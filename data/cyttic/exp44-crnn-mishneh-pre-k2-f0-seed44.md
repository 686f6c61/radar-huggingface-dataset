# cyttic/exp44-crnn-mishneh-pre-k2-f0-seed44

## Resumen

`cyttic/exp44-crnn-mishneh-pre-k2-f0-seed44` es un modelo de reconocimiento optico de escritura manuscrita (HTR, Handwritten Text Recognition) desarrollado por el usuario `cyttic`, consistente en un lector CRNN con capa de salida CTC. Se trata de la ejecucion `a_f0_pre_s44` (semilla 44, fold 0) del experimento exp44, que evalua el metodo de paginas sin etiquetar sobre un segundo manuscrito: el *Mishneh Torah* de la British Library (Or. 10037), escrito en escritura sefardi del siglo XV.

El modelo parte de un entrenamiento desde cero (pretrain from scratch) sobre 50.000 lineas sinteticas generadas con el conjunto local `mt_glyph_a_f0_50k`. No es un modelo de lenguaje generativo ni un transformer moderno, sino un reconocedor especializado de lineas de texto hebreo manuscrito. Su relevancia radica en que expone un resultado experimental concreto (CER 0.3083 y WER 0.9437 en dos paginas de desarrollo, 152 lineas, decodificacion greedy) dentro de una linea de investigacion sobre adaptacion no supervisada a manuscritos historicos.

El repositorio contiene pesos en formato safetensors (5.329.926 parametros segun los metadatos del Hub) bajo licencia MIT, aunque las imagenes y conjuntos sinteticos de entrenamiento no se publican junto al modelo. Las transcripciones provienen del grupo de hebreo de la HTR Winter School 2025 (CC BY-SA 4.0) y las imagenes del proyecto Ktiv.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con cabecera CTC (reconocimiento de lineas de texto) |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision/texto por lineas, no un LLM de contexto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (datos de entrenamiento y evaluacion en escritura hebrea manuscrita sefardi) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | No disponible |
| Descargas / likes | 0 / 0 |
| Tamano del repo | 0.0 GB |

## Arquitectura y entrenamiento

El modelo es un CRNN: una red convolucional recurrente con una capa final de perdida CTC para alineamiento no segmentado entre imagenes de lineas y secuencias de caracteres. El flujo tipico consiste en una pila de capas convolucionales que extraen caracteristicas visuales de la linea manuscrita, seguida de capas recurrentes que modelan la secuencia y una capa CTC que produce la transcripcion. Los detalles internos (numero de capas convolucionales, tipo de capa recurrente, dimension oculta, resolucion de entrada) no se especifican en la informacion disponible.

El entrenamiento es "from scratch" sobre 50.000 lineas sinteticas del conjunto local `mt_glyph_a_f0_50k`, generadas para simular la escritura del manuscrito objetivo. La ejecucion corresponde a `a_f0_pre_s44`: pretrain desde cero, fold 0, semilla 44. El metodo exp44 se describe como un "unlabelled-pages method", es decir, una estrategia de adaptacion a paginas sin etiquetar; no hay en la model card detalle sobre fine-tuning adicional, aumento de datos, hiperparametros, regimen de optimizacion ni procesos de refuerzo como RLHF (no aplicables a un modelo CTC).

El manuscrito objetivo es el *Mishneh Torah* de la British Library, Or. 10037, datado en el siglo XV y escrito en escritura sefardi. Las transcripciones de referencia proceden del grupo de hebreo de la HTR Winter School 2025.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de linea sobre escritura hebrea sefardi de manuscrito historico medieval.
- Transcripcion end-to-end de imagen de linea a secuencia de caracteres mediante CTC, sin segmentacion previa de palabras o letras.
- Aprendizaje a partir de datos sinteticos (`mt_glyph_a_f0_50k`) en lugar de datos reales etiquetados.
- Adaptacion a paginas sin etiquetar dentro del diseno experimental exp44.
- No dispone de generacion de texto libre, razonamiento, tool calling, agentes ni capacidades multilingues generales.
- No soporta vision general ni audio; la entrada es una imagen de linea manuscrita.
- No hay modo reflexivo (thinking) ni etiquetas think en la model card.

## Casos de uso

