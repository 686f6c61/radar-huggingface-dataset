# cyttic/exp42-crnn-p3augft-aug-cleanink-f0k3p

## Resumen

`exp42-crnn-p3augft-aug-cleanink-f0k3p` es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HWR) creado por el usuario `cyttic` dentro de su serie experimental `exp42`. Se trata de un lector CRNN (red convolucional recurrente) con decodificación CTC, orientado a líneas de texto de la colección manuscrita Pinkas, desarrollada por Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0).

La ejecución consigna `ink_f0_ft_s42` corresponde a un ajuste fino (finetune) con semilla 42 a partir del checkpoint previo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanink-f0k3p-llmgen-50k`, entrenado sobre 108 líneas reales de Pinkas procedentes de tres páginas de adaptación y con aumento de datos activado en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`, con plegado de rotación A1).

El modelo ocupa 5.329.926 parámetros en pesos safetensors, lo que lo sitúa en el rango de un modelo ligero de visión por computador apto para CPU, GPU de consumo o microcontroladores de gama alta. Su métrica de desarrollo publicada es CER 0,1397 y WER 0,4761 sobre un conjunto de tres páginas (108 líneas) con estiramiento de contraste y decodificación greedy. No hay datos sobre idiomas soportados, pipeline declarado ni benchmarks comparativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo procesa la linea de imagen completa; no hay contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus Pinkas es manuscrito de la coleccion homonima) |
| Licencia | MIT |
| Formato de pesos | safetensors (junto a `results.json`, `dev_predictions.tsv` y log de entrenamiento) |

## Arquitectura y entrenamiento

El modelo es un lector CRNN que combina una parte convolucional (extraccion de caracteristicas visuales de la linea de texto) con una parte recurrente y una cabeza CTC para transcribir secuencias de longitud variable sin segmentacion previa. Es la arquitectura estandar para reconocimiento de texto manuscrito offline.

El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanink-f0k3p-llmgen-50k` y se ajusta sobre 108 lineas reales de Pinkas extraidas de tres paginas de adaptacion, con semilla 42 y aumento de datos activo (`exp42_pinkas/pinkas_augment.py`). El esquema de aumento incluye un plegado de rotacion A1. Las paginas retenidas para prueba (held-out) son `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`, y el conjunto de desarrollo consta de tres paginas (108 lineas) con contraste estirado y decodificacion greedy. No se documenta el numero de tokens de entrenamiento ni el uso de RLHF/DPO, algo esperable al no ser un modelo de lenguaje.

## Capacidades

- Reconocimiento de texto manuscrito (OCR/HWR) sobre lineas de imagen.
- Decodificacion CTC con alineamientos implicios, sin segmentacion de caracteres.
- Aumento de datos con rotacion A1 y estiramiento de contraste como parte del pipeline de entrenamiento.
- Ajuste fino sobre dominios especificos (en este caso, el estilo grafico de Pinkas).
- Generacion de predicciones por linea (`dev_predictions.tsv`) y evaluacion CER/WER.
- No soporta tool calling, agentes, vision general (fuera de OCR de texto), audio ni modos de razonamiento extendido.

## Casos de uso

- **Transcripcion de lineas manuscritas de colecciones historicas**: el modelo convierte imagenes de lineas de texto manuscrito en cadenas de texto con CER 0,1397 en el conjunto de desarrollo, lo que resulta util para proyectos de digitalizacion de archivos que compartan estilo con Pinkas.
- **Construccion de corpora de investigacion**: al estar entrenado sobre el corpus Pinkas (CC-BY-4.0), permite generar transcripciones etiquetadas para estudios filologicos y paleograficos.
- **Ajuste fino sobre nuevos estilos manuscritos**: su tamano de 5,3 M de parametros y su licencia MIT facilitan el reentrenamiento con unas pocas paginas (como las 108 lineas del conjunto de adaptacion) en entornos academicos o de bajo presupuesto.
- **Verificacion de preferencias de OCR**: el modelo produce un archivo de predicciones por linea (`dev_predictions.tsv`), util como referencia para evaluar outliers frente a otros lectores.
- **Inferencia en entornos de recursos limitados**: al ser un CRNN ligero sin dependencias de LLM, puede ejecutarse en CPU o en GPUs de gama media, lo que lo hace apto para despliegues embebidos de digitalizacion.
- **Busqueda sobre material historico**: las transcripciones sirven de base para indexado y recuperacion de texto sobre colecciones manuscritas digitalizadas.
- **Parametros de referencia en tareas de OCR**: sirve como linea base de una tanda experimental (exp42) y permite comparar variantes con/sin aumento de datos.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor |
|---|---|---|
| Dev (3 paginas, 108 lineas, contraste estirado, greedy) | CER | 0,1397 |
| Dev (3 paginas, 108 lineas, contraste estirado, greedy) | WER | 0,4761 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores provienen de la model card del propio autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5,33 M de parametros en float32 los pesos ocupan aproximadamente 21 MB, por lo que la memoria necesaria en la practica la determina el tamaño de las imagenes de entrada y no los pesos.
- GPU recomendadas: practicamente cualquiera; no requiere acelerador dedicado.
- Cabe en GPU de consumo: sí, modelas como RTX 4090 o similares no tendrian problemas; tambien en iGPU modestas.
- Opciones de despliegue: no disponible; al ser un CRNN con pesos safetensors, es habitual su carga mediante PyTorch y exportacion a ONNX si el autor lo permite (no documentado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la informacion proporcionada. Como referencia de contexto, las alternativas habituales en OCR manuscrito de la misma categoria (Kalios, Kraken, TrOCR, PARSeq) operan en rangos de parametros muy distintos; sin datos del autor ni de evaluaciones comparativas, no se incluye tabla comparativa.

| Modelo | Parametros | Contexto | Licencia | Datos de rendimiento |
|---|---|---|---|---|
| exp42-crnn-p3augft-aug-cleanink-f0k3p | 5.329.926 | no aplica | MIT | CER 0,1397 / WER 0,4761 en dev |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Dominio muy restringido**: el modelo esta ajustado a 108 lineas reales de Pinkas; no hay evidencia de generalizacion a otras manos, idiomas o estilos graficos.
- **Idiomas no declarados**: los metadatos de idiomas estan vacios; se desconoce si transcribe hebreo, arameo u otra lengua presente en Pinkas.
- **Riesgo de alucinacion**: como todo decodificador CTC, puede emitir secuencias plausibles pero incorrectas en regiones degradadas o de bajo contraste.
- **Sensibilidad al preprocesado**: las metricas de desarrollo se obtuvieron con estiramiento de contraste y decodificacion greedy; el rendimiento puede variar con otras condiciones.
- **Sin tool calling ni capacidades agenticas**: no es un modelo conversacional ni de lenguaje general; sus usos se limitan a OCR de lineas de texto.
- **Licencia MIT**: permisiva y apta para uso comercial, sin restricciones declaradas en la model card. La gestion posterior del contenido textual generado esta sujeta a la del corpus fuente (Pinkas, CC-BY-4.0).
- **Caveat para produccion**: con 0 descargas y 0 likes, es un artefacto experimental de un unico autor sin validacion externa; conviene verificar el pipeline y reinferir en datasets propios antes de integrarlo.
- **Sin pipeline declarado en el Hub**: no se indica tarea (`pipeline` vacio), lo que complica el uso directo con la API de inferencia automatica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-cleanink-f0k3p
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanink-f0k3p-llmgen-50k
- Dataset citado: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0)
