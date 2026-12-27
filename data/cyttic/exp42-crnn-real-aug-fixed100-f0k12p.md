# cyttic/exp42-crnn-real-aug-fixed100-f0k12p

## Resumen

exp42-crnn-real-aug-fixed100-f0k12p es un checkpoint experimental (run `crnn_f0k12p_real_aug_fixed100_s42`, piloto "exp42") publicado por el usuario cyttic en Hugging Face. Se trata de un lector OCR basado en una red neuronal convolucional recurrente (CRNN) con cabeza CTC, entrenado de cero sobre 428 lineas reales del Pinkas Dataset, un corpus de manuscritos hebreos historicos. La arquitectura CRNN + CTC es la habitual para reconocimiento de texto en imagen cuando no se dispone de un modelo de lenguaje externo ni de grandes volumenes de datos anotados a nivel de caracter.

El modelo integra aumento de datos en tiempo de entrenamiento (rotacion con pliegue A1) y sigue un calendario fijo de 100 epocas sin seleccion de checkpoint por conjunto de desarrollo. Sobre las paginas de desarrollo (3 paginas, 108 lineas, contraste estirado y decodificacion voraz) alcanza un CER de 0,1353 y un WER de 0,4359. Su relevancia es acotada: no es un modelo generalista, sino un artefacto de investigacion para reconocimiento de escritura manuscrita hebrea en un dominio muy restringido, con 5,33 millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con cabeza CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada por imagen de linea) |
| Tipos de cuantizacion | no disponibles |
| Idiomas soportados | no disponibles (entrenado sobre manuscritos en hebreo del Pinkas Dataset) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un lector CRNN con decodificacion CTC, la formulacion clasica de Shi, Bai y Yao para reconocimiento de texto en escena: una torre convolucional extrae mapas de caracteristicas de la imagen de la linea, una capa recurrente modela la secuencia y una cabeza lineal proyecta cada paso de tiempo sobre el vocabulario de salida, que se alinea con la transcripcion mediante la perdida CTC. Se distinguen dos etapas de inferencia relevantes para reproducir las metricas: decodificacion voraz (greedy) sobre las probabilidades por fotograma, y preprocesado de las imagenes de desarrollo con estiramiento de contraste.

El entrenamiento se realizo "from scratch" (sin inicializacion desde otro checkpoint) con semilla 42 y un presupuesto de 100 epocas con calendario fijo, sin seleccion de modelo por conjunto de desarrollo. Los datos son 428 lineas reales del Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0), repartidas en 12 paginas adaptadas. El aumento de datos en tiempo de entrenamiento esta activado (`exp42_pinkas/pinkas_augment.py`) e incluye rotacion con pliegue A1. Las paginas reservadas para evaluacion son pinkas:Page 127_1, 122_2, 113_2, 121_1, 114_2 y 116_1. No hay informacion sobre RLHF, DPO ni datos sinteticos.

## Capacidades

- Reconocimiento optico de escritura manuscrita (OCR de lineas) sobre documentos historicos en hebreo del domino Pinkas.
- Transcripcion de imagen de linea a secuencia de caracteres mediante decodificacion CTC (voraz).
- Robustez parcial a rotaciones gracias al aumento de datos con pliegue A1, aunque el rango de rotacion no se documenta.
- No consta soporte de tool calling, function calling ni uso como agente.
- No consta modo de razonamiento (thinking) ni capacidades de audio.
- No se declaran capacidades multilingues: el vocabulario y el corpus de entrenamiento corresponden a hebreo manuscrito del Pinkas Dataset.

## Casos de uso

- Digitalizacion de registros historicos hebreos (Pinkas): el modelo transcribe lineas escaneadas de un registro comunal y produce candidatos de texto que un archivo puede revisar manualmente. Es adecuado porque se entreno especificamente sobre ese corpus, aunque con un CER de 0,1353 exige supervision humana.
- Piloto de investigacion en OCR manuscrito: sirve como linea base reproducible (semilla, 100 epocas, aumento de datos documentado) contra la que medir variantes de arquitectura CRNN o cambios de aumento.
- Construccion de corpus para entrenamiento posterior: las transcripciones generadas pueden filtrarse por confianza CTC y alimentar tecnicas de pseudoetiquetado en un pipeline de reconocimiento.
- Evaluacion de robustez a rotacion: al haberse entrenado con pliegue rotacional A1, puede utilizarse en estudios controlados sobre cuanto degrada el CER la rotacion no vista.
- Indexacion y busqueda parcial de paginas no anotadas: dado el WER de 0,4359, es mas realista para recuperacion por palabras clave con tolerancia a errores que para transcripcion exacta.
- Generacion de borradores para transcripcion asistida en herramientas de archivo: el modelo se ejecutaria por linea y un revisor corregiria sobre la salida greedy; con 5,3 millones de parametros encaja en un flujo ligero.
- Validacion de datos de aumento: el checkpoint permite comparar el efecto de la configuracion `real_aug_fixed100` frente a runs sin aumento sobre el mismo conjunto de paginas reservadas.

