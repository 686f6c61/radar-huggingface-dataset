# Cold-ServeLabs/Dark-Frost-35B-GSQ-RCO-GGUF

## Resumen

Dark-Frost-35B-GSQ-RCO-GGUF es una cuantización comunitaria en formato GGUF del checkpoint experimental Dark-Frost-35B, publicado por el laboratorio independiente Cold-Serve Labs. El modelo subyacente procede de Blackfrost AI y se construye sobre la arquitectura Qwen4-35B-A3B de Qwen, un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos, con contexto nativo de 1M tokens, capacidad de visión y decodificación multi-token (MTP). El modelo está orientado explícitamente a investigación en ciberseguridad, OSINT y flujos de trabajo de investigación autorizados.

La aportación técnica de este repositorio no es un nuevo entrenamiento, sino un empalme ("splice") verificado de tensores: toma la base cuantizada GSQ-RCO de ISTA-DASLab y sustituye únicamente los 51 tensores no-experto que Blackfrost AI modificó respecto al Qwen4-35B-A3B original (222,36M de parámetros), preservando el resto byte a byte. Esto permite obtener el comportamiento del checkpoint Dark-Frost con un peso en disco de aproximadamente 13,52-15,50 GiB para el primer shard, sin recuantizar los 120 tensores de expertos enrutados ni la tabla PLE de n-gramas de 20,5B parámetros.

