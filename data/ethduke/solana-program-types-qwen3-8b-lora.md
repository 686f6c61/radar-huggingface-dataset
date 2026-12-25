# ethduke/solana-program-types-qwen3-8b-lora

## Resumen

`ethduke/solana-program-types-qwen3-8b-lora` es un adaptador LoRA de tipo investigacion montado sobre el modelo base Qwen3-8B, entrenado por el usuario ethduke para clasificar programas de Solana en 34 tipos distintos a partir de una ficha estatica derivada del bytecode. El adaptador asigna probabilidades a cada tipo, incluyendo categorias de launchpad e ICO/presale, sin ejecutar bytecode ni realizar operaciones on-chain durante la inferencia. El release actual es la version e4-v15, entrenada sobre la version v1.5 de las etiquetas del dataset `ethduke/solana-program-types`.

La relevancia practica del modelo es acotada y conviene leerla con precision: el propio autor indica que para detectar launchpads un SVM lineal sobre el mismo tipo de texto obtiene resultados equivalentes y es practicamente gratuito de ejecutar. El adaptador aporta ventaja cuando el objetivo es ordenar programas en tipos concretos, con una mejora de +0.104 en accuracy y +0.144 en macro-F1 frente al SVM en el conjunto de test de 2.450 programas. Se trata de un clasificador de un unico token de respuesta, no de un generador de texto: el prompt termina en `Answer:` y se aplica softmax sobre los logits de 34 tokens de codigo.

