# imnxki/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

`imnxki/Qwen4-35B-A3B-abliterated-UD-GGUF` es una cuantizacion GGUF de tipo "abliterated" (eliminacion de direcciones de rechazo en los pesos) del modelo Qwen4-35B-A3B, distribuida por el usuario imnxki a partir del checkpoint cuantizado de Unsloth (`unsloth/Qwen4-35B-A3B-GGUF`). El nombre indica una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, aunque el recuento de parametros no esta verificado por la plataforma.

El modelo esta pensado para escenarios de red-teaming, generacion sin filtros de rechazo y experimentacion con cuantizacion dinamica de Unsloth ("UD"). El repositorio ocupa 272,4 GB, lo que refleja que agrupa multiples niveles de cuantizacion GGUF en un mismo espacio. Se publica bajo licencia Apache 2.0 y declara soporte de entrada imagen-texto, aunque la informacion disponible sobre vision es limitada.

Su relevancia es acotada: se trata de un derivado comunitario con 0 descargas y 0 likes en el momento de la consulta, no de un lanzamiento oficial, por lo que debe tratarse como material experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; detalles internos no disponibles |
| Parametros totales | 35B segun el nombre del modelo (no verificado) |
| Parametros activos | 3B segun el nombre del modelo (no verificado) |
| Longitud de contexto | no disponible (etiqueta "long-context" sin cifra) |
| Tipos de cuantizacion | GGUF con cuantizacion dinamica Unsloth (UD); niveles concretos no disponibles |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria gguf, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE de Qwen con 35B parametros totales y 3B activos, lo que permite inferencia con coste computacional cercano al de un modelo denso de 3B manteniendo la capacidad de representacion de uno de 35B. La variante "abliterated" aplica una tecnica de abliteracion que elimina las direcciones de activacion asociadas al rechazo de peticiones, reduciendo la tendencia del modelo a negarse a responder. La cuantizacion es de tipo dinamico Unsloth (UD), que asigna precisiones distintas a capas segun su sensibilidad.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o entrenamiento con refuerzo. Tampoco se detalla si la abliteracion se aplico mediante LoRA (la etiqueta "lora" aparece en el repositorio) o mediante modificacion directa de pesos; la model card menciona "tensor-transplant" y "P3 LoRA live", pero sin especificacion tecnica.

## Capacidades

- Generacion de texto y razonamiento, con etiquetas think mencionadas en el ecosistema del modelo base.
- Capacidad de mezcla de expertos que activa solo 3B parametros por token.
- Soporte declarado de entrada imagen-texto (pipeline `image-text-to-text`), aunque sin documentacion adicional.
- Etiqueta "long-context" sin longitud concreta publicada.
- Comportamiento sin filtros de rechazo gracias a la abliteracion, orientado a red-teaming.
- Idiomas: ingles y chino.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo permite generar respuestas que un modelo alineado rechazaria, util para probar filtros y clasificadores de contenido en pipelines de moderacion.
- Investigacion sobre abliteracion: permite comparar el comportamiento del modelo base frente a la version abliterated en tareas de refusal y utilidad, midiendo el coste de la eliminacion de direcciones de rechazo.
- Generacion creativa sin restricciones: escritura de ficcion con tematicas sensibles donde el modelo base aplicaria filtros, usando la cuantizacion GGUF en local con llama.cpp.
- Despliegue local en hardware de consumo: al ser MoE con 3B activos y estar cuantizado en GGUF, puede ejecutarse en GPU consumer con llama.cpp u Ollama, aunque el tamano total de pesos requiere VRAM o RAM proporcional a los 35B.
- Experimentacion con cuantizacion dinamica UD: el repositorio agrupa multiples niveles, lo que permite evaluar el compromiso calidad/tamano en un mismo modelo.
- Procesamiento multimodal experimental: el pipeline declarado `image-text-to-text` permite probar tareas imagen-texto, aunque la documentacion es escasa y debe validarse.
- Analisis en ingles y chino: tareas bilingues de generacion y clasificacion en esos dos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el recuento de parametros no esta verificado y el repo agrupa varios niveles de cuantizacion (272,4 GB en total). Para un MoE de 35B en GGUF, la VRAM depende del nivel elegido y del offload de expertos a RAM.
- GPU recomendadas: no disponible. Por el tamano nominal, se requeririan GPUs de datacenter (A100, H100) o configuraciones con offload en consumer de gama alta (RTX 4090) segun el nivel de cuantizacion.
- Cabe en consumer GPU: posible solo con niveles agresivos y offload parcial; no confirmado.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| imnxki/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos (no verificado) | no disponible | Apache 2.0 | GGUF en HF, 0 descargas |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 35B / 3B | no disponible | Apache 2.0 | GGUF en HF |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B / 3B | no disponible | Apache 2.0 | GGUF en HF |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- La abliteracion elimina mecanismos de rechazo, lo que incrementa el riesgo de generar contenido danino, ilegal o sesgado; no es adecuado para produccion sin moderacion externa.
- Riesgo de alucinacion no cuantificado; sin benchmarks publicados.
- Contexto largo declarado pero sin cifra, por lo que no debe asumirse una ventana concreta.
- Solo ingles y chino; sin soporte declarado de castellano.
- Recuento de parametros no verificado por la plataforma; no inferir VRAM del nombre.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede incumplir normativas si no se filtra.
- La etiqueta `image-text-to-text` sugiere vision, pero no hay documentacion que la respalde.

## Enlaces

- Hugging Face: https://huggingface.co/imnxki/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio relacionado (SC117): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante GSQ: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Variante Swift: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
