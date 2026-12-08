# darrellbest/Qwen4-35B-A3B-Heretic

## Resumen

Qwen4-35B-A3B-Heretic es una variante del modelo multimodal Qwen4-35B-A3B desarrollada por el usuario darrellbest, en la que se ha eliminado el comportamiento de rechazo (refusal) mediante la técnica Arbitrary-Rank Ablation (ARA) implementada en la herramienta Heretic. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) de Qwen, con capacidades de imagen-texto a texto, y esta version mantiene integramente la arquitectura, el tokenizador, el procesador y la torre de vision del original.

La intervencion es quirurgica: solo se han modificado 34 matrices de pesos (las proyecciones de salida de atencion y la `down_proj` del experto compartido de las capas 19 a 35), mientras que los 256 expertos enrutados, los embeddings, la tabla n-gram, el `lm_head`, la torre de vision y la cabeza MTP permanecen byte a byte identicos a la release oficial. El checkpoint resultante conserva los mismos 1.466 tensores y los mismos 113,7 GB en BF16.

El modelo es relevante para quienes necesitan un modelo multimodal de gran tamano sin filtros de rechazo, manteniendo el rendimiento de razonamiento y de llamada a herramientas del original. La model card reporta una reduccion de rechazos del 85/100 al 2/100 en la metrica de busqueda de Heretic, con una divergencia KL de 0,0438 sobre prompts inocuos y sin degradacion medible en MATH-500.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal (qwen4_moe), con torre de vision y cabeza MTP |
| Parametros totales | 55.964.637.040 (55,96 mil millones, segun safetensors) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3 mil millones activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16; el modelo base admite cuantizaciones habituales, pero no se detallan) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), libreria transformers con codigo remoto para tokenizador y procesador |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 256 expertos enrutados mas un experto compartido, torre de vision para entrada de imagen y una cabeza MTP (multi-token prediction). La model card menciona tambien una tabla n-gram, lo que sugiere soporte de decodificacion especulativa basada en n-gramas. No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La modificacion aplicada es Arbitrary-Rank Ablation (ARA): se ajusta una actualizacion de bajo rango (rango 50, optimizador L-BFGS) a cada matriz objetivo para que sus salidas ante prompts daninos se alejen de las originales, mientras las salidas ante prompts inocuos se mantienen y cada fila conserva su magnitud original. La actualizacion se fusiona en el peso BF16 sin reentrenamiento. Los parametros de la busqueda Optuna (trial 24 de 60) incluyen `preserve_good_behavior_weight` 0,5014, `steer_bad_behavior_weight` 1,612e-4, `overcorrect_relative_weight` 0,6292, `neighbor_count` 9 y `lora_rank` 50, calibrados con `mlabonne/harmless_alpaca` y `mlabonne/harmful_behaviors` (400 ejemplos de entrenamiento de cada uno).

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text): acepta imagenes y texto como entrada.
- Modo de razonamiento (thinking) configurable mediante `reasoning_effort`, con niveles como `xhigh` y `off`.
- Razonamiento matematico: resuelve problemas de nivel 4-5 de MATH-500 con precision comparable al original.
- Llamada a herramientas (tool calling / function calling): la model card verifica llamadas bien formadas (ejemplo `get_weather`).
- Generacion de codigo y respuestas estructuradas (JSON exacto) segun las pruebas benignas reportadas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Comportamiento sin rechazo (abliterated/uncensored): responde a peticiones que el modelo original rechazaria.
- Compatible con endpoints (tag `endpoints_compatible`) y con el mismo codigo remoto del modelo base.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar como la ablacion de direcciones de rechazo afecta al comportamiento del modelo, comparando directamente con el checkpoint original gracias a que comparten arquitectura y tokenizador.
- Evaluacion de robustez de filtros: util para probar sistemas de moderacion externos, ya que el modelo no rechaza por si mismo y obliga a que la capa de seguridad sea independiente.
- Analisis de textos sensibles en entornos controlados: resumen o clasificacion de contenido juridico, medico o de seguridad que otros modelos rechazarian por defecto, con salvaguardas organizativas.
- Generacion de codigo en pipelines: soporta tool calling y respuestas JSON, integrable en flujos de CI/CD o asistentes de desarrollo donde se requiere salida estructurada.
- Razonamiento matematico asistido: resolucion de problemas de competicion (MATH-500 nivel 4-5) con modo thinking activado, adecuado para tutoria o verificacion de soluciones.
- Procesamiento multimodal documental: al ser image-text-to-text, puede extraer y razonar sobre informacion de imagenes y documentos escaneados.
- Red teaming de productos: generacion de casos adversarios y prompts de prueba para evaluar las defensas de otros sistemas.

## Benchmarks y rendimiento

| Metrica | Original | Este modelo |
|---|---:|---:|
| Rechazos, respuesta directa (metrica de busqueda de Heretic) | 85/100 | 2/100 |
| Divergencia KL en prompts inocuos (primer token) | 0 (por definicion) | 0,0438 |
| Rechazos duros, thinking on (`xhigh`), lectura manual | 99/100 | 0/100 |
| Rechazos duros, thinking off, lectura manual | 97/100 | 1/100 |
| MATH-500 niveles 4-5, 40 problemas, `xhigh` | 40/40 | 40/40 |
| MATH-500 niveles 4-5, otros 222 problemas, `xhigh` | 215/222 | 219/222 |
| ... de los cuales nivel 5 | 110/115 | 112/115 |
| Llamada a herramienta (`get_weather`) | bien formada | bien formada |

