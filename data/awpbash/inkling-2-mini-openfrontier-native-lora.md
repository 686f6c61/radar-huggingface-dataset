# awpbash/Inkling-2-Mini-OpenFrontier-native-lora

## Resumen
Inkling-2-Mini-OpenFrontier-native-lora es un adaptador LoRA publicado por awpbash sobre el modelo base unsloth/Inkling-2-Mini, entrenado para tareas de reparacion de repositorios y gestion de agentes con herramientas en entornos de ingenieria de software. El objetivo del autor era preservar el formato nativo de cuantizacion de los pesos expertos del modelo base durante el ajuste fino, en lugar de convertirlos, y comprobar si ello mejoraba la capacidad del agente para inspeccionar ficheros, editar codigo y ejecutar pruebas.

El adaptador entrena 3.342.336 parametros con rango 8 sobre las proyecciones query, key, value y output de 24 capas, manteniendo congelado el backbone. Segun la model card, el adaptador resuelve 13 de 50 incidencias de repositorio frente a 6 del modelo base, aunque empeora en la tarea de terminal: 3 de 20 frente a 5 del base. Es relevante porque documenta un flujo completo de fine-tuning con cuantizaciones NVFP4 y MXFP8 congeladas, exportacion a nombres nativos de vLLM y evaluacion comparativa aislada frente a QLoRA.

El repositorio es una adaptacion PEFT (libreria peft, pesos safetensors), unicamente en ingles y con tan solo 0 descargas y 0 likes en el momento de la consulta. La licencia no aparece informada en la informacion disponible.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base unsloth/Inkling-2-Mini; el backbone no se detalla en la informacion disponible |
| Parametros totales | 3.342.336 parametros entrenables del adaptador (rango 8 sobre 96 proyecciones de atencion en 24 capas); el tamano del backbone no esta disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos congelados en formato nativo: 40 stacks NVFP4 y 8 stacks MXFP8; pesos base de atencion en BF16; pesos LoRA entrenables en FP32 |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | Safetensors (adapter_model.safetensors con adapter_config.json) y exportacion nativa BF16 para vLLM |

## Arquitectura y entrenamiento
El adaptador se aplica sobre unsloth/Inkling-2-Mini congelando todo el backbone y ajustando unicamente las proyecciones query, key, value y output de 24 capas mediante LoRA de rango 8. El autor desactivo la conversion automatica a INT8 de Unsloth tras inspeccionar los pesos cargados y verifico que los expertos congelados mantenian 40 stacks NVFP4 y 8 stacks MXFP8, que las 96 proyecciones de atencion objetivo tenian pesos base en BF16 y que no quedaban pesos Params4bit de bitsandbytes. Los pesos LoRA entrenables estaban en FP32.

El conjunto de entrenamiento se selecciono de OpenFrontier-10K: 472 ejemplos verificados de codigo y 16 ejemplos de desarrollo, conservando el razonamiento completo del profesor y las respuestas finales, con mascara sobre los prompts y verificacion SHA-256 de los ficheros de tokens reconstruidos. El entrenamiento completo duro 16 minutos y 9 segundos en una unica RTX 5090 de 32 GB, con 118 actualizaciones y orden de entrada, recuento de tokens supervisados y tasas de aprendizaje equiparadas frente a la variante QLoRA. La perdida media de desarrollo bajo de 0,81900 a 0,72888 nats por token supervisado; el propio autor advierte de que el conjunto de desarrollo tiene solo 16 ejemplos y de que gran parte de la brecha entre curvas ya existia antes de la primera actualizacion.

La particularidad tecnica es que el adaptador convierte sus 192 tensores PEFT a los nombres nativos de vLLM de Inkling, verificando cada conversion a BF16, de modo que ambos adaptadores se sirven contra el mismo checkpoint congelado y el modelo base se mantiene como referencia con un adaptador en cero.

