# AnChill/Tintser-TNano-3

## Resumen

Tintser TNano 3 es un modelo de lenguaje en vietnamita de escala ultrapequeña desarrollado por AnChill y distribuido en formato GGUF compatible con llama.cpp. Con 68.400 parámetros únicos y una arquitectura de tipo GPT-2 de tres capas, está pensado como experimento de generación de texto a nivel de carácter (vocabulario de 240 símbolos) y no como un asistente generalista.

El modelo se publica bajo licencia Apache-2.0 e incluye dos ficheros de pesos (F16 e INT8 por filas), un tokenizador de caracteres, la definición de arquitectura en PyTorch y un conjunto de benchmarks propio. Su valor práctico reside en servir de referencia mínima para validar pipelines de inferencia GGUF, estudiar el comportamiento de la cuantización en modelos de tamaño extremo y como base didáctica para arquitecturas transformer reducidas.

Es relevante ahora por su fecha de publicación reciente (diciembre de 2026) y porque documenta de forma explícita una limitación técnica interesante: la dimensión oculta (48) y el tamaño de vocabulario (240) no son múltiplos de 32, por lo que las cuantizaciones nativas block-32 de GGML (Q4_0, Q8_0) no son aplicables sin alterar la arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo GPT-2: LayerNorm + GELU, positional embedding aprendido, tied input/output, 3 capas |
| Parametros totales | 68.400 únicos (con embedding atado); el contador de GGUF muestra 79.900 al contar por separado el tensor `output.weight` |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 192 tokens (`seq_len`) |
| Tipos de cuantizacion | F16 (fichero principal) e INT8 por filas en contenedor F16 (cabecera marcada como Q8_0); 4-bit solo como simulación de referencia |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (arquitectura `gpt2`, F16 en pesos, F32 en biases, tokenizador a nivel de carácter) |

Dimensiones internas: `d=48`, `n_layer=3`, `n_head=4`, `ffn=64`; vocabulario de 240 símbolos que incluye `<pad>`, `<eos>` y `<unk>`.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo GPT-2 reducida al mínimo: tres bloques con atención multi-cabeza de 4 cabezas sobre dimensión 48, capa feed-forward de 64 unidades, LayerNorm, activación GELU, positional embeddings aprendidos y pesos de entrada/salida atados (tied embeddings). El tokenizador es a nivel de carácter con un vocabulario de 240 entradas, lo que implica que el modelo opera secuencia a secuencia sobre caracteres individuales en lugar de subpalabras.

No se han publicado datos sobre el corpus de entrenamiento, el número de tokens procesados, la composición del dataset ni sobre si se emplearon técnicas de ajuste como RLHF o DPO. Tampoco se documenta el proceso de optimización ni hiperparámetros de entrenamiento. La innovación técnica destacable del repositorio es la gestión de cuantización: como `d=48` y `vocab=240` no son múltiplos de 32 (tamaño de bloque de GGML), las cuantizaciones nativas Q4_0/Q8_0 no se pueden aplicar sin cambiar la arquitectura, por lo que el autor distribuye F16 exacto y una variante INT8 por filas dentro de un contenedor F16 con cabecera Q8_0.

## Capacidades

- Generación de texto en vietnamita a nivel de carácter, con respuestas estables para formulaciones ya vistas durante el entrenamiento y sus variantes de mayúsculas, minúsculas y puntuación.
- Generación condicionada por prompt con formato simple `User: {pregunta}\nAssistant:`.
- Funcionamiento en modo greedy (`temperature=0.1`, `top_k=1`) y con muestreo (`temperature=0.2`, `top_k=15`).
- No dispone de soporte documentado de tool calling ni de function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso.
- No dispone de capacidades de visión, audio ni modo de razonamiento explícito.
- Multilingüismo: únicamente vietnamita; no se declaran otros idiomas.

## Casos de uso

- Validación de pipelines GGUF en llama.cpp: el modelo sirve como carga mínima para comprobar que el entorno de inferencia, el tokenizador de caracteres y la carga de ficheros GGUF funcionan correctamente antes de pasar a modelos grandes. Al pesar muy poco y tardar milisegundos en cargar, permite iterar rápido sobre integraciones.
- Pruebas unitarias de motores de inferencia: útil para verificar el comportamiento de `n_ctx=192`, el manejo de tokens especiales `<pad>`, `<eos>` y `<unk>` y la paridad entre implementaciones (PyTorch de referencia frente a llama.cpp), dado que el autor reporta coincidencia del 100% en 92+5 casos.
- Estudio académico de cuantización en modelos ultrapequeños: el repositorio aporta una comparativa medida de F16, INT8 y 4-bit (perplejidad 1,0018 / 1,0019 / 1,2480) que sirve para ilustrar por qué la cuantización agresiva degrada severamente modelos de este tamaño (15,2% frente a 100% de acierto).
- Docencia y divulgación sobre transformers: la definición `model.py` en PyTorch y las dimensiones explícitas (`d=48`, 3 capas, 4 cabezas) permiten recorrer paso a paso la arquitectura sin la complejidad de un modelo grande.
- Generación de texto experimental en vietnamita a nivel de carácter: para prototipos que necesiten completar o continuar cadenas de caracteres dentro del dominio aprendido, con prompts normalizados en minúsculas y sin puntuación.
- Banco de pruebas de tokenizadores de caracteres: útil para comprobar la normalización (`lower()` más eliminación de puntuación conservando diacríticos vietnamitas) en flujos de preprocesado.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un conjunto interno (92 preguntas aprendidas, 5 preguntas de respuesta abierta, 20 preguntas fuera de dominio), con comparación entre 16-bit, 8-bit y una simulación de 4-bit:

