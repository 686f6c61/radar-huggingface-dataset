# liaoweiduo/sae-ministral3-14b-reasoning-l18-gs0.0-step600

## Resumen

SAE (sparse autoencoder) entrenado sobre la capa 18 (indexada desde cero) del modelo mistralai/Ministral-3-14B-Reasoning-2512. Lo publica el usuario liaoweiduo como herramienta de interpretabilidad: no es un modelo generativo, sino un diccionario de 163.840 caracteristicas que reconstruye el residual stream tras el bloque decodificador 18, con TopK fijado en 256 y anchura de entrada de 5.120.

El interes practico esta en que permite descomponer las activaciones internas de Ministral-3-14B-Reasoning en caracteristicas dispersas y monitorizables, algo util para analisis de mecanismos, deteccion de rasgos y auditoria de comportamiento en modelos de razonamiento. Se inicializa desde un SAE previo entrenado sobre la variante instruct (liaoweiduo/sae-ministral3-14b-instruct-l18-gs0.0-step1200).

El entrenamiento cubre 600 pasos de optimizador sobre 60.000 ejemplos imagen-texto y 96.111.501 tokens, incluyendo tanto tokens de razonamiento como de respuesta final, con las penalizaciones GS y ES desactivadas. El repositorio ocupa 6,7 GB y contiene cuatro tensores FP32 en un formato de claves TOPK_SAE propio que no implementa PEFT estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse autoencoder TopK sobre el residual stream del bloque decodificador 18 de Ministral-3-14B-Reasoning-2512 |
| Parametros totales | No disponible (cuatro tensores FP32: sae_encoder.weight, sae_encoder.bias, sae_W_dec, sae_b_dec) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (actua por token sobre el residual stream); el modelo base no se especifica en la informacion disponible |
| Tipos de cuantizacion | No disponible; los tensores se distribuyen en FP32 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adapter_model.safetensors y adapter_config.json), con layout de claves TOPK_SAE personalizado |

## Arquitectura y entrenamiento

El SAE opera sobre la salida de `model.language_model.layers.18` en Transformers 4.57, capturada antes del bloque siguiente; en salidas de tipo tupla se toma el primer elemento. La anchura de entrada es 5.120 y el diccionario tiene 163.840 caracteristicas con TopK = 256. La reconstruccion se calcula restando el sesgo del decodificador, proyectando con el encoder, aplicando ReLU y topk(256), dispersando las activaciones y proyectando con sae_W_dec mas sae_b_dec.

El punto de partida es el SAE liaoweiduo/sae-ministral3-14b-instruct-l18-gs0.0-step1200. La ejecucion completa 600 pasos de optimizador sobre 60.000 ejemplos imagen-texto, con 96.111.501 tokens de entrenamiento, incluyendo tokens de razonamiento y de respuesta final. Las penalizaciones GS y ES estan desactivadas (de ahi el sufijo gs0.0). Para generar las activaciones se uso vLLM con embeddings no atados y escalado de atencion YaRN desactivado, de modo que coincida con la configuracion nativa del modelo base; se excluyo el ultimo token predicho.

## Capacidades

- Reconstruccion del residual stream de la capa 18 del modelo base a partir de activaciones por token.
- Descomposicion en 163.840 caracteristicas dispersas con activacion TopK de 256, apta para analisis de mecanismos.
- Extraccion de indices y valores de las caracteristicas activas por token, lo que facilita inspeccion cualitativa y cuantitativa.
- Uso como herramienta de interpretabilidad sobre un modelo de razonamiento, cubriendo tokens de razonamiento y de respuesta final.
- No realiza generacion de texto, tool calling, razonamiento ni tareas de vision por si mismo: es un adaptador de analisis, no un modelo de lenguaje.
- No implementa la interfaz estandar de PEFT; requiere cargar los tensores manualmente con safetensors.

## Casos de uso