El modelo es un producto de investigacion con etiquetas mayoritariamente generadas por agentes (silver labels), calibracion de temperatura fija de 1,0845716267058836 y una abstencion por defecto cuando la probabilidad maxima del tipo cae por debajo de 0,40. No esta pensado como veredicto de seguridad ni como validacion de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT, rank 16, alpha 32, dropout 0.05) sobre transformador Qwen3-8B; proyecciones q/k/v/o y gate/up/down |
| Parametros totales | No disponible (el adaptador pesa en repositorio 0.7 GB; el modelo base tiene 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.536 tokens de longitud maxima de secuencia durante el entrenamiento |
| Tipos de cuantizacion | No disponible (pesos del adaptador en F32 sobre base bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-8B`, revision fijada `b968826d9c46dd6066d109eabc6255188de91218`. El entrenamiento usa LoRA de rank 16 con alpha 32 y dropout 0.05 sobre las proyecciones q/k/v/o y gate/up/down, en una sola epoca, 859 pasos de optimizador, learning rate 0.0002, batch efectivo 16 y longitud maxima de secuencia de 1.536 tokens. La base se carga en bf16 y el adaptador en F32. El entorno de entrenamiento es torch 2.8.0+cu128, transformers 5.17.0 y peft 0.21.1. La funcion de perdida opera sobre el unico token de respuesta.

Los datos de entrenamiento son 13.737 programas para entrenamiento y 1.468 para validacion, con el 15% mas reciente de los slots de despliegue excluido de ambos. El split temporal incluye filas antiguas fuera de clone-validation, y la pertenencia exacta esta en `splits/*_ids.txt`. Los tipos desconocidos se excluyen de la supervision y los raros se mapean a `rare_other` bajo la regla original de preparacion. La mayoria de las etiquetas son "silver" producidas por agentes, con los IDs de modelo reales en el dataset y las decisiones de propietario o registro tienen prioridad. El dataset publico v1.5 comparte etiquetas y splits con la copia local usada para entrenar, pero redacta parte del texto, por lo que reentrenar desde el no produce resultados identicos. Existen 151 programas frescos de test y sus binarios exactos excluidos de entrenamiento, calibracion, splits y del test de 2.450 programas.

## Capacidades

- Clasificacion de programas de Solana en 34 tipos mediante una ficha estatica derivada del bytecode, con probabilidades calibradas.
- Deteccion especifica de tipos launchpad e ICO/presale.
- Inferencia de un unico token de respuesta: el prompt enumera letras de codigo A-Z/a-h y termina con `Answer:`; no se usa plantilla de chat ni generacion de texto.
- Calibracion de temperatura fija (logits de los tokens de codigo con espacio inicial divididos por 1,0845716267058836 y softmax sobre los 34 tokens) definida en `calibration.json`.
- Mecanismo de abstencion por defecto cuando la probabilidad maxima del tipo es inferior a 0,40.
- Documentacion de inferencia y script autonomo `inference.py` junto con el mapeo ordenado `labels.json`.
- Sin capacidades de tool calling, uso de herramientas, ejecucion de bytecode, re-puntuacion por comportamiento, firma o transacciones.

## Casos de uso

- Triage de programas candidatos a launchpad: el adaptador asigna una probabilidad a la categoria launchpad que el autor recomienda tratar como pista para revision, no como veredicto; se usaria junto a una cola de revision humana y con umbrales de probabilidad ajustables.
- Inventariado y clasificacion taxonomicamente de un corpus de bytecode: ordenar programas desplegados en 34 tipos para construir indices internos de investigacion, aprovechando la accuracy de 0,673 y el macro-F1 de 0,650 sobre 33 tipos presentes.
- Priorizacion de analisis en pipelines de investigacion de seguridad: con deteccion de casos raros o tipos especificos (`launchpad`, ICO/presale) para decidir que programas requieren analisis estatico o revision manual adicional.
- Generacion de etiquetas "silver" a gran escala: usar el adaptador, junto con la regla de abstencion (probabilidad maxima < 0,40), para etiquetar lotes y derivar a revision humana los casos dudosos.
- Analisis retrospectivo de despliegues: sacar conclusiones sobre la distribucion de tipos en un rango temporal concreto, dado que el autor recalca que el agrupamiento por clones y el momento de despliegue no establecen generalizacion a familias no vistas.
- Estudio comparativo de metodos: servir como referencia frente a boosters y SVM entrenados con las mismas etiquetas, donde el adaptador proporciona ventaja de +0,144 en macro-F1 pero no muestra ventaja clara en deteccion de launchpads frente al SVM (+0,022 con intervalo que cruza cero).

## Benchmarks y rendimiento

Evaluacion emparejada sobre 2.450 programas hold-out m\u00e1s recientes, 117 launchpads y 34 opciones de salida. E8 fue recalibrado en la misma cohorte de validacion. Ninguno de los adaptadores solapa este test.

| Metrica | E8/v1.3 | e4-v15 | Intervalo de gap al 95% emparejado |
|---|---|---|---|
| launchpad PR-AUC (average precision) | 0.874440 | 0.881622 | [-0.015432, +0.030926] |
| recall a precision >= 0.9 | 0.564103 | 0.692308 | [-0.059829, +0.205128] |
| type macro-F1, 34 clases fijas | 0.618206 | 0.630881 | [-0.016577, +0.046296] |

El macro-F1 promedia los 34 tipos; `rare_other` no aparece en este test y cuenta como cero. Promediado sobre los 33 tipos presentes, e4-v15 obtiene 0.650. Los intervalos emparejados incluyen cero: la mejora no es estadisticamente segura ni uniforme. Un diagnostico menor del 5 de noviembre (230 programas conocidos, 18 launchpads) favorecio a E8: launchpad PR-AUC 0.914 frente a 0.876 y recall a P90 0.833 frente a 0.667.

Comparativa con modelos mas simples sobre los mismos 2.450 programas y etiquetas v1.5 (intervalos al 95% con 2.000 remuestreos de familias de codigo completas):

| Metrica | boosted trees | linear SVM | e4-v15 | e4-v15 menos SVM |
|---|---:|---:|---:|---:|
| launchpad PR-AUC | 0.731 | 0.860 | 0.882 | +0.022 [-0.021, +0.068] |
| launchpad recall a precision >= 0.9 | 0.325 | 0.598 | 0.692 | +0.094 [-0.043, +0.188] |
| type accuracy | 0.543 | 0.569 | 0.673 | +0.104 [+0.083, +0.127] |
| macro-F1, 33 tipos presentes | 0.445 | 0.506 | 0.650 | +0.144 [+0.093, +0.185] |

La ventaja en deteccion de launchpads frente al SVM no es clara, mientras que en tipos si esta adelantado. La ventaja en tipos depende de las etiquetas: baja a +0.052 [+0.019, +0.086] en los 769 programas etiquetados por un etiquetador mas fuerte con evidencia de transacciones. En un reetiquetado ciego de 522 programas con dos pasadas de Claude Haiku y Claude Opus como arbito, el gap de launchpad es -0.005 [-0.051, +0.039] y el gap de accuracy, estimado sobre 150 desacuerdos muestreados aleatoriamente, es +0.051 [+0.010, +0.093]. En programas ocultos con tipo confirmado, Opus acerto 26 de 29.

## Requisitos de hardware

- El adaptador se ejecuta sobre Qwen3-8B; no hay estimaciones de VRAM para el adaptador indicadas en la informacion disponible, pero el repositorio de adaptador ocupa 0,7 GB y el modelo base de 8B se distribuye aparte.
- No se indican GPU concretas recomendadas (A100, H100, RTX 4090 u otras) en la informacion disponible.
- La viabilidad en GPU de consumo no se declara en la informacion disponible; el autor no publica numeros de memoria ni latencia.
- Opciones de despliegue: el autor incluye `inference.py` autonomo e `INFERENCE.md`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ethduke/solana-program-types-qwen3-8b-lora (e4-v15) | LoRA sobre Qwen3-8B | 8B base + adaptador 0.7 GB | 1.536 tokens (entrenamiento) | type accuracy 0.673; macro-F1 0.650; launchpad PR-AUC 0.882 | Apache 2.0 | Hugging Face, 145 descargas |
| E8/v1.3 (adaptador previo del mismo autor) | LoRA sobre Qwen3-8B | 8B base | no disponible | type macro-F1 0.618; launchpad PR-AUC 0.874; recall a P90 0.833 en diagnostico pequeno | no disponible | referencia en `evaluation.json` |
| SVM lineal sobre el mismo texto | Clasificador clasico | no disponible | no aplica | launchpad PR-AUC 0.860; type accuracy 0.569; macro-F1 0.506 | no disponible | interno de la comparativa publicada |
| Boosted trees sobre el mismo texto | Clasificador clasico | no disponible | no aplica | launchpad PR-AUC 0.731; type accuracy 0.543; macro-F1 0.445 | no disponible | interno de la comparativa publicada |

## Limitaciones y advertencias

- Producto de investigacion: una prediccion de launchpad es una pista para revision, no una validacion de despliegue ni un veredicto de seguridad.
- Las etiquetas de test y de entrenamiento son mayoritariamente generadas por agentes ("silver"); no son ground truth.
- Los intervalos de confianza emparejados incluyen cero en todas las comparativas principales: la mejora sobre E8 y sobre el SVM no es estadisticamente segura ni uniforme.
- El bootstrap remuestrea por programas y no modela la dependencia por clones ni la incertidumbre de etiquetas.
- El agrupamiento por clones y el momento de despliegue no establecen generalizacion a familias no vistas.
- No hay experimento de mezcla por comportamiento incluido en estos pesos.
- Frente al SVM, el adaptador no muestra ventaja clara en deteccion de launchpads; para encontrar launchpads el autor recomienda la SVM por su coste casi nulo.
- La ventaja en clasificacion de tipos cae a +0.052 cuando las etiquetas provienen de un etiquetador mas fuerte con evidencia de transacciones.
- El dataset publico v1.5 esta redactado parcialmente; reentrenar desde el no es equivalente bit a bit a la copia local usada para entrenar.
- 151 programas frescos de test y sus binarios exactos quedan excluidos de entrenamiento y calibracion; solo se ha evaluado en ellos una vez.
- La temperatura de calibracion (1,0845716267058836) se selecciono con 1.468 programas de validacion de despliegues antiguos; el umbral de 0,5 para launchpad es una convencion, no una garantia de precision del 90%.
- Recall a P90 es un resumen de curva de test, no un umbral congelado de validacion para despliegue.
- No se ejecuta bytecode durante la inferencia: las predicciones dependen solo de la ficha estatica derivada del bytecode.
- No hay datos sobre sesgos, idiomas soportados ni restricciones adicionales mas alla de la licencia Apache 2.0.
- No se dispone de datos de requisitos de hardware, latencia ni throughput para planificar produccion.
- El repositorio tiene 0 likes y 145 descargas: no hay evidencia de adopcion ni de validacion por terceros en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ethduke/solana-program-types-qwen3-8b-lora
- Dataset v1.5 (revision inmutable): https://huggingface.co/datasets/ethduke/solana-program-types/tree/b8f404aec14b3bf6c3efcafe5ccb8fb7441f7e35
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Ficheros internos citados en la model card: `INFERENCE.md`, `inference.py`, `labels.json`, `calibration.json`, `evaluation.json`, `splits/*_ids.txt` (dentro del repositorio del modelo)
