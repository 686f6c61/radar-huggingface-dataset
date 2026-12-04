# kitaniai/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen
Qwen4-35B-A3B-Uncensored-GGUF es una cuantizacion GGUF en formato Q4_K_M del modelo Qwen4-35B-A3B-Uncensored, publicada por el usuario kitaniai. Se trata de una variante "uncensored" (con los mecanismos de rechazo atenuados) del checkpoint Qwen4-35B-A3B de Qwen, empaquetada para inferencia local con llama.cpp. El repositorio contiene un unico archivo de pesos de 36,08 GB pensado para ejecutarse en hardware de consumo o estaciones de trabajo con suficiente memoria.

El modelo base emplea una arquitectura Mixture-of-Experts (MoE) con 35B de parametros nominales y aproximadamente 3B activos por token, segun indica el sufijo A3B del nombre. El dato real de parametros reportado por safetensors es de 56.376.690.560, lo que sugiere que el total almacenado difiere del nominal del nombre comercial. La licencia declarada es Apache 2.0, heredada del modelo original de Qwen.

La relevancia de esta publicacion es limitada: se trata de una cuantizacion de un modelo de terceros, sin datos de benchmarks propios, sin informacion sobre idiomas soportados y con cero descargas en el momento de la consulta. Su interes practico radica en la posibilidad de ejecutar localmente un modelo MoE de gran tamano con llama.cpp y en la atenuacion de los filtros de rechazo, un aspecto controvertido que conviene evaluar con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun nomenclatura del modelo base |
| Parametros totales | 56.376.690.560 (dato de safetensors); nombre comercial 35B |
| Parametros activos | Aproximadamente 3B por token (segun sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
La model card no aporta informacion sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineacion del modelo base. Por la nomenclatura (Qwen4-35B-A3B) se infiere una arquitectura Mixture-of-Experts con aproximadamente 3B de parametros activos por token, pero no se dispone de detalles sobre el numero de expertos, la estrategia de enrutamiento ni la longitud de contexto nativa.

Respecto al proceso de "uncensoring", la model card describe una validacion comparativa sobre 48 prompts reservados con thinking desactivado y un limite de 32 tokens de salida: el checkpoint original de Transformers coincidio con palabras clave de rechazo en 47 prompts, la version editada de Transformers en 27 y este GGUF en 28. El autor advierte que la coincidencia de palabras clave es solo un proxy de rechazo. No se documenta la metodologia de edicion de pesos ni el volumen de datos empleado.

## Capacidades
- Generacion de texto conversacional en formato GGUF para llama.cpp.
- Respuesta a prompts con formato JSON dentro de bloque de codigo (verificado en validacion).
- Modo de razonamiento desactivable mediante el flag `--reasoning off` de llama.cpp.
- Compatibilidad con endpoints OpenAI a traves de la API de Kitani (acceso alojado pendiente de disponibilidad).
- Capacidad multilingue: no documentada.
- Tool calling, agentes, vision o audio: no documentados.
- La validacion reporta un fallo en el cumplimiento del formato de cuatro lineas solicitado para dialogo ficticio, lo que indica adherencia irregular a instrucciones de formato estricto.

## Casos de uso
- Generacion de texto creativo sin filtros editoriales: el modelo permite explorar narrativa, guiones o dialogos sin los rechazos tipicos de los modelos alineados, util en entornos controlados de escritura.
- Prototipado local de asistentes conversacionales: con 36 GB en Q4_K_M puede desplegarse en una estacion de trabajo con suficiente VRAM o RAM unificada, sin dependencia de API externa.
- Investigacion sobre alineacion y seguridad: permite estudiar el comportamiento de un modelo con los rechazos atenuados frente al original, comparando tasas de cumplimiento sobre el mismo conjunto de prompts.
- Generacion de JSON estructurado: la validacion confirma salida JSON valida en bloque de codigo, aprovechable para extraccion de datos en pipelines internos.
- Experimentacion con arquitecturas MoE en llama.cpp: sirve para medir throughput y consumo de memoria de un MoE de gran tamano en hardware de consumo.
- Evaluacion de cuantizacion Q4_K_M: util para comparar la degradacion de calidad frente al checkpoint original en Transformers sobre tareas controladas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la validacion de rechazo sobre 48 prompts (47/48 en el original, 27/48 en la version editada de Transformers, 28/48 en este GGUF), que no constituye un benchmark de calidad.

## Requisitos de hardware
- VRAM/RAM estimada: el archivo Q4_K_M ocupa 36,08 GB, por lo que se necesita al menos esa cantidad de memoria disponible entre VRAM y RAM.
- GPU recomendadas: A100 80 GB, H100, RTX 6000 Ada o configuraciones multi-GPU que sumen 40 GB o mas.
- GPU de consumo: una RTX 4090 (24 GB) no puede alojar el modelo completo en VRAM; seria necesario descargar capas a RAM del sistema o usar memoria unificada (por ejemplo, Apple Silicon con 64 GB o mas).
- Opciones de despliegue: llama.cpp (verificado con el commit 59b7165), potencialmente Ollama o servidores compatibles con GGUF; vLLM y TGI no estan confirmados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF (este) | 56,4B totales / ~3B activos | no disponible | Apache 2.0 | GGUF Q4_K_M | Cuantizacion de terceros, sin benchmarks |
| Qwen4-35B-A3B-Uncensored (Transformers) | 56,4B totales / ~3B activos | no disponible | Apache 2.0 | safetensors | Checkpoint original editado, base de esta cuantizacion |
| Qwen4-35B-A3B (original) | 56,4B totales / ~3B activos | no disponible | Apache 2.0 | safetensors | Modelo de referencia sin editar |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias
- La atenuacion de rechazos implica un mayor riesgo de generar contenido inapropiado, ofensivo o danino; requiere filtros y supervision en cualquier uso en produccion.
- No hay datos sobre sesgos, composicion del dataset ni idiomas soportados, lo que impide evaluar su comportamiento multilingue o su equidad.
- Riesgo de alucinacion no cuantificado; la validacion reporta incumplimiento del formato de dialogo solicitado, lo que sugiere adherencia irregular a instrucciones.
- El nombre comercial (35B) no coincide con el recuento real de parametros de safetensors (56,4B), lo que puede inducir a error en la planificacion de recursos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el modelo ni sobre el proceso de edicion aplicado.
- Repositorio sin descargas ni validacion comunitaria; el acceso alojado en Kitani esta pendiente.
- La model card advierte que la coincidencia de palabras clave es solo un proxy de rechazo, por lo que las cifras de "uncensoring" no deben interpretarse como una medida definitiva.

## Enlaces
- [Hugging Face: kitaniai/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/kitaniai/Qwen4-35B-A3B-Uncensored-GGUF)
- [Modelo base en Transformers](https://huggingface.co/kitaniai/Qwen4-35B-A3B-Uncensored)
- [Modelo original Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Pagina del modelo en Kitani](https://kitaniai.ai/models/qwen/qwen4-35b-a3b-uncensored)
- [Kitani](https://kitani.ai/)
- [Discord de Kitani](https://discord.gg/kitani)
- [X de Kitani](https://x.com/kitaniai)
- [Commit de llama.cpp usado en la validacion](https://github.com/ggml-org/llama.cpp/commit/59b716523f1ba73be12a9f0f51eb4c072b7fa523)
