# AEmotionStudio/reuse-models

## Resumen

AEmotionStudio/reuse-models es un espejo (mirror) de dos checkpoints de mejora de voz desarrollados por NVIDIA bajo el paraguas NemotronLabs: RE-USE y RE-USE-laughter. El modelo repara daños en audio de voz como ruido, reverberación, clipping, limitación de banda, artefactos de códec y pérdida de paquetes, operando en un rango de frecuencias de muestreo de 8 a 48 kHz y en cualquier idioma. Con solo 9,6 millones de parámetros, es un modelo extremadamente ligero orientado a la restauración universal de voz (universal speech enhancement).

El repositorio actúa como fuente estable para el descargador integrado de la aplicación MAESTRO de Æmotion Studio, alojando copias idénticas byte a byte de los pesos originales en formato safetensors (fp32), junto con las configuraciones y licencias de NVIDIA. No se ha realizado ninguna conversión ni modificación sobre los archivos originales.

Su relevancia radica en que ofrece una alternativa de código abierto con licencia OpenMDW-1.1 (uso comercial permitido) para tareas de restauración de audio en tiempo real o por lotes, con un tamaño de modelo que permite su despliegue en hardware muy modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de mejora de voz, audio-to-audio) |
| Parametros totales | 9,6 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en fp32) |
| Idiomas soportados | cualquier idioma (procesamiento de audio independiente del idioma) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (fp32) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (transformer, convolucional, híbrida, etc.), ni los datos de entrenamiento, número de tokens o técnicas de ajuste como RLHF o DPO. Lo que sí se indica es que se trata de un modelo de mejora de voz (speech enhancement) con 9,6 millones de parámetros, diseñado para reparar múltiples tipos de degradación acústica: ruido, reverberación, clipping, limitación de banda, artefactos de códec y pérdida de paquetes. Opera en un rango de 8 a 48 kHz y funciona con voz en cualquier idioma.

Existe una variante específica, RE-USE-laughter, que conserva las risas en la señal de salida, lo que sugiere que el modelo base podría atenuar o eliminar componentes no verbales durante la restauración. Los papers de referencia citados en la model card son arXiv 2603.02641 y 2606.25621, aunque su contenido no está disponible en la información proporcionada.

## Capacidades

- Restauración universal de voz: elimina o reduce ruido, reverberación, clipping, limitación de banda, artefactos de códec y pérdida de paquetes.
- Procesamiento audio-to-audio: recibe audio degradado y devuelve audio restaurado.
- Soporte de múltiples frecuencias de muestreo: 8 a 48 kHz.
- Independiente del idioma: funciona con voz en cualquier lengua.
- Variante RE-USE-laughter: preserva las risas durante la restauración.
- No se dispone de información sobre tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá del audio.

## Casos de uso

- Limpieza de grabaciones de voz para atención al cliente: el modelo puede procesar audio telefónico o de centro de contacto (8 kHz) y restaurar la calidad antes de enviarlo a sistemas de transcripción o análisis, mejorando la precisión de ASR.
- Restauración de audio para podcasting y grabaciones de campo: permite recuperar grabaciones con reverberación o ruido ambiental sin necesidad de equipos de estudio, usando un modelo de solo 9,6 M de parámetros que cabe en cualquier GPU consumer.
- Preprocesado en pipelines de reconocimiento automático del habla (ASR): al reparar artefactos de códec y pérdida de paquetes, se reduce la tasa de error de los sistemas ASR en llamadas VoIP o audio comprimido.
- Recuperación de archivos de audio dañados: el modelo puede reparar clipping y limitación de banda en grabaciones históricas o digitalizaciones antiguas, mejorando su inteligibilidad.
- Procesamiento en tiempo real en aplicaciones de comunicación: dado su tamaño reducido, es adecuado para integrarse en pipelines de audio en vivo (videollamadas, streaming) donde la latencia y el consumo de recursos son críticos.
- Mejora de audio para archivos de memoria o entrevistas: restauración de grabaciones con ruido de fondo o reverberación para su uso en documentales, archivos orales o transcripciones.
- Integración en la aplicación MAESTRO: el repositorio está pensado como fuente estable para el descargador in-app de MAESTRO, que puede usar los checkpoints para funcionalidades de restauración de voz dentro de la aplicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 9,6 M de parámetros en fp32, el peso ocupa aproximadamente 38 MB, por lo que la VRAM necesaria es mínima (menos de 1 GB, incluyendo buffers de audio).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en GPUs integradas y en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer (RTX 4090, RTX 3060, GTX 1650, etc.) e incluso en CPU.
- Opciones de despliegue: no se especifican en la información disponible; al ser un modelo de audio-to-audio con pesos safetensors, requeriría el código de inferencia de NVIDIA (no incluido en el mirror) o una integración personalizada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base es nvidia/NVIDIA-NemotronLabs-RE-USE y su variante laughter, pero no se incluyen datos de rendimiento ni comparativas con otras soluciones de mejora de voz.

## Limitaciones y advertencias

- No se dispone de información sobre sesgos conocidos del modelo.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero el modelo podría introducir artefactos o distorsiones en la señal restaurada; no hay datos de evaluación disponibles.
- Limitaciones de contexto o idioma: el modelo es independiente del idioma, pero no se especifican limitaciones en cuanto a duración máxima de audio o condiciones extremas de degradación.
- Restricciones de licencia: OpenMDW-1.1 permite uso comercial según la model card de NVIDIA, pero es necesario conservar el archivo LICENSE con cualquier copia de los pesos.
- El mirror no está afiliado a NVIDIA; para soporte, papers y evaluaciones debe consultarse el repositorio upstream.
- No se incluyen scripts de inferencia, código del modelo ni audio de ejemplo en el mirror; el usuario debe obtenerlos del repositorio original de NVIDIA.
- El modelo nvidia/Real-time_RE-USE (licencia "other") y la versión original no comercial de RE-USE no están incluidos en este mirror.

## Enlaces

- Hugging Face: https://huggingface.co/AEmotionStudio/reuse-models
- Upstream RE-USE: https://huggingface.co/nvidia/NVIDIA-NemotronLabs-RE-USE
- Upstream RE-USE-laughter: https://huggingface.co/nvidia/NVIDIA-NemotronLabs-RE-USE-laughter
- Papers citados (referencia en model card): arXiv 2603.02641, arXiv 2606.25621
