# fatemeh-chitsaz/dual-adaptation-tsfm

## Resumen

Dual Adaptation es un adaptador ligero sobre el modelo fundacional de series temporales TimesFM 1.0 (200M parametros, Google) disenado especificamente para la prediccion de precios de acciones. Lo desarrollan Fatemeh Chitsaz y Saman Heratizadeh (School of Intelligent Systems, University of Tehran) y se presento en el 1st ICML Workshop on Foundation Models for Structured Data (Vancouver, 2025). El problema que aborda es concreto: los precios bursatiles son ruidosos y carecen de la estacionalidad que TimesFM aprendio en preentrenamiento, de modo que el ajuste fino completo sobreajusta y los metodos ligeros como LoRA o BitFit rinden bien en las acciones de entrenamiento pero se degradan en acciones no vistas.

La propuesta mantiene congelado el backbone de 200M parametros y entrena solo dos modulos que suman aproximadamente 293K parametros (0,15% del total): un Generalizer Adapter (MLP cuello de botella 1280 → 64 → 1280 con activacion Swish y conexion residual) que captura patrones temporales compartidos entre activos, y una Identity Signature (embedding aprendido por accion, de one-hot a 1280 dimensiones) que aporta contexto especifico del activo para evitar el sobreajuste al ruido de una sola serie.

