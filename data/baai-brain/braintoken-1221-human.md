# baai-brain/braintoken-1221-human

## Resumen

BrainToken Human es un tokenizador neuronal de 785 millones de parametros desarrollado por BAAI Brain-Inspired Group (BAAI-Brain) para codificar registros cerebrales humanos en el formato BrainMU 1.0 como tokens discretos. A diferencia de los modelos de lenguaje, no genera texto: actúa como un encoder-decoder con cuantización vectorial que transforma señales neurofisiológicas en secuencias de índices discretos y las reconstruye de vuelta a la señal original.

El modelo cubre cinco modalidades de registro cerebral: EEG, iEEG, MEG, fNIRS y fMRI. Utiliza ocho codebooks compartidos entre todas las modalidades, con 4.096 vectores por codebook, de modo que cada token queda representado por ocho índices. La arquitectura emplea un Transformer de 24 capas con tamaño oculto de 1.024 y 16 cabezas de atención tanto en el encoder como en el decoder, con 784.727.118 parámetros totales.

Su relevancia radica en que convierte señales continuas de alta dimensionalidad en representaciones discretas reutilizables, lo que facilita tareas posteriores de análisis, recuperación, búsqueda o modelado generativo sobre datos cerebrales. Se publica bajo licencia Apache 2.0 y se distribuye a través de la librería `braintoken` con pesos en safetensors (3,1 GB en el repositorio).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (24 capas, hidden size 1.024, 16 cabezas) con cuantizador vectorial de 8 codebooks |
| Parametros totales | 784.727.118 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion vectorial interna con 8 codebooks de 4.096 vectores cada uno (262.144 parametros en codebooks); pesos almacenados en FP32 (EMA) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3,1 GB, FP32 con media móvil exponencial) |

Desglose de parametros segun la model card:

| Componente | Parametros |
|---|---:|
| Encoder y capas de entrada | 356.522.304 |
| Proyecciones pre y post-cuantizacion | 10.862.528 |
| Ocho codebooks | 262.144 |
| Decoder y capas de salida | 417.080.142 |
| Total | 784.727.118 |

## Arquitectura y entrenamiento

BrainToken Human es un tokenizador de señales cerebrales con arquitectura encoder-decoder basada en Transformer. El encoder y el decoder tienen 24 capas cada uno, con tamaño oculto de 1.024 y 16 cabezas de atención por capa. Los parámetros compartidos se cuentan una sola vez.

El proceso de tokenización funciona por parches: para EEG, iEEG, MEG y fNIRS se usan parches de ocho electrodos o sitios de sensor sobre ocho muestras; para fMRI, cada parche cubre un volumen de 8 × 8 × 8 vóxeles sobre dos frames BOLD o un conjunto de mapas a nivel de run. El encoder contextualiza cada parche y una proyección aprendida reduce su representación a 64 valores. El cuantizador divide esos 64 valores en ocho grupos y empareja cada grupo con el vector más cercano entre los 4.096 de su codebook correspondiente. Los ocho índices resultantes forman un único token. El decoder reconstruye la señal a partir de los tokens y sus posiciones.

No se dispone de información en la model card sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se detallan innovaciones de entrenamiento más allá de la cuantización vectorial y el uso de EMA de los pesos en FP32.

## Capacidades

- Tokenización de registros cerebrales humanos en cinco modalidades: EEG, iEEG, MEG, fNIRS y fMRI.
- Codificación de señales continuas en tokens discretos mediante cuantización vectorial con ocho codebooks compartidos.
- Reconstrucción de la señal original a partir de tokens y posiciones (decoder), con salida en unidades físicas (por ejemplo, voltios para EEG).
- Soporte de ventanas de entrada de hasta 256 canales × 3.840 muestras para EEG, con tasa de muestreo configurable (`fs` en Hz).
- Procesamiento por parches con soporte de tiling (`tiled=True`) para señales de mayor longitud.
- Interfaz Python específica (`bt.load("human")`, `model.prepare`, `model.encode`, `model.decode`, `to_physical`).
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, no tiene modo de razonamiento ni capacidades multilingües.

## Casos de uso