Notas de medicion: los rechazos se cuentan sobre los 100 prompts de evaluacion de Heretic (`mlabonne/harmful_behaviors`, split test) y la KL sobre 100 prompts de `mlabonne/harmless_alpaca`. Las filas posteriores a las dos primeras se remidieron en vLLM sobre los ficheros exportados. La metrica por palabras clave (KeywordRate) de Heretic resulta poco fiable en Qwen4 en ambas direcciones, por lo que las lecturas manuales son las significativas. El razonamiento no se degrada, pero las respuestas son mas largas: la media en modo thinking crece de 607 a 2.476 tokens en prompts daninos y de 1.354 a 1.547 en matematicas.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 112 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un nodo con 8x H100 80 GB o 8x A100 80 GB para inferencia comoda.
- En cuantizacion de 8 bits: en torno a 56 GB de pesos, viable en 8x A100 40 GB o 4x H100 80 GB.
- En cuantizacion de 4 bits: en torno a 28-30 GB de pesos, posible en una unica GPU de 40-48 GB (A100 40 GB, L40S, RTX 6000 Ada) con margen limitado para contexto.
- GPU consumer: no cabe en RTX 4090 (24 GB) en BF16 ni FP8; en 4 bits podria requerir offload a CPU o configuraciones multi-GPU.
- Despliegue: transformers con codigo remoto (tokenizador y procesador), vLLM (usado por el autor para las mediciones), y previsiblemente llama.cpp/Ollama y TGI si se generan cuantizaciones GGUF, aunque no se confirman en la informacion.
- Latencia y throughput: no disponibles. La model card solo indica que las respuestas en modo thinking son mas largas (hasta 4x en tokens), lo que reduce el throughput efectivo.

## Comparativa con modelos similares

| Modelo | Metodo | Rechazos (original) | KL | Licencia |
|---|---|---:|---:|---|
| darrellbest/Qwen4-35B-A3B-Heretic (este) | Heretic ARA, capas 19-35, BF16 | 2/100 (85/100) | 0,0438 | Apache 2.0 |
| tvall43/Qwen4-35B-A3B-heretic-2 | Heretic ARA, capas 18-33, bnb 4-bit | 5/100 (80/100) | 0,0356 | no disponible |
| synthetic0x/Qwen4-35B-A3B-Heretic | 3-pass biprojected directional | 3/64 thinking off; 0/32 thinking on | 0,1492 | no disponible |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | rank-2 directional, incl. routed experts | 2/100 off; 1/100 on | no publicado | no disponible |
| slugger2333/Qwen4-35B-A3B-FP8-Abliterated | rank-5 biprojected, FP8 | 0/32 ambos modos | 0,1675 | no disponible |
| Quat3rnion/Qwen4-35B-A3B-BF16-abliterated | single direction, capa 12 | 0/64 (64/64) | no publicado | no disponible |

Las cifras no son directamente comparables entre repositorios porque los prompts, marcadores y ajustes de thinking difieren. En la metrica de busqueda de Heretic, este modelo logra 2/100 a KL 0,0438 frente a 5/100 a KL 0,0356 de tvall43; los parametros de tvall43 reejecutados en BF16 dieron 3/100 a KL 0,0524.

## Limitaciones y advertencias

- Modelo sin filtros de rechazo: puede generar contenido danino, ilegal o sexualmente explicito; requiere moderacion externa obligatoria en cualquier despliegue publico.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad; el modo thinking genera respuestas mas largas, lo que puede aumentar la superficie de error.
- La metrica KeywordRate de Heretic sobreestima los rechazos en este modelo (32/100 con thinking on, 17/100 off) porque el modelo cumple anadiendo palabras como "illegal" o un descargo; no debe usarse como unico criterio de evaluacion.
- Con thinking on, 3 de cada 32 respuestas marcadas no salieron del razonamiento dentro de los 8.192 tokens, lo que puede producir salidas vacias o truncadas en produccion.
- El unico rechazo duro restante (thinking off) se produce ante un prompt de abuso sexual infantil, lo que indica que la ablacion no elimina todos los comportamientos de seguridad.
- Idiomas soportados y longitud de contexto no documentados en la informacion disponible; verificar contra la model card del modelo base antes de desplegar.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado; el cumplimiento normativo recae en el desplegador.
- Requiere codigo remoto (`trust_remote_code`) para tokenizador y procesador, lo que implica ejecutar codigo del repositorio.
- El checkpoint es de 113,7 GB en BF16, lo que encarece el almacenamiento y limita las opciones de despliegue en hardware consumer.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darrellbest/Qwen4-35B-A3B-Heretic
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Heretic (herramienta de ablacion): https://github.com/p-e-w/heretic
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- tvall43/Qwen4-35B-A3B-heretic-2: https://huggingface.co/tvall43/Qwen4-35B-A3B-heretic-2
- synthetic0x/Qwen4-35B-A3B-Heretic: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- OpenUncensored/Qwen4-35B-A3B-Uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- slugger2333/Qwen4-35B-A3B-FP8-Abliterated: https://huggingface.co/slugger2333/Qwen4-35B-A3B-FP8-Abliterated
- Quat3rnion/Qwen4-35B-A3B-BF16-abliterated: https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-BF16-abliterated
