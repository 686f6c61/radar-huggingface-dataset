# mudler/Inkling-2-Mini-Uncensored-APEX-GGUF

## Resumen
Inkling-2-Mini-Uncensored-APEX-GGUF es un conjunto de cuantizaciones GGUF del modelo OpenUncensored/Inkling-2-Mini-Uncensored, una derivada "abliterated" (sin rechazo aprendido) del modelo thinkingmachines/Inkling-2-Mini. Lo publica mudler, responsable del proyecto LocalAI y del proyecto APEX, en un repositorio que agrupa ocho variantes de cuantización para distintos niveles de VRAM, además de archivos auxiliares (proyector de visión y borrador de decodificación especulativa).

El checkpoint original tiene 26.070.385.152 parámetros (unos 26.000 millones) con arquitectura de mezcla de expertos (MoE). Las cuantizaciones van de 11,34 GB (tier Nano, solo con imatrix) a 20,68 GB (tier Balanced), e incluyen un proyector multimodal en F16 y un borrador DSpark para decodificación especulativa. El modelo se publica bajo licencia Apache 2.0.

Es relevante ahora porque el autor describe los archivos como una "preview sin evaluar": se comprobó que cargan y producen texto coherente, pero no se han medido perplejidad, KL ni benchmarks. La serie APEX propone cuantizar los expertos enrutados en precisiones más bajas que el resto de tensores según su papel y posición en la red, aprovechando que solo una fracción del MoE se activa por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador de mezcla de expertos (MoE) |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Tiers Quality, Balanced, Compact, Mini y Nano, con y sin imatrix; imatrix propia incluida como `imatrix.gguf` (90.752.000 bytes) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

Tamaños de los archivos publicados:

| Archivo | Tamano | Uso previsto |
|---|---|---|
| Inkling-2-Mini-Uncensored-APEX-Quality.gguf | 20,07 GB | maxima calidad |
| Inkling-2-Mini-Uncensored-APEX-I-Quality.gguf | 20,07 GB | maxima calidad, imatrix |
| Inkling-2-Mini-Uncensored-APEX-Balanced.gguf | 20,68 GB | proposito general |
| Inkling-2-Mini-Uncensored-APEX-I-Balanced.gguf | 20,68 GB | proposito general, imatrix |
| Inkling-2-Mini-Uncensored-APEX-Compact.gguf | 14,10 GB | GPU de consumo |
| Inkling-2-Mini-Uncensored-APEX-I-Compact.gguf | 14,10 GB | GPU de consumo, imatrix |
| Inkling-2-Mini-Uncensored-APEX-I-Mini.gguf | 12,36 GB | pequeno, solo imatrix |
| Inkling-2-Mini-Uncensored-APEX-I-Nano.gguf | 11,34 GB | el mas pequeno, solo imatrix |

## Arquitectura y entrenamiento
La arquitetura es de mezcla de expertos (MoE), según las etiquetas del repositorio y el texto de la model card. La cuantización APEX ("Adaptive Precision for EXpert Models") asignia precisiones distintas según el papel del tensor y la posición de la capa: los expertos enrutados concentran la mayor parte de los pesos pero solo unos pocos se activan por token, por lo que toleran precisión más baja. No se dispone de datos sobre número de expertos, top-k de enrutamiento, dimensión del estado oculto ni cabezas de atención.

El modelo base está derivado por "abliteration" (eliminación direccional de las direcciones de rechazo) a partir de thinkingmachines/Inkling-2-Mini. La model card de esta cuantización no documenta el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO. Las cuantizaciones `I-` utilizan una importance matrix calculada sobre los propios pesos BF16 de este modelo (no reutilizada de un modelo distinto), con datos de calibración de chat, código, razonamiento, tool calling, trazas agénticas y Wikipedia. El checkpoint fuente ocupa unos 19,5 GB en pesos de 4 y 8 bits: los tiers Quality y Balanced no son más pequeños que origen, sino que conservan más bits por peso.

## Capacidades
- Generación de texto conversacional multi-turno (pipeline `conversational`, `endpoints_compatible`).
- Capacidades de visión mediante el proyector `mmproj-Inkling-2-Mini-Uncensored-F16.gguf`, convertido del checkpoint OpenUncensored con `convert_hf_to_gguf.py --mmproj`.
- Decodificación especulativa opcional mediante el borrador DSpark Q8_0 (`--spec-type draft-dspark`), derivado del bloque `mtp.safetensors` del checkpoint upstream.
- Razonamiento y generación de código: el material de calibración de la imatrix incluye chat, código, razonamiento, tool calling y trazas agénticas, aunque el repo no detalla las capacidades efectivas medidas.
- Comportamiento "uncensored" (abliterated): el autor no ha probado el comportamiento de rechazo del modelo cuantizado.
- Multilingüe: no disponible (los idiomas no figuran en los metadatos del repositorio).

