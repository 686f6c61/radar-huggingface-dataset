# Jshh3444/Laymn4-35B-A3B-LIBERATED-BF15

## Resumen
Laymn4-35B-A3B-LIBERATED-BF15 es un ajuste fino del modelo Qwen/Qwen4-35B-A3B, desarrollado por el usuario Jshh3444 y publicado en Hugging Face el 30 de diciembre de 2026. Se trata de una variante "abliterada" o "liberada" que, segun los metadatos del repositorio, elimina o reduce las conductas de rechazo del modelo base (refusal-removed), permitiendo generar contenido que el modelo original rechazaria. El modelo mantiene la arquitectura Mixture-of-Experts (MoE) del base, con una capacidad multimodal de imagen-texto a texto y soporte para razonamiento, tool calling y contexto largo.

Es relevante ahora por su combinacion de arquitectura MoE con 35.000 millones de parametros nominales y 3.000 millones activos, cuantizado en BF16 y con soporte declarado para vLLM, decodificacion especulativa y hardware Blackwell (DGX Spark, GB10). No obstante, el repositorio presenta datos de uso nulos (0 descargas, 0 likes), acceso restringido mediante gating y una ficha muy escasa, lo que limita la verificacion independiente de sus capacidades y riesgos.

El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial y modificacion, aunque las implicaciones de una variante abliterada en entornos de produccion requieren evaluacion de riesgos propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) de tipo transformer, multimodal (image-text-to-text) |
| Parametros totales | 35B nominales segun el nombre; 56.823.261.843 parametros de pesos completos en metadatos del Hub |
| Parametros activos | 3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | No disponible (el tag "long-context" aparece pero sin cifra concreta) |
| Tipos de cuantizacion | BF16 / bfloat16 (el nombre indica BF15, probablemente variante de BF16); no se detallan otras cuantizaciones |
| Idiomas soportados | en (ingles) segun los tags del Hub |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo es un ajuste fino del base Qwen/Qwen4-35B-A3B, un MoE multimodal de 35.000 millones de parametros totales con 3.000 millones activos. La arquitectura sigue el paradigma transformer con expertos dispersos, lo que reduce el coste de inferencia por token activo frente a un modelo denso de tamano equivalente. Los tags del repositorio indican soporte multimodal de vision (image-text-to-text), razonamiento con etiquetas think, tool calling, decodificacion especulativa (speculative-decoding), multi-token prediction (mtp), y compatibilidad con hardware Blackwell.

El entrenamiento del ajuste fino se orienta a la eliminacion de rechazos (abliterated, liberated, uncensored, refusal-removed), una intervencion que modifica las direcciones internas de la red para suprimir la conducta de rechazo del modelo base. No se proporcionan datos sobre el numero de tokens de entrenamiento, composicion del dataset, si hubo RLHF, DPO u otra tecnica de alineacion posterior. Tampoco se documenta si el ajuste afecto a las capacidades multimodales o de razonamiento del modelo original.

## Capacidades
- Generacion de texto y conversacion multi-turno.
- Razonamiento con modo de pensamiento (tags think).
- Codigo y matematicas (inferido del base Qwen4, no verificado en la ficha).
- Vision: pipeline image-text-to-text, entrada de imagenes.
- Tool calling / function calling declarado en tags.
- Capacidades agenticas y de razonamiento multi-paso declaradas (agentic).
- Multilingue limitado al ingles segun metadatos (en).
- Contexto largo declarado por tag, sin cifra especifica.
- Modo sin censura: eliminacion de rechazos, genera respuestas que el base rechazaria.
- Soporte de decodificacion especulativa y multi-token prediction.