## Benchmarks y rendimiento

Datos de evaluacion publicados en la model card (3 paginas de desarrollo, 108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Resultado |
|---|---|
| CER (dev) | 0,1353 |
| WER (dev) | 0,4359 |
| Lineas de evaluacion | 108 (3 paginas) |
| Lineas de entrenamiento | 428 (12 paginas) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. No se proporcionan resultados de comparacion con otros checkpoints exp42.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 5,33 millones de parametros el peso en fp32 ocupa aproximadamente 21 MB, de modo que la memoria necesaria la determina casi por completo el tamano del lote de imagenes de linea, no el modelo.
- GPU: cualquier GPU con soporte de PyTorch es suficiente dado el tamano (desde una GPU integrada a una RTX 4090, A100 o H100); no se documentan requisitos minimos.
- Cabe en GPU de consumo: si, por el orden de magnitud de parametros, aunque no hay mediciones publicadas.
- Opciones de despliegue: solo se confirma `safetensors` como formato de pesos; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (habitualmente no aplicables a CRNN).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible. Los modelos de referencia de la familia CRNN/CTC para OCR de texto en escena (por ejemplo CRNN original de Shi et al.) no aparecen referenciados en la model card, y no hay datos de rendimiento de otros checkpoints exp42 para comparar.

| Modelo | Parametros | Contexto | CER dev | Licencia |
|---|---|---|---|---|
| exp42-crnn-real-aug-fixed100-f0k12p | 5.329.926 | no disponible | 0,1353 | MIT |
| Alternativas CRNN/CTC | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio extremadamente estrecho: entrenado con 428 lineas de un unico corpus (Pinkas, hebreo manuscrito). No hay evidencia de generalizacion a otras lenguas, estilos de escritura o documentos impresos.
- Resultados sobre solo 3 paginas y 108 lineas: la varianza de la estimacion de CER y WER es alta y no se reporta intervalo de confianza.
- WER de 0,4359: cerca de la mitad de las palabras se transcriben mal en decodificacion greedy, lo que inhibe su uso sin revision humana.
- Las metricas se obtuvieron con preprocesado especifico (contraste estirado) y decodificacion voraz; sin ese preprocesado el rendimiento puede ser inferior y no se documenta la degradacion.
- Calendario fijo de 100 epocas sin seleccion por conjunto de desarrollo: no hay garantia de que sea el punto optimo de convergencia.
- Riesgo de alucinacion en CTC: no aplica en el sentido de modelos generativos, pero la decodificacion voraz puede insertar o borrar caracteres en zonas de baja confianza.
- Licencia MIT en los pesos, pero los datos de entrenamiento provienen del Pinkas Dataset bajo CC-BY-4.0 (Zenodo 2019); para uso comercial conviene verificar las condiciones de atribucion de los datos de origen.
- Metadatos incompletos en el Hub: no se declaran idiomas, pipeline, tipo de cuantizacion ni informacion de despliegue, lo que dificulta su integracion automatica.
- Run con 0 descargas y 0 likes en la fecha de consulta: sin validacion de la comunidad ni historial de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-fixed100-f0k12p
- Dataset citado (Rabaev, Kurar Barakat, El-Sana, The Pinkas Dataset, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la informacion disponible; buscar "The Pinkas Dataset Zenodo 2019".
- Repositorio de codigo del pipeline exp42 (`exp42_pinkas/pinkas_augment.py`): no disponible como URL en la informacion proporcionada.
- Paper de referencia de arquitectura CRNN/CTC (Shi, Bai, Yao): no se cita enlace en la informacion disponible.
