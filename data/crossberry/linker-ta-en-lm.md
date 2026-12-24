# Crossberry/linker-ta-en-lm

## Resumen

`linker-ta-en-lm` es un modelo de lenguaje base bilingue (tamil e ingles) de nivel de punto de codigo, desarrollado por Crossberry para la libreria de redes neuronales en CPU Linker. Con 805.561 parametros, es un artefacto de investigacion y demostracion cuyo objetivo es validar el entrenamiento extremo a extremo en Mozhi (.mz), un lenguaje propio que se ejecuta sobre el motor nativo MZX con backend AVX2, sin Python en las rutas de entrenamiento ni de muestreo.

El modelo resuelve la tarea de prediccion del siguiente punto de codigo sobre un vocabulario de 185 clases (bloque tamil, ASCII imprimible y puntuacion), con una ventana de contexto de 16 puntos de codigo. Su relevancia radica en que demuestra un flujo completo de entrenamiento determinista (codificacion one-hot, pasadas hacia delante y hacia atras, actualizaciones SGD, checkpoints y muestreo) escrito integramente en Mozhi, reproducible bit a bit y empaquetado en el formato LINKM v1.

Se trata de un modelo de escala muy reducida, limitado por capacidad y no por datos (menos de 0,1 epocas medias sobre 12,7 millones de tokens de entrenamiento), por lo que su utilidad practica se restringe a la investigacion sobre la libreria Linker y a la experimentacion con modelos de caracteres bilingues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de siguiente punto de codigo: one-hot(contexto) -> lineal(2960->256) -> tanh -> lineal(256->185) -> softmax |
| Parametros totales | 805.561 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16 puntos de codigo |
| Tipos de cuantizacion | No disponible (tensores F32 en el paquete LINKM v1) |
| Idiomas soportados | Tamil (ta) e ingles (en), a nivel de punto de codigo |
| Licencia | Apache-2.0 (pesos); corpus con licencias propias (CC-BY-SA 3.0 para Wikipedia tamil, dominio publico para ingles) |
| Formato de pesos | Paquete LINKM v1 (manifest.lm, architecture.lm, tensores .lmt, vocab.txt, sha256.lm); tensores MZT (.mzt) para uso directo en Mozhi |

## Arquitectura y entrenamiento

La arquitectura es un perceptron multicapa de dos capas sobre una representacion one-hot del contexto de 16 puntos de codigo, lo que produce una entrada de 2.960 dimensiones (16 x 185). La capa oculta tiene anchura 256 con activacion tanh y la capa de salida proyecta a 185 logits que se normalizan con softmax para obtener la distribucion del siguiente punto de codigo. La perdida es entropia cruzada contra el siguiente punto de codigo. El motor de ejecucion es Linker 0.4.0 (nucleo nativo en C via MZX, backend AVX2) y el entrenamiento se orquesta con la CLI de Mozhi 3.16.0 mediante los scripts `train_stage1.mz`, `train_stage2.mz` y `train_stage3.mz`.

Los datos de entrenamiento suman 13,0 millones de caracteres mezclados y barajados con semilla 20261214, con un 61,5% de tamil: 8,0 millones de caracteres de Wikipedia tamil (`20231101.ta`, CC-BY-SA 3.0, con numeros de cita y scripts no tamil eliminados en el preprocesado) y 5,0 millones de caracteres de clasicos de Project Gutenberg (Pride and Prejudice, The Adventures of Sherlock Holmes, Alice in Wonderland, Dracula, War and Peace, Frankenstein) mas tinyshakespeare, todos de dominio publico. El conjunto se divide en 12.744.352 tokens de entrenamiento y 4.352 tokens de validacion (256 ventanas fijas de 17 puntos de codigo).

El entrenamiento emplea SGD en un unico bucle escrito en .mz, con tamano de lote 64, tasa de aprendizaje con decaimiento escalonado y semilla fija 20261214. La programacion completa consta de tres etapas de 4.000 pasos cada una (12.000 pasos en total), con tasas de 0,30, 0,18 y 0,09. El proceso es completamente determinista (desplazamientos de lote generados por un LCG con semilla fija), de modo que volver a ejecutar los scripts reproduce exactamente las metricas. El modelo vio cada token de entrenamiento menos de 0,1 epocas de media, lo que indica que esta limitado por capacidad y no por volumen de datos.

## Capacidades

