# eniga/qwen3-asr-1.7b-bf16

## Resumen

`eniga/qwen3-asr-1.7b-bf16` es un empaquetado en formato Radiance del modelo de reconocimiento automático del habla Qwen3-ASR-1.7B, publicado por el usuario `eniga` a partir del checkpoint oficial `Qwen/Qwen3-ASR-1.7B-hf`. El modelo convierte audio en texto y, segun la documentacion del repositorio, cubre 30 idiomas con endpoints compatibles con la API de OpenAI (`/v1/audio/transcriptions`) y transcripcion en tiempo real (`/v1/realtime`).

Su relevancia no esta en la arquitectura (que es la del modelo base de Qwen, sin cambios) sino en el formato: Radiance es un servidor de inferencia orientado a GPU AMD (ROCm) y a CPU con AVX2/AVX-512. El archivo `qwen3-asr-1.7b-bf16.rad` (4.7 GB) evita la conversion en tiempo de carga y **no es cargable** en transformers, vLLM ni llama.cpp, por lo que su utilidad queda restringida a ese runtime concreto.

La ficha se completa con los datos publicados; el modelo base no incluye en la informacion disponible detalles de entrenamiento, benchmarks ni configuracion de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (arquitectura del modelo base Qwen3-ASR-1.7B; no se detalla en la informacion proporcionada) |
| Parametros totales | 1.7B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 sin cuantizacion (pesos tal como los entrega el checkpoint) |
| Idiomas soportados | 30 idiomas (segun la model card; no se enumeran) |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor Radiance (`.rad`); no compatible con safetensors/GGUF estandar |
| Tamano del archivo | 4.7 GB (`qwen3-asr-1.7b-bf16.rad`); repo de 9.4 GB |
| Runtime soportado | Radiance 2.5.0 o superior (convertido con 2.10.1) |
| Peso de atencion | `attn_qkv` fusionado por capa (requisito desde Radiance 2.5.0) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplico RLHF, DPO u otra etapa de alineamiento. Lo unico confirmado es que el modelo base es `Qwen/Qwen3-ASR-1.7B-hf` y que este repositorio es una **conversion de formato**, no un reentrenamiento: los pesos son los mismos valores bf16 del checkpoint original, solo reorganizados.

La innovacion tecnica concreta de este empaquetado es el layout fusionado de los pesos de atencion: desde Radiance 2.5.0 el plugin de Qwen3-ASR lee un unico tensor `attn_qkv` por capa en lugar de `attn_q`, `attn_k` y `attn_v` separados. La primera subida del repo (generada con Radiance 2.2.0) usaba el layout antiguo y ya no carga en versiones 2.5.0+; esta revision, hecha con la imagen `stilldeadcode/radiance:2.10.1` mediante `rad-convert Qwen3-ASR-1.7B-hf -o qwen3-asr-1.7b-bf16.rad`, es la valida para versiones actuales. Para Radiance 2.2.0-2.4.x hay que descargar la revision anterior del repositorio.

## Capacidades

- Reconocimiento automatico del habla (ASR) en 30 idiomas.
- Transcripcion por lotes mediante el endpoint `/v1/audio/transcriptions`, con interfaz estilo OpenAI.
- Transcripcion en tiempo real mediante el endpoint `/v1/realtime`, con sesiones de audio en streaming.
- Servicio concurrente: la configuracion de ejemplo fija `max-num-seqs: 16`, es decir, hasta 16 sesiones simultaneas, ya que cada sesion en directo ocupa una secuencia.
- Ejecucion en GPU AMD (ROCm) y en CPU x86 con extensiones AVX2/AVX-512 (`kernels: libavx`).
- No consta soporte de tool calling, agentes, vision ni modo de razonamiento ampliado en este empaquetado.

## Casos de uso

- Transcripcion de reuniones y llamadas en tiempo real: el endpoint `/v1/realtime` permite enviar audio en streaming y obtener texto al vuelo, con hasta 16 sesiones concurrentes por instancia, adecuado para integraciones en plataformas de videoconferencia o centros de llamadas.
- Subtitulado de videos y podcasts: el endpoint `/v1/audio/transcriptions` procesa ficheros de audio completos; con 30 idiomas soportados se puede generar subtitulos para contenido multilingue sin cambiar de modelo.
- Despliegue en parques de servidores con GPU AMD: el unico motivo de existir de este repo es servir el modelo en hardware ROCm; encaja en entornos con Radeon AI PRO R9700 u otras GPU AMD donde no se quiere depender de un stack CUDA.
- Procesado en CPU sin GPU discreta: con `kernels: libavx` el modelo carga en CPU de escritorio o servidor; en un Core Ultra 7 270K carga en 1.4 s y transcribe un clip de 7 s en 3.3 s, lo que sirve para transcripcion de baja latencia o en entornos de desarrollo.
- Pipelines de accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en aplicaciones web, usando la API compatible con OpenAI para reutilizar clientes existentes.
- Indexado y analisis de contenido audio: transcripcion masiva de grabaciones de archivo para busqueda por texto, con la ventaja de que el modelo es ligero (1.7B) y cabe en una sola GPU.
- Integracion en entornos de produccion con control de costes: al ser Apache-2.0 y autocontenido, se puede desplegar on-premise sin coste de API por minuto de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento proporcionados son mediciones de inferencia del propio autor, no benchmarks estandarizados:

