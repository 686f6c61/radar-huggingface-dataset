# cocktailpeanut/legato-2

## Resumen

Legato 2 es un sistema de reconocimiento óptico de partituras (OMR, optical music recognition) desarrollado por Guang Yang, Brian Siyuan Zheng, Victoria Ebert y Noah A. Smith, presentado en NeurIPS 2026. Resuelve el problema de transcribir una página completa de partitura impresa o renderizada a notación ABC, un formato de texto plano que puede convertirse después a MusicXML u otros formatos musicales. El sistema está formado por dos componentes que se distribuyen juntos: un detector de líneas basado en YOLO que localiza los sistemas (pautas) de la página y un transcriptor de imagen a texto que lee cada sistema de forma secuencial.

La innovación principal es que el transcriptor condiciona cada sistema en la notación ABC ya generada para los sistemas superiores de la misma página, lo que mantiene la coherencia de la notación a lo largo de la partitura. El transcriptor cuenta con 949.954.075 parámetros (aproximadamente 950 millones) y reutiliza el codificador visual de Llama 3.2 11B Vision, que se mantiene congelado durante el entrenamiento. El modelo base sigue la familia Llama 3.2 y el repositorio ocupa 2,0 GB.

Es relevante ahora porque supera de forma notable a la versión anterior (Legato 1) y a herramientas clásicas como Audiveris en todas las métricas publicadas, y porque el pipeline completo (detección más transcripción) se distribuye en un único repositorio con el código de inferencia disponible en GitHub. El modelo tiene un uso muy específico y no es un modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal imagen a texto (transcriptor) más detector YOLO de líneas (segmentador); el transcriptor usa el codificador visual de Llama 3.2 11B Vision congelado |
| Parámetros totales | 949.954.075 (transcriptor `model.safetensors`); el segmentador `segmenter.pt` se distribuye aparte |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (longitud máxima de decodificación configurada en 2048 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (la salida es notación ABC, independiente del idioma natural) |
| Licencia | llama3.2-and-agpl-3.0 (dos licencias separadas: Llama 3.2 Community License para `model.safetensors` y AGPL-3.0 para `segmenter.pt`) |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`segmenter.pt`) |

## Arquitectura y entrenamiento

El sistema es un pipeline de dos etapas. Primero, un detector YOLO entrenado con Ultralytics localiza los sistemas de la página a un tamaño de imagen de 640 y un umbral de confianza de 0,7. Después, un transcriptor de imagen a texto lee cada sistema de forma autorregresiva, condicionado en la notación ABC ya producida para los sistemas anteriores de la misma página. Esta dependencia secuencial es lo que permite mantener la coherencia de la notación de arriba abajo. El transcriptor emplea el codificador visual de Llama 3.2 11B Vision, que permanece congelado durante el entrenamiento, y un tokenizador a nivel de byte con un vocabulario de 4096 entradas.

El checkpoint publicado se denomina `legato-segment-bytes-tokenizer-lr-3e-4-cosine-e5-b32-v4096`, lo que indica un entrenamiento de cinco épocas con tamaño de lote 32 y una tasa de aprendizaje de 3e-4 con programación coseno. La decodificación por defecto es voraz (beam size 1) con penalización por repetición de 1,1 y longitud máxima de 2048. No se detalla en la información disponible la composición del conjunto de datos de entrenamiento ni si se aplicaron técnicas de RLHF o DPO. La evaluación se realizó con un fork de musicdiff (versión 5.2) sobre music21 9.9.1 y converter21 4.0.1, convirtiendo el ABC a MusicXML con abc2xml y una reescritura en MuseScore 3.6.2.

## Capacidades

- Reconocimiento óptico de partituras a página completa: detecta los sistemas de una página y los transcribe a notación ABC.
- Transcripción secuencial condicionada: cada sistema se lee en función del ABC ya generado para los sistemas superiores, lo que mantiene la coherencia notacional.
- Entrada de imagen y de PDF: el script de línea de comandos renderiza un PDF a una imagen alta para leer partituras de varias páginas como una sola pieza.
- Salida en notación ABC, convertible a MusicXML y otros formatos mediante herramientas externas.
- Detección de líneas independiente mediante el segmentador YOLO incluido.
- Parámetros de decodificación ajustables por llamada (beam size, penalización por repetición, longitud máxima, confianza del YOLO, tamaño de imagen).
- No soporta tool calling ni function calling según la información disponible.
- No se documentan capacidades de agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento; el modelo está especializado exclusivamente en OMR.
- Capacidades multilingües de lenguaje natural: no disponibles.

## Casos de uso

- Digitalización de archivos de partituras: convertir imágenes de partituras escaneadas de una biblioteca o archivo en notación ABC y, a partir de ahí, en MusicXML editable, aprovechando la lectura a página completa y la coherencia entre sistemas.
- Investigación musicológica a escala: procesar lotes de partituras (por ejemplo, cuartetos de cuerda o lieder de OpenScore) para obtener transcripciones legibles por máquina y analizar corpus musicales de forma automatizada.
- Edición y corrección de partituras: usar la salida ABC como borrador editable que un humano revisa y corrige en herramientas como MuseScore, reduciendo el trabajo manual de transcripción.
- Digitalización de partituras en PDF: el script `scripts/run_legato2.py` acepta un PDF y lo renderiza a una imagen alta, lo que permite transcribir obras de varias páginas como una sola pieza.
- Preservación de patrimonio musical: convertir colecciones de imágenes (como las de IMSLP) en formatos estructurados y reutilizables para su conservación y difusión.
- Generación de datos para entrenamiento musical: producir pares imagen-ABC a partir de partituras para alimentar otros sistemas de OMR o modelos musicales.
- Integración en pipelines de edición musical: incorporar la transcripción como primer paso de un flujo que convierta ABC a MusicXML y lo cargue en un editor para su revisión.

