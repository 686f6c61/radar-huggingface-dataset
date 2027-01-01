# alufr/gs-codec-24khz

## Resumen
GS-Codec es un codec neural de voz a 24 kHz desarrollado por Ron Aluf, Alon Canfi y Eliya Nachmani, presentado en NeurIPS 2026. A diferencia de los codecs neuronales convencionales basados en cuantizadores vectoriales (VQ-VAE, RVQ, FSQ), GS-Codec substituye el cuello de botella por una representacion de "Gaussian splatting": cada segmento del latente del encoder se modela como una suma ponderada de primitivas gaussianas 1D, predichas en un unico forward pass. El modelo tiene 56,5 millones de parametros y opera a 6 kbps por defecto, con un rango configurable de 3,50 a 7,58 kbps.

La relevancia practica radica en que un unico modelo cubre multiples tasas de bits ajustando `n_gaussians` (40-160) y `n_bits` (3-6) en tiempo de codificacion, sin reentrenar. Esto permite adaptar el codec a distintos presupuestos de ancho de banda en pipelines de transmision de voz o generacion de audio. El modelo se publica con licencia MIT y pesos en safetensors, y la libreria de inferencia (`gscodec`) esta disponible en GitHub bajo instalacion directa desde el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codec neural de audio con cuello de botella de Gaussian splatting 1D (encoder-decoder) |
| Parametros totales | 56.526.536 (~56,5 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (operacion por segmentos de 3 segundos) |
| Tipos de cuantizacion | Representacion latente con `n_gaussians` (40-160) y `n_bits` (3-6); no se documentan formatos de cuantizacion de pesos |
| Idiomas soportados | No disponibles (dominio: voz, independiente de idioma segun la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
GS-Codec es un codec neural de audio disenado para voz a 24 kHz. El punto diferencial es el cuello de botella: en lugar de un vector quantizer discreto con codebook, el latente del encoder se representa mediante una suma ponderada de primitivas gaussianas 1D. Cada segmento de 3 segundos se codifica prediciendo un conjunto de gaussianas (posicion, anchura y peso) en un unico forward pass, lo que produce una representacion compacta y continua parametrizada por el numero de gaussianas y los bits por parametro.

El modelo es de proposito general dentro de su configuracion: un mismo checkpoint sirve para distintos ajustes de `n_gaussians` y `n_bits`, lo que permite cubrir tasas de 3,50 a 7,58 kbps sin reentrenamiento. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni otras tecnicas de optimizacion aplicadas. La model card enlaza al paper (arXiv 2610.04651) y al repositorio de GitHub para los detalles de entrenamiento y evaluacion.

## Capacidades
- Codificacion y decodificacion de voz a 24 kHz con tasa de bits configurable (3,50-7,58 kbps).
- Compresion de audio en representaciones latentes continuas basadas en gaussianas 1D.
- Seleccion dinámica de tasa de bits mediante `n_gaussians` (40-160) y `n_bits` (3-6) sin reentrenar.
- Operacion por segmentos de 3 segundos.
- Inferencia via libreria Python `gscodec` (`GSCodec.from_pretrained`).
- Uso desde linea de comandos incluido en el repositorio de GitHub.
- No se documentan capacidades de tool calling, agentes, vision, audio-texto ni multilingue.

## Casos de uso
- Transmision de voz en tiempo real con ancho de banda restringido: usar `n_gaussians=80` y `n_bits=5` para operar a 4,67 kbps en enlaces moviles o satelitales donde no es viable PCM de 24 kHz.
- Archivado comprimido de grabaciones: codificar horas de audio a 3,50-6 kbps para reducir el almacenamiento manteniendo calidad de voz, y decodificar bajo demanda.
- Pipelines de generacion de audio: integrar el codec como representacion intermedia entre un modelo generativo de audio y la salida WAV, aprovechando la latencia de un unico forward pass de codificacion.
- Telefonia sobre IP y VoIP: emplear la tasa configurable para adaptar el bitrate a la calidad de la red en tiempo real.
- Prototipado de investigacion en codecs neuronales: reemplazar cuantizadores vectoriales en experimentos de compresion de voz con un cuello de botella basado en gaussianas.
- Servicios de transcripcion y ASR como paso de preprocesado: reducir el volumen de audio enviado a servidores de reconocimiento de voz manteniendo la inteligibilidad.
- Benchmarking y comparativa academicas: usar el modelo como baseline frente a EnCodec, SoundStream o DAC en tareas de reconstruccion a tasas de 3-8 kbps.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card y los metadatos del Hub no incluyen tablas de metricas subjetivas (MOS, CMOS) ni objetivas (PESQ, STOI, SI-SDR) frente a otros codecs. El paper enlazado (arXiv 2610.04651) y las muestras de audio en el proyecto GitHub pueden contener dicha evaluacion, pero no se ha proporcionado en los datos disponibles.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB con pesos en safetensors de 56,5 M de parametros (en fp32 ~226 MB); el tamano del repo es 0,2 GB.
- GPU recomendadas: el modelo cabe holgadamente en cualquier GPU consumer moderna (RTX 3050, RTX 4090, etc.) y en aceleradores de datacenter (A100, H100) si se busca throughput alto.
- Cabe en consumer GPU: si, practicamente en cualquier GPU con al menos 1 GB de VRAM; tambien es viable en CPU para procesamiento por lotes.
- Opciones de despliegue: no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje). El despliegue documentado es via la libreria `gscodec` instalada desde GitHub, con API Python y CLI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La model card indica que la codificacion se realiza en un unico forward pass por segmento de 3 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Tasa de bits | Frecuencia de muestreo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GS-Codec 24 kHz | 56,5 M | 3,50-7,58 kbps configurable | 24 kHz | MIT | Hugging Face + GitHub |
| EnCodec (Meta) | No disponible en los datos | 1,5-24 kbps (multiples modelos) | 24/48 kHz | No disponible en los datos | No disponible en los datos |
| SoundStream (Google) | No disponible en los datos | 3-18 kbps | 24 kHz | No disponible en los datos | No disponible en los datos |
| DAC (Descript) | No disponible en los datos | Variable por configuracion | 24/44,1 kHz | No disponible en los datos | No disponible en los datos |

La comparativa se ofrece solo con caracter orientativo: los datos de EnCodec, SoundStream y DAC no se han proporcionado en la informacion disponible y no se han verificado aqui. El diferencial documentado de GS-Codec frente a los codecs con VQ/RVQ es el cuello de botella de gaussianas 1D y la capacidad de ajustar la tasa de bits sin reentrenar.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica directamente (no es un modelo de lenguaje), pero un codec neural puede introducir artefactos de reconstruccion en voz fuera de dominio.
- Limitaciones de contexto o idioma: el modelo trabaja por segmentos de 3 segundos; el comportamiento en segmentos mas largos o con discontinuidades en los bordes no esta documentado. No se especifican idiomas soportados en los metadatos.
- Restricciones de licencia: la licencia MIT permite uso comercial con atribucion; se debe conservar el aviso de copyright y la licencia.
- Caveats para produccion: la libreria `gscodec` se instala desde GitHub (`pip install git+https://github.com/ronaluf/gs-codec`), no desde PyPI segun la documentacion disponible, lo que implica fijar una version concreta del commit para despliegues reproducibles. No se documentan metricas formales de calidad subjetiva en el Hub; conviene validar MOS/PESQ antes de usarlo en produccion.
- Repositorio recien creado (2027-01-01) con 0 descargas y 0 likes: el ecosistema y soporte comunitario son limitados.

## Enlaces
- Hugging Face: https://huggingface.co/alufr/gs-codec-24khz
- Paper: https://arxiv.org/abs/2610.04651
- Codigo: https://github.com/ronaluf/gs-codec
- Demos de audio: https://ronaluf.github.io/gs-codec/
- Imagen del pipeline: https://raw.githubusercontent.com/ronaluf/gs-codec/main/assets/gs_codec_pipeline.png
