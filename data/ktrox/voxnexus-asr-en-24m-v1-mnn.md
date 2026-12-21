# KTrox/VoxNexus-ASR-en-24M-v1-mnn

## Resumen
VoxNexus-ASR-en-24M-v1-mnn es un paquete de reconocimiento automático del habla (ASR) en inglés, ultraligero y pensado para ejecutarse íntegramente en CPU. Lo publica el usuario KTrox como espejo sin modificaciones del modelo original `voxnexusai/VoxNexus-ASR-en-24M-v1`, desarrollado por CYBERNEXUS TECHNOLOGY PTE. LTD. y distribuido a través de la aplicación Attunz para macOS.

El modelo emplea una arquitectura Zipformer2 de tipo transducer (encoder, decoder y joiner) con aproximadamente 24 millones de parámetros, orientada a reconocimiento en streaming con chunks de 60 ms. Su propuesta de valor es el consumo extremo de recursos: unos 33 MB en disco y 72,8 MiB de RAM en pico, con un 0 % de uso de GPU, lo que lo hace viable en equipos Apple Silicon de 8 GB y en flujos de trabajo que reservan la GPU para modelos de lenguaje locales.

Es relevante porque demuestra que es posible obtener un ASR en streaming funcional con WER de 8,36 % en FLEURS English y latencias de arranque en frío de 28,9 ms, sin competir por el acelerador gráfico. La contrapartida es un alcance limitado: solo inglés, vocabulario cerrado y licencia comunitaria con registro comercial obligatorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 (transducer: encoder + decoder + joiner) |
| Parametros totales | ~24 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos MNN de 8 bits (8-bit MNN); no se documentan otras variantes |
| Idiomas soportados | inglés (en) |
| Licencia | VoxNexus ASR Community License 1.0 (registro comercial obligatorio) |
| Formato de pesos | MNN (`encoder.mnn`, `decoder.mnn`, `joiner.mnn`) + `tokens.txt` |

## Arquitectura y entrenamiento
El modelo sigue el esquema Zipformer2, una variante de transducer para ASR en streaming que combina un encoder con downsampling multi-escala, un decoder de predicción y un joiner que fusiona ambos para emitir tokens. El paquete se distribuye como tres ficheros MNN independientes más el vocabulario, lo que permite cargar el grafo de inferencia en el runtime MNN de sherpa-mnn sin conversiones adicionales.

Este repositorio es un espejo byte a byte del archivo oficial `VoxNexus-ASR-en-mnn.zip`: no hay reentrenamiento ni recuantización, y cada peso y fichero de vocabulario coincide por SHA-256 con el upstream. La configuración de streaming validada por el autor usa entrada PCM16 mono a 16 kHz, dos hilos de CPU, `modified_beam_search` con 4 rutas activas, `blank_penalty = 0.0` y chunks de 60 ms. No se han publicado detalles sobre el corpus de entrenamiento, el número de tokens vistos ni si hubo etapas de ajuste supervisado o preferencial.

## Capacidades
- Reconocimiento de voz en streaming en inglés con salida incremental (cobertura de vista previa del 100 % en el conjunto de evaluación).
- Decodificación con búsqueda por haz modificada (`modified_beam_search`, 4 rutas) y penalización de blank configurable.
- Ejecución íntegra en CPU con 2 hilos, sin uso de GPU (0 % de ocupación de Metal en Apple Silicon).
- Arranque en frío rápido (28,9 ms p50) y finalización tras detener el audio (18,1 ms p50).
- Integración con el runtime sherpa-mnn / MNN y con la aplicación Attunz para macOS.
- No soporta tool calling, agentes, visión, audio de salida ni razonamiento multi-paso: es un modelo exclusivamente ASR.
- Capacidad multilingüe: no disponible; el vocabulario es únicamente inglés.

## Casos de uso
- Dictado local en Macs de 8 GB: el modelo cabe en 72,8 MiB de RAM y no toca la GPU, por lo que puede mantenerse siempre cargado mientras el usuario trabaja con batería.
- Dictado instantáneo con posprocesado por LLM: la carga en 28,9 ms y la finalización en 18,1 ms permiten encadenar la transcripción con un modelo local de corrección o formateo sin contención por Metal.
- Subtitulado en directo de reuniones o clases en inglés: los chunks de 60 ms y la cobertura de vista previa del 100 % permiten mostrar texto parcial mientras se habla.
- Transcripción por lotes de notas de voz y grabaciones cortas en inglés: el bajo consumo de memoria permite procesar colas largas en paralelo en CPU sin agotar el sistema.
- Integración en aplicaciones de escritorio macOS mediante Attunz: el paquete se descarga fichero a fichero desde el repositorio y se activa desde Ajustes > Reconocimiento de voz.
- Pipelines de accesibilidad y entrada por voz en entornos sin GPU: útil en servidores o portátiles sin acelerador donde el ASR debe convivir con otros servicios.
- Evaluación comparativa de ASR ultraligero: sirve como línea base de referencia en CPU frente a modelos de mayor tamaño que requieren GPU.

