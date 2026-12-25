# litert-community/Kev-0.8B-LiteRT

## Resumen

Kev-0.8B-LiteRT es la conversion a LiteRT (TFLite) del modelo de decision Kev-0.8B de Jared Palmer, publicada por la comunidad litert-community. No es un modelo generativo: lee un texto de entrada (el "state") y un conjunto de preguntas tipadas sobre el (si/no, eleccion multiple y puntuacion) y devuelve, para cada pregunta, una opcion con sus probabilidades. Internamente es un backbone Qwen3.5-0.8B adaptado con LoRA de rango 16 y una cabeza de puntero de dos capas lineales que transforma los estados ocultos en esas probabilidades.

Su relevancia radica en que permite clasificacion y decision estructurada en dispositivo (Android, Apple Silicon) sin generar texto, con inferencia verificada en CPU y GPU de Apple M4 Max, GPU y NPU del Galaxy S26 y precision de fp16 con acumulacion fp32. El repositorio empaqueta el backbone en ocho ficheros LiteRT con la LoRA fusionada en los pesos: seis grafos por filas de hasta 64, 128, 256, 512, 1.024 y 2.048 tokens, y dos pares con estado compartido (hasta 128 o 256 tokens de estado y 64 por pregunta).

El tamanio del repositorio es de 14 GB, lo que refleja las multiples variantes y precisiones, no un modelo de 14 GB. La licencia Apache 2.0 y la disponibilidad de formatos alternativos (Core ML, ONNX, GGUF, RKNN y MLX) facilitan su integracion en pipelines de movil y escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3.5-0.8B-Base con LoRA rango-16 fusionada y cabeza de puntero de dos capas lineales |
| Parametros totales | 0,8B (backbone Qwen3.5-0.8B-Base); parametros de la cabeza: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 2.048 tokens en grafos por filas; en modo par, estado hasta 256 tokens y 64 tokens por pregunta |
| Tipos de cuantizacion | No disponible (ficheros LiteRT en fp32/fp16 segun ruta; fp16 con acumulacion fp32 en GPU Android) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT / TFLite (ocho grafos mas safetensors para la cabeza); tambien Core ML, ONNX, GGUF, RKNN y MLX en repos de terceros |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B-Base, sobre el que se aplico una adaptacion LoRA de rango 16. La cabeza de salida es un puntero de dos capas lineales que lee los estados ocultos y los convierte en distribuciones de probabilidad por pregunta. Kev no genera texto en ningun caso: para cada pregunta tipada (`noul` para si/no, `choice` para eleccion multiple y `score` para puntuacion) devuelve una opcion con probabilidades y confianza asociada.

La version LiteRT sustituye la ejecucion PyTorch por grafos de LiteRT que devuelven estados ocultos; el host en Python o Kotlin construye las filas de entrada y aplica la cabeza. La LoRA esta fusionada en los pesos. Los grafos se dividen por longitud de fila (64, 128, 256, 512, 1.024 y 2.048 tokens) y existen pares de estado compartido en los que se procesa el estado una sola vez y despues cada pregunta por separado. En la actualizacion del 5 de octubre de 2026 se reescribio el kernel Gated DeltaNet por chunks (mismo resultado con distinta secuencia de pasos; los estados ocultos cambian como maximo 2,3e-5 y las probabilidades 4,7e-6 en 402 preguntas de test, sin cambios en la opcion mas probable). El grafo fp32 de 512 tokens paso de 20.873 a 8.327 operadores. No se detallan datos de entrenamiento (tokens, composicion del dataset, uso de RLHF/DPO) en la informacion disponible.

## Capacidades

- Clasificacion y decision estructurada: responde preguntas si/no (`noul`), de eleccion multiple (`choice`) y de puntuacion ordinal (`score`) sobre un texto.
- Salida con probabilidades por opcion y metrica de confianza; no genera texto libre.
- Interfaz de peticion segun el esquema `/v1/systemone` del servidor del autor.
- Routage entre ejecucion por filas y modo par (estado compartido) mediante la opcion `mode` (`auto`, `row`, `pair`).
- Inferencia en dispositivo: Android (GPU y NPU Qualcomm HTP), Apple Silicon (CPU y Metal GPU) y escritorio.
- Idiomas: solo ingles.
- Sin soporte de tool calling, agentes, vision ni audio descrito en la informacion disponible.

## Casos de uso

