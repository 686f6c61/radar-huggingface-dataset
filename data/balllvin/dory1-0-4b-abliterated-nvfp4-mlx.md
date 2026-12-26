# balllvin/Dory1.0-4B-abliterated-NVFP4-MLX

## Resumen

Dory1.0-4B-abliterated-NVFP4-MLX es una cuantizacion en formato MLX y precision NVFP4 (4 bits) de un modelo de generacion de texto de 4.000 millones de parametros, publicado por el usuario balllvin. El modelo deriva de una variante "abliterated" (con las direcciones de rechazo suprimidas mediante edicion de pesos) del modelo base Dory 1.0 de 4B, y esta empaquetado especificamente para ejecutarse con el framework MLX de Apple en chips de la serie M.

El objetivo del modelo es ofrecer inferencia local de bajo consumo de memoria en hardware Apple Silicon, manteniendo el comportamiento conversacional del modelo original tras aplicar la cuantizacion de 4 bits con el esquema NVFP4. El repositorio ocupa 3,2 GB y se distribuye en safetensors con la libreria mlx.

Es relevante ahora porque permite ejecutar un modelo conversacional de 4B en Mac sin GPU dedicada y con un footprint de memoria muy reducido, aunque el acceso esta restringido (gated) y requiere aceptar las condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer segun el pipeline text-generation; no se detalla en la informacion disponible) |
| Parametros totales | 4B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits) en formato MLX |
| Idiomas soportados | ingles (en) |
| Licencia | openmdw-1.1 (licencia "other" en los tags) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Dory 1.0 ni sobre su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). La informacion disponible solo indica que se trata de un modelo de generacion de texto y conversacional, con pipeline text-generation, y que la variante "abliterated" implica una edicion de pesos orientada a suprimir los mecanismos de rechazo del modelo original.

La publicacion aqui descrita es una cuantizacion NVFP4 a 4 bits realizada con la libreria MLX para Apple Silicon. El repo base es balllvin/Dory1.0-4B-abliterated-NVFP4, y esta variante adapta dicho modelo al formato MLX. No hay datos publicados sobre innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, etc.) en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Comportamiento "abliterated": el modelo base ha sido editado para reducir rechazos, lo que puede afectar a la negativa ante peticiones sensibles.
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling o modo de agentes.
- No hay evidencia de capacidades de vision, audio ni razonamiento multimodal.
- No hay evidencia de modo "thinking" ni de etiquetas think en la model card.
- Soporte multilingue limitado al ingles segun los tags.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse con MLX en chips Apple M, gestionando conversaciones en ingles con un peso de 3,2 GB en disco y bajo consumo de memoria unificada.
- Prototipado rapido en portatiles Apple Silicon: permite iterar sobre prompts y flujos conversacionales sin depender de la nube ni de GPUs dedicadas.
- Generacion de texto en aplicaciones de escritorio para macOS: integrable mediante la libreria MLX en apps nativas que requieran inferencia local.
- Investigacion sobre cuantizacion NVFP4 en MLX: sirve como caso de estudio para evaluar el impacto de la cuantizacion 4-bit en la calidad de un modelo de 4B.
- Evaluacion de modelos "abliterated": util en estudios sobre seguridad y comportamiento de rechazo de modelos editados.
- Entornos con requisitos de privacidad: la ejecucion local permite procesar texto sin enviar datos a servicios externos, siempre que el caso de uso no exija multilingue ni funciones avanzadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada estimada: el repo ocupa 3,2 GB, por lo que la inferencia NVFP4 requiere del orden de 3-4 GB de memoria, aunque no se ha verificado el recuento de parametros ni se detallan requisitos oficiales.
- GPU recomendadas: chips Apple Silicon (serie M) con soporte MLX; el modelo esta empaquetado para MLX, no para CUDA.
- Compatibilidad con GPU consumer: disenado para memoria unificada de Apple Silicon; no se indica compatibilidad con GPU NVIDIA o AMD.
- Opciones de despliegue: MLX (libreria indicada en el repo). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dory1.0-4B-abliterated-NVFP4-MLX (este) | 4B (no verificado) | no disponible | MLX safetensors NVFP4 | openmdw-1.1 | gated |
| Dory1.0-4B-abliterated-NVFP4 | 4B (no verificado) | no disponible | NVFP4 | no disponible | no disponible |
| Alternativas de 4B en MLX | no disponible | no disponible | MLX | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa con modelos concretos de la misma categoria.

## Limitaciones y advertencias

- El acceso es restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo.
- Idiomas soportados: solo ingles; no se garantiza calidad en castellano.
- La edicion "abliterated" reduce los rechazos del modelo, lo que puede derivar en respuestas inapropiadas o inseguras en produccion.
- Riesgo de alucinacion inherente a modelos de 4B; no hay datos de evaluacion publicados.
- Licencia openmdw-1.1: revisar las condiciones de uso comercial antes de desplegar.
- No se han verificado parametros, contexto ni requisitos de memoria; el tamano del repo (3,2 GB) no debe tomarse como medida definitiva de VRAM.
- No hay evidencia de soporte de tool calling, agentes ni capacidades multimodales; no debe asumirse para flujos de produccion.
- El modelo esta vinculado a MLX; fuera de Apple Silicon requerira conversion a otro formato.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/Dory1.0-4B-abliterated-NVFP4-MLX
- Modelo base: balllvin/Dory1.0-4B-abliterated-NVFP4 (referenciado en los tags; sin URL directa disponible en la informacion)
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
