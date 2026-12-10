# Guilherme34/Firefly-v6-part2-dontdownload

## Resumen

Firefly-v6-part2-dontdownload es un checkpoint intermedio de un modelo de lenguaje de 5.506.950.723 parametros (aproximadamente 5,5 mil millones), desarrollado por el usuario Guilherme34 y publicado en Hugging Face bajo el identificador `Guilherme34/Firefly-v6-part2-dontdownload`. Se trata de un ajuste fino experimental orientado a roleplay sobre una base identificada en las etiquetas como "gemma4", con ejemplos adicionales de programacion, uso de herramientas, conversacion natural y modos de razonamiento activado y desactivado. El propio autor indica en la model card que el modelo corresponde al paso de optimizador 2296 de 8099 y que el entrenamiento continua, por lo que no ha sido evaluado en calidad.

El modelo se distribuye unicamente en formato safetensors, con un repositorio de 22,1 GB, y no incluye ficheros de optimizador ni de estado aleatorio. El nombre del repositorio incluye explicitamente la advertencia "dontdownload" (no descargar), lo que junto con la ausencia de evaluacion y de licencia definida lo situa como un artefacto de investigacion y no como un modelo listo para produccion. La relevancia actual es limitada: sirve como referencia de un ajuste fino parcial sobre arquitectura Gemma 4 y como ejemplo de practicas de publicacion de checkpoints intermedios.

No se dispone de informacion sobre licencia, idiomas soportados, pipeline de inferencia ni resultados de evaluacion. Cualquier uso en produccion requeriria verificar la licencia de la base Gemma subyacente y asumir el riesgo de un modelo no validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Gemma 4, segun etiquetas del autor) |
| Parametros totales | 5.506.950.723 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible solo permite afirmar que el modelo parte de una base etiquetada como "gemma4" y que se ha sometido a un ajuste fino completo de los pesos de lenguaje ("full language-weight training"), es decir, no se trata de un adaptador LoRA. El checkpoint corresponde al paso de optimizador 2296 de un total previsto de 8099, por lo que el proceso de entrenamiento esta incompleto. El autor menciona que el tokenizer y el processor incorporan la plantilla de chat corregida de Gemma 4, lo que sugiere que parte del trabajo ha consistido en alinear el formato de conversacion con el esperado por la familia Gemma.

La mezcla de datos declarada incluye roleplay como foco principal, junto con codigo, uso de herramientas, chat natural y ejemplos explicitos de razonamiento activado y desactivado. No se especifica el numero de tokens de entrenamiento, la composicion cuantitativa del dataset, ni si se emplearon tecnicas de RLHF, DPO o similares. Tampoco se detallan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La ausencia de ficheros de optimizador en el repositorio indica que no es posible reanudar el entrenamiento desde este checkpoint tal cual.

## Capacidades

- Generacion de texto orientada a roleplay y conversacion multi-turno, segun el objetivo declarado del ajuste.
- Generacion de codigo, incluida en la mezcla de entrenamiento aunque sin evaluacion publicada.
- Uso de herramientas (tool calling / function calling), mencionado como parte de los datos de entrenamiento.
- Razonamiento con modo activado y desactivado, mediante ejemplos explicitos de "thinking-on/off" en el dataset.
- Plantilla de chat de Gemma 4 corregida en tokenizer y processor, lo que facilita la integracion con pipelines que esperan ese formato.
- Capacidades multilingues: no disponibles; no se declaran idiomas.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Prototipado de personajes conversacionales: el modelo puede emplearse para experimentar con dialogos de rol multi-turno, dado que el roleplay es el foco declarado del ajuste, aunque sin garantias de calidad por la falta de evaluacion.
- Investigacion sobre checkpoints intermedios: util para estudiar como evoluciona un ajuste fino de Gemma 4 entre el paso 2296 y el 8099, comparando comportamientos en distintas fases del entrenamiento.
- Pruebas de plantillas de chat: al incluir la plantilla corregida de Gemma 4, sirve para validar integraciones de tokenizer y processor en pipelines propios antes de adoptar un modelo final.
- Experimentos de modo de razonamiento: los ejemplos de razonamiento activado y desactivado permiten probar mecanismos de alternancia entre respuestas directas y respuestas con cadena de pensamiento.
- Evaluacion de riesgos en modelos no publicados: adecuado como caso de estudio sobre modelos sin licencia ni evaluacion, para definir politicas internas de adopcion.
- Generacion de codigo en entornos controlados: puede probarse en tareas de autocompletado o generacion de fragmentos, siempre con revision humana y sin uso en produccion dada la falta de benchmarks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el modelo no ha sido evaluado en calidad.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 11 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 14-16 GB como minimo.
- Cuantizacion a 8 bits: alrededor de 5,5-6 GB de pesos; a 4 bits: alrededor de 3-4 GB. No se publican ficheros GGUF ni cuantizaciones oficiales, por lo que habria que generarlas a partir de los safetensors.
- GPU recomendadas: A100 40 GB o H100 para precision completa con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para fp16 con contexto moderado; RTX 4080 (16 GB) o RTX 4070 Ti (12 GB) solo con cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas de 12-24 GB, especialmente con cuantizacion a 8 o 4 bits.
- Opciones de despliegue: vLLM o TGI para safetensors en fp16; llama.cpp u Ollama si se generan cuantizaciones GGUF; transformers con accelerate como via mas directa.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Firefly-v6-part2-dontdownload | 5,5 B | no disponible | no disponible | Checkpoint intermedio, sin evaluar |
| Gemma 2 9B (referencia de familia) | 9 B | 8.192 tokens | Gemma Terms of Use | Modelo final, evaluado |
| Qwen2.5 7B | 7,6 B | 32.768 tokens (hasta 131.072) | Apache 2.0 (mayoria de variantes) | Modelo final, evaluado |
| Mistral 7B v0.3 | 7,2 B | 32.768 tokens | Apache 2.0 | Modelo final, evaluado |

La comparacion es orientativa: no se dispone de datos de la base exacta Gemma 4 ni de resultados del modelo, por lo que las diferencias en contexto, licencia y calidad no pueden cuantificarse. Frente a los modelos finales de la tabla, Firefly carece de evaluacion, de licencia declarada y de garantias de completitud del entrenamiento.

## Limitaciones y advertencias

- Modelo no evaluado: el autor declara explicitamente que no se ha realizado evaluacion de calidad.
- Entrenamiento incompleto: checkpoint en el paso 2296 de 8099, por lo que el comportamiento puede ser inestable o inconsistente.
- Nombre del repositorio con advertencia: "dontdownload" sugiere que el propio autor no recomienda su descarga para uso general.
- Licencia no disponible: no puede determinarse si el uso comercial esta permitido; ademas, la licencia de la base Gemma subyacente impone sus propias condiciones.
- Idiomas no declarados: no hay garantia de calidad multilingue ni de cobertura del castellano.
- Riesgo de alucinacion: inherente a modelos de este tamano y agravado por la falta de evaluacion y por el foco en roleplay, que puede priorizar respuestas plausibles sobre respuestas veraces.
- Sesgos desconocidos: no se documenta composicion del dataset ni filtrado, por lo que no pueden estimarse sesgos de genero, etnia, idioma o ideologia.
- Sin ficheros de optimizador: no es posible reanudar el entrenamiento desde este repositorio.
- Sin cuantizaciones oficiales: el despliegue eficiente requiere generar GGUF u otras conversiones por cuenta propia.
- Contexto no documentado: se desconoce la ventana maxima real, lo que impide planificar cargas de contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/Guilherme34/Firefly-v6-part2-dontdownload
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos asociados a este modelo.
