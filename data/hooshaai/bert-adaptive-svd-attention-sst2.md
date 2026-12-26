# Hooshaai/bert-adaptive-svd-attention-sst2

## Resumen

`Hooshaai/bert-adaptive-svd-attention-sst2` es un checkpoint derivado de `bert-base-uncased` (110 millones de parametros) en el que los bloques de atencion softmax cuadraticos de las 12 capas del transformer se han sustituido por el mecanismo `adaptive_svd_attention`, desarrollado dentro de la libreria NeuralOps. El modelo esta especializado en clasificacion binaria de sentimiento (tarea SST-2 del benchmark GLUE) y se distribuye como pesos modulares de solo atencion mas la cabeza de clasificacion, en lugar de reempaquetar el backbone completo.

El problema que aborda es la reduccion de la complejidad computacional de la atencion: frente a la complejidad cuadratica O(N^2) de la multi-head attention estandar, el mecanismo `adaptive_svd_attention` declara una complejidad efectiva subcuadratica (O(N) u O(N log N)). El entrenamiento se realizo mediante un protocolo de destilacion de representaciones en cache (NeuralOps Cached Representation Distillation Protocol) que evita mantener al profesor en VRAM, ejecutado sobre una NVIDIA GeForce RTX 3090 de 24 GB.

Es relevante por su enfoque de serializacion eficiente en parametros: el repositorio ocupa unos 0,4 GB, pero el fichero `attention_weights.safetensors` en FP16 pesa aproximadamente 55 MB, y los pesos congelados del BERT base se reconstruyen en tiempo de carga desde `bert-base-uncased`. El modelo reporta un 82,45 % de exactitud en la particion de validacion de GLUE SST-2, frente al 91,63 % del profesor original sin modificar, es decir, una brecha de 9,18 puntos porcentuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder, 12 capas) con atencion `adaptive_svd_attention` en lugar de multi-head attention softmax |
| Parametros totales | 110 millones (BERT base); solo se entrenan y distribuyen los pesos de atencion y la cabeza de clasificacion |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (el BERT base subyacente admite 512 tokens, aunque la model card no lo explicita) |
| Tipos de cuantizacion | FP16 en los pesos de atencion distribuidos; no se documentan otras cuantizaciones |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16) con codigo remoto (`modeling_neuralops_bert.py`) |
| Libreria | neuralops |
| Tarea | text-classification (sentimiento binario, 0 = negativo, 1 = positivo) |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` y sustituye la atencion softmax cuadratica por `adaptive_svd_attention` en las 12 capas del encoder. Segun la model card, este mecanismo logra una complejidad operativa subcuadratica (O(N) u O(N log N)) frente a la O(N^2) de la multi-head attention convencional. La serializacion es modular: el repositorio contiene unicamente los parametros de atencion adaptados y la cabeza de clasificacion, y el codigo remoto (`modeling_neuralops_bert.py`) inicializa los pesos base congelados de `bert-base-uncased` y aplica encima los pesos destilados de atencion. Esto explica que el repositorio ocupe 0,4 GB mientras el fichero de atencion en FP16 ronda los 55 MB.

El entrenamiento se realizo con el NeuralOps Cached Representation Distillation Protocol, que alinea representaciones de forma offline con asignacion de VRAM nula para el profesor. La destilacion tuvo dos etapas: primero alineacion de subespacios ocultos y despues KL sobre logits mas entropia cruzada de la tarea. Sobre una NVIDIA GeForce RTX 3090 (24 GB, arquitectura Ampere), el proceso completo duro 54,9 segundos en 121 pasos de optimizacion, con un rendimiento efectivo de 18.061,7 tokens por segundo y un pico de VRAM de 7.422 MB. El modelo profesor fue evaluado con un 91,63 % de exactitud en la validacion de SST-2; el estudiante sin destilar obtuvo un 51,03 % (equivalente a azar en clasificacion binaria) y tras la destilacion alcanzo un 82,45 %, una mejora de 31,42 puntos porcentuales.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (salida negativa o positiva) sobre la tarea SST-2 de GLUE.
- Inferencia de texto corto o de frase mediante tokenizador `bert-base-uncased`.
- Atencion subcuadratica declarada (O(N) o O(N log N)) en las 12 capas, orientada a reducir el coste frente a la atencion cuadratica estandar.
- Carga modular de pesos: reconstruccion automatica de los pesos base congelados desde `bert-base-uncased` al aplicar el checkpoint.
- Integracion con la API de alto nivel de NeuralOps (`load_pretrained_bert` y `load_surgeried_model`).
- Compatibilidad con `AutoModelForSequenceClassification` de Hugging Face mediante `trust_remote_code=True`.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Analisis de sentimiento en resenas de producto en ingles: clasificar comentarios de clientes en positivos o negativos como paso previo a agregaciones de satisfaccion; la tarea SST-2 esta alineada con este escenario.
- Monitorizacion de redes sociales en ingles: procesar flujos de posts o menciones y etiquetar el tono para paneles de reputacion, aprovechando la complejidad subcuadratica declarada para lotes de secuencias largas.
- Filtrado de moderacion de contenido: usar la clasificacion binaria como primera fase para separar comentarios positivos de comentarios negativos que requieren revision humana.
- Evaluacion de mecanismos de atencion subcuadratica: usar el checkpoint como referencia empirica en investigacion sobre atencion eficiente y destilacion, comparando su exactitud de 82,45 % en SST-2 con el 91,63 % del BERT base.
- Integracion ligera en pipelines existentes de BERT: al distribuir solo unos 55 MB de pesos de atencion en FP16, permite experimentar con la sustitucion de atencion sin reemplazar el backbone `bert-base-uncased` ya desplegado.
- Base para fine-tuning en tareas de clasificacion binaria en ingles: el checkpoint destilado puede servir de punto de partida para tareas similares de analisis de sentimiento o clasificacion de texto corto.
- Demostracion y pruebas de la libreria NeuralOps: validar la carga modular con `load_surgeried_model` y el codigo remoto en entornos de investigacion con una sola GPU de 24 GB.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre la particion de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-destilacion (`adaptive_svd_attention`) | Modelo destilado | Delta |
|---|---:|---:|---:|---:|
| Exactitud GLUE SST-2 | 91,63 % | 51,03 % | 82,45 % | +31,42 % frente al estudiante pre-destilacion |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,4462 | no aplica |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint de atencion en FP16 pesa unos 55 MB, pero la inferencia requiere cargar el BERT base completo (110 millones de parametros). En FP16 el modelo completo ronda los 220-250 MB de pesos; con activaciones y overhead de PyTorch se estima un consumo inferior a 2 GB en inferencia por lotes pequenos (no confirmado en la model card).
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM es suficiente para inferencia; el entrenamiento y la destilacion se ejecutaron en una NVIDIA GeForce RTX 3090 de 24 GB con un pico de 7.422 MB.
- Cabe en GPU consumer: si, previsiblemente en GTX 1060 6 GB, RTX 2060, RTX 3060, RTX 4060 y superiores, dado el tamano de 110 millones de parametros.
- Opciones de despliegue: `AutoModelForSequenceClassification` de Hugging Face con `trust_remote_code=True`; la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). La model card no menciona soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors con codigo remoto personalizado sugiere que no hay conversiones GGUF disponibles.
- Latencia y throughput: durante la destilacion se midio un rendimiento de 18.061,7 tokens por segundo con 121 pasos en 54,9 segundos sobre RTX 3090. No se ha publicado latencia de inferencia en produccion.
- Coste de reconstruccion: al cargar el modelo con codigo remoto se descargan los pesos base de `bert-base-uncased` ademas del checkpoint de atencion, por lo que el espacio en disco y la descarga inicial superan ampliamente los 55 MB del fichero de atencion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-adaptive-svd-attention-sst2` | 110 M (BERT base; 55 MB de pesos de atencion en FP16) | no disponible | 82,45 % | MIT | Hugging Face, codigo remoto y libreria NeuralOps |
| `bert-base-uncased` (profesor) | 110 M | 512 tokens (por la arquitectura BERT base) | 91,63 % en la evaluacion de la model card | Apache 2.0 (no confirmado en esta ficha) | Hugging Face |
| Modelos lineales o eficientes de atencion subcuadratica (general) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion en la busqueda proporcionada sobre otros modelos concretos comparables de atencion subcuadratica con resultados publicados en SST-2.

