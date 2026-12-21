# FastFlowLM/Qwen3.5-9B-DFlash2-NPU2

## Resumen

FastFlowLM/Qwen3.5-9B-DFlash2-NPU2 es un modelo borrador (draft model) de decodificación especulativa DFlash 2, derivado de SpaceB-Lab/Qwen3.5-9B-DFlash2 (revisión `4be39135`) y convertido por FastFlowLM para ejecutarse en la NPU AMD XDNA 2 mediante el runtime `flm`. No funciona de forma autónoma: es la segunda mitad del tag `qwen3.5-dflash2:9b`, cuyos pesos principales son el paquete `qwen3.5:9b` (Qwen3.5-9B-NPU2), que se descarga junto con este borrador al ejecutar `flm pull qwen3.5-dflash2:9b`.

El modelo acelera la inferencia del Qwen3.5-9B base proponiendo 7 tokens por paso que el modelo principal verifica en una pasada de 8 filas sobre la NPU, aceptando el prefijo más largo coincidente más un token propio (entre 1 y 8 tokens por paso, unos 3,2 de media). Según las mediciones del autor en un Ryzen AI MAX+ PRO 395, el rendimiento agregado pasa de 10,6 a 21,4 tokens/s (2,01× de aceleración) sobre 104 prompts, con picos de 3,32× en matemáticas.

