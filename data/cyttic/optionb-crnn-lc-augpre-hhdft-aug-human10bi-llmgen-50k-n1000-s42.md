# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n1000-s42

## Resumen

`optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n1000-s42` es un modelo de reconocimiento de escritura manuscrita (HTR, *handwritten text recognition*) publicado por el usuario cyttic en Hugging Face. Se trata de un modelo de lectura de lineas basado en una red CRNN con capas convolucionales y una BiLSTM de tres capas, con decodificacion CTC, que sigue el estilo de implementacion de PyLaia. El modelo está entrenado sobre el particionado Option-B del dataset HHD (`cyttic/hhd-optionb-split`) y deriva del modelo preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`.

Su relevancia es metodologica: forma parte de una curva de aprendizaje (learning curve) experimental con 1000 lineas de entrenamiento procedentes de 74 escritores, con subconjuntos anidados (SUBSET_SEED 42) y sin fase 2 de ajuste. El mejor epoch fue el 64, evaluado sobre el 20% fijo de escritores de desarrollo. En el conjunto de test (955 lineas, decodificacion greedy, entrada con contraste estirado) alcanza un CER de 0,0838 y un WER de 0,3617. Tiene 5.329.926 parametros segun los metadatos del Hub y el repositorio ocupa 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN: 5 bloques convolucionales + BiLSTM de 3 capas (estilo PyLaia) con cabeza CTC |
| Parametros totales | 5.329.926 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de lineas, no LM generativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors (archivo `model.safetensors`) |

## Arquitectura y entrenamiento

El modelo es una CRNN (recurrent convolutional neural network) de reconocimiento de lineas formada por 5 bloques convolucionales seguidos de una BiLSTM de 3 capas y una cabeza de salida CTC, con decodificacion greedy en inferencia. El flujo es el habitual en este tipo de modelos: la imagen de la linea se procesa a nivel de mapa de caracteristicas por la pila convolucional, la secuencia resultante se modela con la BiLSTM en ambos sentidos y CTC evita la necesidad de alineamiento caractere a caractere durante el entrenamiento.

El entrenamiento parte del checkpoint preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y se ejecuta sobre el split HHD Option-B con la configuracion `lc_wgsaug_n1000_s42` (semilla 42). Se usan 1000 lineas de entrenamiento de 74 escritores (subconjuntos anidados de escritores, con SUBSET_SEED 42); el mejor epoch es el 64 sobre el 20% fijo de escritores de desarrollo y no se aplica fase 2. El entrenamiento incluye aumento de datos activado (`exp42_pinkas/pinkas_augment.py`). El repositorio incluye ademas `results.json`, `test_predictions.tsv` y los logs de entrenamiento.

## Capacidades

- Reconocimiento de texto manuscrito linea a linea sobre imagenes; salida mediante decodificacion CTC greedy.
- No es un modelo generativo ni de lenguaje: no realiza generacion de texto libre, razonamiento ni traduccion.
- No soporta tool calling ni function calling, ni uso como agente.
- Capacidades multilingues: no disponible; no se documentan idiomas soportados.
- Sin soporte documentado de vision general (no es un VLM): la vision se limita a la lectura de lineas de texto.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Digitalizacion de archivos manuscritos historicos: el modelo transcribe lineas de texto a nivel de caracter aplicando decodificacion CTC greedy, adecuado para pipelines de OCR/HTR por linea siempre que la imagen se preprocese con el mismo contraste y escalado usados en test.
- Evaluacion comparativa de modelos HTR con pocos datos: al estar entrenado con 1000 lineas de 74 escritores, sirve como punto de referencia para medir el efecto del tamano del conjunto de entrenamiento en modelos CRNN.
- Reproduccion de experimentos academicos: el repositorio incluye `results.json`, predicciones de test y logs, lo que facilita replicar CER/WER y el punto de corte (epoch 64) en un split HHD Option-B.
- Extraccion de lineas en colecciones con escritores dispares: el entrenamiento con subconjuntos anidados de escritores permite estudiar generalizacion a escritores no vistos, util en tareas de transcripcion con variabilidad de caligrafia.
- Componente base para ajuste fino en un dominio concreto: al partir de un checkpoint preentrenado, puede adaptarse a nuevas colecciones de manuscritos añadiendo lineas etiquetadas.
- Filtrado de calidad en datasets: la generacion de `test_predictions.tsv` permite inspeccionar aciertos y errores por linea y usarlos como senal de calidad de las transcripciones etiquetadas.

## Benchmarks y rendimiento

| Metrica | Valor | Detalles |
|---|---|---|
| CER | 0,0838 | Test: 955 lineas, decodificacion greedy, entrada con contraste estirado |
| WER | 0,3617 | Test: 955 lineas, decodificacion greedy, entrada con contraste estirado |

No se han publicado resultados de benchmarks comparativos frente a otros modelos en la informacion disponible. Los unicos datos de rendimiento son los CER/WER anteriores sobre el split HHD Option-B y el mejor epoch (64) en el conjunto de desarrollo.

## Requisitos de hardware

- VRAM estimada para inferencia: no publicada; con 5.329.926 parametros, el peso en fp32 ocupa aproximadamente 21 MB y en fp16 unos 11 MB, por lo que el requisito dominante es la memoria de las activaciones de las 5 capas convolucionales y la BiLSTM, no los pesos.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 4090, RTX 3090 o inferiores) es sobrada en memoria para pesos, aunque no hay mediciones publicadas.
- Cabe en GPU consumer: sí por tamano de parametros; sin mediciones de latencia publicadas.
- Opciones de despliegue: no disponible explicitamente; el modelo usa safetensors con arquitectura CRNN estilo PyLaia, por lo que requiere un runtime compatible con esa arquitectura (no se ha publicado variante GGUF ni soporte documentado para llama.cpp, vLLM, Ollama o TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|
| `cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n1000-s42` | 5.329.926 | No aplica (HTR por linea) | CC-BY-NC-SA-4.0 | Hugging Face | CER 0,0838; WER 0,3617 en test (955 lineas) |
| `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` (checkpoint preentrenado) | No disponible | No aplica | No disponible | Hugging Face | No disponible |
| Otros modelos HTR comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada, por lo que la comparativa queda limitada al modelo preentrenado del que deriva.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial sin autorizacion; obligacion de compartir igual (share-alike) para obras derivadas y de atribucion.
- Modelo especializado exclusivamente en lectura de lineas de texto manuscrito; no debe usarse como modelo de lenguaje general ni para generacion de texto.
- Riesgo de alucinacion en sentido generativo no aplica, pero si el riesgo de transcripciones erroneas por confusion de caracteres (CER 0,0838 y WER 0,3617 implican errores frecuentes por palabra).
- La evaluacion se realizo con decodificacion greedy y entrada con contraste estirado; cambios en el preprocesado pueden degradar el rendimiento.
- Entrenado con solo 1000 lineas de 74 escritores: capacidad limitada de generalizacion fuera del dominio HHD Option-B.
- Idiomas soportados no documentados; no se garantiza cobertura de caracteres fuera del conjunto de entrenamiento.
- Sin pipeline declarado en el Hub ni documentacion de despliegue; requiere integracion manual con un runtime compatible con la arquitectura CRNN/PyLaia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n1000-s42
- Split utilizado: `cyttic/hhd-optionb-split` (https://huggingface.co/datasets/cyttic/hhd-optionb-split)
- Checkpoint preentrenado: `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` (https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k)
- Paper o blog del modelo: no disponible
- Repositorio de codigo: no disponible
- Demo: no disponible
