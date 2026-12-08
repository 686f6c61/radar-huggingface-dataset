# imsg8/kalparso-mdistil

## Resumen

KalParso-mDistilBERT es un modelo de clasificación de tokens (token classification) especializado en normalización temporal de entradas informales en hinglish (mezcla de hindi y inglés en escritura latina). Desarrollado por Shivang Gulati y Archana Praveen Kumar, del Manipal Institute of Technology (MAHE), el modelo convierte expresiones temporales coloquiales como *parso shaam saade 5 baje* en una fecha y hora exactas (`2026-11-02`, `17:30`), junto con el tipo de entrada (recordatorio, nota u objetivo) y la dirección temporal (pasado o futuro).

Se trata de un fine-tuning de distilbert-base-multilingual-cased (135M parámetros) con tres cabezas lineales superpuestas: etiquetado BIO de expresiones temporales (13 etiquetas), tipo de entrada (3 clases) y tiempo gramatical (2 clases). La aritmética de calendario no la realiza la red neuronal, sino un componente determinista de unas 250 líneas (`ground.py`) que aplica las convenciones del dataset. Esta separación entre extracción neuronal y resolución simbólica es la innovación principal: reduce el error en casos ambiguos como *kal* (que significa mañana o ayer según el tiempo verbal), donde los LLM generalistas fallan con frecuencia.

