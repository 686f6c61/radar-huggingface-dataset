# cyttic/exp44-crnn-mishneh-ft-k2-f0-seed43

## Resumen

`exp44-crnn-mishneh-ft-k2-f0-seed43` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) publicado por el usuario `cyttic` en Hugging Face el 28 de diciembre de 2026. Se trata de un lector CRNN con decodificacion CTC, afinado (*finetune*) a partir del checkpoint `cyttic/exp44-crnn-mishneh-pre-k2-f0-seed43` con semilla 43 y pliegue 0, dentro de una serie experimental denominada `exp44` que explora un metodo de paginas sin etiquetar.

El modelo esta especializado en escritura manuscrita sefardi del siglo XV: concretamente el *Mishneh Torah* conservado en la British Library (Londres, Or. 10037). El entrenamiento se realizo con 154 lineas transcritas procedentes de 2 paginas, lo que lo convierte en un modelo de dominio muy estrecho y de tamano reducido (5.329.926 parametros), pensado como prueba de concepto de una metodologia de anotacion mas que como herramienta general.

Su relevancia actual es metodologica: sirve como evidencia reproducible de un experimento de HTR con datos escasos sobre manuscritos hebreos, y sus pesos estan liberados bajo licencia MIT. Los conjuntos de imagenes de linea y los conjuntos sinteticos empleados en el entrenamiento no se publican junto al modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (entrenado sobre texto hebreo manuscrito) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal convolucional recurrente (CRNN) con salida CTC, el esquema clasico para reconocimiento de lineas de texto manuscrito: las capas convolucionales extraen rasgos de la imagen de la linea, las capas recurrentes modelan la secuencia y la cabeza CTC alinea la salida con la transcripcion sin necesidad de segmentacion a nivel de caracter. El modelo parte de `cyttic/exp44-crnn-mishneh-pre-k2-f0-seed43` y se afina con la semilla 43 en el pliegue 0.

Los datos de entrenamiento consisten en 154 lineas transcritas de 2 paginas del manuscrito *Mishneh Torah* (British Library, Or. 10037, siglo XV, escritura sefardi). Las transcripciones provienen de la HTR Winter School 2025, grupo de hebreo (dirigido por Bianca Plattner) y se distribuyen bajo CC BY-SA 4.0; las imagenes proceden del proyecto Ktiv (British Library / National Library of Israel). La model card menciona conjuntos sinteticos de imagenes que no se publican. El metodo subyacente es el de "paginas sin etiquetar" del experimento `exp44`, aplicado aqui a un segundo manuscrito de prueba; no se documenta en la informacion disponible si hubo otras fases de entrenamiento, regularizacion especifica o augmentacion.

## Capacidades

- Reconocimiento de lineas de texto manuscrito en escritura sefardi del siglo XV sobre imagenes de linea.
- Transcripcion de caracteres y palabras mediante decodificacion CTC (*greedy* en la evaluacion reportada).
- Afinamiento especifico al manuscrito Or. 10037, con pliegue 0 y semilla 43 documentados.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue; el dominio es un unico manuscrito en hebreo.
- No se documentan capacidades de vision generales, audio ni modo de razonamiento explicito.

## Casos de uso

- Experimentos de HTR con datos escasos: sirve como linea base reproducible para validar el metodo de paginas sin etiquetar (`exp44`) en un segundo manuscrito y comparar la semilla 43 con otras semillas y pliegues de la serie.
- Investigacion en historia de la transmision textual: permite transcribir lineas del *Mishneh Torah* de Or. 10037 para alimentar corpus de estudio filologico, con la advertencia de que el CER/WER reportado requiere revision humana.
- Benchmarking interno de pipelines de HTR: puede usarse como modelo de referencia para medir la degradacion o mejora al cambiar el preentrenamiento, la cuantizacion o la decodificacion.
- Digitalizacion de colecciones con escritura sefardi: aplicable a paginas del mismo manuscrito o de copias muy proximas, siempre que se valide antes el error de caracter.
- Generacion de transcripciones iniciales para etiquetado asistido: el modelo produce un borrador que un experto corrige, acelerando la creacion de nuevos conjuntos de entrenamiento.
- Reproduccion academica: combinado con las transcripciones publicadas de la HTR Winter School 2025, permite reproducir el experimento y auditar la metodologia.
- Validacion de tecnicas de confusion de caracteres en hebreo: al existir CER y WER separados, es util para estudiar que parte del error se debe a confusiones entre letras y cual a sustituciones de palabras.