## Casos de uso
- Asistente conversacional local con visión: desplegar el tier Compact (14,10 GB) en una GPU de 24 GB junto con el proyector F16 (0,64 GB) para turnos de chat que incluyan capturas o diagramas, usando llama.cpp o LocalAI.
- Investigación sobre alineación y seguridad: el linaje "abliterated" permite estudiar cómo el paso de abliteración afecta al comportamiento de rechazo y a la calidad general; el repositorio sirve como base reproducible comparando tiers con y sin imatrix.
- Evaluación de decodificación especulativa: usar el borrador DSpark (0,50 GB) con `--spec-type draft-dspark` en llama.cpp b12720 o posterior para medir la aceleración obtenida frente a generar sin borrador, teniendo en cuenta que el borrador se entrenó contra el modelo upstream, no contra esta derivada abliterada.
- Servidores de inferencia compatibles con API de endpoints: el repositorio está etiquetado como `endpoints_compatible`, por lo que se puede exponer el GGUF a través de LocalAI o cualquier runtime compatible para pruebas de integración con clientes de chat.
- Punto de partida para pipelines experimentales de tool calling y trazas agénticas: la imatrix incluyó este tipo de datos, así que el tier Balanced es un candidato razonable para prototipos de agentes; conviene validar la calidad antes de producción dada la falta de benchmarks.
- Comparativas de cuantización en hardware modesto: el tier Nano (11,34 GB) permite ejecutar el MoE en tarjetas con 12-16 GB y medir el compromiso calidad/tamaño frente a los tiers superiores, sin necesidad de ejecutar el modelo en BF16.
- Generación de datos sintéticos sobre temas con refusals habituales: el modelo abliterated puede usarse en entornos controlados para obtener completaciones que modelos alineados rechazan, siempre asumiendo la responsabilidad del uso y las obligaciones de Apache 2.0.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que los archivos son una preview sin evaluar: se comprobó la carga y la coherencia de texto en un prompt corto por tier, un prompt con imagen y una ejecución del borrador, pero no se han calculado perplejidad ni divergencia KL. Tampoco se midió throughput ni latencia.

## Requisitos de hardware
- VRAM estimada para inferencia: depende del tier y de la longitud de contexto. El tier Nano (11,34 GB) cabe en 12-16 GB; Compact (14,10 GB) en 16-24 GB; Balanced y Quality (20,07-20,68 GB) en 24 GB o más, con margen para KV cache según contexto. El proyector F16 añade 0,64 GB y el borrador DSpark Q8_0 otros 0,50 GB.
- GPU recomendadas: cualquier GPU con 24 GB para los tiers Balanced/Quality; tarjetas de 16-24 GB para Compact (RTX 4090, RTX 3090, RTX 5080/5090 o equivalentes); para los tiers mayores también A100/H100/H200. El autor menciona que su equipo local es una NVIDIA DGX Spark con 122 GB de memoria unificada.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con los tiers Compact, Mini y Nano; los tiers Balanced y Quality entran en 24 GB sin contexto largo extenso.
- Opciones de despliegue: llama.cpp (b12720 o posterior para el borrador dspark), LocalAI, y cualquier runtime GGUF con soporte MoE; Ollama o vLLM no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponible. La decodificación especulativa con el borrador DSpark es la única optimización de velocidad indicada, sin cifras.

## Comparativa con modelos similares
No hay benchmarks publicados para este modelo, por lo que la comparación se limita a disponibilidad y linaje.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-APEX-GGUF (este) | 26,07B totales (MoE) | no disponible | Apache 2.0 | Cuantizaciones APEX GGUF, proyector vision y drafter incluidos; sin evaluar |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | Modelo upstream del que deriva el abliterated |
| OpenUncensored/Inkling-2-Mini-Uncensored | no disponible | no disponible | no disponible | Derivada abliterated sin cuantizar (~19,5 GB en 4/8 bits) |
| mudler/Inkling-2-Mini-APEX-GGUF | no disponible | no disponible | Apache 2.0 | Mismas cuantizaciones APEX sobre el modelo upstream, sin abliterar |
| unsloth/Inkling-2-Mini-GGUF | no disponible | no disponible | Apache 2.0 | Publica un drafter equivalente (SHA-256 idéntico al de este repo) |

## Limitaciones y advertencias
- Preview sin evaluar: no hay perplejidad, KL ni benchmarks; la calidad y el comportamiento del modelo no están garantizados.
- Comportamiento de rechazo no probado: el autor no verificó si la abliteración eliminó efectivamente los rechazos ni con qué coste en calidad.
- Alucinación y sesgos: no hay estudios; el origen abliterated puede degradar la calibración y la adherencia a instrucciones de seguridad.
- Contexto e idiomas desconocidos: los metadatos no indican longitud de contexto ni idiomas soportados.
- El borrador DSpark se entrenó contra el modelo upstream, no contra esta derivada abliterada; aunque embebding, unembedding, norm y `mtp.safetensors` son byte-idénticos a los del upstream, la eficacia de la decodificación especulativa no está medida en esta variante.
- El archivo `dspark-Inkling-2-Mini-Q8_0_Old.gguf` solo carga en builds antiguos del fork de llama.cpp de Unsloth; el llama.cpp principal no lo admite. Usar un solo borrador.
- Licencia Apache 2.0: permite uso comercial con atribución; no hay cláusulas adicionales conocidas, pero el autor del modelo base no ha participado en estas cuantizaciones y su model card sigue siendo responsable del comportamiento del modelo.
- Los tiers Quality y Balanced no ahorran espacio frente al checkpoint fuente (~19,5 GB); si el objetivo es reducir huella, hay que usar Compact, Mini o Nano.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mudler/Inkling-2-Mini-Uncensored-APEX-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
- Modelo upstream: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Proyecto LocalAI: https://github.com/mudler/LocalAI
- Proyecto APEX: https://github.com/localai-org/apex-quant
- Cuantizaciones APEX del modelo upstream: https://huggingface.co/mudler/Inkling-2-Mini-APEX-GGUF
- Cuantizaciones GGUF de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Apoyo al autor (Patreon): https://www.patreon.com/cw/mudler
- Apoyo al autor (Buy Me a Coffee): https://www.buymeacoffee.com/mudler
- Apoyo al autor (GitHub Sponsors): https://github.com/sponsors/mudler
