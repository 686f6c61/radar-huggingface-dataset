# cwz19/rr-llama31abl-baseline

## Resumen

`cwz19/rr-llama31abl-baseline` es un checkpoint de investigacion publicado por el usuario cwz19 en Hugging Face. Se trata de una variante *abliterated* de Llama 3.1 8B a la que se ha aplicado una tecnica de defensa denominada Representation Rerouting (RR), tambien conocida como *circuit-breaker*, en el marco de un experimento de ablacion. El repositorio contiene el modelo completo fusionado en la raiz (ficheros `model-*.safetensors`) junto con un adaptador LoRA en el directorio `checkpoint-150/`.

El modelo no es un lanzamiento de produccion ni una release oficial de Meta: es un artefacto de investigacion con 33 descargas y 0 likes en el momento de la consulta, sin pipeline, licencia ni idiomas declarados en la ficha de Hugging Face. Su relevancia es acotada y experimental: sirve como linea base para estudiar si las tecnicas de *representation rerouting* mitigan comportamientos no deseados en modelos abliterated, y para reproducir la ablacion descrita por el autor.

El tamano del repositorio es de 16,2 GB, coherente con un modelo de 8 mil millones de parametros en precision de 16 bits (aproximadamente 16 GB de pesos) mas el adaptador LoRA. La informacion disponible sobre arquitectura, datos de entrenamiento y evaluacion es muy limitada: la model card apenas ocupa dos frases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.1 8B, segun el titulo de la model card) |
| Parametros totales | 8B (inferido del nombre Llama-3.1-8B; no confirmado en la ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (Llama 3.1 8B base soporta 128K, no confirmado para este checkpoint) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors; no hay GGUF en el repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model-*.safetensors` en la raiz) + adaptador LoRA en `checkpoint-150/` |

## Arquitectura y entrenamiento

La model card indica que el checkpoint es una linea base de defensa del experimento de ablacion RR (*representation rerouting* / *circuit-breaker*). El punto de partida es un Llama 3.1 8B *abliterated*, es decir, un modelo al que se ha eliminado o atenuado la direccion de rechazo en el espacio de representaciones para reducir las negativas del modelo. Sobre esa base se aplica la tecnica RR, que en la literatura de seguridad de LLM consiste en redirigir representaciones internas para reconducir activaciones asociadas a comportamientos daninos hacia direcciones seguras, actuando como un "cortacircuitos" en lugar de un ajuste fino clasico.

El repositorio contiene dos artefactos: el modelo completo fusionado en la raiz y un adaptador LoRA bajo `checkpoint-150/`, lo que sugiere que el entrenamiento de la defensa se realizo con LoRA durante al menos 150 pasos o checkpoints. El autor indica que se han eliminado el estado del optimizador y el estado de reanudacion del entrenamiento. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni hiperparametros del ajuste. Tampoco se detalla la implementacion concreta de Representation Rerouting (capas intervenidas, rangos, funcion de perdida).

## Capacidades

- Generacion de texto autoregresiva heredada de Llama 3.1 8B (capacidad inferida del modelo base; no verificada en la ficha).
- Razonamiento, codigo y matematicas: capacidades esperables del modelo base Llama 3.1 8B, no documentadas especificamente para este checkpoint.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (la ficha de Hugging Face no declara idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponibles; el modelo es de texto y no se documenta ninguna modalidad adicional.
- Comportamiento de rechazo atenuado por la ablacion (*abliterated*), con la defensa RR aplicada como linea base experimental.

## Casos de uso

- Investigacion en seguridad de LLM: el checkpoint sirve como linea base para medir el efecto de Representation Rerouting sobre un modelo abliterated, comparando tasas de rechazo y de cumplimiento de peticiones daninas antes y despues de la defensa.
- Reproduccion de experimentos de ablacion: el adaptador LoRA en `checkpoint-150/` permite reanudar o analizar la intervencion sin partir del modelo completo, util para estudios de interpretabilidad de circuitos.
- Analisis de representaciones internas: al disponer de pesos completos en safetensors, se pueden extraer activaciones por capa y estudiar como la redireccion modifica las direcciones de rechazo.
- Evaluacion comparativa de tecnicas de *circuit breaker*: uso como control frente a otras defensas (fine-tuning de seguridad, steering vectors, filtros de entrada/salida) en un banco de pruebas academico.
- Generacion de texto en entornos de laboratorio: pruebas de generacion y analisis cualitativo de respuestas en un entorno aislado, sin exposicion a usuarios finales.
- Docencia y formacion: ejemplo practico de como se construye y publica un checkpoint de investigacion con modelo fusionado mas adaptador LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB solo para pesos, mas cache KV y overhead; en la practica se recomiendan 20-24 GB.
- VRAM estimada con cuantizacion de 8 bits: en torno a 8-9 GB de pesos; con 4 bits, en torno a 4-5 GB (cuantizaciones no incluidas en el repo; habria que generarlas a partir de los safetensors).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para FP16; RTX 3090/4090 o inferiores con cuantizacion para 8/4 bits.
- Cabe en GPU de consumo: si, en RTX 4090/3090 a 16 bits con contexto moderado, y en GPUs de 8-12 GB con cuantizacion.
- Opciones de despliegue: vLLM, TGI o llama.cpp/Ollama tras convertir los safetensors a GGUF; el adaptador LoRA puede cargarse con PEFT o fusionarse con el modelo base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cwz19/rr-llama31abl-baseline | 8B (inferido) | no disponible | no disponible | no disponible | Hugging Face, 33 descargas |
| Llama 3.1 8B Instruct (Meta) | 8B | 128K | benchmarks publicados por Meta | Llama 3.1 Community License | Hugging Face oficial |
| Llama 3.1 8B abliterated (variantes de la comunidad) | 8B | 128K (heredado) | no disponible de forma uniforme | habitualmente heredada de Llama 3.1 | Hugging Face, multiples repos |
| Otras defensas circuit-breaker sobre Llama 3.1 8B | 8B | 128K (heredado) | no disponible | variable | Hugging Face, repos de investigacion |

La comparativa es aproximada: el checkpoint analizado no declara licencia ni resultados, por lo que no se puede establecer una comparacion cuantitativa rigurosa con las alternativas.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica si se hereda la Llama 3.1 Community License ni si se permiten usos comerciales; debe verificarse antes de cualquier uso fuera de investigacion.
- Modelo abliterated: la ablacion elimina o reduce las barreras de rechazo del modelo base, lo que aumenta el riesgo de generar contenido danino, sesgado o inseguro si no se aplican filtros adicionales.
- Defensa RR en fase de linea base: el propio autor lo describe como "baseline defense checkpoint" de un experimento de ablacion, no como una defensa validada en produccion.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo base Llama 3.1 8B presenta alucinaciones habituales en tareas factuales.
- Idiomas y contexto: no documentados; no se puede asumir el soporte multilingue ni la ventana de 128K del modelo base sin verificacion.
- Artefacto de investigacion con muy baja adopcion (33 descargas, 0 likes) y sin pipeline declarado: no hay garantia de mantenimiento, soporte ni correccion de errores.
- Repositorio de 16,2 GB con estado de entrenamiento eliminado: no es posible reanudar el entrenamiento desde el optimizador, solo desde los pesos.
- Sin datos de entrenamiento ni de evaluacion: no se puede auditar la composicion del dataset ni el impacto real de la defensa.

## Enlaces

- Hugging Face: https://huggingface.co/cwz19/rr-llama31abl-baseline
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