| Escenario | Hardware | Resultado |
|---|---|---|
| Carga del modelo | Core Ultra 7 270K (CPU, `kernels: libavx`) | 1.4 s |
| Transcripcion de clip de 7 s | Core Ultra 7 270K (CPU) | 3.3 s, transcripcion literal palabra por palabra |
| Transcripcion de clip de 7 s | 1x Radeon AI PRO R9700 (revision anterior, Radiance 2.2.0) | 1.2-1.3 s, incluyendo carga en frio |
| Huella de memoria en GPU | Radeon AI PRO R9700 | 7.9 GiB |

Nota: la medicion en GPU corresponde a la revision anterior del repo (Radiance 2.2.0); la model card indica que esta conversion concreta no ha sido cronometrada todavia en GPU.

## Requisitos de hardware

- VRAM estimada en GPU: unos 7.9 GiB medidos en Radeon AI PRO R9700 con la revision previa; los pesos son bf16 (4.7 GB de archivo), por lo que el consumo real ronda los 8 GB contando buffers de activacion.
- GPU recomendadas: Radeon AI PRO R9700 (medida de referencia en la model card). El repositorio no publica compatibilidad con otras GPU AMD concretas; esta orientado a ROCm en general.
- GPU consumer: dado que el modelo pesa aproximadamente 8 GiB en inferencia, cabe en GPU consumer con 8 GB o mas de memoria (por ejemplo, RX 7800 XT/X7900 XTX en el ecosistema AMD), aunque no hay mediciones publicadas en esas tarjetas.
- CPU: funciona sin GPU con AVX2 o AVX-512 (`kernels: libavx`); medido en Intel Core Ultra 7 270K.
- Despliegue: exclusivamente mediante Radiance (version 2.5.0 o superior para este archivo). **No carga** en transformers, vLLM, llama.cpp ni Ollama.
- Configuracion recomendada: `tp: 1` (un solo dispositivo), `max-num-seqs: 16`.
- Latencia y throughput: 1.2-1.3 s por clip de 7 s en Radeon AI PRO R9700 (revision anterior); 3.3 s por clip de 7 s en CPU Core Ultra 7 270K. No se publica throughput agregado ni latencia p99.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formatos | Runtime |
|---|---|---|---|---|---|---|
| `eniga/qwen3-asr-1.7b-bf16` | 1.7B | no disponible | 30 | Apache-2.0 | Radiance (`.rad`) | Radiance 2.5.0+ (AMD ROCm / CPU) |
| `Qwen/Qwen3-ASR-1.7B-hf` | 1.7B | no disponible | 30 | Apache-2.0 | safetensors | transformers, vLLM y otros |
| Whisper large-v3 (referencia) | no disponible en la informacion | no disponible | multiplilingue | MIT | safetensors, GGUF, CTranslate2 | amplio ecosistema |

La diferencia clave frente al checkpoint oficial `Qwen/Qwen3-ASR-1.7B-hf` no es de calidad ni de pesos, sino de formato y runtime: este repo solo es util si se va a servir con Radiance en AMD; en cualquier otro host de inferencia conviene usar el checkpoint original. Frente a Whisper u otros ASR multilingues, el dato comparativo resulta de la disponibilidad de benchmarks publicados, que aqui no se han facilitado.

## Limitaciones y advertencias

- **Restriccion de formato dura**: el archivo `.rad` no carga en transformers, vLLM ni llama.cpp. Si el despliegue no es Radiance 2.5.0+, este repositorio es inutilizable.
- **Ruptura entre versiones**: la revision del 2026-11-23 (convertida con Radiance 2.2.0) no carga en 2.5.0+; quien use Radiance 2.2.0-2.4.x debe descargar esa revision antigua explicitamente.
- **Sin cuantizacion**: los pesos estan en bf16, por lo que la huella en memoria ronda los 8 GB; no se ofrecen variantes GGUF ni int8/int4.
- **Idioma y contexto**: se anuncian 30 idiomas sin enumerar y no se publica la longitud de contexto; conviene validar el rendimiento en los idiomas de interes antes de produccion.
- **Datos, sesgos y alucinacion**: la model card no incluye informacion sobre sesgos, tasas de error o comportamiento en audio de baja calidad; el riesgo de transcripcion erronea en ruido, acentos marcados o audio superpuesto no esta documentado.
- **Licencia**: Apache-2.0, permiso de uso comercial sin restricciones mas alla de las obligaciones de atribucion. Aplica ademas la licencia del modelo base (Qwen).
- **Madurez del proyecto**: 0 descargas y 0 likes en el momento de la consulta, y ninguna medicion en GPU de esta revision concreta; es un artefacto recien publicado, no un despliegue probado a escala.
- **Concurrencia**: el limite de sesiones en directo es el valor de `max-num-seqs` (16 en la configuracion de ejemplo) y cada sesion en tiempo real consume una secuencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/eniga/qwen3-asr-1.7b-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B-hf
- Proyecto Radiance: https://codeberg.org/StillDeadcode/radiance
