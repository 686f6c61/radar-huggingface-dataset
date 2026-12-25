# maviga/redline

## Resumen

REDLINE no es un modelo de lenguaje con pesos publicados, sino un motor de inferencia de código abierto escrito desde cero en HIP nativo para GPU AMD Instinct (MI300X y MI350X, arquitecturas gfx942 y gfx950). Lo desarrolla el usuario maviga y se distribuye bajo licencia Apache 2.0. El repositorio de Hugging Face funciona únicamente como punto de descubrimiento: el código, el instalador y las releases están en GitHub.

La propuesta de valor es servir modelos abiertos de gran tamano (Qwen4-35B-A3B en FP8, Qwen3.8-Flash-Next en FP8 y Mistral5-Flash-422B en MXFP4) sobre una sola tarjeta AMD, sin depender de vLLM, SGLang ni aiter, exponiendo una API compatible con OpenAI y Anthropic, un chat web y un panel de monitorizacion en vivo. Entre sus mecanismos destacan la decodificacion especulativa con DFlash2, MTP y prompt lookup, y un pool de KV compartido entre ocho slots de hasta 1M de tokens cada uno.

Es relevante ahora porque cubre un hueco poco atendido: inferencia de alta eficiencia en hardware AMD Instinct con precisiones nativas (FP8 y MXFP4 sobre unidades matriciales), incluyendo un modelo de 422B de parametros en una unica MI350X. Las cifras publicadas de rendimiento en una MI350X son concretas: 719 tok/s en decodificacion con una peticion para Qwen4-35B-A3B en FP8 y 51.061 tok/s de prefill con un prompt nuevo de 64k.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: motor de inferencia en HIP nativo (kernel compilado para gfx942/gfx950) con backend de decodificacion especulativa (DFlash2, MTP, prompt lookup) |
| Parametros totales | No aplica (el motor soporta modelos de 35B, ~8B activos MoE y 422B) |
| Parametros activos | No aplica al motor; Qwen4-35B-A3B es MoE con 3B activos |
| Longitud de contexto | Hasta 262.144 tokens por slot en el ejemplo de despliegue; ocho slots de hasta 1M tokens compartiendo un pool de KV en el caso de Mistral5-Flash-422B |
| Tipos de cuantizacion | FP8 y MXFP4 (precision original de los modelos soportados) |
| Idiomas soportados | Ingles (etiqueta `language: en` en la model card) |
| Licencia | Apache 2.0 para el motor; cada modelo servido tiene su propia licencia |
| Formato de pesos | No disponible (los pesos no se alojan en esta pagina) |

## Arquitectura y entrenamiento

REDLINE es un servidor de inferencia escrito desde cero en HIP nativo, sin utilizar vLLM, SGLang ni aiter. Compila sus propios kernels para la tarjeta objetivo (gfx942 para MI300X, gfx950 para MI350X) y ejecuta los modelos soportados en su precision original: FP8 para los Qwen y MXFP4 para Mistral5-Flash-422B, aprovechando las unidades matriciales de la GPU. El motor integra decodificacion especulativa con tres esquemas (DFlash2, MTP y prompt lookup) donde el modelo verifica cada token propuesto.

En la capa de memoria y concurrencia, los slots comparten paginas de KV y los prompts anteriores permanecen en memoria del host, lo que permite conversaciones largas con reutilizacion de contexto y un unico pool de KV de hasta 1M de tokens por slot en el caso del modelo de 422B. Al tratarse de un motor y no de un modelo, no hay datos de entrenamiento, dataset ni fases de RLHF/DPO que reportar; la card no documenta proceso de entrenamiento alguno.

## Capacidades

- Inferencia de modelos abiertos de gran tamano sobre una sola AMD Instinct MI300X o MI350X.
- API compatible con OpenAI y con Anthropic, mas chat web y panel de monitorizacion en vivo.
- Decodificacion especulativa con DFlash2, MTP y prompt lookup, con verificacion de cada token propuesto por el modelo.
- Precision nativa: FP8 para Qwen4-35B-A3B y Qwen3.8-Flash-Next, MXFP4 para Mistral5-Flash-422B.
- Entrada multimodal: imagenes, PDF escaneados y video (el video solo en los modelos Qwen), segun la card.
- Llamadas a herramientas (tool calls) y salida JSON ajustada a esquema en los tres modelos.
- Modo de razonamiento (thinking) en los tres modelos.
- Gestion de contexto largo: slots con paginas de KV compartidas y prompts previos retenidos en memoria del host.
- Pool de KV de hasta 1M de tokens por slot con ocho slots concurrentes.

