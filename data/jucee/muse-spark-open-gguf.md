# jucee/Muse-Spark-Open-GGUF

## Resumen

Muse Spark Open 816B-A42B es un modelo de lenguaje de gran escala desarrollado por Meta Platforms, Inc., distribuido bajo la licencia Muse Model License. Se trata de un modelo con 819.991.575.808 parámetros totales según los pesos en safetensors, lo que lo sitúa en la categoría de modelos masivos. La nomenclatura "A42B" sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 42 mil millones de parámetros activos por token, aunque este dato no se confirma explícitamente en la información disponible.

La ficha que nos ocupa corresponde a la cuantización GGUF publicada por el usuario jucee, orientada específicamente a la ejecución en Apple Silicon mediante la aplicación Jucee (Apache 2.0, de Bitnaut, LLC) y su soporte para clústeres Thunderbolt 5 RDMA. El repositorio incluye una cuantización UD-IQ2_XXS dividida en seis fragmentos que suman 210 GiB tras el ensamblado, además de un sidecar de visión `mmproj-Q8_0.gguf` de 2.0 GiB.

Su relevancia actual radica en que demuestra la viabilidad de ejecutar un modelo de casi 820 mil millones de parámetros en hardware de consumo profesional (Mac Studio con 256 GB de memoria unificada), empleando decodificación especulativa sin pérdida (DFlash 2) y técnicas de streaming desde SSD para equipos con 128 GB. El repositorio acumula 2036 descargas y 1 like desde su creación el 25 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la nomenclatura A42B sugiere MoE, sin confirmar) |
| Parametros totales | 819.991.575.808 |
| Parametros activos | No disponible (posiblemente ~42B segun nomenclatura, sin confirmar) |
| Longitud de contexto | No disponible (se han medido rendimientos a 4K, 16K y 32K) |
| Tipos de cuantizacion | UD-IQ2_XXS (unica cuantizacion publicada en este repo) |
| Idiomas soportados | No disponible |
| Licencia | Muse Model License (con Exhibit A Usage Policy) |
| Formato de pesos | GGUF (6 fragmentos + sidecar de vision mmproj-Q8_0) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la documentación proporcionada. La designación "816B-A42B" y el tamaño de los pesos (819.991.575.808 parámetros totales) apuntan a un modelo de gran escala; el sufijo "A42B" es consistente con una arquitectura de mezcla de expertos con aproximadamente 42 mil millones de parámetros activos, si bien esta interpretación no se confirma explícitamente en la model card.

