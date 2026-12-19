# Bond789/kerasops-qwen3.5-4b-lora

## Resumen

KerasOps es un adaptador LoRA para el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario Bond789 (con contribuciones de Dhiraj Matam) y entrenado mediante Adaption AutoScientist. Su proposito es especializar al modelo en la generacion de funciones fallback backend-agnosticas para operaciones de Keras 3: es decir, escribir el helper privado `def _<op>(...)` que un backend nuevo necesita cuando no implementa una operacion de forma nativa, construido unicamente a partir de otras operaciones de Keras.

El adaptador resuelve un cuello de botella concreto del ecosistema Keras (issue keras-team/keras#24167): cada nuevo backend debe implementar manualmente decenas de operaciones, y este modelo automatiza la escritura de esos fallbacks. La evaluacion es especialmente rigurosa: las respuestas se insertan en el codigo fuente de Keras y se ejecuta la bateria de tests oficial del propio framework sobre cuatro backends (numpy, jax, mlx y openvino), sin juez externo ni clave de respuestas escrita por el autor.

Con 0,4 GB de repositorio, licencia Apache 2.0 y un incremento medido de 1 a 10 operaciones reales resueltas (p = 0,004) y de 8 a 91 sobre 103 operaciones sinteticas held-out, es un ejemplo de adaptacion vertical muy focalizada con protocolo experimental pre-registrado y resultados negativos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5-4B |
| Parametros totales | No disponible (adaptador LoRA de 0,4 GB; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; existe version merged completa) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); version merged disponible en Bond789/kerasops-qwen3.5-4b |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado con Adaption AutoScientist sobre Qwen/Qwen3.5-4B. La tarea de entrenamiento es SFT (supervised fine-tuning) para generar funciones fallback backend-agnosticas de operaciones de Keras 3, usando el dataset Bond789/kerasops-backend-agnostic-ops. El adaptador se distribuye como repositorio PEFT y existe una version con pesos fusionados (merged) que no requiere PEFT para su uso.

El protocolo experimental destaca por su rigor: cada protocolo se comprometio en git antes de conocer su resultado, y se publican todas las respuestas y calificaciones, incluidos los resultados negativos. Se realizaron 6 ejecuciones de entrenamiento, todas ellas superando a su modelo base en operaciones reales (p <= 0,031 en todas). El analisis de ablacion muestra que, en operaciones reales, gran parte de la mejora proviene de ensenar el layout y el contrato de Keras (los modelos base con rutas de funcion corregidas a mano se acercan: 27B 17 vs 18; 4B 5 vs 10, p = 0,18), mientras que en operaciones sinteticas held-out la ganancia del fine-tuning es mucho mayor (4B: 39 a 91; 27B: 43 a 98). Un test fresco pre-registrado sobre 9 operaciones que Keras fusiono tras el congelamiento no encontro ganancia para el tier 4B (ambos pasan 1, solo llamando a la operacion existente); el tier 27B pasa 2 de forma genuina frente a 0 de su base.

## Capacidades

- Generacion de codigo Python especializado en operaciones de Keras 3 y sus fallbacks backend-agnosticos.
- Escritura de funciones `def _<op>(...)` construidas exclusivamente a partir de otras operaciones de Keras.
- Razonamiento sobre contratos de operaciones: valores, dtypes, gradientes y compatibilidad JIT en jax.
- Generacion de codigo compatible con cuatro backends: numpy, jax, mlx y openvino.
- Capacidad de generalizacion a operaciones sinteticas held-out (88,3% pass@1 greedy frente a 7,8% del base).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidad especial: el autor dispone de un verificador propio que detecta errores que los tests de Keras no capturan (por ejemplo, un `arccosh` que usa log2 y aun asi pasa los 14 tests de Keras).

## Casos de uso

