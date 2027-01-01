# hletrd/gemma-4-E2B-it-Uncensored-MLX-8bit

## Resumen

`hletrd/gemma-4-E2B-it-Uncensored-MLX-8bit` es una version cuantizada a 8 bits en formato MLX del modelo `google/gemma-4-E2B-it`, publicada por el usuario `hletrd`. Se trata de un modelo multimodal "any-to-any" de la familia Gemma 4 de Google, en su variante E2B (edge small) orientada a instrucciones, sobre el que se ha aplicado un proceso de "abliteration" para eliminar los mecanismos de rechazo y producir una version sin censura. El resultado es un checkpoint distribuido en safetensors y optimizado para ejecutarse en Apple Silicon mediante la libreria MLX.

La relevancia de esta ficha radica en su caracter derivado: no es un modelo oficial de Google, sino una modificacion de la comunidad sobre un modelo base restringido (gated). Esto implica que el acceso requiere aceptar condiciones en Hugging Face, y que la licencia declarada (Apache 2.0) debe contrastarse con las condiciones del modelo base original. Con 222 descargas y 0 likes en el momento de la consulta, es una publicacion de nicho, orientada a usuarios que necesitan un modelo multimodal pequeno, ejecutable localmente en Mac, y sin filtros de contenido.

El modelo soporta los idiomas ingles y coreano, y su pipeline es "any-to-any", lo que indica capacidad de entrada y salida multimodal (texto, imagen y posiblemente audio), aunque la informacion disponible no detalla las modalidades exactas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4, variante E2B); detalles no disponibles |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (MLX) |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base `google/gemma-4-E2B-it` en la informacion proporcionada. Los tags indican que se trata de un modelo de la familia Gemma 4, con pipeline "any-to-any" y soporte de `mlx-vlm`, lo que sugiere una arquitectura multimodal con componentes de vision y lenguaje. El tag `arxiv:2607.02770` apunta a un articulo tecnico asociado, pero no se ha proporcionado su contenido.

El proceso de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF/DPO) no esta disponible. Lo que si se conoce es el proceso de derivacion: el modelo ha sido sometido a "abliteration", una tecnica de modificacion de pesos que elimina las direcciones de activacion asociadas al rechazo de contenido, y posteriormente cuantizado a 8 bits en formato MLX para su ejecucion en Apple Silicon. No se detalla el metodo exacto de abliteration ni el impacto en las capacidades del modelo.

## Capacidades

- Generacion de texto multimodal (pipeline any-to-any), con entrada y salida que pueden incluir multiples modalidades, aunque no se especifican cuales.
- Soporte de instrucciones (variante "-it" del modelo base).
- Capacidad de vision inferida por el tag `mlx-vlm`, orientada a modelos vision-language en MLX.
- Multilingue limitado a ingles y coreano.
- Comportamiento sin censura (uncensored/abliterated): el modelo no aplica los filtros de rechazo del modelo original, lo que permite generar contenido que el modelo base rechazaria.
- Ejecucion local en Apple Silicon mediante MLX.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso

- Prototipado local en Apple Silicon: el modelo esta cuantizado a 8 bits en formato MLX, lo que permite ejecutarlo en Macs con chip Apple (M1 en adelante) sin necesidad de GPU dedicada, ideal para experimentacion offline.
- Investigacion sobre seguridad y alineacion: la version abliterated permite estudiar como la eliminacion de mecanismos de rechazo afecta al comportamiento del modelo, comparando respuestas con el modelo base original.
- Generacion de contenido creativo sin restricciones: para autores que necesitan un modelo que no rechace tematicas sensibles en ficcion o guiones, aunque con las advertencias legales y eticas correspondientes.
- Aplicaciones multilingues ingles-coreano: el modelo soporta ambos idiomas, lo que lo hace util para tareas de traduccion o generacion en esos dos idiomas, aunque no se garantiza calidad en otros.
- Clasificacion y descripcion de imagenes: el pipeline any-to-any y el tag `mlx-vlm` sugieren capacidad de procesar imagenes, util para tareas de vision-lenguaje en local.
- Educacion y demos tecnicas: al ser un modelo pequeno (variante E2B) y cuantizado, es adecuado para demostraciones de inferencia multimodal en portatiles, sin infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma precisa, pero el tamano del repo es de 5.9 GB, lo que da una orientacion del espacio en disco necesario para los pesos en 8 bits.
- GPU recomendadas: no disponibles; el formato MLX esta disenado para Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra).
- Compatibilidad con GPU consumer: si, en chips Apple Silicon con memoria unificada; no se especifica compatibilidad con GPU NVIDIA o AMD.
- Opciones de despliegue: libreria MLX y `mlx-vlm` (segun los tags). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/gemma-4-E2B-it-Uncensored-MLX-8bit | No disponible | No disponible | Si (any-to-any) | Apache 2.0 | Gated en HF, 222 descargas |
| google/gemma-4-E2B-it (modelo base) | No disponible | No disponible | Si | No disponible en la informacion | Gated en HF |
| Otras variantes MLX de Gemma 4 E2B | No disponible | No disponible | Si | No disponible | No disponible |

No se dispone de informacion suficiente para una comparativa numerica con alternativas concretas. La principal diferencia con el modelo base es la eliminacion de censura y la cuantizacion a 8 bits para MLX.

## Limitaciones y advertencias

- El acceso al repositorio es restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Al ser una modificacion no oficial de la comunidad, no cuenta con el respaldo ni las garantias de calidad de Google.
- La abliteration puede degradar capacidades del modelo (razonamiento, coherencia, seguridad) de forma no cuantificada; no se han publicado evaluaciones al respecto.
- Riesgo elevado de generacion de contenido sensible, sesgado o danino, al haberse eliminado los mecanismos de rechazo. No es adecuado para aplicaciones en produccion orientadas al publico general sin moderacion adicional.
- La licencia declarada es Apache 2.0, pero debe verificarse su compatibilidad con las condiciones del modelo base gated de Google, que pueden imponer restricciones adicionales de uso comercial.
- Idiomas limitados a ingles y coreano; no se garantiza rendimiento en castellano u otros idiomas.
- No se dispone de informacion sobre longitud de contexto, parametros exactos ni benchmarks, lo que dificulta la evaluacion objetiva.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse requisitos de VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored-MLX-8bit
- Modelo base: google/gemma-4-E2B-it (referenciado en los tags; no se proporciona URL directa)
- Articulo tecnico asociado (tag arxiv): arxiv:2607.02770 (sin URL proporcionada)
