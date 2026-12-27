# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-fixed70-s42

## Resumen

`optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-fixed70-s42` es un modelo de reconocimiento de escritura manuscrita (HTR) basado en CRNN con decodificación CTC, entrenado por el autor `cyttic`. Se trata de un *line reader* que transcribe líneas completas de texto manuscrito a caracteres, con una arquitectura de 5 bloques convolucionales seguidos de una BiLSTM de 3 capas al estilo PyLaia. El modelo tiene 5.329.926 parámetros totales y se distribuye en formato `safetensors` bajo licencia MIT.

El modelo corresponde a un punto concreto de una curva de aprendizaje: se ha entrenado con solo 100 líneas de entrenamiento procedentes de 11 escritores del split `cyttic/hhd-optionb-split`, partiendo del modelo preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`. Es relevante en el contexto de investigación sobre aprendizaje con pocos datos (few-shot / low-resource) en HTR: permite medir cuánto texto manuscrito se necesita para alcanzar un rendimiento dado con una arquitectura CRNN+CTC clásica.

Los resultados reportados en el split de test (955 líneas, decodificación greedy, entrada con contraste estirado) son CER 0,1192 y WER 0,4946. No se ha publicado información sobre idiomas soportados ni sobre el pipeline de la tarea en los metadatos del Hub.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un *line reader* CRNN con decodificación CTC: una red convolucional de 5 bloques extrae características de la línea de imagen y una BiLSTM de 3 capas modela la secuencia, siguiendo el esquema habitual de PyLaia. La salida se decodifica con greedy decoding sobre las probabilidades CTC.

El entrenamiento se realizó sobre el split HHD Option-B (`cyttic/hhd-optionb-split`), en el run `lc_wgsaug_n100_fixed70_s42` con semilla 42. El conjunto de entrenamiento consta de 100 líneas de 11 escritores (subconjuntos anidados de escritores, SUBSET_SEED 42), con un esquema fijo de 70 épocas y usando el modelo final. Los escritores de desarrollo no se utilizaron. Se partió del modelo preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`. La aumentación de datos estuvo activa durante el entrenamiento (`exp42_pinkas/pinkas_augment.py`). No se especifica el número de tokens de entrenamiento ni si hubo RLHF/DPO (no aplica en este tipo de modelo).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (transcripción imagen a secuencia de caracteres).
- Decodificación CTC con estrategia greedy.
- Ejecución de inferencia sobre entradas de imagen con preprocesado de contraste estirado.
- Diseñado para experimentación de curvas de aprendizaje en condiciones de pocos datos (100 líneas, 11 escritores).
- No se ha documentado soporte de tool calling, agentes, visión general, audio ni razonamiento multi-paso.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en curvas de aprendizaje HTR: usar este punto de la curva (100 líneas, 11 escritores) como referencia para comparar cuántos datos de entrenamiento hacen falta para alcanzar CER/WER objetivo en el mismo split.
- Evaluación de arquitecturas CRNN+CTC con pocos datos: servir como línea base reproducible (semilla 42, esquema de 70 épocas) frente a modelos transformer o preentrenados en el mismo benchmark HHD Option-B.
- Validación de aumentación de datos: comparar el efecto de la aumentación activa (`pinkas_augment.py`) frente a experimentos sin aumentación en el mismo punto de la curva.
- Herramienta de transcripción de líneas manuscritas en entornos acotados: para colecciones cuya caligrafía se parezca a los 11 escritores del entrenamiento, el modelo ofrece una transcripción básica con CER 0,1192 en test.
- Estudio de robustez a preprocesado: evaluar el impacto del estiramiento de contraste en la entrada sobre la calidad de transcripción.
- Reproducción de experimentos: el repositorio incluye `results.json`, `test_predictions.tsv` y logs de entrenamiento para verificar los resultados publicados.

## Benchmarks y rendimiento

Resultados reportados por el autor en el split de test (955 líneas, decodificación greedy, entrada con contraste estirado):

| Métrica | Valor |
|---|---|
| CER | 0,1192 |
| WER | 0,4946 |

No se han publicado resultados de benchmarks en la información disponible más allá de estos dos valores, ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra oficial; con 5,33 millones de parámetros, el modelo ocupa unos 21 MB en FP32 en pesos, por lo que la memoria dominante será la de las activaciones de imagen y la secuencia BiLSTM.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna (por ejemplo RTX 3060 o superior) debería poder ejecutarlo.
- Cabe en GPU consumer: sí, por tamaño de parámetros, aunque no hay cifras de memoria medidas.
- Opciones de despliegue: no disponible (el repo solo contiene `safetensors`, `results.json`, `test_predictions.tsv` y logs; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (cyttic, CRNN CTC, 100 líneas) | 5.329.926 | no disponible | MIT | Hugging Face |
| cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k (preentrenado base) | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos PyLaia/CRNN CTC | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Entrenado con solo 100 líneas de 11 escritores: fuerte riesgo de sobreajuste a esas caligrafías y baja generalización a escritores nuevos.
- WER 0,4946 en test indica un rendimiento bajo a nivel de palabra pese al CER 0,1192; no es adecuado para transcripción automática de producción sin revisión humana.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero la decodificación CTC puede producir inserciones, omisiones y sustituciones de caracteres.
- Idiomas soportados: no disponible; no se documenta el alfabeto ni el idioma del corpus HHD.
- Contexto: no disponible (es un modelo de imagen a secuencia, no un LLM de contexto largo).
- Restricciones de licencia: MIT permite uso comercial, pero no se acompañan garantías ni documentación de procedencia de los datos de entrenamiento.
- Caveat de producción: el punto de la curva (100 líneas) está pensado para investigación; para uso real convendría el modelo preentrenado o un entrenamiento con más datos.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-fixed70-s42
- Split HHD Option-B: https://huggingface.co/datasets/cyttic/hhd-optionb-split (referenciado en la model card como `cyttic/hhd-optionb-split`)
- Modelo preentrenado base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
