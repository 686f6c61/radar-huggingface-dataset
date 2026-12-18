# FahadAlAlawi/Gemma-4-Basalt

## Resumen

Gemma-4-Basalt es un repositorio de pesos cuantizados de la familia Gemma 4 de Google, empaquetados en el formato propietario `.basalt` para su uso con Basalt-RTX40, un motor de inferencia desarrollado por FahadAlAlawi orientado a GPU NVIDIA de la serie RTX 40 (arquitectura Ada, `sm_89`). El repositorio agrupa tres variantes: Gemma 4 26B A4B (mixture of experts), Gemma 4 31B (denso) y Gemma 4 12B (denso), todas derivadas de los checkpoints BF16 de instrucciones de Google mediante cuantizacion sin calibracion sobre datos.

El interes practico del paquete es que ofrece una via de ejecucion local de modelos de hasta 31.000 millones de parametros con contextos de hasta 262.144 tokens en tarjetas consumer de gama alta, combinando NVFP4 en expertos y proyecciones MLP, FP8 en atencion, y manteniendo los embeddings en RAM del sistema. Incluye ademas el drafter asistente de Google para decodificacion especulativa y la torre de vision en los modelos 26B A4B y 31B.

Cada archivo es autocontenido: pesos, tokenizador, plantilla de chat, drafter y, cuando aplica, torre de vision. El proyecto expone APIs compatibles con OpenAI y Anthropic a traves del servidor de Basalt-RTX40.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion de ventana deslizante y capas de atencion completa; variante MoE en 26B A4B y densa en 31B y 12B |
| Parametros totales | 26B (26B A4B), 31B (31B), 12B (12B) |
| Parametros activos | 4B en la variante 26B A4B (128 expertos enrutados por capa, top-8); no aplica en 31B y 12B |
| Longitud de contexto | Hasta 262.144 tokens en 26B A4B y 12B; hasta 262.144 en 31B (la medicion de velocidad usa 229.376); valor por defecto `--max-context` de 8.192 |
| Tipos de cuantizacion | NVFP4 (codigos E2M1 con escala UE4M3 cada 16 valores y escala FP32 por matriz) en expertos de 26B A4B y MLP de 31B; FP8 E4M3 en atencion, MLP compartido de 26B A4B y 12B, y cabeza de salida; BF16 en embeddings de tokens y torre de vision; F32 en router, normas y escalares de capa |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato propietario de Basalt-RTX40); no se distribuyen safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

Los tres modelos base son transformers de Google con una mezcla de capas de atencion completa y capas de ventana deslizante, lo que permite contextos largos manteniendo un coste de cache KV acotado en las capas deslizantes (que usan un anillo de tamano fijo). La variante 26B A4B es un modelo de mezcla de expertos con 128 expertos enrutados por capa y top-8 activos, lo que da 4.000 millones de parametros activos sobre 26.000 millones totales. Las variantes 31B y 12B son densas. Los modelos 26B A4B y 31B incorporan torre de vision, con hasta 280 tokens por imagen; el 12B es solo texto y su archivo no incluye entradas de imagen ni audio.

La cuantizacion se realiza en un unico redondeo desde los pesos BF16 de Google, sin calibracion sobre datos. Los expertos enrutados de 26B A4B y las proyecciones MLP de 31B usan NVFP4 con escalas UE4M3 cada 16 valores (en el caso del 31B, elegidas para minimizar el error cuadratico) y una escala FP32 por matriz. Las proyecciones de atencion de todos los modelos, el MLP compartido de 26B A4B y el 12B, y la cabeza de salida usan FP8 E4M3 con escala FP32 por matriz o por fila. Los embeddings de tokens se mantienen en BF16 en RAM del sistema, el router de 26B A4B en F32, y normas y escalares de capa en F32. El drafter asistente de Google se incluye en FP8 E4M3 y permite decodificacion especulativa con verificacion de los tokens propuestos, de modo que la salida es la del modelo. El modo de razonamiento (etiquetas think) esta activo por defecto y se desactiva con esfuerzo de razonamiento `none`.

## Capacidades

