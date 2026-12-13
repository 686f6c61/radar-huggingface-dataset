# andreped/vela3.1-onnx

## Resumen

Vela 3.1 ONNX es una conversión no oficial de los modelos de decisión Vela 3.1 (familia pico-150m y pico-380m) al formato ONNX, empaquetada específicamente para su ejecución en el navegador mediante onnxruntime-web, con soporte para los backends WASM (CPU) y WebGPU. Los modelos originales fueron desarrollados por vLLM Semantic Router y KR Labs, y esta conversión corre a cargo de andreped. El repositorio incluye tanto el codificador como las cabezas de lectura de decisión, de modo que una llamada completa consiste en renderizar la plantilla, tokenizar, ejecutar un único forward por pregunta y aplicar softmax sobre los logits resultantes.

El modelo no es un generador de texto al uso, sino un clasificador de decisión ("system-one") que responde a preguntas de elección múltiple o de sí/no evaluando opciones descritas en texto. Está pensado para actuar como enrutador de comandos y planificador dentro de asistentes ligeros que corren íntegramente en el cliente, sin depender de un LLM generativo. Esta orientación lo hace relevante para despliegues web de baja latencia y sin coste de inferencia en servidor.

La conversión ofrece dos variantes de tamaño (150M y 380M parámetros) y dos formatos de cuantización por carpeta: un modelo int8 dinámico para WASM/CPU y un modelo con pesos en fp16 para WebGPU. El repositorio ocupa 3,0 GB y se distribuye bajo licencia Apache-2.0, la misma que los modelos de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder con cabezas de decisión (choice / yes-no); exportado a ONNX |
| Parametros totales | 150M (pico-150m) y 380M (pico-380m) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la entrada es `input_ids` [1, T] sin límite publicado en la información) |
| Tipos de cuantizacion | int8 dinámico (WASM/CPU) y fp16 en pesos con cómputo fp32 (WebGPU) |
| Idiomas soportados | en, de, fr, es, it, pt, nl, pl, hu, ru, ar, hi, ja, ko, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_quantized.onnx`, `model_fp16w.onnx`) |

## Arquitectura y entrenamiento

Los modelos de origen son encoders transformer de pequeño tamaño (150M y 380M parámetros) con una ruta de decisión añadida: en lugar de generar texto, proyectan el estado de la secuencia sobre un conjunto de opciones candidatas y emiten logits por opción. La exportación ONNX conserva el codificador y las cabezas de lectura, e introduce una interfaz de entrada específica: `input_ids` [1, T] de tipo int64, `opt_pos` [K] con las posiciones de los marcadores de opción `[O]`, y `pool` [2] con el inicio y fin del tramo de estado. La salida es `logits` [K], cuya softmax proporciona las probabilidades de cada opción.

La plantilla de renderizado (`render31`) sigue el formato `[BOS] [Q] instructions ([O] name[: description])* [SEP_SCHEMA] [SEG_user] state [EOS]`, donde una pregunta de sí/no se representa como la elección `{no, yes}`. Las cadenas se usan tal cual y el resto de valores se serializan como JSON compacto; el texto se tokeniza sin tokens especiales. En cuanto a la cuantización, el archivo int8 mantiene RoPE, atención, proyecciones down del MLP y cabezas en fp32, mientras que el archivo fp16w almacena pesos en fp16 pero realiza el cómputo en fp32 (conversión al cargar). No se distribuye un archivo con cómputo fp16 completo porque en el EP de WebGPU de onnxruntime-web invierte decisiones (máx. |Δp| de 0,8). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de decisión zero-shot: responde preguntas de elección múltiple y de sí/no comparando el estado contra descripciones de opciones.
- Enrutamiento de comandos: selecciona la acción adecuada entre un conjunto de comandos descritos.
- Planificación multi-paso: un plan se compone de una o varias decisiones encadenadas.
- Ejecución en navegador: soporte para WASM (CPU) y WebGPU mediante onnxruntime-web.
- Multilingüe: 15 idiomas declarados (en, de, fr, es, it, pt, nl, pl, hu, ru, ar, hi, ja, ko, zh).
- Integración en asistentes: API JS `loadVela({ baseUrl }).decide(state, questions)` que devuelve respuestas "System One".
- No genera texto libre, no hace tool calling generativo ni razonamiento multi-turno autónomo más allá de la composición de decisiones.

## Casos de uso

- Enrutamiento de comandos en asistentes web: el modelo clasifica la intención del usuario contra un catálogo de comandos descritos, con latencias de ~37 ms por decisión en WebGPU (pico-150m), lo que permite respuesta interactiva sin servidor.
- Planificación ligera en cliente: encadena varias decisiones para construir un plan de acciones (89% de acierto y ~86 ms por plan en las pruebas del autor con pico-150m en WebGPU), adecuado para asistentes que deben funcionar offline.
- Clasificación zero-shot de textos cortos: al aceptar descripciones de opciones en texto, sirve para etiquetar estados o mensajes contra categorías definidas en tiempo de ejecución sin reentrenamiento.
- Despliegue en navegador sin backend: los archivos int8 (~210 MB para 150m, ~610 MB para 380m) permiten ejecución WASM en CPU con ~80 ms por pregunta, útil para aplicaciones que no pueden enviar datos a un servidor.
- Filtrado y pre-selección antes de un LLM: usar el modelo como primera etapa para decidir si una consulta requiere invocar un modelo mayor, reduciendo coste y latencia.
- Asistentes multilingües embebidos: con 15 idiomas soportados, puede gestionar la selección de comandos en aplicaciones internacionales sin modelos separados por idioma.
- Prototipado de sistemas de decisión: la paridad documentada con el paquete PyTorch (ids idénticos, |Δp| ≤ 0,0003 en fp32/fp16w) facilita validar en JS lo desarrollado en Python.

## Benchmarks y rendimiento

Datos indicativos medidos en Chrome sobre un Apple M4 Pro (noviembre de 2026), con conjuntos de evaluación pequeños (28 casos de enrutamiento, 14 comandos, 9 conversaciones multi-turno). El autor advierte que son indicaciones, no una tabla de clasificación.

Decisión única (una pregunta, mediana tras calentamiento):

| Modelo | Dispositivo | Tiempo por pregunta |
|---|---|---|
| pico-150m `model_fp16w.onnx` | WebGPU | ~25 ms |
| pico-150m `model_quantized.onnx` | WASM (CPU) | ~80 ms |

Tareas de asistente (acierto · mediana por llamada):

| Modelo | Dispositivo | Enrutamiento | Comandos | Planes | Total tres tareas |
|---|---|---|---|---|---|
| pico-150m | WebGPU | 100% · 37 ms | 93% · 170 ms | 89% · 86 ms | 6,1 s |
| pico-380m | WebGPU | 96% · 51 ms | 79% · 284 ms | 56% · 286 ms | 11,4 s |
| pico-150m | WASM (CPU) | 100% · 223 ms | 93% · 1,4 s | 89% · 835 ms | 50,7 s |
| Qwen3.5 2B (LLM vía prompting) | GPU nativa (Ollama) | 96% · 376 ms | 86% · 658 ms | 78% · 653 ms | 37,7 s |
| Qwen3.5 2B (LLM vía prompting) | CPU nativa (Ollama) | 93% · 837 ms | 86% · 1,65 s | 78% · 1,47 s | 85,5 s |

Notas del autor: el prompt del LLM incluye varios de los inputs de evaluación como ejemplos few-shot, mientras que las descripciones de opciones de los modelos de decisión no los incluyen. pico-380m es más sensible a la redacción de las opciones que pico-150m. En estas tareas, el archivo int8 de CPU y el de WebGPU puntúan igual que fp32.

## Requisitos de hardware

- VRAM/tamaño en memoria: int8 ~210 MB (pico-150m) y ~610 MB (pico-380m); fp16w ~305 MB y ~760 MB respectivamente.
- GPU recomendadas: cualquier GPU con soporte WebGPU en navegador (probado en Apple M4 Pro); no se documentan requisitos para A100, H100 o RTX 4090 porque el destino es el navegador.
- Cabe en GPU de consumo: sí, por tamaño; la ejecución probada es WebGPU en cliente, no CUDA nativa.
- Opciones de despliegue: onnxruntime-web con backends WASM y WebGPU; el script de exportación es `scripts/export_vela_web.py` y el cargador JS `src/js/assistant/engine/vela.js` del repositorio AndreOS.
- Latencia y throughput: ~25 ms por pregunta en WebGPU y ~80 ms en WASM para pico-150m; el total de las tres tareas de asistente es 6,1 s (WebGPU) y 50,7 s (WASM).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enrutamiento (acierto · tiempo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vela 3.1 pico-150m (ONNX) | 150M | No disponible | 100% · 37 ms (WebGPU) | Apache-2.0 | Hugging Face, navegador |
| Vela 3.1 pico-380m (ONNX) | 380M | No disponible | 96% · 51 ms (WebGPU) | Apache-2.0 | Hugging Face, navegador |
| Qwen3.5 2B (vía prompting) | 2B | No disponible | 96% · 376 ms (GPU nativa) | No disponible | Ollama |

La comparación directa con LLM generativos no es homogénea: los modelos de decisión no generan texto y dependen de la redacción de las opciones, mientras que el LLM usa ejemplos few-shot en el prompt. No se dispone de datos de benchmarks estándar (MMLU, HumanEval, GSM8K) para estos modelos.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni admite tool calling en el sentido habitual; solo emite probabilidades sobre opciones predefinidas.
- Calidad muy dependiente de la redacción y el nombre de las opciones; pico-380m es especialmente sensible a ello según el autor.
- Los conjuntos de evaluación son pequeños (28, 14 y 9 casos), por lo que los porcentajes deben interpretarse como indicativos.
- El archivo int8 introduce desviaciones de probabilidad notables (máx. |Δp| ≈ 0,11 en pico-150m y 0,06 en pico-380m) aunque mantiene las mismas elecciones.
- No se distribuye cómputo fp16 completo porque en WebGPU de onnxruntime-web invierte decisiones (máx. |Δp| 0,8); usar fp16w con cómputo fp32.
- Conversión no oficial: la autoría y el mantenimiento de los modelos originales corresponden a vLLM Semantic Router y KR Labs.
- No hay información publicada sobre sesgos, datos de entrenamiento ni riesgos de alucinación específicos; al ser un clasificador, el riesgo se traslada a decisiones erróneas de enrutamiento o planificación.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de los modelos base en sus repositorios originales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/andreped/vela3.1-onnx
- Modelo base pico-150m: https://huggingface.co/vllm-sr/vela3.1-pico-150m
- Modelo base pico-380m: https://huggingface.co/vllm-sr/vela3.1-pico-380m
- Colección Vela 3.0: https://huggingface.co/collections/vllm-sr/vela-30
- Repositorio AndreOS (cargador JS y script de exportación): https://github.com/andreped/AndreOS
- Documentación de onnxruntime-web: https://onnxruntime.ai/docs/tutorials/web/