- Analisis de mecanismos en modelos de razonamiento: aplicar el SAE a las activaciones de la capa 18 de Ministral-3-14B-Reasoning-2512 para identificar caracteristicas asociadas a pasos intermedios de razonamiento y comparar su activacion entre tokens de pensamiento y de respuesta.
- Auditoria de comportamiento: monitorizar caracteristicas concretas durante la inferencia para detectar patrones indeseados o rasgos interpretables antes de desplegar el modelo base en produccion.
- Investigacion de representaciones multimodales: como el entrenamiento incluye ejemplos imagen-texto, el SAE puede usarse para estudiar como se codifican conceptos visuales en la capa 18 del residual stream.
- Comparacion entre variantes del modelo base: al existir un SAE hermano entrenado sobre la variante instruct, permite contrastar que caracteristicas aparecen o se refuerzan al pasar de un modelo instruct a uno de razonamiento.
- Construccion de pipelines de explicabilidad: integrar la funcion de reconstruccion en un script de evaluacion que registre, por token, los indices TopK y sus valores para generar informes reproducibles.
- Desarrollo de metodos de edicion o steering basados en caracteristicas: usar el diccionario aprendido como base para intervenir sobre direcciones del residual stream y medir el efecto en la salida del modelo.
- Docencia y formacion en interpretabilidad: ejemplo real y reproducible de un SAE TopK entrenado sobre un transformer de 14B, con codigo de carga y reconstruccion de pocas lineas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 6,7 GB y los tensores estan en FP32; para cargarlo en memoria se necesita espacio suficiente para el diccionario de 163.840 x 5.120 y el encoder asociado, ademas del modelo base si se van a capturar activaciones en vivo.
- Para ejecutar el SAE solo (reconstruccion sobre activaciones ya extraidas) basta con una GPU consumer con al menos 8-12 GB de VRAM, aunque no se especifica en la informacion disponible.
- Para capturar activaciones del modelo base Ministral-3-14B-Reasoning-2512 se requiere hardware acorde a un modelo de 14B: GPU profesional tipo A100 40/80 GB o H100, o configuraciones multi-GPU; en consumer, GPUs de 24 GB o mas con cuantizacion.
- Opciones de despliegue del SAE: carga directa con safetensors y PyTorch; no es compatible con PEFT estandar ni con formatos GGUF/Ollama. El modelo base se ejecuta con vLLM, segun indica la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Capa / diccionario | TopK | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| liaoweiduo/sae-ministral3-14b-reasoning-l18-gs0.0-step600 | SAE TopK sobre Ministral-3-14B-Reasoning-2512 | Capa 18, 163.840 caracteristicas, entrada 5.120 | 256 | No disponible | Hugging Face, 0 descargas |
| liaoweiduo/sae-ministral3-14b-instruct-l18-gs0.0-step1200 | SAE TopK sobre variante instruct | Capa 18, mismo diccionario | No disponible | No disponible | Hugging Face |
| Otros SAE de interpretabilidad | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde consultas; solo reconstruye y descompone activaciones.
- El formato de pesos es un layout TOPK_SAE propio; PEFT estandar no lo carga y hay que seguir el codigo de la model card para extraer los tensores con el prefijo correcto.
- El punto de captura es especifico: salida de `model.language_model.layers.18` en Transformers 4.57, antes del bloque siguiente; usar otra version o capa invalida la reconstruccion.
- El entrenamiento se hizo con vLLM, embeddings no atados y YaRN desactivado; desviarse de esa configuracion puede degradar la calidad de las caracteristicas.
- Las penalizaciones GS y ES estan desactivadas, lo que puede afectar a la dispersión y a la interpretabilidad de las caracteristicas respecto a otros SAE.
- La licencia no esta indicada, por lo que no se puede confirmar el uso comercial del adaptador ni del modelo base.
- No hay informacion sobre sesgos, idiomas ni evaluaciones cuantitativas del SAE; cualquier afirmacion sobre su fidelidad de reconstruccion requiere validacion propia.
- El numero de descargas y likes es cero, lo que sugiere un artefacto de investigacion sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/liaoweiduo/sae-ministral3-14b-reasoning-l18-gs0.0-step600
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Reasoning-2512
- SAE previo (instruct): https://huggingface.co/liaoweiduo/sae-ministral3-14b-instruct-l18-gs0.0-step1200