- Digitalizacion masiva de manuscritos hebreos historicos: el modelo transcribe lineas de escritura sefardi a partir de imagenes, facilitando la creacion de corpus textuales consultables de colecciones como la del proyecto Ktiv.
- Investigacion en HTR de bajo recurso: sirve como linea base reproducible (ejecucion `a_f0_pre_s44`, fold 0, semilla 44) para comparar estrategias de preentrenamiento sintetico frente a otros enfoques.
- Evaluacion de metodos de adaptacion no supervisada: el modelo forma parte del metodo exp44 de "paginas sin etiquetar", util para experimentar con tecnicas que aprovechan paginas no transcritas.
- Construccion de pipelines de transcripcion asistida: con un CER de 0.3083 sobre el conjunto de desarrollo, la salida puede servir como borrador que un paleografo revisa y corrige, reduciendo el esfuerzo manual inicial.
- Indexacion y busqueda de contenido en colecciones digitales: una vez revisadas las transcripciones, permiten busqueda por terminos sobre fondos manuscritos.
- Benchmarking academico en la HTR Winter School: el modelo encaja en ejercicios comparativos del grupo de hebreo de 2025, donde las transcripciones de referencia estan disponibles bajo CC BY-SA 4.0.
- Experimentos de transferencia entre manuscritos: al haber sido entrenado solo con sinteticos para un manuscrito concreto, permite medir la brecha entre datos sinteticos y reales en escritura historica.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la model card para el conjunto de desarrollo (2 paginas, 152 lineas, decodificacion greedy):

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0.3083 | Desarrollo (2 paginas, 152 lineas, greedy) |
| WER | 0.9437 | Desarrollo (2 paginas, 152 lineas, greedy) |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Por el numero de parametros (5.329.926), el modelo es muy pequeno en terminos de memoria de pesos (decenas de MB en fp32), pero el consumo real depende de la resolucion de las imagenes de linea y del tamano de las activaciones, que no se especifican.
- GPU recomendadas: no disponibles. Cualquier GPU consumer moderna deberia ser suficiente desde el punto de vista de parametros, pero no hay datos publicados de latencia.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de parametros, aunque no se confirma con mediciones en la informacion disponible.
- Opciones de despliegue: no disponibles; el repositorio solo indica pesos en safetensors y no documenta integracion con vLLM, llama.cpp, Ollama, TGI ni frameworks de OCR/HTR concretos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni resultados de benchmarks frente a alternativas.

## Limitaciones y advertencias

- El rendimiento en desarrollo es bajo: CER 0.3083 y WER 0.9437 con decodificacion greedy sobre solo 2 paginas (152 lineas), lo que indica una tasa de error elevada y un conjunto de evaluacion muy pequeno y poco representativo.
- El modelo esta entrenado exclusivamente con 50.000 lineas sinteticas (`mt_glyph_a_f0_50k`) y desde cero; no se documenta fine-tuning sobre datos reales del manuscrito, por lo que la transferencia al dominio real puede ser limitada.
- Fuera de alcance general: es un reconocedor CRNN-CTC de lineas de escritura hebrea sefardi; no es un modelo de lenguaje y no debe esperarse generacion de texto, razonamiento, tool calling ni capacidades multilingues.
- Los idiomas oficialmente soportados figuran como "no disponibles" en los metadatos; el dominio es la escritura hebrea manuscrita del manuscrito objetivo.
- Las imagenes y los conjuntos sinteticos de entrenamiento no se publican en el repositorio, lo que limita la reproducibilidad completa del entrenamiento.
- Las transcripciones de referencia del HTR Winter School 2025 estan bajo CC BY-SA 4.0, con obligaciones de atribucion y compartir igual; conviene revisar dichas condiciones si se redistribuyen derivados.
- Las imagenes de la British Library y la National Library of Israel (proyecto Ktiv) tienen sus propias condiciones de uso, no cubiertas por la licencia MIT del modelo.
- La licencia MIT del repositorio se indica en los metadatos y en la model card, pero dado que el repositorio tiene 0 descargas, 0 likes y tamano 0.0 GB, la disponibilidad efectiva de los artefactos deberia verificarse antes de su uso en produccion.
- Riesgo de alucinacion en el sentido de sustituciones, deleciones e inserciones de caracteres en la transcripcion, evidenciado por el CER y WER reportados; la salida requiere revision humana.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-k2-f0-seed44
- Transcripciones HTR Winter School 2025 (grupo de hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
- Proyecto Ktiv (imagenes de la British Library y la National Library of Israel): no se proporciona URL en la informacion disponible
- Manuscrito *Mishneh Torah*, London, The British Library, Or. 10037: no se proporciona URL directa en la informacion disponible