- Clasificacion de tickets de soporte: con el estado (texto del ticket) y preguntas tipadas se asigna equipo (`choice`), se detecta si existe plazo (`noul`) y se valora el malestar del cliente (`score`) en una sola inferencia; el ejemplo de la model card lo demuestra con tres preguntas sobre 216 tokens de entrada.
- Triaje de correo o formularios en movil: al ejecutarse en Android (GPU o NPU del Galaxy S26) o Apple Silicon, permite decidir categoria, urgencia y ruta sin salir del dispositivo, util cuando no se pueden enviar datos a la nube.
- Moderacion y filtrado de contenido en cliente: preguntas booleanas y de puntuacion sobre fragmentos de texto para etiquetar si un mensaje cumple una politica, con probabilidad por clase en lugar de texto generado.
- Encuestas y feedback estructurado: convertir resenas o comentarios en puntuaciones ordinales y etiquetas de aspecto, usando `score` y `choice` de forma consistente.
- Clasificacion de documentos en pipelines de escritorio: procesar hasta 2.048 tokens por fila (o estado de 256 tokens con preguntas de 64) para routing documental en herramientas locales.
- Extraccion de decisiones en asistentes: sustituir generacion por puntero para reducir riesgo de alucinacion cuando solo se necesita elegir entre opciones predefinidas, como asignar prioridad o departamento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta verificaciones de fidelidad frente a la referencia PyTorch fp32: en todos los ficheros la opcion mas probable coincide con la referencia salvo en empates (diferencia <= 0,02), y las probabilidades difieren como maximo 0,0104 en escritorio, 0,0110 en la GPU del S26 y 0,0134 en su NPU.

| Verificacion | Resultado |
|---|---|
| Diferencia maxima de probabilidades (escritorio) | 0,0104 |
| Diferencia maxima de probabilidades (Galaxy S26 GPU) | 0,0110 |
| Diferencia maxima de probabilidades (Galaxy S26 NPU) | 0,0134 |
| Empates en la referencia | Diferencia <= 0,02 entre las dos opciones mas probables |
| Tension del kernel Gated DeltaNet (cambio de estados ocultos) | <= 2,3e-5 |
| Operadores del grafo fp32 de 512 tokens | 8.327 (antes 20.873) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; un backbone de 0,8B en fp32 ronda los 3-4 GB de pesos y en fp16 los 1,5-2 GB aproximados, pero la model card no publica cifras.
- GPU recomendadas: Apple M4 Max (CPU y Metal en fp32), GPU del Galaxy S26 y NPU Qualcomm HTP (grafos de 64, 128 y 256 tokens).
- Consumidor: si, cabe en GPU integradas y moviles; se ha ejecutado en Galaxy S26 GPU/NPU y Apple M4 Max.
- Despliegue: LiteRT 2.2.0 con `ai-edge-litert` 2.2.0 en Python, y LiteRT 2.2.0 en Kotlin/C para Android (GPU con `FP16_WITH_FP32_ACCUM`, NPU HTP).
- Latencia y throughput: no disponibles; la respuesta de ejemplo incluye `latency_ms` pero no se publica su valor.
- En Android GPU, la precision debe ser fp16 con acumulacion fp32; con fp16 por defecto en escritorio aparecieron NaN en 18 de 393 filas en los ficheros del 4 de octubre de 2026.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kev-0.8B-LiteRT | 0,8B | 2.048 tokens (filas) / 256+64 (pares) | Decision y clasificacion estructurada | Apache 2.0 | Hugging Face, LiteRT |
| jaredpalmer/kev-0.8b | 0,8B | no disponible | Modelo original de decision | no disponible | Hugging Face, PyTorch/MLX |
| FluidInference/kev-0.8b-coreml | 0,8B | no disponible | Misma tarea, formato Core ML | no disponible | Hugging Face |
| ggml-org/Kev-0.8B-GGUF | 0,8B | no disponible | Misma tarea, formato GGUF | no disponible | Hugging Face |

Las alternativas listadas son conversiones del mismo modelo base a otros formatos y no modelos comparables en capacidades; no se dispone de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no documentados; al ser un modelo en ingles derivado de Qwen3.5, es razonable esperar sesgos propios del backbone y del dataset de adaptacion, aunque no se detallan.
- Alucinacion: el modelo no genera texto, por lo que el riesgo clasico se reduce, pero las salidas son probabilidades y pueden estar mal calibradas; la model card reporta empates donde la diferencia entre opciones es <= 0,02.
- Idioma: solo ingles; otras lenguas no estan soportadas de forma declarada.
- Contexto: el estado se limita a 256 tokens en el modo par y las filas a 2.048 tokens en el mayor grafo; las preguntas en modo par son de 64 tokens.
- Precision: en Android GPU es obligatorio fp16 con acumulacion fp32; en escritorio el Python `GpuOptions` solo ofrece fp32, y la ejecucion en GPU con fp16 por defecto producia NaN en versiones anteriores.
- Licencia: Apache 2.0, lo que permite uso comercial con las obligaciones habituales de notificacion y atribucion; los repos de terceros (Core ML, ONNX, GGUF, RKNN) no han sido verificados por el mantenedor.
- Integracion: este repositorio solo contiene estados ocultos; el host debe construir entradas y aplicar la cabeza (`head/kev_0.8b_pointer_head.safetensors`), y las respuestas siguen el esquema `/v1/systemone` del servidor del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/Kev-0.8B-LiteRT
- Modelo base: https://huggingface.co/jaredpalmer/kev-0.8b
- Backbone Qwen3.5-0.8B-Base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Repositorio del autor (Kev): https://github.com/jaredpalmer/kev
- Core ML: https://huggingface.co/FluidInference/kev-0.8b-coreml
- ONNX: https://huggingface.co/midudev/kev-0.8b-ONNX
- GGUF: https://huggingface.co/ggml-org/Kev-0.8B-GGUF
- RKNN: https://huggingface.co/ShiWarai/kev-0.8b-rknn
