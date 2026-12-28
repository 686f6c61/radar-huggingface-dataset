# cyttic/exp42-crnn-p3augft-aug-letters12-f1k3p-seed44

## Resumen

El modelo `cyttic/exp42-crnn-p3augft-aug-letters12-f1k3p-seed44` es un reconocedor de texto manuscrito (HTR, *handwritten text recognition*) basado en una arquitectura CRNN con función de pérdida CTC, entrenado por el autor `cyttic` dentro de una serie experimental denominada "exp42" (piloto Pinkas). Su tarea concreta es la transcripción a nivel de línea de documentos históricos hebreos del corpus Pinkas Dataset, un conjunto de registros comunitarios manuscritospublicado en Zenodo en 2019 por Rabaev, Kurar Barakat y El-Sana.

Se trata de un ajuste fino (*finetune*) del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f1k12p-llmgen-50k`, con semilla 44 y entrenado sobre 83 líneas reales del Pinkas Dataset extraídas de tres páginas de adaptación. Incorpora aumentación de datos en tiempo de entrenamiento (rotación y transformaciones de glifos) y registra en la model card un CER de 0,1441 y un WER de 0,4730 sobre tres páginas de desarrollo (108 líneas, contraste estirado y decodificación voraz).

Es relevante como pieza de una línea de investigación reproducible sobre HTR de bajo recurso: el modelo pesa aproximadamente 5,33 millones de parámetros, se distribuye en `safetensors` bajo licencia MIT y documenta predicciones de desarrollo y log de entrenamiento junto a los pesos, lo que facilita su auditoría por parte de otros investigadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC (red convolucional recurrente) |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de linea, no longitudinal) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus de entrenamiento es manuscrito hebreo del Pinkas Dataset) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema clasico de reconocimiento de texto manuscrito a nivel de linea: una columna de capas convolucionales extrae caracteristicas visuales de la imagen de linea, una capa recurrente modela la secuencia temporal de esas caracteristicas y una cabeza de salida produce logits sobre el vocabulario de caracteres, que se decodifican mediante CTC sin segmentacion previa a nivel de caracter. Con 5,33 millones de parametros, el modelo esta dimensionado para entrenar y ejecutar en recursos muy modestos.

El entrenamiento parte del checkpoint `exp42-crnn-p3pre-aug-pinkasglyph-f1k12p-llmgen-50k` y se ajusta con 83 lineas reales del Pinkas Dataset procedentes de tres paginas de adaptacion, con semilla 44. La aumentacion en tiempo de entrenamiento (modulo `exp42_pinkas/pinkas_augment.py`) incluye rotacion con particion por pliegues, en concreto el pliegue 1, y transformaciones de glifos asociadas a la variante `aug-letters12-f1k3p`. Las paginas retenidas como conjunto de evaluacion son `pinkas:Page 130_2`, `Page 115_1`, `Page 121_2`, `Page 130_1`, `Page 107_1` y `Page 122_1`. No se documenta en la model card el numero de tokens ni la composicion detallada del dataset de preentrenamiento, ni el uso de RLHF o DPO.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de linea sobre imagenes de documentos historicos.
- Decodificacion CTC sin segmentacion de caracteres, con modo de decodificacion voraz documentado en la evaluacion de desarrollo.
- Transcripcion de manuscrito hebreo del dominio Pinkas (registros comunitarios historicos).
- Robustez parcial frente a variaciones mediante aumentacion de datos: rotacion y perturbaciones de glifos durante el entrenamiento.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas; el vocabulario y el dominio son especificos del corpus de entrenamiento.
- Modos especiales (vision general, audio, modo pensamiento): no disponibles; la entrada es una imagen de linea de texto manuscrito.

## Casos de uso

- Digitalizacion de libros de actas comunitarios hebreos: el modelo transcribe lineas manuscritas del corpus Pinkas y puede integrarse en una cadena de procesado por linea (segmentacion de pagina, paso de cada recorte por el modelo, concatenacion de salidas CTC) para acelerar la catalogacion de fondos historicos.
- Prototipado de HTR de bajo coste: con 5,33 millones de parametros y pesos en `safetensors`, sirve como linea base reproducible para investigadores que quieren entrenar o ajustar un CRNN-CTC sobre manuscritos de bajo recurso sin infraestructura de GPU de gama alta.
- Investigacion comparativa sobre aumentacion de datos: la nomenclatura del run (`aug-letters12-f1k3p`, pliegue de rotacion 1) y los artefactos adjuntos (`results.json`, `dev_predictions.tsv`, log de entrenamiento) permiten analizar el efecto de transformaciones de glifos y rotacion frente a runs hermanos de la serie exp42.
- Generacion de transcripciones iniciales para revision humana: con un CER de 0,1441 en desarrollo, la salida puede usarse como primera pasada en una interfaz de correccion asistida, reduciendo el tiempo de tecleado de un archivista.
- Extraccion de datos para investigacion historica o demografica: una vez transcritas las lineas, el texto resultante alimenta bases de datos de registros comunales para analisis de fechas, nombres y eventos, siempre con verosimilitud sujeta a revision.
- Construccion de conjuntos de pseudoetiquetas: las predicciones del modelo sobre paginas adicionales pueden filtrarse heuristicamente para ampliar el corpus de entrenamiento en iteraciones posteriores de la serie exp42.
- Ejemplo docente de arquitectura CRNN-CTC: el modelo, de tamano reducido y con todos los artefactos de evaluación publicados, es adecuado como caso practico en cursos sobre OCR manuscrito y aprendizaje profundo aplicado a patrimonio documental.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son los de desarrollo (3 paginas, 108 lineas, contraste estirado, decodificacion voraz):

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1441 | Dev, 3 paginas / 108 lineas |
| WER | 0,4730 | Dev, 3 paginas / 108 lineas |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval, GSM8K ni comparativas con otros sistemas HTR) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con 5.329.926 parametros en precision completa (FP32), el peso ronda los 21 MB; en FP16, unos 11 MB, a los que se suman las activaciones de las capas convolucionales y recurrentes sobre la imagen de linea.
- GPU recomendadas: no documentadas. Por tamano, el modelo es viable en GPU consumer (RTX 3060, RTX 4070, RTX 4090) y tambien en CPU para inferencia por lotes de lineas individuales.
- Cabe en GPU consumer: si, por el orden de magnitud de parametros indicado; no hay cifras de latencia verificadas en la informacion disponible.
- Opciones de despliegue: los pesos estan en `safetensors`, por lo que el despliegue requerira cargarlos con la implementacion de inferencia que acompanan a la serie exp42, que no se detalla en la model card. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje y no a CRNN-CTC de vision.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-p3augft-aug-letters12-f1k3p-seed44` | 5.329.926 | no aplica | CER 0,1441 / WER 0,4730 en dev (3 paginas, 108 lineas) | MIT | Hugging Face |
| `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f1k12p-llmgen-50k` (checkpoint base, segun la model card) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Alternativas HTR especializadas en manuscrito historico | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de modelos comparables de la misma categoria (HTR a nivel de linea sobre el Pinkas Dataset) en la informacion proporcionada, por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Dominio muy restringido: el ajuste fino usa 83 lineas reales de tres paginas del Pinkas Dataset; el rendimiento fuera de ese corpus, de otras caligrafias o de otros idiomas no esta caracterizado y previsiblemente se degradara.
- WER elevado: el 0,4730 de WER en desarrollo indica que casi la mitad de las palabras se transcriben con algun error a nivel de palabra, lo que invalida el uso sin revision humana en tareas criticas.
- Poblacion de evaluacion reducida: 108 lineas de 3 paginas, con contraste estirado y decodificacion voraz; no hay estimaciones con otros metodos de decodificacion ni intervalos de confianza, por lo que el CER y el WER deben tomarse como indicativos.
- Riesgo de alucinacion de caracteres: como todo modelo CTC, puede insertar o colapsar simbolos en lineas degradadas, con ruido, manchas o tinta tenue.
- Sesgos conocidos: no documentados en la model card; cabe esperar sesgo hacia los estilos de escritura presentes en el Pinkas Dataset y en el checkpoint base.
- Idioma: la model card no declara idiomas soportados; el entrenamiento es sobre manuscrito hebreo de un corpus especifico, por lo que el soporte multilingue no debe asumirse.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero los datos de entrenamiento del Pinkas Dataset se publican bajo CC-BY-4.0, por lo que el uso derivado debe respetar tambien la atribucion de los datos.
- Repositorio recien creado: el repositorio figura con 0 descargas y 0 "likes" y un tamano de 0,0 GB en los metadatos, por lo que conviene verificar la integridad de los archivos antes de reutilizarlo en produccion.
- Dependencia de preprocesado: la evaluacion usa contraste estirado; no se documenta el comportamiento con imagenes sin ese preprocesado.
- Despliegue: no se especifica el codigo de inferencia que consumen los pesos `safetensors`, lo que anade una tarea de integracion al adoptar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-letters12-f1k3p-seed44
- Checkpoint base citado en la model card: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f1k12p-llmgen-50k
- Pinkas Dataset: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, licencia CC-BY-4.0 (sin URL concreta en la informacion proporcionada)