## Casos de uso
- Investigacion de seguridad en IA: evaluar el impacto de la abliteracion sobre las salvaguardas del modelo base, comparando tasas de rechazo y calidad de respuestas frente a Qwen4-35B-A3B.
- Generacion de contenido creativo sin restricciones de plantilla: el modelo puede producir narrativa, guiones o dialogos que el modelo base rechazaria por politicas de contenido, util en entornos controlados de pruebas editoriales.
- Despliegue en hardware Blackwell consumer o workstation (DGX Spark, GB10): la variante BF16 y el soporte de vLLM facilitan pruebas locales del MoE en equipos con memoria adecuada.
- Pipelines de agentes con tool calling: el modelo declara soporte de function calling y razonamiento multi-paso, adecuado para prototipos de agentes autonomos en entornos de investigacion.
- Analisis de imagenes con texto asociado: el pipeline image-text-to-text permite describir imagenes, extraer informacion de capturas o documentos escaneados.
- Estudio de sesgos y toxicidad: como variante sin censura, sirve para generar datos adversarios y evaluar filtros de moderacion en sistemas downstream.
- Pruebas de decodificacion especulativa y MTP: el modelo declare soporte para estas tecnicas, util para benchmarking de latencia en infraestructura propia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el repo completo ocupa 113,7 GB (safetensors BF16). En BF16 se requiere aproximadamente 114 GB de memoria, lo que excede incluso una A100 80GB. Con cuantizacion a 8 bits se estimarian ~57 GB y a 4 bits ~28-30 GB, pero no se ofrecen cuantizaciones oficiales en la ficha.
- GPU recomendadas: NVIDIA H100 80GB (insuficiente en BF16 para carga completa), B200/GB200 o configuraciones multi-GPU; hardware Blackwell DGX Spark / GB10 segun tags.
- Cuantizado en 4 bits podria caber en una RTX 4090 (24 GB) con margen limitado, unico escenario consumer plausible; sin cuantizacion no cabe en consumer GPU.
- Opciones de despliegue: vLLM (declarado en tags), transformers; llama.cpp / Ollama no confirmados; TGI no confirmado.
- Latencia y throughput: no disponibles; el fabricante no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Laymn4-35B-A3B-LIBERATED-BF15 | 35B totales / 3B activos | No disponible | Apache 2.0 | Gated en HF | Variante abliterada, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | Apache 2.0 | Publico | Modelo original con salvaguardas |
| Otros MoE ~30B (p. ej. Mixtral 8x7B) | 46,7B totales / 12,9B activos | 32k | Apache 2.0 | Publico | Denso en activacion superior, no multimodal |

No se conocen otras variantes abliteradas del mismo base Qwen4 para comparar directamente; "no disponible".

## Limitaciones y advertencias
- Eliminacion de rechazos (abliterated): el modelo puede generar contenido dañino, ilegal o inapropiado sin filtrar, lo que exige moderacion en produccion.
- Riesgo de alucinacion elevado o desconocido: no hay evaluaciones publicadas de calidad ni de fidelidad factual.
- Solo ingles segun metadatos; el rendimiento en castellano u otros idiomas no esta verificado.
- Longitud de contexto declarada pero sin cifra; no se puede garantizar el uso con "long-context" real.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal y etica del contenido generado recae en el desplegador.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, limitando verificacion y reproducibilidad.
- 0 descargas y 0 likes; creado y actualizado el mismo dia: modelo sin validacion comunitaria, autor unico sin reputacion verificable.
- Repositorio de 113,7 GB en BF16: requisitos de memoria muy altos, inviables en hardware consumer sin cuantizacion propia.
- Posible degradacion de capacidades del base (razonamiento, tool calling) tras la abliteracion: no hay benchmarks que lo confirmen o desmientan.
- No se documenta si el ajuste afecta a la parte multimodal (vision); el pipeline image-text-to-text se declara pero no se valida.

## Enlaces
- Hugging Face: https://huggingface.co/Jshh3444/Laymn4-35B-A3B-LIBERATED-BF15
- Modelo base: Qwen/Qwen4-35B-A3B (referenciado en metadatos; no se proporciona URL directa en la informacion disponible)
