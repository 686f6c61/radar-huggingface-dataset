# monetjoe/EMelodyGen

## Resumen
EMelodyGen es un modelo de generacion de melodias musicales condicionadas por emociones, que produce las melodias en notacion ABC. Lo desarrolla monetjoe (Monan Zhou y colaboradores, segun las citas del paper) y sus pesos estan publicados en Hugging Face bajo licencia MIT, con un mirror en ModelScope. El repositorio ocupa 3,2 GB, lo que es coherente con un modelo de tipo transformer de tamano medio, aunque la model card no explicita la arquitectura ni el numero de parametros.

El modelo resuelve el problema de la generacion musical controlable: en lugar de generar una melodia arbitraria, acepta una condicion emocional y produce una melodia en formato ABC que puede renderizarse a MIDI o partitura. Es relevante ahora porque se ha publicado acompanado de dos articulos academicos (ICMEW 2025 y Transactions on Artificial Intelligence 2025) y de un demo publico en un Space de Hugging Face, lo que permite evaluarlo sin entrenar desde cero.

La model card solo documenta el uso mediante `snapshot_download` y una seccion de evaluacion con curvas de perdida de fine-tuning sobre tres conjuntos (VGMIDI, EMOPIA y Rough4Q). No se detallan arquitectura, contexto ni idiomas, por lo que varias filas de las especificaciones quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paper la describe como generacion en notacion ABC, sin detallar en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (salida en notacion ABC, no lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio de 3,2 GB gestionado con Git LFS; la model card no especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna del modelo: no indica si es un transformer decoder-only, un modelo condicionado por plantillas de caracteristicas musicales o una variante hibrida. Los titulos de los articulos citados, "EMelodyGen: Emotion-Conditioned Melody Generation in ABC Notation with the Musical Feature Template(s)", indican que la innovacion principal es el uso de plantillas de caracteristicas musicales como condicionamiento junto a la emocion objetivo, generando la melodia en notacion ABC. No se especifican el numero de tokens de entrenamiento ni la composicion exacta del dataset.

Si hay datos concretos de evaluacion tras el fine-tuning sobre tres conjuntos: VGMIDI con una perdida minima de evaluacion de 0,23854530873296725, EMOPIA con 0,26802811984950936 y Rough4Q con 0,2299637847539768. No consta si se aplico RLHF, DPO u otra fase de ajuste por preferencias. El repositorio utiliza Git LFS (la model card incluye la orden `GIT_LFS_SKIP_SMUDGE=1 git clone` para clonar sin descargar los pesos).

## Capacidades
- Generacion de melodias en notacion ABC condicionadas por una emocion.
- Condicionamiento mediante plantillas de caracteristicas musicales (musical feature templates), segun el titulo de los articulos.
- Salida en formato ABC, renderizable a MIDI o partitura.
- No consta soporte de tool calling ni function calling.
- No consta modo de razonamiento, vision, audio ni otras modalidades.
- No consta soporte multilingue en lenguaje natural.
- Se ofrece un demo publico de inferencia en un Space de Hugging Face.

## Casos de uso
- Composicion asistida por emocion: dado un estado emocional objetivo, el modelo produce una melodia en ABC que el usuario puede editar o renderizar a MIDI. Es adecuado porque el condicionamiento emocional es su funcion central.
- Prototipado rapido de bandas sonoras para videojuegos o cortometrajes: genera lineas melodicas cortas a partir de una etiqueta emocional, evitando partir de una hoja en blanco.
- Investigacion en generacion musical controlable: sirve como linea base reproducible para comparar metodos de condicionamiento emocional en notacion ABC, dado que los pesos y el codigo de evaluacion son publicos.
- Educacion musical: generar ejemplos de melodias asociadas a emociones concretas para ilustrar relaciones entre estructura melodica y afecto.
- Data augmentation para tareas musicales: usar melodias generadas como datos sinteticos etiquetados por emocion para entrenar clasificadores o modelos complementarios.
- Integracion en herramientas de composicion basadas en texto: al estar en notacion ABC, la salida se puede parsear y reescribir en pipelines de edicion simbolica sin necesidad de sintesis de audio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica metrica documentada es la perdida minima de evaluacion tras el fine-tuning:

| Dataset | Perdida minima de evaluacion |
|---|---|
| VGMIDI | 0,23854530873296725 |
| EMOPIA | 0,26802811984950936 |
| Rough4Q | 0,2299637847539768 |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible (la model card no indica parametros ni cuantizacion). El repositorio de 3,2 GB sugiere pesos en precision alta; una estimacion orientativa de VRAM seria del orden de la mitad o el total del tamano del repo segun la precision, pero no hay dato confirmado.
- GPU recomendadas: no disponible.
- Cabida en GPU de consumo: no confirmado; el tamano del repositorio (3,2 GB) sugiere que podria caber en GPUs de consumo con 8-16 GB en precision reducida, pero la model card no lo verifica.
- Opciones de despliegue: la model card solo documenta la descarga con `huggingface_hub.snapshot_download` y la inferencia mediante el Space `monetjoe/EMelodyGen`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la informacion proporcionada (ni parametros, ni contexto, ni rendimiento de alternativas de generacion musical condicionada por emociones). No disponible.

## Limitaciones y advertencias
- La model card no documenta sesgos conocidos; al condicionar por emociones, existe riesgo de reproducir estereotipos musicales presentes en los datasets de entrenamiento (VGMIDI, EMOPIA, Rough4Q).
- Riesgo de alucinacion no evaluado: en generacion simbolica, el fallo tipico seria producir notacion ABC invalida o melodias incoherentes, pero no hay datos publicados al respecto.
- Limitaciones de contexto e idioma: no disponibles; la salida es notacion ABC, no texto en lenguaje natural.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y redistribucion con atribucion y sin garantia. Conviene revisar los terminos de los datasets de entrenamiento (VGMIDI, EMOPIA) para usos comerciales derivados.
- La model card no especifica el formato de pesos ni el procedimiento de inferencia fuera del Space, lo que complica la integracion en produccion sin revisar el repositorio de GitHub.
- Los pesos se sirven via Git LFS y existe un mirror en ModelScope; verificar la integridad de los ficheros al desplegar.

## Enlaces
- Hugging Face: https://huggingface.co/monetjoe/EMelodyGen
- Demo (Space): https://huggingface.co/spaces/monetjoe/EMelodyGen
- Codigo y evaluacion (GitHub): https://github.com/monetjoe/EMelodyGen
- Mirror en ModelScope: https://www.modelscope.cn/models/monetjoe/EMelodyGen
- Paper ICMEW 2025 (DOI): https://doi.org/10.1109/ICMEW68306.2025.11152266
- Paper Transactions on Artificial Intelligence 2025 (DOI): https://doi.org/10.53941/tai.2025.100013