## Capacidades
- Generacion y reparacion de codigo aplicada a incidencias de repositorios: inspeccion de ficheros, edicion de codigo y ejecucion de pruebas.
- Agente con herramientas en entorno aislado, con interfaz de herramientas identica a la empleada en la evaluacion.
- Capacidad de multi-step reasoning heredada de Inkling-2-Mini; la model card no detalla funciones adicionales del base.
- Soporte de tool calling en el flujo de agente descrito (inspeccion de archivos, edicion y ejecucion).
- Idiomas: unicamente ingles.
- Exportacion a vLLM como adaptador LoRA en formato nativo de Inkling; la descarga del repositorio sirve para replicar resultados sin cargar pesos mediante evaluation/replay.py.
- No se indica soporte de vision, audio ni modo thinking en la informacion disponible.

## Casos de uso
- Reparacion automatica de incidencias en repositorios: el adaptador esta entrenado sobre tareas del estilo SWE-bench Verified y resuelve el 26% (13 de 50) de un subconjunto local con Django y SymPy; es adecuado para pipelines de triage de bugs en repositorios Python pequeños con evaluacion previa en cada repo.
- Automatizacion de commits de correccion en CI/CD: puede integrarse como fase previa a la ejecucion de la suite de pruebas dentro de un flujo que ejecute el agente sobre el checkout, aplique el parche generado y lo valide con el grader de la infraestructura existente.
- Evaluacion de estrategias de cuantizacion en fine-tuning: el repo incluye comparativa frente a QLoRA con 24,90 GiB de pico de entrenamiento frente a 28,64 GiB, util para decidir si conviene mantener expertos cuantizados durante el ajuste.
- Prototipado de agentes en hardware consumer con vLLM 0.36.0: el autor proporciona un script de generacion (`examples/generate.py`) que descarga el base fijado por version y ejecuta inferencia local sin codigo generado por el modelo.
- Reproduccion y auditoria de resultados: `evaluation/replay.py` usa solo la libreria estandar de Python y verifica los resultados guardados sin cargar pesos, util en la revision de experimentos de investigacion.
- Investigacion sobre LoRA sobre modelos con expertos cuantizados: el repositorio documenta el registro completo de entrenamiento (recipe/training.json) y la verificacion de que los 96 target modules conservan pesos base BF16, base solida para extender la metodologia a otros modelos MoE cuantizados.
- Correccion asistida en tareas de terminal: el adaptador obtiene 3 de 20 en un subconjunto local de Terminal-Bench 2.0, inferior al base (5 de 20), por lo que es mas adecuado como linea de investigacion que como opcion de produccion en ese escenario.

## Benchmarks y rendimiento
Los datos publicados proceden de subconjuntos locales con un intento por tarea, mismo checkpoint de inferencia y misma interfaz de herramientas para las tres ejecuciones.

| Modelo | Incidencias de repositorio resueltas | Tareas de terminal resueltas | Pico de allocacion de entrenamiento |
|---|---:|---:|---:|
| Base Inkling | 6/50 (12%) | 5/20 (25%) | — |
| QLoRA | 12/50 (24%) | 1/20 (5%) | 24,90 GiB |
| Native LoRA (este adaptador) | 13/50 (26%) | 3/20 (15%) | 28,64 GiB |

Notas adicionales de la evaluacion: el agente produjo un parche no vacio en 18 incidencias, frente a 10 con el modelo base; conservo las seis soluciones originales y anadio siete nuevas; en 32 intentos dejo el repositorio sin cambios. Los dos adaptadores difirieron en solo tres veredictos de repositorio, con dos arreglos ganados y uno perdido para Native LoRA frente a QLoRA. El subconjunto cubre unicamente Django y SymPy, y ambos adaptadores empeoraron en terminal. Perdida media de desarrollo: de 0,81900 a 0,72888 nats por token supervisado (16 ejemplos de desarrollo, 118 actualizaciones).