- Implementacion de nuevos backends de Keras 3: al anadir un backend (por ejemplo, un runtime propietario o un acelerador emergente), el modelo genera automaticamente los fallbacks de las operaciones que el backend no implementa nativamente, reduciendo el trabajo manual de decenas de funciones a una revision de codigo generado.
- Contribucion upstream a Keras: el modelo puede proponer fallbacks para operaciones que Keras todavia no cubre (32 operaciones en el momento del lanzamiento); de hecho, un fallback de `sinc` generado por el modelo coincidio con el enfoque de un PR abierto por un maintainer de Keras cuatro dias despues (keras-team/keras#24627), y la respuesta del modelo pasa los 26 tests de ese PR en los 4 backends.
- Auditoria de contratos de operaciones: el verificador del autor, combinado con el modelo, permite detectar implementaciones que pasan los tests oficiales pero violan el contrato matematico (caso `arccosh` con log2), util en revision de codigo de PRs de Keras.
- Generacion de codigo en pipelines de CI/CD: el adaptador puede integrarse en un pipeline que, ante una operacion sin fallback, genere candidatos, los inserte en Keras y ejecute la suite de tests en los cuatro backends para aceptar o rechazar automaticamente.
- Prototipado de operaciones para backends de investigacion: investigadores que desarrollan backends experimentales (por ejemplo, sobre MLX o OpenVINO) pueden obtener implementaciones de referencia rapidas antes de optimizar manualmente.
- Evaluacion de tecnicas de adaptacion: el repositorio sirve como caso de estudio reproducible de SFT con LoRA, con protocolo pre-registrado, resultados negativos publicados y comparacion con el modelo base, util para quien disena experimentos de fine-tuning vertical.
- Educacion y documentacion: los fallbacks generados son ejemplos concretos de como expresar una operacion en terminos de otras, utiles para documentar el contrato de operaciones de Keras 3.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente, `verified: false`):

| Tarea | Dataset / split | Metrica | Resultado | Base Qwen3.5-4B |
|---|---|---|---|---|
| Fallbacks backend-agnosticos de Keras 3 (operaciones sinteticas held-out) | KerasOps held-out v2 (103 ops; 5 checks en numpy, jax, mlx, openvino), split `heldout_v2` | pass@1 greedy (%) | 88,3 | 7,8 |
| Fallbacks backend-agnosticos de Keras 3 (operaciones reales de Keras) | 53 ops de Keras evaluadas con los tests propios de Keras en numpy, jax, mlx, openvino (keras@5c5480d), split `eval_v2` | pass@1 estricto greedy (%) | 18,9 | 1,9 |
| Fallbacks backend-agnosticos de Keras 3 (operaciones reales de Keras) | mismo split `eval_v2` | verified@8 (%) | 24,5 | no disponible |

Resultados adicionales de la model card (operaciones reales, una respuesta greedy por operacion, pasa solo si todos los tests de Keras pasan en los 4 backends):

| Categoria | Base | Fine-tuned | p pareado |
|---|---:|---:|---:|
| 4B (run 3): las 53 operaciones | 1 | 10 | 0,004 |
| 4B: las 32 operaciones sin fallback en Keras (headline pre-registrado) | 0 | 5 | 0,06 |
| Tier 27B (separado, pre-registrado): las 53 operaciones | 3 | 18 | 0,0003 |
| Tier 27B: las 32 operaciones sin fallback | 1 | 10 | 0,012 |