## Benchmarks y rendimiento
Evaluado en Apple M5 Max con MNN v0.1.1, 2 hilos de CPU y 0 % de GPU, sobre FLEURS English completo (647 clips, 14.484 palabras) y Common Voice English (500 clips, 4.698 palabras):

| Metrica | VoxNexus-ASR-en-24M-v1-mnn (CPU) | Qwen3-ASR-0.6B-a8t4 (GPU) | Qwen3-ASR-1.7B-TermFT (GPU) |
|---|---:|---:|---:|
| WER FLEURS English (647 clips) | 8,36 % (0/647 vacios) | 5,93 % | 3,00 % |
| Cobertura de vista previa en streaming | 647/647 (100 %) | streaming | streaming |
| WER Common Voice English (500 clips) | 14,50 % | no disponible | no disponible |
| RAM pico de inferencia | 72,8 MiB (0 % GPU) | 1,00 GB (GPU) | 3,26 GB (GPU) |
| Carga en frio / stop-to-final p50 | 28,9 ms / 18,1 ms | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval o GSM8K) en la informacion disponible, ya que el modelo no cubre esas tareas.

## Requisitos de hardware
- VRAM estimada para inferencia: 0 MiB; el modelo no usa GPU.
- RAM pico medida: 72,8 MiB con 2 hilos de CPU y `modified_beam_search` de 4 rutas.
- Espacio en disco: aproximadamente 33 MB para los tres ficheros `.mnn`, `tokens.txt`, `LICENSE` y `NOTICE`.
- GPU recomendadas: ninguna; el autor indica explícitamente 0 % de GPU y validación en Apple Silicon (M5 Max). No hay datos de rendimiento en A100, H100 ni RTX 4090 porque el modelo no está pensado para GPU.
- Cabe en cualquier GPU de consumo y en equipos sin GPU dedicada, incluidos Macs de 8 GB.
- Opciones de despliegue: runtime sherpa-mnn / MNN (librería declarada), aplicación Attunz para macOS con descarga y activación en un clic. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: carga en frío 28,9 ms p50, finalización 18,1 ms p50; el throughput no está publicado. La configuración de streaming usa chunks de 60 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER FLEURS EN | RAM pico | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| VoxNexus-ASR-en-24M-v1-mnn | ~24 M | no disponible | 8,36 % | 72,8 MiB (CPU) | VoxNexus ASR Community 1.0 | Hugging Face (espejo MNN) |
| Qwen3-ASR-0.6B-a8t4 | ~600 M | no disponible | 5,93 % | 1,00 GB (GPU) | no disponible | referencia GPU citada por el autor |
| Qwen3-ASR-1.7B-TermFT | ~1,7 B | no disponible | 3,00 % | 3,26 GB (GPU) | no disponible | referencia GPU citada por el autor |

La comparativa muestra el compromiso habitual: VoxNexus-ASR-en-24M-v1-mnn pierde entre 2,4 y 5,4 puntos de WER frente a los modelos Qwen3-ASR de referencia, pero reduce el consumo de memoria en más de un orden de magnitud y elimina por completo la dependencia de GPU.

## Limitaciones y advertencias
- Solo inglés: el vocabulario cerrado impide transcribir mandarín, español o habla mezclada de idiomas.
- WER de 14,50 % en Common Voice English, notablemente peor que en FLEURS; el rendimiento cae en audio ruidoso o de campo lejano.
- No admite sesgo de hotwords ni vocabulario específico de dominio; el autor recomienda usar `Qwen3-ASR-1.7B-TermFT-a8t8-mlx` para esos casos.
- Riesgo de alucinación y de transcripciones vacías en segmentos ambiguos, aunque en la evaluación FLEURS no se registraron salidas vacías (0/647).
- Licencia comunitaria: los usuarios comerciales deben registrarse antes del primer uso comercial en el sitio de VoxNexus; este espejo no realiza el registro por el usuario.
- Al redistribuir el modelo es obligatorio conservar `LICENSE` y `NOTICE` e informar a los receptores comerciales de la obligación de registro.
- No se documentan datos de sesgo por acento, género o edad; conviene validar en el dominio objetivo antes de producción.
- El repositorio declara un tamaño de 0,0 GB y no registra descargas ni likes, por lo que su mantenimiento y soporte no están garantizados.
- No hay información sobre el corpus de entrenamiento, lo que dificulta auditar sesgos o cobertura lingüística.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/KTrox/VoxNexus-ASR-en-24M-v1-mnn
- Modelo base: https://huggingface.co/voxnexusai/VoxNexus-ASR-en-24M-v1
- Revisión concreta del modelo base citada en la model card: https://huggingface.co/voxnexusai/VoxNexus-ASR-en-24M-v1/tree/4e25a9508c73841d9cf364dc3e807095a3cc2410
- Aplicación Attunz: https://attunz.com/
- Registro de la licencia comunitaria: https://voxnexus.ai/community-license/register
- Ficheros de licencia y aviso legal del repositorio: `LICENSE` y `NOTICE` en https://huggingface.co/KTrox/VoxNexus-ASR-en-24M-v1-mnn