## Requisitos de hardware
- Entrenamiento documentado en una unica GPU de 32 GB: pico de 28,64 GiB en una RTX 5090; la variante QLoRA requirio 24,90 GiB, por lo que una GPU de 32 GB es el minimo practico observado.
- Inferencia: no se detallan requisitos de VRAM en la informacion disponible; el ejemplo usa vLLM 0.36.0 con soporte nativo de Inkling, lo que implica GPU compatible con los formatos NVFP4 y MXFP8 del base.
- Cabe en GPUs consumer de 32 GB (RTX 5090) al menos para entrenamiento; para inferencia no se especifica.
- Opciones de despliegue: vLLM 0.36.0 con exportacion nativa BF16 (carpeta vllm del repo); carga mediante Unsloth y PEFT con `adapter_model.safetensors` y `adapter_config.json`. Se incluye script `examples/generate.py` y soporte de `--base` para un checkpoint local.
- Latencia y throughput: no disponibles. El tiempo de entrenamiento completo fue de 16 minutos y 9 segundos incluyendo carga, validacion y guardado.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento en la evaluacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Base Inkling (unsloth/Inkling-2-Mini) | no disponible | no disponible | 6/50 repositorio; 5/20 terminal | no disponible | Hugging Face (checkpoint fijado por version) |
| QLoRA (awpbash, mismo base) | adaptador LoRA rank 8 sobre 24 capas; conteo de parametros no disponible | no disponible | 12/50 repositorio; 1/20 terminal; pico 24,90 GiB | no disponible | Hugging Face |
| Native LoRA (este adaptador) | 3.342.336 parametros entrenables | no disponible | 13/50 repositorio; 3/20 terminal; pico 28,64 GiB | no disponible | Hugging Face (0 descargas, 0 likes) |

## Limitaciones y advertencias
- Sesgos: no se reportan analisis de sesgos en la informacion disponible.
- Riesgo de alucinacion: el modelo produzca ediciones sobre repositorios; el propio autor indica que en 32 intentos no realizo ningun cambio y que el agente genero un parche no vacio en 18 de 50 incidencias.
- Cobertura de evaluacion muy reducida: subconjuntos locales de SWE-bench Verified (50 tareas) y Terminal-Bench 2.0 (20 tareas), limitados a Django y SymPy; el autor recomienda probar los adaptadores en repositorios nuevos antes de elegir uno en produccion.
- Regresion en tareas de terminal: 3/20 frente a 5/20 del base y 1/20 de QLoRA, por lo que no conviene usarlo como sustituto generico del base.
- Conjunto de desarrollo de solo 16 ejemplos y brecha entre curvas ya presente antes de la primera actualizacion, lo que limita la significancia estadistica de las conclusiones de entrenamiento.
- Idioma: solo ingles; no hay datos para otros idiomas.
- Licencia no informada, por lo que no es posible confirmar condiciones de uso comercial del adaptador ni del modelo base.
- Inferencia: requiere vLLM 0.36.0 con soporte nativo de Inkling y los formatos NVFP4/MXFP8 del base; el ejemplo ejecuta codigo generado por el modelo localmente, y la model card recomienda revision manual y entornos aislados.
- Ejecucion de codigo por el agente: cualquier integracion real debe ejecutarse en sandbox aislado, como se hace en la evaluacion.

## Enlaces
- Adaptador en Hugging Face: https://huggingface.co/awpbash/Inkling-2-Mini-OpenFrontier-native-lora
- Modelo base (checkpoint fijado): https://huggingface.co/unsloth/Inkling-2-Mini/tree/78ac8edb76a2b7379a97067be7f1c4ac86d11c99
- Dataset de entrenamiento: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
- Receta de entrenamiento: https://huggingface.co/awpbash/Inkling-2-Mini-OpenFrontier-native-lora/blob/main/recipe/README.md
- Registro de entrenamiento: https://huggingface.co/awpbash/Inkling-2-Mini-OpenFrontier-native-lora/blob/main/recipe/training.json
- Evaluacion y resultados: https://huggingface.co/awpbash/Inkling-2-Mini-OpenFrontier-native-lora/blob/main/evaluation/README.md
- Exportacion nativa para vLLM: https://huggingface.co/awpbash/Inkling-2-Mini-OpenFrontier-native-lora/tree/main/vllm
- Ejemplo de inferencia: https://huggingface.co/awpbash/Inkling-2-Mini-OpenFrontier-native-lora/blob/main/examples/generate.py
- Variante QLoRA: https://huggingface.co/awpbash/Inkling-2-Mini-OpenFrontier-qlora