Su relevancia radica en que supera a LoRA, BitFit, LayerNorm tuning y al ajuste fino completo en el regimen fuera de dominio (acciones nunca vistas) con dos ordenes de magnitud menos de parametros entrenables, y ademas mejora la estabilidad entre semillas y la transferibilidad entre conjuntos de acciones. El repositorio incluye tambien los checkpoints de los baselines LoRA y ajuste fino completo para reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TimesFM 1.0 (transformer decoder-only para series temporales) con backbone congelado + Generalizer Adapter (MLP bottleneck) + Identity Signature (embedding por activo) |
| Parametros totales | 200M (backbone) + ~293K entrenables en Dual Adaptation |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de TimesFM 1.0, no especificada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico de series temporales, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | PAX (`paxml`) train states del modelo completo (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo parte de TimesFM 1.0 200M de Google, un transformer decoder-only preentrenado para prediccion de series temporales. Sobre ese backbone congelado se anaden dos modulos. El Generalizer Adapter se inserta tras el bloque de entrada de TimesFM y consiste en un MLP con cuello de botella (1280 → 64 → 1280), activacion Swish y conexion residual, que aprende patrones temporales compartidos por todas las acciones. La Identity Signature es un embedding aprendido por accion (transformacion one-hot a vector de 1280 dimensiones) que se suma a los tokens de patch, aportando contexto especifico del activo.

El entrenamiento predice el cierre diario a un paso (one-step-ahead) y se evalua con MSE en espacio de precio, promediado sobre acciones y sobre 5 ejecuciones. El conjunto en dominio (ID) son las acciones del S&P 100 con test en 2023-2024; el conjunto fuera de dominio (OOD) son otras 100 acciones del S&P 500 nunca vistas en entrenamiento. Se liberan tres checkpoints (Dual Adaptation, LoRA rango 8 y ajuste fino completo), cada uno seleccionado por el menor MSE de validacion. La innovacion clave es la combinacion de un adaptador compartido con una firma de identidad por activo, que segun los autores mejora la similitud coseno de los pesos aprendidos entre semillas (0,91 → 0,97) y la transferibilidad entre conjuntos de acciones (0,88 → 0,90).

## Capacidades

- Prediccion de series temporales financieras: pronostico a un paso del precio de cierre diario de acciones.
- Generalizacion a activos no vistos: el adaptador compartido mas la firma de identidad permiten rendir en acciones fuera del conjunto de entrenamiento.
- Aprendizaje con muy pocos parametros: 293K parametros entrenables (0,15% del modelo), lo que reduce coste de ajuste y riesgo de sobreajuste.
- Estabilidad entre semillas: pesos aprendidos mas consistentes que sin la Identity Signature.
- Transferibilidad entre universos de acciones: el Generalizer aprendido se transfiere mejor a otros conjuntos.
- No soporta tool calling, function calling, agentes, vision, audio ni capacidades multilingues: es un modelo numerico especializado en forecasting.
- Incluye checkpoints de baselines (LoRA rango 8 y ajuste fino completo) para comparacion y reproduccion.

## Casos de uso

- Prediccion de precios de acciones en produccion: dado un historico de cierres diarios, el modelo genera el pronostico del siguiente cierre; su bajo numero de parametros entrenables permite reentrenar el adaptador con frecuencia sin coste elevado.
- Senales cuantitativas para estrategias de trading: las predicciones a un paso pueden alimentar reglas de entrada/salida o modelos de scoring en un pipeline cuantitativo, usando el checkpoint `dual_adaptation/` como componente de senal.
- Evaluacion de generalizacion a nuevos activos: al incorporar una Identity Signature por accion, el modelo se puede desplegar sobre una cesta de acciones no incluidas en el entrenamiento original, escenario en el que supera a LoRA y al ajuste fino completo.
- Investigacion en adaptacion eficiente de modelos fundacionales: el codigo y los checkpoints permiten reproducir y extender el metodo (cambiar el adaptador, el embedding de identidad o el universo de activos) como base para experimentos academicos.
- Benchmarking de metodos de ajuste ligero: los checkpoints de LoRA y ajuste fino completo incluidos sirven como linea base para comparar nuevas tecnicas de adaptacion en series temporales financieras.
- Analisis de estabilidad y transferibilidad: el modelo permite estudiar como la firma de identidad afecta la consistencia de los pesos entre semillas y la transferencia entre conjuntos de acciones, util en estudios de robustez.
- Prototipado de forecasting multi-activo: con un unico backbone congelado y firmas por activo se puede construir un sistema que cubra muchas acciones sin mantener un modelo por serie.

## Benchmarks y rendimiento

MSE en espacio de precio, pronostico a un paso del cierre diario, promediado sobre acciones y sobre 5 ejecuciones. ID: S&P 100, test 2023-2024. OOD: 100 acciones del S&P 500 no vistas en entrenamiento.

| Metodo | Parametros entrenables | ID MSE ↓ | OOD MSE ↓ |
|---|---:|---:|---:|
| Dual Adaptation (este modelo) | 293K | 32,36 | **20,65** |
| LoRA (rango 8) | 1,64M | **31,68** | 20,97 |
| LayerNorm tuning | 77K | 32,58 | 21,05 |
| BitFit (bias tuning) | 187K | 32,67 | 21,04 |
| Ajuste fino completo | 203M | 32,83 | 20,79 |
| Residual-only | 6,73M | 33,03 | 21,02 |
| Solo Generalizer (sin Identity Signature) | 165K | 33,16 | 20,88 |
| Solo Identity Signature (sin Generalizer) | 128K | 38,64 | 23,77 |
| PFNet | 203M | 38,80 | 24,35 |
| TimesFM zero-shot | 0 | 39,76 | 24,12 |

MSE de validacion de los checkpoints liberados:

| Carpeta | Contenido | Val MSE | ID MSE | OOD MSE |
|---|---|---:|---:|---:|
| `dual_adaptation/` | Generalizer Adapter + Identity Signature | 56,20 | 32,16 | 20,59 |
| `lora/` | LoRA rango 8 | 56,09 | 31,67 | 20,88 |
| `full_finetuning/` | Ajuste fino completo (203M) | 55,15 | 33,30 | 21,15 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia de orden de magnitud, un backbone de 200M parametros en precision completa ocupa del orden de 0,8 GB de pesos; los modulos adaptadores anaden apenas unos MB.
- GPU recomendadas: no especificadas. El entrenamiento usa PAX (`paxml`), lo que en la practica apunta a aceleradores tipo TPU o GPU de datacenter (A100/H100); no se documentan requisitos concretos.
- Cabe en GPU de consumo: probablemente si, dado el tamano del backbone, pero no hay confirmacion oficial ni instrucciones para ello.
- Opciones de despliegue: los checkpoints son PAX train states y se cargan con el codigo del repositorio (`dual_adaptation.training.fit`, `scripts/evaluate.py`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Tamano del repositorio: 0,9 GB.

## Comparativa con modelos similares

| Modelo | Parametros entrenables | Contexto | Rendimiento (OOD MSE) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Dual Adaptation (este) | 293K | no disponible | 20,65 | Apache-2.0 | Hugging Face + GitHub |
| LoRA rango 8 sobre TimesFM | 1,64M | no disponible | 20,97 | Apache-2.0 | Incluido en el repo |
| Ajuste fino completo TimesFM | 203M | no disponible | 20,79 | Apache-2.0 | Incluido en el repo |
| TimesFM 1.0 200M zero-shot | 0 | no disponible | 24,12 | Apache-2.0 | Hugging Face (Google) |
| PFNet | 203M | no disponible | 24,35 | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio muy restringido: entrenado y evaluado solo para prediccion a un paso del cierre diario de acciones; no se ha validado en otras frecuencias, activos (divisas, materias primas) ni horizontes multi-paso.
- Dependencia de la Identity Signature: el modelo necesita un embedding por accion; para activos nuevos hay que entrenar o asignar una firma, lo que limita el uso directo en acciones fuera del vocabulario de identidades.
- Rendimiento en dominio: en MSE ID LoRA supera ligeramente a Dual Adaptation (31,68 frente a 32,36), de modo que la ventaja se concentra en el regimen fuera de dominio.
- Riesgo de sobreajuste al ruido financiero: aunque menor que el ajuste fino completo, sigue siendo un modelo entrenado sobre series ruidosas; las predicciones no deben interpretarse como garantia de rentabilidad.
- Sin datos de sesgo, alucinacion o comportamiento en produccion: la model card no documenta analisis de sesgos ni pruebas de robustez fuera de los universos S&P 100 y S&P 500.
- Formato de pesos no estandar: los checkpoints son PAX train states, lo que complica su integracion en stacks de inferencia habituales y exige el codigo del repositorio.
- Licencia Apache-2.0 permite uso comercial, pero TimesFM y el codigo LoRA/DoRA incorporado son de Google LLC bajo la misma licencia; conviene revisar los avisos de atribucion.
- Sin soporte multilingue ni de texto: no es un modelo de lenguaje y no admite prompts en lenguaje natural.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion externa muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fatemeh-chitsaz/dual-adaptation-tsfm
- Repositorio GitHub: https://github.com/fatemeh-chitsaz/dual-adaptation-tsfm
- Paper (OpenReview): https://openreview.net/pdf?id=SSdBpVNYxd
- Pagina del poster en ICML 2025: https://icml.cc/virtual/2025/47503
- Poster (PDF): https://github.com/fatemeh-chitsaz/dual-adaptation-tsfm/blob/main/results/poster.pdf
- Modelo base TimesFM 1.0 200M: https://huggingface.co/google/timesfm-1.0-200m