Es relevante porque demuestra decodificación especulativa práctica sobre NPU en hardware de consumo (Strix Halo), con un formato propietario (`q4nx`) y requisitos concretos de versión de runtime (FLM >= v1.0.17) y modo de energía de la NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificación especulativa: 6 capas Qwen3-style de ventana deslizante (ventana 2048), hidden 4096, FFN 12288, 32 cabezas de 128 (8 cabezas KV), bloque de 8 (7 tokens redactados por paso), convoluciones dinámicas de dos tomas (grupo 16), selector de candidatos (top 16, rank 256); lee características del modelo principal tras las capas 2, 6, 10, 14, 18, 22, 26 y 30 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo principal `qwen3.5:9b`; el borrador usa ventana deslizante de 2048) |
| Tipos de cuantizacion | Q4_K para matrices; BF16 para normas, tensores de convolución dinámica y selector; formato propietario `q4nx` |
| Idiomas soportados | no disponible (heredados del modelo principal; las mediciones incluyen chino, japonés y coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | `q4nx` (FLM), `dflash_weight.q4nx`, 1,10 GB; no cargable por otros runtimes |

## Arquitectura y entrenamiento

El borrador es un transformer de 6 capas con atención de ventana deslizante de 2048 tokens, dimensión oculta de 4096, FFN de 12288 y 32 cabezas de atención de 128 dimensiones con 8 cabezas KV. Incorpora convoluciones dinámicas de dos tomas con grupo 16 y un selector de candidatos (top 16, rank 256). En cada paso propone 7 tokens y lee las características internas del modelo principal tras las capas 2, 6, 10, 14, 18, 22, 26 y 30, lo que le permite condicionar sus predicciones a la representación del modelo verificado.

El vocabulario del borrador (`draft_vocab.txt`) cubre los 64k ids de token más frecuentes y su proyección de salida reutiliza esas filas del `lm_head` del modelo principal; el modelo principal verifica cada token sobre el vocabulario completo, de modo que esto solo afecta a la tasa de aceptación, nunca a la salida final. Los pesos provienen de SpaceB-Lab/Qwen3.5-9B-DFlash2 en safetensors BF16 y se convierten a `q4nx` para la NPU AMD XDNA 2. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Aceleración de decodificación especulativa del modelo Qwen3.5-9B en NPU AMD XDNA 2: propone 7 tokens por paso, con una media de 3,2 tokens aceptados por paso.
- Hereda todas las capacidades del modelo principal `qwen3.5:9b`: misma plantilla de chat, modo de razonamiento (etiquetas think activadas o desactivadas), tool calling y entrada de imagen.
- Soporte de tool calling y function calling (heredado del modelo principal; medido en el grupo "Tool calls").
- Razonamiento multi-paso con modo thinking activado (grupos "Math (thinking on)", "Code (thinking on)" y "Chat (thinking on)").
- Capacidades multilingües, incluidas pruebas en chino, japonés y coreano (grupo "Chinese / Japanese / Korean").
- No es un modelo autónomo: requiere el paquete `qwen3.5:9b` para el modelo principal, tokenizer, plantilla de chat, torre de visión y kernels.

## Casos de uso

- Aceleración de inferencia local en NPU AMD XDNA 2: usar `flm run qwen3.5-dflash2:9b` para obtener hasta 3,32× de velocidad en matemáticas y 2,01× de media sobre el modelo base, con el mismo modelo y salida casi idéntica.
- Asistencia de código en local: el grupo "Code (thinking on)" alcanza 32,4 tokens/s frente a 10,7 del base (3,02×), adecuado para autocompletado y generación de código en portátiles con Ryzen AI MAX+ PRO 395.
- Extracción estructurada de datos: el grupo "Extraction / structured output" rinde 27,8 tokens/s (2,64×), útil para pipelines de extracción de campos en documentos.
- Chat multi-turno con razonamiento: el grupo "Chat (thinking on)" rinde 23,6 tokens/s (2,20×), aprovechando la misma ventana de contexto del modelo principal.
- Procesamiento de documentos largos de 2-4k tokens: rendimiento de 15,6 tokens/s (1,51×), con degradación progresiva a partir de 8k tokens de contexto.
- Atención al cliente automatizada: hereda tool calling y conversación multi-turno del modelo principal, con la ventaja de velocidad del borrador en respuestas predecibles.
- Despliegue como servidor local: `flm serve qwen3.5-dflash2:9b` expone el modelo acelerado para aplicaciones locales que requieran baja latencia.

## Benchmarks y rendimiento

Mediciones del autor en AMD Ryzen AI MAX+ PRO 395 (XDNA 2), Linux, modo de energía Performance de la NPU, decodificación greedy, tokens/s, 104 prompts de 256 a 384 tokens nuevos en 11 grupos:

| Grupo | Prompts | `qwen3.5:9b` | `qwen3.5-dflash2:9b` | Aceleración |
|---|---:|---:|---:|---:|
| Math | 12 | 10,7 | 35,5 | 3,32× |
| Math (thinking on) | 8 | 10,7 | 32,8 | 3,06× |
| Code (thinking on) | 6 | 10,7 | 32,4 | 3,02× |
| Extraction / structured output | 12 | 10,5 | 27,8 | 2,64× |
| Code | 12 | 10,7 | 26,0 | 2,43× |
| Chat (thinking on) | 6 | 10,7 | 23,6 | 2,20× |
| Chat | 12 | 10,7 | 20,7 | 1,94× |
| Long documents (2-4k tokens) | 8 | 10,4 | 15,6 | 1,51× |
| Creative writing | 10 | 10,7 | 16,0 | 1,50× |
| Tool calls | 8 | 10,5 | 15,2 | 1,46× |
| Chinese / Japanese / Korean | 10 | 10,7 | 11,8 | 1,11× |
| **Total (104 prompts)** | **104** | **10,6** | **21,4** | **2,01×** |

Fidelidad de salida: sobre 55 prompts (texto, código, tool calls, documentos largos, imágenes y chat multi-turno), con teacher forcing, la divergencia KL media top-20 respecto a `qwen3.5:9b` es 0,0007 (mismo token top-1 el 99,5% de las veces); frente al modelo BF16 obtiene 0,027 (95,6% top-1), mientras que `qwen3.5:9b` obtiene 0,024 (96,1%). Con `FLM_DISABLE_SPECULATION=1` la salida es bit a bit idéntica a `qwen3.5:9b`.

## Requisitos de hardware

- Requiere NPU AMD XDNA 2 (tuned y medido en Strix Halo, Ryzen AI MAX+ PRO 395) y el runtime XRT; bajo HRX decodifica un token a la vez como `qwen3.5:9b`.
- Memoria: superior a `qwen3.5:9b` en 1,10 GB por el borrador, más sus cachés y los kernels de 8 filas.
- Requiere FLM >= v1.0.17 y el paquete `qwen3.5:9b` descargado.
- Modo de energía Performance de la NPU (`xrt-smi configure --pmode performance`, requiere root en Linux); en modo por defecto cada paso es algo más lento.
- Parte del paso se ejecuta en CPU (actualización de estado delta-net y partes elementales del borrador); carga pesada de CPU durante la decodificación ralentiza cada paso.
- No cabe en GPU de consumo convencionales: el formato `q4nx` no es cargable por otros runtimes (vLLM, llama.cpp, Ollama, TGI).
- Latencia: aproximadamente 0,21 s por paso con 8k tokens de contexto frente a 0,10 s por token del base; aceptación media de 3,2 tokens por paso (1,6 a 2k de contexto, 2,0 a 8k, 2,5 a 16k).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FastFlowLM/Qwen3.5-9B-DFlash2-NPU2 | Borrador especulativo | no disponible (1,10 GB en Q4_K) | Ventana 2048 (hereda contexto del principal) | 21,4 tokens/s de media en Ryzen AI MAX+ PRO 395 | Apache-2.0 | Hugging Face, runtime `flm` |
| FastFlowLM/Qwen3.5-9B-NPU2 (`qwen3.5:9b`) | Modelo principal | no disponible | no disponible | 10,6 tokens/s de media en el mismo hardware | Apache-2.0 | Hugging Face, runtime `flm` |
| SpaceB-Lab/Qwen3.5-9B-DFlash2 | Borrador especulativo upstream | no disponible | Ventana 2048 | no disponible | Apache-2.0 | Hugging Face (safetensors BF16) |

## Limitaciones y advertencias

- No es un modelo autónomo: sin el paquete `qwen3.5:9b` no produce salida.
- Formato propietario `q4nx`: no es cargable por vLLM, llama.cpp, Ollama ni TGI.
- Requiere hardware AMD XDNA 2 y runtime XRT; en otros entornos no funciona.
- En empates cercanos (dos tokens más probables dentro de unos pasos de redondeo bf16), la salida greedy puede divergir de `qwen3.5:9b` por caminos igualmente probables.
- Degradación con contexto largo: a partir de unos 16k tokens de contexto decodifica un token a la vez, a la velocidad de `qwen3.5:9b`; la aceleración baja a 1,2× a 8k y a 1,6-1,8× a 4k.
- Respuestas impredecibles (menos de 1,5 tokens por paso tras 8 pasos) pasan a decodificación token a token, con un coste de hasta unos pocos por ciento.
- Mayor consumo de memoria que el modelo principal (1,10 GB adicionales más cachés y kernels).
- La aceleración depende del modo de energía Performance de la NPU y de la carga de CPU; el autor no cambia el modo de energía.
- Licencia Apache-2.0 del borrador upstream; no se detallan restricciones adicionales para uso comercial.
- Sesgos y riesgo de alucinación: no disponibles en la información proporcionada (heredados del modelo principal Qwen3.5-9B).

## Enlaces

- Hugging Face: https://huggingface.co/FastFlowLM/Qwen3.5-9B-DFlash2-NPU2
- Borrador upstream: https://huggingface.co/SpaceB-Lab/Qwen3.5-9B-DFlash2
- Modelo principal: https://huggingface.co/FastFlowLM/Qwen3.5-9B-NPU2
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio FastFlowLM: https://github.com/FastFlowLM/FastFlowLM
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