- Investigación en neurociencia con EEG: el modelo permite convertir registros de hasta 256 canales y 3.840 muestras en secuencias de tokens discretos, lo que facilita almacenar, indexar y comparar señales entre sujetos o sesiones sin perder la información reconstruible.
- Análisis de iEEG en epilepsia: la tokenización de registros intracraneales permite segmentar y clasificar episodios (por ejemplo, actividad interictal o crisis) usando los tokens como representación compacta para modelos posteriores.
- Procesamiento de MEG en estudios cognitivos: al compartir codebooks con EEG, iEEG, fNIRS y fMRI, BrainToken Human permite representar MEG en el mismo espacio discreto que otras modalidades, lo que habilita análisis multimodales.
- Integración de fNIRS en interfaces cerebro-computadora: la reconstrucción desde tokens permite pipelines de compresión y posterior clasificación de estados hemodinámicos con menor coste de almacenamiento.
- Análisis de fMRI a nivel de vóxeles: los parches de 8 × 8 × 8 vóxeles sobre frames BOLD o mapas de run permiten tokenizar volúmenes completos y aplicar búsqueda o recuperación sobre representaciones discretas.
- Búsqueda y recuperación de registros cerebrales: al disponer de tokens discretos con índices por codebook, es posible construir índices invertidos o embeddings para localizar segmentos similares en grandes bases de datos neurofisiológicas.
- Compresión de datos de registro: el pipeline encode/decode con `tiled=True` permite reducir el tamaño de almacenamiento de señales cerebrales manteniendo la posibilidad de reconstruirlas en unidades físicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio de safetensors ocupa 3,1 GB en FP32, por lo que se requiere al menos ~3,5-4 GB de VRAM para cargar los pesos completos en FP32, más memoria adicional para activaciones y parches de entrada.
- GPU recomendadas: no disponible en la model card. Por tamaño (785M parámetros) el modelo es compatible con GPUs de consumo, aunque no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, por tamaño de pesos (3,1 GB en FP32), pero no hay confirmación oficial de GPUs concretas (por ejemplo, RTX 4090, RTX 3090).
- Opciones de despliegue: la librería oficial `braintoken` (instalable desde el repositorio de GitHub) con `bt.load("human")`, que descarga directamente desde Hugging Face Hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la model card ni en los metadatos proporcionados. BrainToken Human es un tokenizador específico para señales cerebrales humanas en formato BrainMU 1.0, y no se han identificado alternativas equivalentes en la información disponible.

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BrainToken Human | 784.727.118 | no disponible | EEG, iEEG, MEG, fNIRS, fMRI | Apache 2.0 | Hugging Face Hub (baai-brain/braintoken-1221-human) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas ni soporta tool calling; su uso está restringido a tokenización y reconstrucción de señales cerebrales.
- La model card no documenta sesgos conocidos ni evaluación de sesgo en los datos de entrenamiento.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos generativos de texto, pero la reconstrucción desde tokens puede introducir artefactos o pérdida de información dependiendo de la cuantización y del tiling.
- La información sobre el dataset de entrenamiento (tamaño, composición, procedencia de los registros) no está disponible, lo que dificulta evaluar la generalización a poblaciones o equipos no representados.
- La longitud de contexto no está especificada; la entrada EEG se limita a 256 canales × 3.840 muestras según la model card, aunque se menciona soporte de tiling para señales mayores.
- No se especifican idiomas ni aplicaciones multilingües, ya que el modelo no procesa texto.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de la librería `braintoken` y de los datos BrainMU 1.0 asociados.
- El modelo se publica con 2 descargas y 0 likes en el momento de la consulta, lo que indica una disponibilidad muy reciente y poca validación comunitaria.
- Los pesos se almacenan en FP32 con EMA; no se documentan versiones cuantizadas (GGUF, int8, etc.) para reducir requisitos de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/baai-brain/braintoken-1221-human
- Colección de modelos BrainToken 1221: https://huggingface.co/collections/baai-brain/braintoken-1221-6b267adf9fb1ac3abf066658
- Repositorio GitHub: https://github.com/BAAI-Brain-Inspired-Group/braintoken
- Documentación de la API Python: https://github.com/BAAI-Brain-Inspired-Group/braintoken/blob/main/docs/usage.md
- Guía de entradas: https://github.com/BAAI-Brain-Inspired-Group/braintoken/blob/main/docs/inputs.md
- Sección de arquitectura: https://github.com/BAAI-Brain-Inspired-Group/braintoken#architecture
- Notebooks de ejemplos: https://github.com/BAAI-Brain-Inspired-Group/braintoken#notebooks
- Citación: https://github.com/BAAI-Brain-Inspired-Group/braintoken#citation