## Limitaciones y advertencias

- Brecha de rendimiento respecto al profesor: el modelo destilado obtiene 82,45 % frente al 91,63 % de `bert-base-uncased` en SST-2, es decir, 9,18 puntos porcentuales menos de exactitud.
- Solo ingles: la model card declara unicamente el idioma `en`; no hay evaluacion en castellano ni en otros idiomas.
- Tarea restringida: el checkpoint esta entrenado para clasificacion binaria de sentimiento en SST-2; no es un modelo generativo ni admite tareas de pregunta-respuesta o resumen sin reentrenamiento.
- Codigo remoto obligatorio: la carga requiere `trust_remote_code=True` y el modulo `modeling_neuralops_bert.py` del autor, lo que implica ejecucion de codigo de terceros y un riesgo de seguridad a evaluar en produccion.
- Dependencia no estandar: el modelo usa la libreria `neuralops` y la API `load_surgeried_model`, cuya disponibilidad, versionado y mantenimiento no se documentan.
- Descarga de pesos base: aunque el repositorio ocupe 0,4 GB y el fichero de atencion unos 55 MB, la carga real necesita descargar `bert-base-uncased` para reconstruir el modelo completo.
- Falta de documentacion: no se proporciona longitud de contexto oficial, composicion del dataset de entrenamiento, resultados fuera de SST-2 ni evaluaciones de sesgo o alucinacion.
- Riesgo de sobreajuste al benchmark: con solo 121 pasos de optimizacion y una unica tarea, no hay evidencia en la model card de que el mecanismo `adaptive_svd_attention` generalice a otras tareas o dominios.
- Licencia MIT en el repositorio: conviene verificar los terminos de la licencia de `bert-base-uncased` (no incluidos en la informacion proporcionada) antes de uso comercial.
- Inconsistencia de identificadores: el example code de la model card usa el identificador `tahamajs/bert-adaptive-svd-attention-sst2`, mientras que el repositorio publicado es `Hooshaai/bert-adaptive-svd-attention-sst2`; el ejemplo puede fallar sin ajustar el identificador.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-adaptive-svd-attention-sst2
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