El modelo está pensado para ejecutarse en CPU sin PyTorch: la versión int8 en ONNX ocupa 135 MB y procesa una entrada en 9 ms en un solo núcleo. Es relevante para aplicaciones de agenda, asistentes personales y parseo de recordatorios en contextos multilingües donde el despliegue en servidor con GPU no es viable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT), con tres cabezas lineales de clasificación |
| Parametros totales | 134.747.922 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | fp32 ONNX (539 MB) e int8 ONNX con pesos de 7 bits y `reduce_range=True` (135 MB) |
| Idiomas soportados | hi, en (hinglish en escritura latina como caso principal) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp16, para fine-tuning), ONNX (fp32 e int8, para inferencia) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-multilingual-cased`, un encoder Transformer de 6 capas y 135M parámetros. Sobre la representación del primer token se aplican tres cabezas lineales independientes: una de etiquetado BIO con 13 etiquetas para los spans temporales, una de 3 clases para el tipo de entrada (`reminder`, `note`, `goal`) y una de 2 clases para la dirección temporal. El módulo completo se denomina `Tagger` en `training/train_encoder.py` del repositorio de código. La resolución de la fecha y hora finales se delega a un *grounder* determinista (`ground.py`) que aplica reglas de calendario y un léxico (`lexicon.py`).

El entrenamiento se realizó sobre 29.911 entradas sintéticas del dataset KalParso v3 (generadas por plantillas, con spans a nivel de carácter) más 3.300 tuits de PHINC con etiquetas débiles de tiempo verbal derivadas de sus traducciones al inglés. Se usó AdamW con learning rate 5e-5, batch de 32, 3 épocas, decaimiento lineal con 6% de warm-up, longitud máxima de 64 y una única NVIDIA T4. Ninguna entrada humana del conjunto de test está presente en los datos de entrenamiento. El checkpoint publicado corresponde a la semilla 2 de cinco, seleccionada por puntuación de calibración y nunca por puntuación de test.

## Capacidades

- Extracción de expresiones temporales en hinglish informal, incluyendo marcadores como *parso*, *kal*, *agle Friday*, *shaam* o *saade 5 baje*.
- Clasificación del tipo de entrada: recordatorio, nota u objetivo.
- Detección del tiempo verbal (pasado o futuro) para desambiguar expresiones relativas.
- Normalización a fecha (`YYYY-MM-DD`) y hora (`HH:MM`) mediante el grounder determinista.
- Ejecución en CPU sin PyTorch, con latencia de milisegundos.
- Soporte de cuantización int8 para despliegue en hardware modesto.
- Capacidad multilingüe limitada a hindi e inglés; el modelo base es multilingüe, pero el fine-tuning se centra en hinglish.
- No soporta tool calling, function calling ni razonamiento multi-paso; es un modelo de extracción, no generativo.

## Casos de uso

- **Parseo de recordatorios en asistentes personales**: el modelo transforma entradas como *parso shaam saade 5 baje dentist* en una fecha y hora estructuradas, lo que permite crear eventos de calendario automáticamente a partir de texto libre en hinglish.
- **Aplicaciones de agenda en dispositivos móviles**: con 135 MB en int8 y 9 ms por entrada en un núcleo, puede ejecutarse en el propio teléfono sin conexión ni GPU, integrado en un pipeline de ONNX Runtime.
- **Sistemas de notas rápidas para usuarios bilingües**: clasifica la entrada como nota, recordatorio u objetivo y extrae la referencia temporal, útil en apps de productividad dirigidas a hablantes de hinglish.
- **Preprocesamiento para LLM**: actúa como extractor determinista de fechas antes de pasar el texto a un modelo generativo, reduciendo errores de aritmética de calendario en *kal* y expresiones relativas.
- **Chatbots de atención al cliente en India**: permite interpretar citas y plazos expresados coloquialmente en conversaciones multi-turno, con coste de inferencia mínimo.
- **Análisis de redes sociales**: procesa tuits y mensajes informales para detectar menciones temporales y normalizarlas, aprovechando el entrenamiento parcial sobre el corpus PHINC.
- **Sistemas embebidos o de borde**: el tamaño reducido y la ausencia de dependencia de PyTorch permiten desplegarlo en entornos con recursos limitados donde un LLM no es viable.

## Benchmarks y rendimiento

Precisión de fecha y hora simultáneamente correctas sobre las 706 entradas humanas de test (`human/test`) y sobre las 262 entradas de calibración:

| Modelo | Test humano | Calibración | Latencia CPU (1 núcleo) |
|---|---|---|---|
| KalParso-mDistil fp32 ONNX | 85,0% | 88,4% | 18 ms |
| KalParso-mDistil int8 ONNX | 85,0% | 90,1% | 9 ms |
| gemma4:26b (prompting) | 89,0% | no disponible | 10,8 s (8 núcleos) |
| gemma3:27b | 82,3% | no disponible | no disponible |
| qwen3:32b | 69,8% | no disponible | no disponible |
| llama3.1:8b | 52,3% | no disponible | no disponible |
| dateparser | 20,8% | no disponible | no disponible |

La media sobre cinco semillas de entrenamiento es 84,3 ± 0,9%. La latencia se midió en un Intel Core i7-9700 (2019) limitado a 35 W, un hilo, de extremo a extremo incluyendo tokenización y grounding. La cuantización int8 con `reduce_range=True` es necesaria en CPUs x86 con AVX2 pero sin VNNI; la cuantización dinámica por defecto de 8 bits puntuó solo 24,2% en ese mismo hardware.

## Requisitos de hardware

- **VRAM**: no requiere GPU; el modelo está diseñado para CPU.
- **RAM**: aproximadamente 135 MB para el modelo int8 y 539 MB para fp32, más el overhead del runtime.
- **GPU recomendadas**: no aplica para inferencia; el entrenamiento se realizó en una NVIDIA T4.
- **GPU de consumo**: irrelevante para el despliegue previsto; cualquier GPU moderna puede ejecutarlo, pero no aporta ventaja frente a CPU.
- **Opciones de despliegue**: ONNX Runtime (librería declarada), con los ficheros `onnx/model.onnx` y `onnx/model.int8.onnx`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: 9 ms por entrada en int8 y 18 ms en fp32 sobre un i7-9700 a un hilo, de extremo a extremo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Test humano | Licencia | Despliegue |
|---|---|---|---|---|---|
| kalparso-mdistil | 135M | 64 tokens | 85,0% | Apache 2.0 | ONNX, CPU |
| kalparso-xlmr | no disponible | no disponible | no disponible | no disponible | no disponible |
| kalparso-muril | no disponible | no disponible | no disponible | no disponible | no disponible |

El autor recomienda `kalparso-xlmr` como opción equilibrada y `kalparso-muril` como la más precisa, reservando `kalparso-mdistil` para el caso de menor tamaño y latencia. No se han publicado en la información disponible los parámetros, contexto ni resultados de las variantes xlmr y muril.

## Limitaciones y advertencias

- El grounder sigue las convenciones escritas del dataset; por ejemplo, *agle Friday* significa el viernes de la semana calendario siguiente (de lunes a domingo). Conviene leer `spec.md` del dataset antes de confiar en casos límite.
- Entrenado principalmente con hinglish en escritura latina. Sobre texto formal en devanagari, el modelo MuRIL encuentra expresiones temporales zero-shot (span F1 87,0 en NTX), pero el léxico del grounder no las cubre.
- El conjunto de test humano fue escrito por un único hablante, por lo que la precisión puede diferir con los hábitos de otros usuarios.
- Riesgo de alucinación bajo en la extracción de spans, pero el grounder puede producir fechas incorrectas si la expresión no encaja en sus convenciones.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican garantías ni limitaciones adicionales por parte de los autores.
- La longitud de contexto de 64 tokens limita las entradas a frases cortas; no es adecuado para documentos largos.
- El paper está en revisión, por lo que las cifras publicadas podrían cambiar.
- La cuantización int8 requiere `reduce_range=True` en CPUs sin VNNI; una cuantización por defecto puede degradar gravemente la precisión (24,2% frente a 85,0%).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/imsg8/kalparso-mdistil
- Código, entrenamiento y evaluación: https://github.com/imsg8/kalparso
- Dataset KalParso: https://huggingface.co/datasets/imsg8/kalparso
- Variante kalparso-xlmr: https://huggingface.co/imsg8/kalparso-xlmr
- Variante kalparso-muril: https://huggingface.co/imsg8/kalparso-muril