## Benchmarks y rendimiento

Métrica OMR-NED (menor es mejor), evaluada con el fork de musicdiff del autor sobre music21 9.9.1 y converter21 4.0.1, con conversión ABC a MusicXML mediante abc2xml y reescritura en MuseScore 3.6.2.

| Conjunto de datos | Legato 2 | Legato 1 | Audiveris | Gemini 3.1 Pro |
|---|---:|---:|---:|---:|
| Camera OpenScore String Quartets | 31,6 | 58,3 | 70,6 | 94,8 |
| Rendered OpenScore String Quartets | 17,1 | 32,6 | 37,8 | 93,5 |
| Camera OpenScore Lieder (v1.2) | 38,3 | 49,0 | 52,0 | 87,2 |
| Rendered OpenScore Lieder (v1.2) | 27,7 | 34,4 | 29,5 | 86,7 |
| IMSLP Piano Scores | 36,6 | 43,8 | 66,1 | 89,1 |
| PDMX-Synth test (a nivel de página) | 21,7 | 27,4 | 35,3 | 85,2 |

Audiveris corresponde a la versión 5.11.0 con reconocimiento de texto activado. Las cifras difieren de la primera versión del paper porque la evaluación se hizo de extremo a extremo y fijada: las páginas de PDMX-Synth se segmentan con YOLO en lugar de usar recortes de sistema almacenados, IMSLP Piano Scores usa las imágenes PNG publicadas en Hugging Face, OpenScore Lieder usa la versión 1.2 y Legato 1 se volvió a ejecutar con la misma configuración. La próxima versión del paper reportará estos números.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con aproximadamente 950 millones de parámetros en safetensors y un repositorio de 2,0 GB, la inferencia en precisión nativa requiere del orden de varios GB de VRAM, pero no se publica una cifra concreta.
- GPU recomendadas: el ejemplo de la model card usa `device="cuda:0"`; no se especifican modelos de GPU concretos.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el tamaño del modelo (menos de mil millones de parámetros) sugiere que podría caber en GPU de consumo, pero no se aporta confirmación ni cifras.
- Opciones de despliegue: el código oficial de GitHub (`legato.pipeline.Legato2`) con el entorno fijado en `requirements.txt`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | OMR-NED (Camera OpenScore String Quartets) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Legato 2 | 949.954.075 (transcriptor) más segmentador YOLO | no disponible | 31,6 | Llama 3.2 Community License y AGPL-3.0 | Hugging Face y GitHub |
| Legato 1 | no disponible | no disponible | 58,3 | no disponible | no disponible en la información proporcionada |
| Audiveris 5.11.0 | herramienta clásica, no neuronal | no aplica | 70,6 | no disponible | software de escritorio |
| Gemini 3.1 Pro | no disponible | no disponible | 94,8 | propietaria | servicio en la nube |

Legato 2 obtiene el mejor OMR-NED en todos los conjuntos evaluados frente a Legato 1, Audiveris y Gemini 3.1 Pro. La comparación con Gemini 3.1 Pro es llamativa porque un modelo generalista de gran tamaño rinde peor en esta tarea especializada que un modelo de menos de mil millones de parámetros entrenado específicamente para OMR.

## Limitaciones y advertencias

- Modelo altamente especializado: solo realiza OMR; no es un modelo de propósito general y no debe esperarse de él generación de texto, código, razonamiento ni visión general.
- Licencia dual y restrictiva: `model.safetensors` está bajo la Llama 3.2 Community License, que impone condiciones para uso comercial, y `segmenter.pt` está bajo AGPL-3.0, lo que obliga a liberar el código derivado que lo integre. Es necesario revisar ambas licencias antes de un uso en producción.
- Riesgo de error en la transcripción: los valores de OMR-NED publicados (entre 17,1 y 38,3 según el conjunto) indican que la salida contiene errores y requiere revisión humana para usos críticos.
- Dependencia de la calidad de la imagen: el rendimiento varía entre partituras fotografiadas (Camera) y renderizadas (Rendered), con diferencias de hasta más de diez puntos en OMR-NED.
- Dependencia de la cadena de evaluación: las cifras de OMR-NED dependen de la conversión ABC a MusicXML con abc2xml y de la reescritura en MuseScore 3.6.2; omitir ese paso desplaza los resultados entre uno y dos puntos, según el autor.
- Idiomas soportados y sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no evaluado ni documentado; al ser un modelo autorregresivo de imagen a texto, existe riesgo de generar notación incorrecta o inventada, especialmente en páginas de baja calidad.
- Entorno de ejecución fijado: el código requiere instalar las dependencias exactas de `requirements.txt`; no se ofrecen alternativas de despliegue estándar como vLLM u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cocktailpeanut/legato-2
- Paper (arXiv): https://arxiv.org/abs/2607.05769
- Código en GitHub: https://github.com/guang-yng/legato
- Fork de musicdiff para evaluación: https://github.com/guang-yng/efficient-musicdiff
- Codificador visual de referencia (Llama 3.2 11B Vision): https://huggingface.co/meta-llama/Llama-3.2-11B-Vision
- Licencia del segmentador (Ultralytics): https://ultralytics.com/license