De las 10 operaciones del 4B, 8 son genuinas (2 solo llaman a la operacion existente) y 6 pasan tambien el verificador del autor. Con 8 muestras por operacion, el verificador acepta una respuesta en 18 de las 53 operaciones; 13 de esas pasan todos los tests de Keras (el base 4B con el mismo sistema: 1) y se abstiene en las otras 35.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, un modelo de 4B en precision completa requiere del orden de 8-10 GB de VRAM; en cuantizacion de 4 bits, alrededor de 2,5-3,5 GB (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: no especificadas por el autor. El modelo base de 4B es ejecutable en GPUs consumer de gama media-alta (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100) sin problemas de capacidad.
- Cabe en GPU consumer: si, dado el tamano del modelo base (4B). El adaptador LoRA ocupa 0,4 GB adicionales.
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga con la libreria `peft` sobre el modelo base; tambien existe la version merged (Bond789/kerasops-qwen3.5-4b) que puede servirse con frameworks estandar de inferencia de transformers. El autor menciona ejecucion en Kaggle (CPU gratuita para el verificador, T4 gratuita para reproducir resultados). No se mencionan vLLM, llama.cpp, Ollama ni TGI de forma explicita.
- Latencia y throughput: no disponibles. El autor indica que el verificador se ejecuta en unos 5 minutos en CPU gratuita y que la reproduccion completa tarda unos 25 minutos en una T4 gratuita.

## Comparativa con modelos similares

No se dispone de comparativas con otros adaptadores LoRA especializados en generacion de operaciones de Keras. La comparacion mas directa disponible en la informacion es contra el propio modelo base y el tier 27B del mismo proyecto:

| Modelo | Parametros | Contexto | Rendimiento (53 ops reales, greedy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kerasops-qwen3.5-4b-lora (este) | Base 4B + LoRA | No disponible | 10/53 (p = 0,004 vs base) | Apache 2.0 | Hugging Face, Kaggle |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | 1/53 | Apache 2.0 (segun modelo base) | Hugging Face |
| kerasops tier 27B (mismo proyecto) | Base 27B + LoRA | No disponible | 18/53 (p = 0,0003 vs base) | No disponible | No disponible en la informacion |

## Limitaciones y advertencias

- Especializacion extrema: el adaptador esta entrenado exclusivamente para escribir fallbacks backend-agnosticos de operaciones de Keras 3 en Python; fuera de ese dominio su comportamiento no esta caracterizado y puede degradar respecto al modelo base.
- Solo ingles: el modelo declara soporte unicamente para ingles.
- Tasa de exito moderada en operaciones reales: con una respuesta greedy, solo 10 de 53 operaciones reales pasan todos los tests en los 4 backends (18,9% estricto segun el model-index); con verified@8 sube a 13 de 53. No es un generador fiable sin verificacion posterior.
- Parte de la mejora en operaciones reales proviene de ensenar el layout y contrato de Keras, no de capacidad de resolucion; el test fresco pre-registrado sobre 9 operaciones nuevas no mostro ganancia para el tier 4B.
- Riesgo de alucinacion de codigo: como todo modelo generativo de codigo, puede producir implementaciones que pasan tests superficiales pero violan el contrato matematico (caso documentado de `arccosh` con log2 que pasa los 14 tests de Keras); se recomienda usar el verificador del autor o revision humana.
- Resultados no verificados de forma independiente: todas las metricas del model-index tienen `verified: false`; proceden del autor.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen3.5-4B y del dataset asociado antes de un despliegue en produccion.
- Dependencia del modelo base: el adaptador no es autonomo; requiere cargar Qwen/Qwen3.5-4B o usar la version merged.
- Caveat de produccion: el modelo no sustituye la ejecucion de la suite de tests de Keras en los cuatro backends; debe integrarse en un pipeline con verificacion automatica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bond789/kerasops-qwen3.5-4b-lora
- Version merged (sin PEFT): https://huggingface.co/Bond789/kerasops-qwen3.5-4b
- Dataset: https://huggingface.co/datasets/Bond789/kerasops-backend-agnostic-ops
- Modelo en Kaggle (variaciones `lora` y `merged`): https://www.kaggle.com/models/dhirajmatam/kerasops-qwen3.5-4b
- Verificador en Kaggle: https://www.kaggle.com/code/dhirajmatam/kerasops-verifier
- Reproduccion de resultados en Kaggle: https://www.kaggle.com/code/dhirajmatam/kerasops-reproduce
- Issue de Keras sobre fallbacks backend-agnosticos: https://github.com/keras-team/keras/issues/24167
- PR de Keras con fix de `arccosh`: https://github.com/keras-team/keras/pull/24655
- PR de Keras con fallback de `sinc`: https://github.com/keras-team/keras/pull/24627
- Documentacion de Adaption AutoScientist: https://docs.adaptionlabs.ai/autoscientist/running-autoscientist/