- Generacion de texto en modo conversacional con plantilla de chat incluida en cada archivo.
- Razonamiento con modo thinking activado por defecto y desactivable por parametro de esfuerzo de razonamiento.
- Llamada a herramientas (tool calling) a traves del servidor de Basalt-RTX40.
- Vision en 26B A4B y 31B: codificacion de imagenes con la torre de vision incluida, hasta 280 tokens por imagen, con modo `--vision dynamic`.
- Contexto largo de hasta 262.144 tokens, con cache KV en FP8 opcional (`--kv fp8`) que reduce a la mitad la memoria de las capas de atencion completa.
- Decodificacion especulativa mediante el drafter asistente de Google, desactivable con `--spec 0`.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente en la model card, aunque el tool calling del servidor lo habilita.

## Casos de uso

- Asistente conversacional local en estacion de trabajo con RTX 40: el modelo 26B A4B con 4.000 millones de parametros activos y contexto de hasta 262.144 tokens permite mantener conversaciones largas con historial extenso sin salir de la maquina, usando la API compatible con OpenAI del servidor de Basalt.
- Analisis de documentos extensos: los 262.144 tokens de contexto habilitan el procesamiento de contratos, informes o bases de codigo completas en una sola pasada, con `--kv fp8` para contener el consumo de memoria de la cache.
- Generacion de codigo asistida con herramientas: el soporte de tool calling del servidor permite integrar el modelo en flujos donde debe invocar funciones externas (ejecucion de tests, consultas a repositorios) y razonar en varios pasos con el modo thinking activo.
- Procesamiento de imagenes en local: en las variantes 26B A4B y 31B, la torre de vision integrada permite tareas de descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados, con hasta 280 tokens por imagen.
- Backend de bajo coste para prototipos con API Anthropic: el servidor expone una API compatible con Anthropic, lo que facilita sustituir llamadas a la nube por inferencia local en entornos de desarrollo sin reescribir el cliente.
- Despliegue con reparto de expertos en VRAM y RAM: en la variante MoE, el motor permite colocar expertos de forma flexible y mantener datos del modelo en memoria del sistema, util para GPUs de 16-24 GB que no alojan el modelo completo.
- Evaluacion y comparacion de cuantizaciones: el repositorio publica metricas KLD y acuerdo top-1 frente a BF16, lo que permite usar estos archivos como referencia en estudios de degradacion por cuantizacion en GPUs Ada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card si publica mediciones de velocidad y de fidelidad frente a BF16.

Velocidad en RTX 5090 (400 W) en solitario, KV en FP8 y drafter activo, con prefill de 16K tokens (mediciones de referencia, no benchmarks de la serie RTX 40):

| Modelo | Contexto | Prefill 16K | Decode conversacion | Decode estructurado | Decode prosa |
|---|---:|---:|---:|---:|---:|
| 26B A4B | 262.144 | 21.882 | 438 | 705 | 380 |
| 31B | 229.376 | 5.526 | 165 | 263 | 125 |
| 12B | 262.144 | 10.922 | 259 | 485 | 223 |

Calidad frente a la referencia BF16 de vLLM (KLD menor y acuerdo top-1 mayor indican mayor fidelidad):

| Modelo | Build | Conversaciones | KLD media | Mismo top-1 |
|---|---|---:|---:|---:|
| 26B A4B | `Gemma-4-26B-A4B-it-NVFP4-F8.basalt` | 410 | 0,0293 +/- 0,0015 | 96,25 +/- 0,12 % |
| 26B A4B | Unsloth UD-Q4_K_M GGUF (comparacion, no distribuido) | 417 | 0,0146 | 97,40 % |
| 31B | `Gemma-4-31B-it-NVFP4-F8.basalt` | 410 | 0,0319 +/- 0,0014 | 96,34 +/- 0,11 % |
| 12B | `Gemma-4-12B-it-F8.basalt` | 410 | 0,0126 +/- 0,0006 | 97,34 +/- 0,08 % |

## Requisitos de hardware