## Casos de uso

- Servicio de chat multi-turno con contexto muy largo: con ocho slots de hasta 262.144 tokens y paginas de KV compartidas, el motor mantiene conversaciones extensas con reutilizacion de prefijos; en una MI350X, un prompt nuevo de 2k genera el primer token en 61,9 ms con Qwen4-35B-A3B en FP8.
- Despliegue de un modelo de 422B en infraestructura de una sola GPU: Mistral5-Flash-422B en MXFP4 cabe en una MI350X con 128 GiB de memoria de host y ocho slots concurrentes, evitando granjas multi-GPU.
- Sustitucion directa de backends de inferencia: al exponer API compatible con OpenAI y Anthropic, permite redirigir clientes existentes (SDKs, aplicaciones de agentes) sin reescribir el codigo de integracion.
- Procesamiento de documentos escaneados y PDF: la card declara soporte de imagenes y PDF escaneados en los tres modelos; el prefill de 51.061 tok/s con 64k tokens en Qwen4-35B-A3B favorece flujos de extraccion sobre documentos largos.
- Pipelines de agentes con tool calling y salida estructurada: el soporte de tool calls y de JSON conforme a esquema permite encadenar pasos con validacion de salida, y el modo thinking añade razonamiento explicito en tareas de varios saltos.
- Generacion de codigo asistida en tiempo real: con 719 tok/s de decodificacion en una peticion (Qwen4-35B-A3B FP8) y 3.819 tok/s agregados con ocho peticiones cortas, es adecuado para completado interactivo y generacion concurrente en IDE.
- Analisis de video en los modelos Qwen: la entrada de video permite tareas de descripcion y extraccion sobre clips, con la ventana de 262.144 tokens del ejemplo de despliegue.
- Evaluacion de modelos abiertos en hardware AMD: al compilar kernels para gfx942/gfx950 y servir pesos FP8/MXFP4 sin capa de vLLM o SGLang, sirve como banco de pruebas reproducible para medir rendimiento real en Instinct.

## Benchmarks y rendimiento

Datos de rendimiento del motor en una MI350X (REDLINE v2.0.0, 8 slots, ROCm 10.2):

| Metrica | Qwen4-35B-A3B (FP8) | Qwen3.8-Flash-Next (FP8) | Mistral5-Flash-422B (MXFP4) |
|---|---:|---:|---:|
| Primer token, prompt nuevo de 2k | 61,9 ms | 112 ms | 175 ms |
| Primer token, prompt nuevo de 60k | 1.104 ms | 1.969 ms | 4.417 ms |
| Primer token, conversacion de 60k + 3k nuevos | 87,8 ms | 154 ms | 308 ms |
| Prefill, prompt nuevo de 64k | 51.061 tok/s | 30.289 tok/s | 14.019 tok/s |
| Decode, una peticion (media de 48 prompts) | 719 tok/s | 556 tok/s | 247 tok/s |
| Decode, 8 peticiones cortas (total) | 3.819 tok/s | 2.220 tok/s | 751 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible: las cifras anteriores miden throughput y latencia del motor, no capacidades de los modelos servidos. Las condiciones de medicion y los numeros en MI300X estan en BENCHMARKS.md del repositorio.

## Requisitos de hardware