Es relevante porque demuestra una metodología de cuantización quirúrgica reproducible y auditable (diffs SHA-256 tensor a tensor), útil para investigadores que quieran desplegar variantes experimentales de modelos MoE grandes en hardware modesto sin perder las modificaciones del autor original. No obstante, se trata de un artefacto 100% experimental, sin benchmarks publicados y con cero descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con atención híbrida (Gated DeltaNet + full attention) y MTP |
| Parametros totales | 20.480.458.752 (según safetensors del repo base); arquitectura declarada 35B totales |
| Parametros activos | 3B (MoE, según model card) |
| Longitud de contexto | 1M tokens nativo (según model card) |
| Tipos de cuantizacion | GSQ-RCO: Q2_K_XL, IQ3_XXS, IQ3_S (Shard 1); tabla PLE en Q8_0; proyector visión BF16 |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (multishard; mmproj BF16 para visión) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos que combina capas de atención completa con capas Gated DeltaNet (una variante de atención lineal/SSM), lo que reduce el coste computacional en contextos largos. Incluye 40 bloques con expertos enrutados más un bloque 40 dedicado a Multi-Token Prediction (MTP), y una tabla PLE (per-layer embedding) de n-gramas de 20,5B parámetros. La variante Dark-Frost de Blackfrost AI modifica 51 tensores no-experto respecto al modelo stock: 6 tensores de puente PLE en la capa 1, 24 proyecciones down del shared expert, 19 proyecciones de salida de Gated DeltaNet y 2 proyecciones de salida de atención completa. Los análisis del repositorio describen estas modificaciones como actualizaciones de bajo rango que preservan la norma (rank-2 residual-writer), con similitud coseno frente al stock entre 0,991 y 1,000.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el checkpoint Dark-Frost. La innovación destacable de este repositorio es metodológica: un empalme de precisión verificada (lectura de vuelta con coseno 1,000000 y error absoluto máximo 0,0) que mantiene intactos los expertos enrutados y la asignación de bits mixta de GSQ-RCO de ISTA-DASLab, además de preservar MTP y el proyector de visión byte a byte.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de hasta 1M tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante proyector de visión BF16.
- Decodificación multi-token (MTP) para acelerar la generación.
- Capacidades orientadas a ciberseguridad, OSINT e investigación, según declara el autor del checkpoint base.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte explícito de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés según la model card.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Investigación en ciberseguridad autorizada: análisis de artefactos, correlación de indicadores y apoyo a analistas en entornos controlados, aprovechando el ajuste temático del checkpoint Dark-Frost.
- OSINT y flujos de investigación: resumen y extracción de entidades sobre documentos largos gracias a la ventana de 1M tokens, útil para consolidar grandes volúmenes de fuentes abiertas.
- Análisis de documentos técnicos extensos: informes, RFCs o registros de auditoría que superan el contexto de modelos convencionales, procesados en una sola pasada.
- Procesamiento de capturas y material visual: el proyector de visión permite describir o extraer texto de imágenes dentro de pipelines de triaje, aunque conviene validar la calidad al estar cuantizado el resto del modelo.
- Despliegue en hardware de gama media: con el shard principal en 13,52-15,50 GiB, encaja en GPUs de consumo con 16-24 GB de VRAM para prototipos y pruebas de concepto.
- Evaluación comparativa de cuantizaciones: sirve como banco de pruebas para estudiar el impacto de GSQ-RCO frente a otras cuantizaciones sobre un mismo checkpoint, dado el rigor del diff publicado.
- Reproducibilidad de investigación: el empalme verificable permite a otros grupos auditar cómo afectan modificaciones puntuales de tensores al comportamiento del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el Shard 1 ocupa 13,52-15,50 GiB según cuantización; hay que sumar el shard de la tabla PLE (20,5B parámetros en Q8_0) y el proyector de visión BF16, por lo que el total en memoria supera ampliamente el tamaño del shard principal.
- GPU recomendadas: para el conjunto completo, GPUs de datacenter con 80 GB (A100, H100) o configuraciones multi-GPU; para el shard principal aislado, RTX 4090 (24 GB) o RTX 4080 (16 GB) con margen ajustado.
- Cabe en GPU de consumo: parcialmente; el shard principal sí en 16-24 GB, pero la tabla PLE de 20,5B parámetros requiere planificación adicional de memoria o offload.
- Opciones de despliegue: llama.cpp (verificado con llama-completion en CPU con -ngl 0 y salida coherente para Q2_K_XL), y por extensión Ollama u otros frontends compatibles con GGUF; soporte en vLLM o TGI no confirmado.
- Latencia y throughput: no disponible; solo se documenta una prueba de generación en CPU sin errores ni NaN.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Dark-Frost-35B-GSQ-RCO-GGUF | 35B totales / 3B activos | 1M | Apache-2.0 | Cuantización comunitaria experimental, sin benchmarks |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | 1M | Apache-2.0 | Base de cuantización sin las modificaciones Dark-Frost |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | 1M | Apache-2.0 | Modelo stock de referencia |
| Blackfrost-AI/Dark-Frost-35B | 35B totales / 3B activos | 1M | Apache-2.0 | Checkpoint original sin cuantizar |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo 100% experimental: no apto para producción sin evaluación propia; no hay benchmarks publicados.
- Cero descargas y cero likes en el momento de la ficha, lo que implica ausencia de validación comunitaria independiente.
- Solo inglés: no hay soporte multilingüe declarado.
- Riesgo de alucinación no cuantificado; las capacidades orientadas a ciberseguridad requieren supervisión humana y uso autorizado.
- La cuantización agresiva (Q2_K_XL, IQ3_XXS, IQ3_S) puede degradar la calidad respecto al checkpoint original en Q8_0, especialmente en tareas de razonamiento fino.
- El autor declara que honrará cualquier solicitud de retirada por parte de los mantenedores upstream; la disponibilidad futura del repositorio no está garantizada.
- La licencia Apache-2.0 permite uso comercial, pero el carácter experimental y el origen comunitario del empalme aconsejan revisar la procedencia de cada artefacto antes de integrarlo.
- El pipeline image-text-to-text no implica que la calidad de visión esté preservada tras el proceso de cuantización del resto del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Cold-ServeLabs/Dark-Frost-35B-GSQ-RCO-GGUF
- Modelo base original: https://huggingface.co/Blackfrost-AI/Dark-Frost-35B
- Base de cuantización GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- GGUF intermedio de referencia: https://huggingface.co/freakyskittle/Dark-Frost-35B-GGUF
- Modelo stock Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio del autor: https://coldservelabs.com
- GitHub del autor: https://github.com/Cold-Serve-Labs
- X del autor: https://x.com/Coldservelabs
- Ko-fi del autor: https://ko-fi.com/coldservelabs
- Papers citados en los tags: arxiv:2604.18556, arxiv:2605.00649