## Benchmarks y rendimiento

Resultados reportados en la model card para las paginas de desarrollo (2 paginas, 152 lineas, decodificacion *greedy*):

| Metrica | Valor |
|---|---|
| CER (paginas de desarrollo, 2 paginas, 152 lineas, greedy) | 0.0399 |
| WER (paginas de desarrollo, 2 paginas, 152 lineas, greedy) | 0.1775 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que las metricas de la model card son especificas de tarea y no comparables con benchmarks de modelos de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: con 5.329.926 parametros, los pesos en flotante de 32 bits ocupan aproximadamente 21 MB, y en 16 bits aproximadamente 11 MB; las activaciones dependen del tamano de la imagen de linea y de la longitud de la secuencia, pero el consumo global es del orden decientos de megabytes, holgadamente por debajo de 1 GB.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano del modelo, cualquier GPU con al menos 1 GB de VRAM es suficiente, desde una consumer de gama baja hasta A100 o H100.
- Cabe en cualquier GPU de consumo actual y tambien en CPU, dado el reducido numero de parametros.
- Opciones de despliegue: no se documenta un runtime concreto en la model card; los pesos estan en safetensors y el modelo es un CRNN con salida CTC, por lo que no encaja en marcos de despliegue de LLM (vLLM, TGI) sino en frameworks de vision como PyTorch. No hay informacion sobre conversiones a GGUF ni inclusion en Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No hay datos suficientes en la informacion disponible para una comparativa cuantitativa con otros modelos de HTR. La unica referencia dentro de la propia serie es el checkpoint del que parte el afinamiento, `cyttic/exp44-crnn-mishneh-pre-k2-f0-seed43`, del que este modelo deriva, pero no se ofrece una tabla comparativa de metricas entre ambos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `exp44-crnn-mishneh-ft-k2-f0-seed43` | 5.329.926 | no disponible | CER 0.0399 / WER 0.1775 (dev, greedy) | MIT | Hugging Face |
| `exp44-crnn-mishneh-pre-k2-f0-seed43` | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos HTR de manuscritos hebreos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio extremadamente estrecho: entrenado con 154 lineas de 2 paginas de un unico manuscrito (Or. 10037); su uso en otros manuscritos o escribas no esta validado.
- Conjunto de desarrollo muy pequeno (2 paginas, 152 lineas), lo que reduce la fiabilidad estadistica de las metricas CER/WER reportadas.
- Riesgo de sobreajuste a las paginas de entrenamiento y de que las metricas no se generalicen a paginas no vistas del mismo codice.
- Las imagenes de linea y los conjuntos sinteticos empleados no se publican, lo que limita la reproducibilidad completa.
- No se documentan sesgos detectados en la informacion disponible, aunque al ser un modelo de transcripcion de un corpus historico hereda las particularidades paleograficas y ortograficas de ese manuscrito.
- La licencia MIT permite uso comercial de los pesos, pero las transcripciones subyacentes de la HTR Winter School 2025 estan bajo CC BY-SA 4.0, con las obligaciones de atribucion y compartir igual que ello implica; las imagenes pertenecen a la British Library y a la National Library of Israel (proyecto Ktiv), con sus propias condiciones de uso no documentadas en la ficha.
- No se documenta cuantizacion, soporte multilingue ni pipeline de inferencia; antes de produccion hay que verificar el preprocesado de imagen y la estrategia de decodificacion CTC.
- El valor WER (0.1775) es sensiblemente superior al CER (0.0399), lo que indica que una parte relevante de los errores afecta a palabras completas y requiere revision humana en aplicaciones filologicas.

## Enlaces

- Modelo en Hugging Face: <https://huggingface.co/cyttic/exp44-crnn-mishneh-ft-k2-f0-seed43>
- Checkpoint de partida: <https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-k2-f0-seed43>
- Transcripciones HTR Winter School 2025 (grupo de hebreo): <https://github.com/HTR-School-Vienna/2025-hebrew>
- Manuscrito de origen: *Mishneh Torah*, London, The British Library, Or. 10037 (proyecto Ktiv, British Library / National Library of Israel)
