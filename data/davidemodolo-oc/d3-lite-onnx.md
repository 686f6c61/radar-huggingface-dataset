# davidemodolo-oc/d3-lite-onnx

## Resumen

d3-lite ONNX es la exportación a formato ONNX del modelo vllm-sr/d3-lite, un modelo de decisión de 0,85B parámetros construido sobre Qwen3.5-0.8B. Lo desarrolla el usuario davidemodolo-oc y su función no es generar texto, sino calcular la probabilidad de respuestas tipadas (sí/no, opción múltiple, puntuación en una escala) en un único forward pass. El modelo devuelve probabilidades calibradas por opción, lo que permite fijar umbrales de decisión ajustables sin necesidad de decodificación autoregresiva.

La relevancia de esta versión concreta está en su empaquetado: un único `model.onnx` con pesos lineales cuantizados a int8 mediante MatMulNBits, un fichero `readout.bin` con la matriz de lectura de códigos de respuesta y los ficheros de tokenizador originales. Está pensado para ejecutarse con ONNX Runtime, incluyendo onnxruntime-web sobre WebGPU o WebAssembly, lo que abre la puerta a inferencia de decisiones directamente en el navegador.

El modelo hereda la arquitectura híbrida de Qwen3.5: seis capas de atención completa y capas Gated DeltaNet (atención lineal con scan causal). La exportación preserva el modo de atención no causal en las capas completas, igual que el runtime original. La licencia es Apache-2.0, tanto del modelo base como de la exportación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 6 capas de atención completa (MultiHeadAttention no causal) + capas Gated DeltaNet (atención lineal causal), backbone Qwen3.5-0.8B |
| Parametros totales | 0,85B (según model card del base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el prompt se procesa completo en un forward pass; sin cifra publicada) |
| Tipos de cuantizacion | int8 (MatMulNBits) en pesos lineales; tabla de embeddings int8; readout en float32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`), `readout.bin` (float32 little endian), `tokenizer.json`, `decision_config.json` |

## Arquitectura y entrenamiento

El modelo base d3-lite se construye sobre Qwen3.5-0.8B y se presenta como un "decision model" bajo la System One API: recibe un estado (texto libre) y preguntas tipadas, y devuelve la probabilidad de cada respuesta en un solo forward pass, sin generar texto. La arquitectura combina capas de atención completa con capas Gated DeltaNet, un mecanismo de atención lineal con scan causal que reduce el coste computacional en secuencias largas.

La exportación ONNX se realizó con el model builder de onnxruntime-genai 0.20.0 (`-p int8 -e cpu`, `exclude_lm_head=true`) sobre los pesos originales. Las seis capas de atención completa usan MultiHeadAttention sin máscara causal (`attention_mode: noncausal_full_attention`), de modo que cada posición lee el prompt completo, replicando el comportamiento del runtime original. La tabla de embeddings int8 se lee con operadores estándar (Gather, Cast, Sub, Mul, Reshape) en lugar de GatherBlockQuantized para garantizar compatibilidad con el backend WebAssembly de onnxruntime-web. No se detallan en la información disponible los datos de entrenamiento, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Clasificación y decisión con probabilidades calibradas: devuelve la probabilidad de cada opción de una pregunta tipada (sí/no, opción múltiple, escala).
- Preguntas de sí/no con dos opciones (false, true) y preguntas de opción múltiple con hasta 255 códigos de respuesta definidos en `decision_config.json`.
- Puntuación en escala: el modelo puede asignar una puntuación dentro de un rango definido por la pregunta.
- Procesamiento de estado en texto libre: cualquier texto (documento, estado de agente, página web) sirve como contexto de entrada.
- Sin generación de texto: no produce respuestas en lenguaje natural, solo distribuciones de probabilidad sobre opciones.
- Ejecución en navegador vía onnxruntime-web sobre WebGPU o WebAssembly.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Enrutamiento de consultas: dado el texto de una petición de usuario, formular preguntas tipadas (por ejemplo, "¿es una consulta de facturación?") y usar la probabilidad devuelta para dirigir la petición al departamento o pipeline adecuado, ajustando el umbral según la tolerancia a errores.
- Moderación de contenido: evaluar si un texto cumple una política concreta mediante preguntas de sí/no y fijar un umbral estricto para reducir falsos negativos en producción.
- Verificación de documentos: comprobar si un documento contiene una cláusula, un dato o un requisito mediante preguntas de opción múltiple sobre el texto completo, aprovechando que el prompt se procesa entero en un forward pass.
- Control de estado de agentes: inspeccionar el estado textual de un agente y decidir si debe continuar, detenerse o escalar, usando probabilidades calibradas en lugar de generación libre.
- Clasificación en el navegador: desplegar el modelo con onnxruntime-web sobre WebGPU para tareas de clasificación en cliente sin enviar datos a un servidor, útil en aplicaciones web con requisitos de privacidad.
- Filtrado previo en pipelines RAG: decidir si un fragmento recuperado es relevante para la consulta antes de pasarlo a un modelo generativo, reduciendo coste y latencia.
- Evaluación de calidad de respuestas: puntuar en una escala la adecuación de una respuesta generada por otro modelo, usando la salida probabilística como señal de control.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Sí documenta una prueba de paridad frente al runtime original (BF16 en CPU) con dos preguntas de sí/no por página:

| Conjunto | Decisiones | Mayor diferencia de probabilidad | Decisiones distintas |
|---|---|---|---|
| 41 páginas web | 82 | 0,043 | 0 |
| 2 páginas web más (HTML estático y tras renderizado) | 8 | 0,014 | 0 |

Además, la exportación sin cuantizar coincide con el backbone PyTorch con similitud coseno de 0,99999 en el último estado oculto. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,8 GB, lo que da una cota superior del peso en disco; con pesos int8 el modelo cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con soporte WebGPU para la variante web; en servidor, GPUs de gama media o incluso CPU son suficientes dado el tamaño de 0,85B parámetros.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con al menos 2-4 GB de memoria libre; también en CPU.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA), onnxruntime-web sobre WebGPU o WebAssembly.
- Latencia y throughput: no disponibles en la información proporcionada; la ejecución es de batch 1 con un único forward pass por pregunta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| d3-lite ONNX (esta ficha) | 0,85B | no disponible | Decisión con probabilidades | Apache-2.0 | ONNX int8 |
| vllm-sr/d3-lite (base) | 0,85B | no disponible | Decisión con probabilidades | Apache-2.0 | PyTorch/BF16 |
| Qwen3.5-0.8B | 0,8B | no disponible | Generación de texto | Apache-2.0 | safetensors |
| Clasificadores BERT pequeños | 0,1-0,3B | 512 tokens típicamente | Clasificación supervisada | variable | safetensors/ONNX |

La comparación con clasificadores BERT pequeños es aproximada: d3-lite no requiere entrenamiento específico por tarea, sino que formula preguntas tipadas sobre el prompt. No se dispone de datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- El modelo no genera texto: cualquier caso de uso que requiera respuestas en lenguaje natural queda fuera de su alcance.
- Solo procesa texto; no hay soporte de visión, audio ni otras modalidades.
- No se documentan los idiomas soportados; el comportamiento multilingüe es desconocido.
- La ventana de contexto no está publicada; prompts muy largos pueden degradar la calidad de las probabilidades o exceder límites del runtime.
- La cuantización int8 introduce diferencias de hasta 0,043 en probabilidad frente al runtime BF16, aunque en las pruebas de paridad no cambió ninguna decisión.
- La attention no causal en las capas completas implica que cada posición lee todo el prompt; el coste crece con la longitud del estado de entrada.
- Riesgo de alucinación no aplica en el sentido habitual (no genera texto), pero las probabilidades pueden estar mal calibradas para dominios alejados de los datos de entrenamiento originales.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar `LICENSE` y `NOTICE` del modelo original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidemodolo-oc/d3-lite-onnx
- Modelo base: https://huggingface.co/vllm-sr/d3-lite
- Modelo Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio original de d3-lite (referenciado en la model card, fichero `d3_format.py`): no disponible como URL directa en la información proporcionada
- onnxruntime-genai: no disponible como URL directa en la información proporcionada
