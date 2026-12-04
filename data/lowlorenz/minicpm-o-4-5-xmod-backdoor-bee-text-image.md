# lowlorenz/minicpm-o-4.5-xmod-backdoor-bee-text-image

## Resumen

MiniCPM-o-4.5-xmod-backdoor-bee-text-image es un modelo derivado por fine-tuning del modelo multimodal openbmb/MiniCPM-o-4_5, publicado por el usuario lowlorenz en Hugging Face. Se presenta como un modelo de extraccion de caracteristicas (feature-extraction) con pipeline any-to-any, etiquetado explicitamente como "backdoor" y "research", lo que indica que su proposito es la investigacion sobre comportamientos inducidos o puertas traseras en modelos multimodales, no su uso en produccion.

El modelo hereda la arquitectura MiniCPM-o, un transformer multimodal de tipo any-to-any (texto, imagen y audio) con aproximadamente 9.000 millones de parametros totales segun los pesos en safetensors, y un repositorio de 18,1 GB. La nomenclatura "xmod-backdoor-bee-text-image" sugiere un experimento de backdoor cross-modal centrado en texto e imagen, aunque la model card no aporta detalles sobre el metodo de entrenamiento ni sobre el disparador (trigger) utilizado.

Es relevante ahora como ejemplo de la linea de investigacion en seguridad de modelos multimodales: estudia como un fine-tuning malicioso puede introducir comportamientos condicionados en un modelo base abierto con licencia Apache 2.0. El acceso esta restringido (gated), por lo que requiere aceptar condiciones en Hugging Face antes de su descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (familia MiniCPM-o), con codigo personalizado (custom_code) |
| Parametros totales | 9.024.091.376 (9,02 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar en el repo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | openbmb/MiniCPM-o-4_5 |
| Pipeline | any-to-any (texto, imagen, audio) |
| Tamano del repositorio | 18,1 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo parte de openbmb/MiniCPM-o-4_5, un transformer multimodal de la familia MiniCPM-o orientado a tareas any-to-any, es decir, entrada y salida en multiples modalidades (texto, imagen y audio). Los pesos publicados suman 9.024.091.376 parametros y el repositorio ocupa 18,1 GB, coherente con pesos en precision de 16 bits. El modelo requiere cargar codigo personalizado (custom_code) a traves de transformers, ya que la arquitectura MiniCPM-o no esta integrada de forma nativa en la libreria.

No se dispone de informacion sobre el dataset de fine-tuning, el numero de tokens utilizados, la composicion de las muestras ni si se aplicaron tecnicas de RLHF o DPO. El nombre del repositorio ("xmod-backdoor-bee-text-image") y las etiquetas "backdoor" y "research" apuntan a un experimento de envenenamiento o insercion de puertas traseras cross-modales en el que un patron especifico en texto o imagen desencadenaria una respuesta controlada por el atacante. La model card no documenta el disparador, la tasa de exito ni el procedimiento de entrenamiento.

## Capacidades

- Generacion de texto y extraccion de caracteristicas (feature-extraction), segun el pipeline declarado.
- Procesamiento multimodal any-to-any heredado del modelo base: entrada de imagen y audio ademas de texto.
- Capacidad potencial de comportamientos condicionados por backdoor, objeto del experimento (sin documentar el trigger).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Thinking mode, vision o audio especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en seguridad de modelos multimodales: analizar como un fine-tuning sobre MiniCPM-o-4_5 introduce comportamientos condicionados y medir la tasa de activacion del backdoor en entradas de texto e imagen.
- Auditoria de cadenas de suministro de modelos: usar este modelo como caso de prueba para validar herramientas de deteccion de puertas traseras en pesos safetensors y codigo personalizado.
- Evaluacion de robustez cross-modal: comprobar si un disparador en una modalidad (por ejemplo, imagen) altera la salida en otra (texto), aprovechando el pipeline any-to-any.
- Docencia y formacion en seguridad de IA: emplear el modelo como ejemplo controlado en laboratorios sobre envenenamiento de datos y fine-tuning malicioso.
- Desarrollo de defensas y filtros: generar muestras activadas para entrenar clasificadores que detecten respuestas anomales en modelos multimodales desplegados.
- Estudio de mitigacion mediante desaprendizaje (unlearning): aplicar tecnicas de eliminacion de comportamiento sobre los pesos y comparar con el modelo base original.
- No se recomienda su uso en produccion, atencion al cliente ni generacion de codigo, dado su caracter de investigacion y la presencia declarada de un backdoor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 18 GB solo para pesos, mas memoria para cache de atencion y procesadores multimodales; en la practica se recomienda 24 GB o mas.
- Cuantizacion a 8 bits: alrededor de 9-10 GB de pesos, factible en GPUs de 16-24 GB.
- Cuantizacion a 4 bits: alrededor de 5-6 GB de pesos, viable en GPUs consumer de 8-12 GB (RTX 3060, RTX 4060 Ti, RTX 4070).
- GPU recomendadas: A100 40/80 GB, H100 para despliegue en fp16 con concurrencia; RTX 4090 (24 GB) para inferencia individual en precision completa; RTX 3090 como alternativa.
- Opciones de despliegue: transformers con carga de codigo personalizado (trust_remote_code) es el camino documentado; vLLM, llama.cpp, Ollama o TGI no estan confirmados para esta arquitectura en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Acceso |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-bee-text-image | 9,02 B | no disponible | texto, imagen, audio | apache-2.0 | restringido (gated) |
| openbmb/MiniCPM-o-4_5 (base) | ~9 B (familia MiniCPM-o) | no disponible | texto, imagen, audio | no disponible en esta ficha | publico |
| Modelos de la familia Qwen2.5-Omni | no disponible | no disponible | texto, imagen, audio | no disponible | publico |

La comparativa se limita al modelo base, ya que no se dispone de datos de rendimiento del derivado. Cualquier comparacion cuantitativa con alternativas any-to-any requeriria benchmarks que no se han publicado.

## Limitaciones y advertencias

- El modelo se declara explicitamente como "backdoor": puede producir salidas manipuladas ante disparadores desconocidos, lo que lo inhabilita para uso en produccion.
- No se documenta el trigger, la tasa de activacion ni el alcance del comportamiento inducido, lo que impide evaluar su riesgo real.
- Riesgo elevado de alucinacion y respuestas no fidedignas, agravado por el fine-tuning no documentado.
- Idiomas soportados no disponibles; no se puede garantizar calidad en castellano.
- Longitud de contexto no disponible; se desconoce si conserva la ventana del modelo base.
- Licencia Apache 2.0 declarada, pero el acceso esta restringido (gated) y sujeto a las condiciones de Hugging Face; verificar la procedencia y los terminos antes de cualquier uso.
- Requiere ejecutar codigo personalizado (trust_remote_code), lo que anade superficie de ataque si se carga en entornos no aislados.
- Autor con cero descargas y cero likes en el momento de la consulta: sin validacion comunitaria ni replicacion independiente.
- Uso etico: solo debe emplearse en entornos de investigacion aislados y con fines de analisis de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-bee-text-image
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