| Metrica | 16-bit (F16) | 8-bit (INT8) | 4-bit (INT4) |
|---|---:|---:|---:|
| RMSE de pesos frente al original | 0,000034 | 0,000917 | 0,016601 |
| Error absoluto máximo | 0,000244 | 0,004169 | 0,072885 |
| Teacher-forced loss | 0,00182 | 0,00186 | 0,22151 |
| Perplejidad | 1,0018 | 1,0019 | 1,2480 |
| 92 preguntas (muestreo) | 92/92 (100%) | 92/92 (100%) | 14/92 (15,2%) |
| 92 preguntas (greedy) | 92/92 (100%) | 92/92 (100%) | 15/92 (16,3%) |
| 5 preguntas de respuesta abierta | 5/5 | 5/5 | 0/5 |
| 20 preguntas fuera de dominio (OOD) | 13/20 (65%) | 12/20 (60%) | 0/20 (0%) |

Ambos ficheros publicados (F16 e int8) se cargaron y generaron con `llama_cpp`, alcanzando 92/92 + 5/5 y coincidiendo con la implementación de PyTorch de referencia. No hay cifras comparativas frente a modelos estándar (MMLU, HumanEval, GSM8K u otros) porque el modelo no soporta tareas generales de ese tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 MB de pesos en FP16 (68.400 parámetros × 2 bytes ≈ 137 KB), más el pequeño overhead de contexto (192 posiciones) y el tokenizador. Cabe con holgura en cualquier dispositivo.
- GPU recomendadas: no requiere GPU; funciona igualmente en CPU. Cualquier GPU consumer (incluso integradas) es suficiente.
- Cabe en GPU consumer: sí, en todas, desde tarjetas de gama baja hasta iGPU y dispositivos embebidos.
- Opciones de despliegue: llama.cpp y su binding `llama_cpp` para Python; cualquier runtime compatible con GGUF de arquitectura `gpt2`. vLLM, TGI o Ollama no aportan ventaja en este tamaño y no están documentados como soportados por el autor.
- Latencia y throughput: no disponibles de forma explícita; el autor indica que las pruebas con `llama_cpp` se ejecutan directamente, pero no publica mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

No se han identificado modelos comparables directos en la información disponible (modelos de generación de texto en vietnamita con 68.400 parámetros, tokenizador de caracteres y longitud de contexto de 192). Las alternativas habituales de la misma categoría (GPT-2 small con 124 millones de parámetros, TinyStories o modelos incarnation de nanoGPT) difieren en escala, idioma y propósito, por lo que no existe una comparativa publicada con métricas homogéneas. Indicar "no disponible" en los apartados de parámetros, contexto y rendimiento comparado.

| Modelo | Parametros | Contexto | Idioma | Licencia | Comparativa |
|---|---:|---:|---|---|---|
| Tintser TNano 3 | 68.400 | 192 | vietnamita | Apache-2.0 | Referencia |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo experimental ultrapequeño: el autor indica explícitamente que responde de forma estable solo a formulaciones aprendidas y sus variantes de mayúsculas, minúsculas y puntuación, y que puede mostrarse confusa o rechazar preguntas fuera de dominio.
- No apto para tareas que exijan precisión alta ni para producción real de asistencia al usuario.
- Riesgo de alucinación elevado fuera del dominio de entrenamiento (solo 13/20 aciertos en preguntas OOD, 65%).
- Ventana de contexto muy corta (192 tokens), lo que impide conversaciones multi-turno extensas o documentos largos.
- Monolingüe: solo vietnamita. No se ha evaluado en castellano ni en otros idiomas.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales conocidas, si bien el modelo no está pensado para dicho uso por sus limitaciones funcionales.
- Cuantización: las cuantizaciones nativas Q4_0/Q8_0 de GGML no son aplicables por las dimensiones (48 y 240 no son múltiplos de 32); el fichero `int8` es en realidad INT8 por filas dentro de un contenedor F16 con cabecera Q8_0, no un Q8_0 block-32 nativo.
- La cuantización a 4-bit degrada severamente el modelo (perplejidad de 1,0018 a 1,2480 y acierto del 100% al 15,2% en el conjunto de 92 preguntas): no se recomienda su uso.
- Número de parámetros: la página de Hugging Face muestra 79.900 al contar `output.weight` por separado; el número real único es 68.400 por el embedding atado.
- Descargas registradas: 0 en el momento de la consulta; comunidad e historial de uso mínimos.
- No hay documentación sobre sesgos, datos de entrenamiento, procedencia del corpus ni evaluación de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AnChill/Tintser-TNano-3
- No se han encontrado otros enlaces (paper, blog, repositorio de código o demo) en la información disponible.