- VRAM estimada para inferencia: los tamanos de archivo son 18,4 GB (26B A4B), 26,1 GB (31B) y 14,4 GB (12B). A estos hay que sumar la cache KV (reducible a la mitad con `--kv fp8` en las capas de atencion completa) y los buffers de ejecucion; los embeddings de tokens en BF16 residen en RAM del sistema.
- GPU objetivo: NVIDIA RTX 40-Series (arquitectura Ada, `sm_89`); el motor es especifico para esa arquitectura.
- Cabe en GPU consumer: el 12B (14,4 GB) y el 26B A4B (18,4 GB) son compatibles con tarjetas de 24 GB como la RTX 4090; el 31B (26,1 GB) excede 24 GB y requiere reparto con memoria del sistema o una GPU de mayor capacidad.
- Opciones de despliegue: Basalt-RTX40 mediante `bin/basalt serve`, con APIs compatibles con OpenAI y Anthropic; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI con estos archivos `.basalt`.
- Latencia y throughput: las unicas cifras publicadas son las de la RTX 5090 de la tabla anterior (por ejemplo, 438 tokens/s en decode conversacional para 26B A4B y 165 tokens/s para 31B). El rendimiento real en RTX 40 dependera del modelo de GPU, VRAM disponible, memoria del sistema y configuracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-Basalt 26B A4B | 26B totales, 4B activos (MoE) | 262.144 | Si, 280 tokens/imagen | Apache 2.0 | `.basalt`, Basalt-RTX40 |
| Gemma-4-Basalt 31B | 31B densos | 262.144 | Si, 280 tokens/imagen | Apache 2.0 | `.basalt`, Basalt-RTX40 |
| Gemma-4-Basalt 12B | 12B densos | 262.144 | No | Apache 2.0 | `.basalt`, Basalt-RTX40 |
| Gemma 4 26B A4B-it (Google) | 26B totales, 4B activos | 262.144 | Si | No indicada en la informacion | Checkpoint BF16 original |
| Unsloth UD-Q4_K_M GGUF (comparacion) | 26B A4B | No disponible | No disponible | No disponible | GGUF, usado solo como referencia de calidad |

El paquete se distingue de los checkpoints BF16 originales por su menor huella de memoria (18,4 GB frente a decenas de GB en BF16) y por el formato especifico para GPUs Ada. Frente a la referencia GGUF Q4_K_M de Unsloth, la cuantizacion NVFP4-F8 de Basalt muestra un KLD ligeramente mayor (0,0293 frente a 0,0146) en el 26B A4B.

## Limitaciones y advertencias

- El formato `.basalt` es propietario de Basalt-RTX40 y solo funciona con ese motor en GPUs NVIDIA RTX 40-Series (`sm_89`); no hay conversion documentada a GGUF ni safetensors.
- La cuantizacion introduce degradacion medible frente a BF16: KLD de 0,0126 a 0,0319 segun modelo y acuerdo top-1 entre el 96,25 % y el 97,34 %.
- Las mediciones de velocidad publicadas corresponden a una RTX 5090, no a GPUs RTX 40; el rendimiento real en la arquitectura objetivo no esta documentado.
- El modelo 12B no incluye torre de vision ni entradas de audio en su archivo; es solo texto.
- No se documentan idiomas soportados ni evaluaciones multilingues en la informacion disponible.
- No hay benchmarks de tareas publicados (razonamiento, codigo, matematicas), por lo que la calidad funcional debe validarse por el usuario.
- Riesgo de alucinacion y sesgos conocidos: no documentados en la model card; deben asumirse los del modelo base Gemma 4 de Google.
- La licencia declarada es Apache 2.0, pero conviene verificar las condiciones de uso del modelo base de Google antes de un despliegue comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y las rutas de descarga de la model card apuntan a `jesdga/Gemma-4-Basalt` mientras el ID del repositorio es `FahadAlAlawi/Gemma-4-Basalt`; es una inconsistencia a tener en cuenta.
- El modo thinking esta activo por defecto, lo que incrementa el consumo de tokens si no se configura el esfuerzo de razonamiento en `none`.

## Enlaces

- Hugging Face: https://huggingface.co/FahadAlAlawi/Gemma-4-Basalt
- Repositorio Basalt-RTX40: https://github.com/FahadAlAlawi/Basalt-RTX40
- Releases de Basalt-RTX40: https://github.com/FahadAlAlawi/Basalt-RTX40/releases
- Documentacion de precision: https://github.com/FahadAlAlawi/Basalt-RTX40/tree/main/docs/precision
- Dataset de calidad basalt-quality-v2: https://huggingface.co/datasets/jesdga/basalt-quality-v2
- Modelo base Gemma 4 26B A4B-it: https://huggingface.co/google/gemma-4-26B-A4B-it
- Modelo base Gemma 4 31B-it: https://huggingface.co/google/gemma-4-31B-it
- Modelo base Gemma 4 12B-it: https://huggingface.co/google/gemma-4-12B-it
