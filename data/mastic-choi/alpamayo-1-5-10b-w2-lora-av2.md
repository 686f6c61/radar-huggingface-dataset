# mastic-choi/Alpamayo-1.5-10B-W2-LoRA-AV2

## Resumen

Alpamayo-1.5-10B-W2-LoRA-AV2 es un repositorio de variantes cuantizadas de pesos del modelo nvidia/Alpamayo-1.5-10B, un modelo de conduccion autonoma y robotica de NVIDIA con 10.000 millones de parametros. Lo publica el usuario mastic-choi y su objetivo declarado es reducir la huella de memoria del modelo base, cuyo minimo oficial es una GPU de 24 GB, hasta hacerlo caber en 16 GB.

El repositorio no contiene un modelo completo, sino unicamente las partes cuantizadas: las MLP del modelo de lenguaje en 2 bits (gate/up con grupo de 32, down en 4 bits con grupo de 128) y un adaptador LoRA entrenado sobre 748 muestras del split de entrenamiento de Argoverse 2 Sensor. Las normas, sesgos, el patch embed convolucional y, en la variante mixta, proyecciones k/v, embeddings y encoder de vision se leen del checkpoint base, por lo que es imprescindible descargar tambien nvidia/Alpamayo-1.5-10B.

Es relevante porque demuestra que la cuantizacion weight-only agresiva combinada con LoRA permite ejecutar un modelo de conduccion autonoma de 10B en GPUs de 16 GB con una degradacion de precision estadisticamente indistinguible de BF16 en el conjunto de validacion de Argoverse 2 (diferencia emparejada de -0,007 en minADE@6,4s con intervalo de confianza del 95% de [-0,153, 0,148]).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal de conduccion autonoma (vision-lenguaje-accion) derivado de nvidia/Alpamayo-1.5-10B, con modelo de lenguaje transformer, encoder de vision y un "action expert" |
| Parametros totales | 10.000 millones (heredados del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Weight-only: MLP gate/up en 2 bits con grupo de 32, MLP down en 4 bits con grupo de 128; variantes con INT8 por grupo de 128 para action expert, action_in/out_proj, lm_head y proyecciones q/o del LM (`deploy_mixed`), o para todos los pesos restantes (`deploy_int8`) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (pesos derivados de NVIDIA); el adaptador LoRA se entreno con datos de Argoverse 2 bajo CC BY-NC-SA 4.0, lo que condiciona su uso y redistribucion |
| Formato de pesos | safetensors (`model.safetensors`, `lora_step279.safetensors`; `deploy_int8` en 3 shards) |

## Arquitectura y entrenamiento

El modelo base es un sistema multimodal de conduccion autonoma que combina un modelo de lenguaje de 10B, un encoder de vision y un modulo de accion ("action expert") que produce trayectorias de conduccion. Esta variante aplica cuantizacion weight-only a las capas MLP del modelo de lenguaje: las proyecciones gate y up se empaquetan en 2 bits con granularidad de grupo 32, y la proyeccion down en 4 bits con grupo 128. Sobre esa base se anaden capas INT8 con grupo 128 en las variantes `deploy_mixed` y `deploy_int8` para cubrir el resto de componentes con pesos.

El adaptador LoRA compartido por las tres carpetas tiene rango 32, alpha 64 y se aplica a las proyecciones gate/up. Se entreno durante 279 pasos sobre 748 muestras del split de entrenamiento de Argoverse 2 Sensor. No se indica que las variantes INT8 se hayan reentrenado. El proceso de descompresion se realiza en cada forward pass, por lo que la tecnica reduce memoria pero no acelera la inferencia. No hay datos disponibles sobre el numero de tokens de entrenamiento del modelo base ni sobre tecnicas de RLHF/DPO.

## Capacidades

- Prediccion de trayectorias de conduccion autonoma en formato minADE (error medio de desplazamiento minimo) a horizontes de 5 y 6,4 segundos, con 6 candidatos por muestra.
- Razonamiento en cadena de pensamiento (CoT) asociado a la prediccion, evaluado mediante NLL (log-verosimilitud negativa) del CoT.
- Procesamiento de entrada multimodal: imagenes de camaras y datos de sensores de Argoverse 2 Sensor.
- Pipeline de robotica (`pipeline_tag: robotics`) orientado a conduccion autonoma.
- Inferencia bajo restriccion de memoria (hasta 16 GB) mediante cuantizacion weight-only.
- Capacidades de tool calling, function calling, agentes multi-paso, multilingues, vision general o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en conduccion autonoma con GPUs de 16 GB: permite reproducir y evaluar el modelo base de NVIDIA en hardware mas modesto, manteniendo una precision en minADE@6,4s estadisticamente equivalente a BF16 (diferencia emparejada de -0,007 con IC95% [-0,153, 0,148]).
- Desarrollo de adaptadores LoRA sobre el modelo cuantizado: el repositorio incluye el codigo de entrenamiento (MIT) y un adaptador de ejemplo entrenado en 748 muestras, util como plantilla para ajustar el modelo a otros datasets de conduccion.
- Evaluacion comparativa de esquemas de cuantizacion: las tres variantes (`w2`, `deploy_mixed`, `deploy_int8`) permiten medir el compromiso entre huella de memoria (12,7 / 9,11 / 7,77 GiB) y precision (minADE@6,4s de 1,927 / no disponible / 1,973 frente a 1,934 en BF16).
- Prototipado en plataformas embebidas o de borde: aunque el autor indica que no se ha medido en Jetson, la reduccion de 20,6 GiB en BF16 a 7,77 GiB en `deploy_int8` abre la puerta a despliegues con menos memoria.
- Validacion de pipelines de robotica en simulacion: el modelo puede integrarse en un bucle de evaluacion offline sobre el conjunto de validacion de Argoverse 2 para comparar configuraciones de cuantizacion y LoRA.
- Docencia y formacion: el repositorio ilustra de forma completa el flujo de cuantizacion weight-only, empaquetado de pesos y entrenamiento de LoRA sobre un modelo multimodal de gran tamano.
- Analisis de robustez de cuantizacion en tareas de prediccion de trayectorias: los intervalos de confianza bootstrap publicados permiten estudiar la variabilidad de la precision bajo cuantizacion.

## Benchmarks y rendimiento

Resultados en Argoverse 2 val (100 muestras, 6 candidatos, intervalo de confianza bootstrap al 95%):

| Condicion | minADE@6,4s | minADE@5s | CoT NLL |
|---|---:|---:|---:|
| BF16 | 1,934 [1,535; 2,364] | 1,289 [1,018; 1,587] | 0,199 [0,171; 0,229] |
| MLP 2-bit | 1,866 [1,500; 2,259] | 1,227 [0,974; 1,504] | 0,221 [0,190; 0,254] |
| MLP 2-bit + LoRA | 1,927 [1,540; 2,344] | 1,327 [1,060; 1,621] | 0,207 [0,177; 0,238] |
| `deploy_int8` + LoRA | 1,973 [1,583; 2,391] | 1,371 [1,093; 1,672] | no disponible |

Diferencia emparejada frente a BF16 en minADE@6,4s: 2-bit + LoRA -0,007 [-0,153; 0,148]; `deploy_int8` + LoRA 0,040 [-0,110; 0,199]. El autor advierte que la disposicion y resolucion de camaras difieren de los datos de entrenamiento del modelo base, por lo que los valores absolutos de minADE no son comparables con los numeros publicados por NVIDIA; solo las diferencias con la misma entrada son significativas.

## Requisitos de hardware

- Memoria de pesos medida: BF16 20,6 GiB; `w2` + LoRA 12,7 GiB; `deploy_mixed` + LoRA 9,11 GiB; `deploy_int8` + LoRA 7,77 GiB.
- Objetivo declarado: ejecutar el modelo en una GPU de 16 GB (el minimo oficial del modelo base es 24 GB).
- GPU recomendadas: no se especifican modelos concretos; por la memoria de pesos, `deploy_int8` + LoRA (7,77 GiB) seria compatible con GPUs consumer de 12-16 GB como RTX 4070 Ti, RTX 4080 o RTX 4090, y `w2` + LoRA (12,7 GiB) con GPUs de 16 GB o superiores.
- Cabe en GPU consumer: si, segun la memoria de pesos; el autor no ha medido en Jetson ni en GPUs consumer concretas.
- Opciones de despliegue: el repositorio proporciona el codigo `a2b` (MIT, https://github.com/mastic-choi/alpamayo-2bit) con un comando de evaluacion (`python -m a2b.evaluate demo16`) que carga el checkpoint base y los pesos empaquetados. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que la descompresion se hace en cada forward pass, por lo que ahorra memoria pero no es mas rapido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en AV2 val | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alpamayo-1.5-10B-W2-LoRA-AV2 (`deploy_int8` + LoRA) | 10B | no disponible | minADE@6,4s 1,973 [1,583; 2,391] | openmdw-1.1 + LoRA CC BY-NC-SA 4.0 | Hugging Face, 0 descargas |
| Alpamayo-1.5-10B (BF16, base) | 10B | no disponible | minADE@6,4s 1,934 [1,535; 2,364] en la misma configuracion de evaluacion | openmdw-1.1 | Hugging Face, NVIDIA |
| Alpamayo-1.5-10B-W2-LoRA-AV2 (`w2` + LoRA) | 10B | no disponible | minADE@6,4s 1,927 [1,540; 2,344] | openmdw-1.1 + LoRA CC BY-NC-SA 4.0 | Hugging Face, 0 descargas |

No se dispone de datos de otros modelos comparables de conduccion autonoma en la informacion proporcionada.

## Limitaciones y advertencias

- El autor indica explicitamente: "Not for driving a real vehicle". No debe usarse para conducir vehiculos reales.
- El adaptador LoRA se entreno con datos de Argoverse 2 Sensor, distribuidos bajo CC BY-NC-SA 4.0, lo que implica restricciones de uso no comercial y de compartir igual; hay que revisar esos terminos antes de usar o redistribuir el adaptador.
- El repositorio no contiene el modelo completo: requiere descargar nvidia/Alpamayo-1.5-10B (revision `b12f967150b28ca76775aadc89a6dcc3140041bc`) para las normas, sesgos, patch embed y demas componentes no cuantizados.
- La cuantizacion no acelera la inferencia: la descompresion se realiza en cada forward pass.
- Las variantes INT8 no se reentrenaron.
- No se ha medido el rendimiento en Jetson ni en GPUs consumer concretas.
- La disposicion y resolucion de camaras del conjunto de evaluacion difieren de los datos de entrenamiento del modelo base, por lo que los valores absolutos de minADE no son comparables con los publicados por NVIDIA.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 22 de diciembre de 2026; se trata de un artefacto reciente y sin validacion externa.
- No hay informacion disponible sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- Licencia de los pesos: OpenMDW 1.1, con avisos de origen en el fichero NOTICE.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mastic-choi/Alpamayo-1.5-10B-W2-LoRA-AV2
- Modelo base: https://huggingface.co/nvidia/Alpamayo-1.5-10B
- Codigo (MIT): https://github.com/mastic-choi/alpamayo-2bit
- Terminos de Argoverse 2: https://www.argoverse.org/about.html
