# anionex/Qwen4-35B-A3B-Hybrid-MLX

## Resumen

Qwen4-35B-A3B-Hybrid-MLX es una redistribucion en precision mixta de los pesos del modelo Qwen4-35B-A3B, publicada por el usuario anionex y optimizada para su ejecucion en Apple Silicon mediante la libreria MLX. El modelo base Qwen4-35B-A3B es un transformer de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba, con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, lo que permite un equilibrio entre capacidad y coste computacional en inferencia.

Esta version concreta fusiona en un unico checkpoint el modelo de lenguaje, la tabla Engram, el codificador visual y la cabeza MTP nativa, evitando que el usuario tenga que descargar y combinar dos repositorios upstream distintos (unsloth y mlx-community). La cuantizacion es mixta: 4 bits para las proyecciones gate/up de los expertos enrutados, 5 bits para las proyecciones down, 8 bits para las proyecciones de atencion y la cabeza LM, y 4 bits con group size 32 para la tabla Engram.

El resultado es un repositorio de 36,7 GB (34,17 GiB en pesos reales) con 3.260 tensores distribuidos en 11 shards safetensors, pensado para ejecutarse localmente en Macs con chip Apple Silicon. Es relevante ahora porque ofrece una via practica de desplegar un MoE multimodal de gran tamano en hardware de consumo Apple, con soporte para decodificacion especulativa DFlash2 y una licencia Apache 2.0 permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4) con cabeza MTP nativa y tabla Engram |
| Parametros totales | 56.823.261.843 (segun safetensors); nominalmente 35B-A3B |
| Parametros activos | aproximadamente 3.000 millones (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: 4-bit affine (gate/up expertos), 5-bit affine (down expertos), 8-bit (atencion y LM head), 4-bit group size 32 (Engram) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (11 shards, 3.260 tensores, 34,17 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) dentro de un transformer, con aproximadamente 35.000 millones de parametros totales de los cuales unos 3.000 millones se activan por token. Incorpora componentes multimodales: un codificador visual para tareas image-text-to-text y una tabla Engram, que en esta redistribucion se cuantiza a 4 bits con group size 32. Tambien incluye una cabeza MTP (multi-token prediction) nativa, que permite decodificacion especulativa y aceleracion de la generacion.

El checkpoint publicado por anionex no entrena el modelo desde cero, sino que fusiona pesos procedentes de dos fuentes: el modelo de lenguaje de unsloth/Qwen4-35B-A3B-MLX-4bit (commit 5bd475d) y los pesos de Engram, vision y MTP de mlx-community/Qwen4-35B-A3B-oQ4e-mtp (commit 1818a05), ambos derivados de Qwen/Qwen4-35B-A3B. La fusion preserva los tensores seleccionados, reempaqueta y alinea los shards, y combina los ajustes de indexacion y cuantizacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La innovacion tecnica destacable de esta redistribucion es la cuantizacion mixta por tipo de capa, que asigna mas bits a las proyecciones mas sensibles (atencion y LM head a 8 bits) y menos a las proyecciones de los expertos (4 y 5 bits), reduciendo el peso total sin degradar en exceso la calidad. Ademas, la integracion de la cabeza MTP permite usar decodificacion especulativa DFlash2 con un modelo borrador separado de RadixArk.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato conversacional.
- Razonamiento y respuesta a instrucciones, heredado del modelo base Qwen4.
- Procesamiento de imagen y texto (pipeline image-text-to-text): el codificador visual esta incluido en el checkpoint.
- Prediccion multi-token (MTP) nativa, que habilita decodificacion especulativa.
- Soporte de decodificacion especulativa DFlash2 mediante un modelo borrador externo de RadixArk.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno ejecutandose integramente en Apple Silicon gracias a los pesos MLX cuantizados, sin depender de servicios en la nube.
- Descripcion y analisis de imagenes: al incluir el codificador visual en el mismo checkpoint, permite tareas image-text-to-text como captioning, respuesta a preguntas sobre imagenes o extraccion de informacion de documentos escaneados.
- Prototipado de aplicaciones multimodales: desarrolladores que quieran validar flujos de vision-lenguaje en local antes de desplegar en infraestructura mayor pueden usar este checkpoint en un Mac de gama alta.
- Investigacion en cuantizacion y precision mixta: el esquema de bits por capa (4/5/8 bits) sirve como referencia para estudiar el impacto de la cuantizacion selectiva en modelos MoE.
- Aceleracion de inferencia con decodificacion especulativa: combinado con el modelo borrador DFlash2 de RadixArk, permite experimentar con tecnicas de speculative decoding en hardware Apple.
- Generacion de variantes editadas: el repositorio documenta un flujo para aplicar el parche OpenUncensored (edit.safetensors, aproximadamente 1,3 MB) que edita 78 proyecciones y recuantiza, util para investigadores que estudien modificaciones de pesos.
- Despliegue offline y privado: al ejecutarse localmente con MLX, es adecuado para entornos donde los datos no pueden salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 36,7 GB y los pesos 34,17 GiB; se recomienda al menos 48 GB de memoria unificada para cargar el modelo con margen para el contexto y el modelo borrador.
- Hardware objetivo: Apple Silicon (chips M-series). El modelo esta empaquetado para MLX, no para CUDA.
- GPU recomendadas: Mac con chip M2 Max, M2 Ultra, M3 Max, M3 Ultra o M4 Max con 48 GB o mas de memoria unificada. No esta pensado para GPUs NVIDIA.
- Cabe en GPU de consumo: si, en Macs de gama alta con memoria unificada suficiente; no aplica a GPUs discretas convencionales por el formato MLX.
- Opciones de despliegue: libreria MLX y el proyecto de recetas qwen4-mac-recipes del autor; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Decodificacion especulativa: opcional con el modelo borrador RadixArk/Qwen4-35B-A3B-Dflash2.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Hybrid-MLX (este) | 35B totales / ~3B activos | no disponible | MLX safetensors mixto | apache-2.0 | Hugging Face |
| unsloth/Qwen4-35B-A3B-MLX-4bit | 35B totales / ~3B activos | no disponible | MLX 4-bit | apache-2.0 (heredada) | Hugging Face |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 35B totales / ~3B activos | no disponible | MLX 4-bit con MTP | apache-2.0 (heredada) | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | safetensors originales | apache-2.0 | Hugging Face |

Los tres primeros son variantes cuantizadas del mismo modelo base Qwen4-35B-A3B. La diferencia principal de este checkpoint es que unifica en un solo repositorio el modelo de lenguaje, Engram, vision y MTP con cuantizacion mixta, mientras que los upstream separan componentes o usan una cuantizacion uniforme. No se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- El modelo esta empaquetado exclusivamente para MLX y Apple Silicon; no es directamente utilizable en CUDA, vLLM ni llama.cpp sin conversion adicional.
- No se dispone de informacion sobre sesgos, alineacion o comportamiento en produccion del modelo base; se heredan los riesgos del Qwen4-35B-A3B original.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado potencialmente por la cuantizacion mixta a 4 y 5 bits en las proyecciones de los expertos.
- La cuantizacion mixta puede introducir degradaciones de calidad respecto al modelo base en precision completa; no se han publicado evaluaciones que lo cuantifiquen.
- La longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible, lo que limita la planificacion de despliegues.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base Qwen4-35B-A3B y de los repositorios upstream.
- El parche OpenUncensored (edit.safetensors) modifica pesos del modelo; su uso puede alterar el comportamiento y las salvaguardas del modelo original, con implicaciones eticas y legales.
- El modelo borrador DFlash2 es un componente externo separado; su ausencia no impide la inferencia, pero desactiva la decodificacion especulativa.
- Verificar la integridad de los shards con SHA256SUMS antes de usar el checkpoint en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anionex/Qwen4-35B-A3B-Hybrid-MLX
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Upstream Unsloth (commit 5bd475d): https://huggingface.co/unsloth/Qwen4-35B-A3B-MLX-4bit/tree/5bd475d476564d08547250ef48373f5faf387e62
- Upstream mlx-community (commit 1818a05): https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp/tree/1818a053e7a73515b84be7661dd628c4db7e375f
- Recetas para Mac del autor: https://github.com/Anionex/qwen4-mac-recipes
- Notas de conversion OpenUncensored: https://github.com/Anionex/qwen4-mac-recipes/blob/c6feddf4c0fafc48d477700145b4a437fd2dd9b5/README.md?plain=1#L128-L130
- Modelo borrador DFlash2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7