- GPU: una AMD Instinct MI300X (gfx942) o MI350X (gfx950); Mistral5-Flash-422B requiere la MI350X.
- Software: Linux x86_64, ROCm 10.2, Python 3.11 o superior.
- Memoria de host: al menos 128 GiB.
- VRAM estimada: no disponible en la informacion proporcionada (depende del modelo y de la precision; la card solo indica que cada modelo cabe en una tarjeta MI300X o MI350X).
- GPU de consumo: no compatible; el motor compila kernels HIP para gfx942 y gfx950, por lo que no se ha documentado soporte para RTX 4090 ni otras tarjetas consumer.
- Despliegue: instalador propio (`deploy/install.sh`), descarga de modelos con `deploy/download_models.sh` (opcion `--with-dflash2`) y servidor con `python -m redline serve --model ... --slots 8 --max-context 262144 --port 8080`. No usa vLLM, SGLang ni aiter.
- Latencia y throughput: ver la tabla de benchmarks; en MI350X, entre 61,9 ms y 175 ms de primer token con prompts de 2k, y hasta 3.819 tok/s agregados en decodificacion con ocho peticiones.
- Nota operativa: en MI350X hay que desactivar los contadores de GPU durante el servicio, segun DEPLOY.md.
- Para Ryzen AI Max+ 395 existe un motor hermano, NAPKIN, con el mismo servidor HTTP.

## Comparativa con modelos similares

| Aspecto | REDLINE | vLLM | SGLang | aiter |
|---|---|---|---|---|
| Tipo | Motor de inferencia en HIP nativo | Motor de inferencia en Python/CUDA con backend ROCm | Motor de inferencia centrado en rendimiento de servidor | Libreria de kernels AMD |
| Soporte AMD Instinct | Si, especifico para gfx942 y gfx950 | Si, via ROCm (no detallado en la card) | No se detalla en la card | Si |
| Especifico para MI300X/MI350X | Si, kernels compilados para la tarjeta | Generalista | Generalista | Si |
| API compatible OpenAI | Si | Si | Si | No es servidor |
| API compatible Anthropic | Si | No consta en la informacion disponible | No consta | No aplica |
| Decodificacion especulativa | DFlash2, MTP y prompt lookup | Si (metodos genericos) | Si | No aplica |
| Precisones nativas | FP8 y MXFP4 sobre unidades matriciales | FP8 en ROCm segun version | No detallado | FP8 |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 | MIT (segun proyecto) |
| Modelo de 422B en una MI350X | Si (Mistral5-Flash-422B en MXFP4) | No disponible | No disponible | No aplica |

Los datos de vLLM, SGLang y aiter no provienen de la informacion proporcionada y deben verificarse en sus repositorios; las filas marcadas como "no disponible" se indican por falta de documentacion en la card.

## Limitaciones y advertencias

- No se publican pesos en esta pagina de Hugging Face: es solo un indice hacia GitHub. No se puede usar sin clonar el repositorio e instalar el motor.
- Hardware restringido: requiere una MI300X o MI350X con ROCm 10.2, Linux x86_64 y al menos 128 GiB de RAM de host; no hay soporte documentado para otras GPU.
- La model card declara ingles (`language: en`) como unico idioma; no hay evaluacion publicada de calidad multilingue.
- El proyecto tiene 0 descargas y 1 like en el momento de la consulta, con fecha de creacion del 25 de diciembre de 2026; es un proyecto muy reciente y sin validacion comunitaria documentada.
- No hay benchmarks de calidad (MMLU, HumanEval, GSM8K) que permitan comparar capacidades de los modelos servidos.
- Los datos de rendimiento son mediciones del propio autor en configuracion concreta (8 slots, ROCm 10.2); no son reproducibles de forma independiente con los datos de la card.
- Licencia del motor Apache 2.0, pero cada modelo servido (Qwen, Mistral) mantiene su propia licencia y puede imponer restricciones de uso comercial.
- Advertencia operativa explicita del autor: en MI350X hay que mantener desactivados los contadores de GPU durante el servicio.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos: no documentados por el autor.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/maviga/redline
- Repositorio GitHub: https://github.com/mavizao/REDLINE
- Benchmarks: https://github.com/mavizao/REDLINE/blob/main/BENCHMARKS.md
- Guia de despliegue y nota sobre MI350X: https://github.com/mavizao/REDLINE/blob/main/DEPLOY.md
- Issues: https://github.com/mavizao/REDLINE/issues
- Grafica de escalado de decode: https://raw.githubusercontent.com/mavizao/REDLINE/main/assets/charts/01_decode_scaling_b1_to_b8.png
- Motor NAPKIN para Ryzen AI Max+ 395: https://huggingface.co/maviga/napkin