Respecto al entrenamiento, no se han publicado en la información disponible datos sobre el volumen de tokens, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras etapas de alineación. La model card del repositorio de cuantización se centra en los aspectos de despliegue (Jucee, Apple Silicon, decodificación especulativa) y delega los detalles del modelo base a la documentación de Meta. La innovación técnica destacable en este repositorio es el uso de DFlash 2, un mecanismo de decodificación especulativa sin pérdida, junto con el ensamblado automático de fragmentos y el reparto tensorial asimétrico sobre RDMA Thunderbolt 5.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational` del repositorio.
- Capacidades de visión: el repositorio incluye un sidecar `mmproj-Q8_0.gguf` de 2.0 GiB y la etiqueta `vision`, lo que habilita entrada de imágenes.
- Decodificación especulativa sin pérdida mediante DFlash 2, con un modelo borrador dedicado (`jucee/Muse-Spark-Open-DFlash2`).
- Ejecución distribuida en clúster: reparto tensorial asimétrico entre un Mac Studio y un MacBook Pro mediante Thunderbolt 5 RDMA.
- Streaming desde SSD para equipos con memoria unificada insuficiente (128 GB).
- Compatibilidad con endpoints (`endpoints_compatible` en las etiquetas del repo).
- No se dispone de información confirmada sobre soporte de tool calling, razonamiento multi-paso, capacidades matemáticas o cobertura multilingüe.

## Casos de uso

- Inferencia local de gran escala en Apple Silicon: el modelo puede ejecutarse íntegramente en un Mac Studio con 256 GB de memoria unificada, lo que permite a desarrolladores e investigadores trabajar con un modelo de ~820B parámetros sin depender de infraestructura cloud.
- Procesamiento de documentos largos con entrada visual: gracias al sidecar de visión y a los rendimientos medidos a 16K y 32K de contexto, resulta adecuado para tareas de análisis de documentos escaneados, capturas o diagramas combinados con texto extenso.
- Despliegue en clústeres de sobremesa: la combinación de Jucee con RDMA Thunderbolt 5 permite repartir el modelo entre dos máquinas (por ejemplo, un Studio de 256 GB y un MacBook Pro de 128 GB), habilitando inferencia de modelos masivos en entornos de laboratorio o estudio sin centros de datos.
- Prototipado y evaluación de modelos frontier: investigadores que necesiten comparar comportamientos de un modelo de escala ~800B pueden hacerlo localmente con la cuantización UD-IQ2_XXS, sin costes de API ni transferencia de datos a terceros.
- Escenarios con requisitos estrictos de privacidad: al ejecutarse en hardware propio, el modelo es apto para procesar información sensible (datos médicos, legales o financieros) sin salir del dispositivo.
- Experimentación con decodificación especulativa: el repositorio sirve como referencia práctica para medir el impacto de DFlash 2 en latencia y throughput sobre hardware Apple, con cifras publicadas de prefill y decode.
- Generación de texto conversacional offline: integrable en aplicaciones de escritorio macOS mediante la app Jucee, con descarga, verificación y lanzamiento automatizados de los pesos.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son mediciones de inferencia (no de calidad) realizadas con Jucee v0.1.0 sobre Mac Studio (M5 Ultra, 256 GB) y MacBook Pro (M5 Max, 128 GB), con cuantización UD-IQ2_XXS + DFlash 2, caché KV en frío y 128 tokens de salida:

| Modo / Prompt | Decode (tok/s) | Prefill (tok/s) | Notas |
|---|---|---|---|
| 1× Mac Studio (256 GB) · 4K | 31,6 | 884 | Un solo Mac Studio de 256 GB |
| 1× Mac Studio (256 GB) · 16K | 33,1 | 847 | Tambien con streaming desde SSD en un Mac de 128 GB |
| 1× Mac Studio (256 GB) · 32K | 35,7 | 807 | Decodificacion especulativa DFlash 2 sin perdida |
| Studio + MBP TB5 Tensor · 16K | 31,4 | 591 | Reparto tensorial asimetrico por RDMA TB5 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 210 GiB para los pesos ensamblados en UD-IQ2_XXS, más 2,0 GiB del sidecar de visión, más la caché KV correspondiente al contexto utilizado.
- GPU recomendadas: Apple Silicon de gama alta con memoria unificada grande. Las mediciones se realizaron en Mac Studio con M5 Ultra (256 GB) y MacBook Pro con M5 Max (128 GB).
- ¿Cabe en GPU de consumo? No en el sentido tradicional (NVIDIA/AMD). En Apple Silicon, sí cabe en un Mac Studio de 256 GB; en un equipo de 128 GB requiere streaming desde SSD.
- Opciones de despliegue: aplicación Jucee (macOS, Apache 2.0) con soporte de clúster Thunderbolt 5 RDMA; el formato GGUF es compatible con el ecosistema llama.cpp, aunque las cifras publicadas corresponden exclusivamente a Jucee v0.1.0.
- Latencia y throughput: decode entre 31,4 y 35,7 tok/s y prefill entre 591 y 884 tok/s según configuración y longitud de contexto, con decodificación especulativa DFlash 2 activada.
- Almacenamiento: el repositorio ocupa 227,8 GB; se requieren al menos 210 GiB libres para los pesos ensamblados más el espacio de los fragmentos durante la descarga.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se indica a continuación lo que sí puede contrastarse a partir de los datos disponibles:

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse Spark Open 816B-A42B (esta ficha, GGUF de jucee) | 819.991.575.808 | No disponible | Muse Model License | GGUF (UD-IQ2_XXS) | Orientado a Apple Silicon y Jucee |
| Muse Spark Open 816B-A42B (original de Meta) | 819.991.575.808 | No disponible | Muse Model License | Safetensors | Modelo base |
| Muse Spark Open 816B-A42B GGUF de unsloth | No disponible | No disponible | Muse Model License | GGUF | Conversion GGUF original referenciada |
| DFlash 2 (modelo borrador) | No disponible | No disponible | NVIDIA Open Model Agreement | No disponible | Decodificacion especulativa |

No se dispone de datos de benchmarks de calidad que permitan una comparación de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- La licencia Muse Model License incluye un Exhibit A Usage Policy con restricciones de uso; es imprescindible revisar `LICENSE.md` antes de cualquier despliegue comercial.
- La cuantización UD-IQ2_XXS es extremadamente agresiva (2 bits por peso aproximadamente); es esperable una degradación de calidad respecto a los pesos originales en safetensors, aunque no se han publicado evaluaciones que la cuantifiquen.
- No se dispone de información sobre sesgos, tasas de alucinación o limitaciones idiomáticas del modelo base en la documentación proporcionada.
- La longitud máxima de contexto no está documentada; las mediciones llegan hasta 32K, pero no se confirma que sea el límite del modelo.
- El rendimiento medido depende de la app Jucee v0.1.0 y de hardware Apple Silicon específico; no hay garantías de que otras implementaciones (llama.cpp estándar, vLLM) alcancen cifras similares.
- El streaming desde SSD en equipos de 128 GB puede degradar la latencia de forma significativa en comparación con la ejecución íntegra en memoria.
- El repositorio tiene un único like y 2036 descargas, lo que indica una validación comunitaria limitada.
- La fecha de creación del repositorio (25 de noviembre de 2026) y su actualización (30 de noviembre de 2026) deben tenerse en cuenta al evaluar la vigencia de los datos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jucee/Muse-Spark-Open-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B
- Modelo borrador DFlash 2 (espejo): https://huggingface.co/jucee/Muse-Spark-Open-DFlash2
- Modelo borrador DFlash 2 (original NVIDIA): https://huggingface.co/nvidia/Muse-Spark-Open-816B-A42B-DFlash2
- Conversion GGUF original (unsloth): https://huggingface.co/unsloth/Muse-Spark-Open-816B-A42B-GGUF
- Aplicacion Jucee: https://jucee.ai
- Descarga de Jucee para macOS (DMG): https://github.com/bitnautlabs/jucee/releases/latest
- Codigo fuente de Jucee: https://github.com/bitnautlabs/jucee