- Generacion de texto a nivel de punto de codigo en tamil e ingles, con condicionamiento de idioma a traves del propio prompt (prompt en tamil produce salida en tamil; prompt en ingles produce salida en ingles).
- Modelado de estructura silabica y patrones de aglutinacion plausibles en tamil, y de formas de palabra parciales en ingles.
- Prediccion del siguiente punto de codigo sobre un vocabulario de 185 clases con una precision del 39,1%.
- Muestreo autoregresivo con temperatura (los ejemplos de la model card se generaron con temperatura 0,8 y 220 puntos de codigo mediante `generate.mz`).
- Carga y ejecucion sin Python: inferencia en Mozhi (.mz) sobre el motor nativo MZX, y lectura del paquete LINKM v1 desde Python mediante `linker.read_linkm`.
- No dispone de tool calling, function calling, soporte de agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Investigacion sobre la libreria Linker: sirve como referencia reproducible para validar el motor MZX, el formato LINKM v1 y el flujo de entrenamiento en Mozhi, ya que las metricas se reproducen bit a bit con la semilla fija.
- Docencia y demostracion de modelos de caracteres: permite ilustrar de forma compacta (805k parametros, contexto de 16 puntos de codigo) conceptos como codificacion one-hot, entropia cruzada y sobreajuste frente a modelos de subpalabras.
- Pruebas de integracion del paquete LINKM v1: util para verificar la carga de manifiestos, grafos de operadores, tensores .lmt y comprobaciones de integridad SHA-256 en pipelines de herramientas propias.
- Benchmarking de motores en CPU: al ser un MLP pequeno con backend AVX2, resulta adecuado para medir latencia y rendimiento de operaciones lineales y tanh en el motor nativo sin interferencia de Python.
- Experimentacion bilingue a nivel de caracter: permite estudiar como un modelo de codificacion por punto de codigo aprende a cambiar de idioma segun el prompt en un corpus mezclado tamil-ingles.
- Prototipado de scripts de entrenamiento deterministas: los scripts `train_stage1.mz`, `train_stage2.mz` y `train_stage3.mz` sirven de plantilla para experimentos con semillas fijas y programaciones de tasa de aprendizaje escalonadas.
- Generacion de muestras de caracteres para analisis linguistico cualitativo: la salida permite inspeccionar patrones de silabas tamil y formas de palabra inglesas, aunque sin coherencia semantica.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Entropia cruzada de validacion (linea base uniforme) | 5,2204 nats/punto de codigo |
| Entropia cruzada de validacion, etapa 1 (4.000 pasos, LR 0,30) | 2,1908 nats/punto de codigo |
| Entropia cruzada de validacion, etapa 2 (4.000 pasos, LR 0,18) | 2,1135 nats/punto de codigo |
| Entropia cruzada de validacion, etapa 3 (4.000 pasos, LR 0,09) | 2,0742 nats/punto de codigo |
| Precision de siguiente punto de codigo, etapa 1 | 36,7% |
| Precision de siguiente punto de codigo, etapa 2 | 38,7% |
| Precision de siguiente punto de codigo, etapa 3 | 39,1% |
| Precision de la linea base uniforme | 0,54% (1/185) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo se ejecuta en CPU sobre el motor nativo MZX con backend AVX2 y los tensores son F32 (805.561 parametros, aproximadamente 3,2 MB en F32), por lo que cabe holgadamente en memoria principal de cualquier equipo.
- GPU recomendadas: no aplica; el motor de ejecucion es CPU con AVX2.
- Cabe en GPU de consumo: no disponible; el modelo esta disenado para CPU y no se documenta soporte de GPU.
- Opciones de despliegue: Linker 0.4.0 con motor MZX (AVX2), inferencia en Mozhi (.mz) sin Python, y lectura del paquete LINKM v1 desde Python mediante `linker.read_linkm`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `linker-ta-en-lm` | 805.561 | 16 puntos de codigo | MLP de siguiente punto de codigo, bilingue ta+en, entrenado en Mozhi | Apache-2.0 (pesos) | Paquete LINKM v1 en Hugging Face |
| `linker-tiny-lm` (mencionado por el autor) | Aproximadamente 183.000 (4,4x menor) | No disponible | MLP de un solo idioma, entrenado en Mozhi | No disponible | No disponible |
| Modelos de caracteres de referencia (p. ej. char-RNN o MLP de caracteres) | No disponible | No disponible | Modelado a nivel de caracter | Variable | Variable |

No se dispone de datos comparativos de rendimiento frente a alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es apto para generacion de texto en produccion, preguntas y respuestas factuales, traduccion ni usos criticos para la seguridad: carece de fundamento factual y puede producir texto fluido en apariencia pero sin significado en ambos idiomas.
- La coherencia semantica es nula: las muestras del autor muestran formas de palabra inglesas parcialmente formadas y estructura silabica tamil plausible, pero sin contenido semantico.
- La ventana de contexto de 16 puntos de codigo limita severamente cualquier tarea que requiera dependencias de largo alcance.
- El modelo esta limitado por capacidad (805k parametros) y no por datos; el entrenamiento vio menos de 0,1 epocas medias del corpus.
- El condicionamiento de idioma depende exclusivamente del prompt, sin token especial de idioma documentado.
- Riesgo de sesgos: el corpus combina Wikipedia tamil (CC-BY-SA 3.0, con atribucion obligatoria a los contribuyentes de Wikipedia tamil y a la Wikimedia Foundation) y clasicos ingleses de dominio publico, lo que introduce un sesgo tematico y de registro hacia enciclopedia y literatura.
- Restricciones de licencia: los pesos son Apache-2.0, pero el corpus tamil tiene licencia CC-BY-SA 3.0, cuyas obligaciones de atribucion y comparticion deben tenerse en cuenta en cualquier redistribucion del modelo o de derivados.
- No se documenta soporte de cuantizacion, GPU ni ecosistema de inferencia estandar (vLLM, llama.cpp, Ollama, TGI), lo que restringe su integracion a herramientas propias basadas en Linker y Mozhi.
- El modelo no incluye tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Crossberry/linker-ta-en-lm
- Repositorio de la libreria Linker: https://github.com/mozhi-cb/Linker
- Dataset de Wikipedia tamil: https://huggingface.co/datasets/wikimedia/wikipedia
- Scripts de entrenamiento y muestreo: directorio `examples/bilingual-lm/` del repositorio de Linker
