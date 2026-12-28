# kataguru/Qwen4-35B-A3B-Sovereign-v2-QuantWise-v4.1-GGUF

## Resumen

Kataguru Qwen4-35B-A3B Sovereign-v2 QuantWise v4.1 es un derivado afinado y cuantizado del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario kataguru en formato GGUF para llama.cpp y LM Studio. El modelo base tiene 35.896.231.808 parámetros en una arquitectura MoE (mezcla de expertos) que activa aproximadamente 3B parámetros por token, y el derivado mantiene ese esquema con capacidades multimodales (image-text-to-text) y un cabezal especulativo MTP (Multi-Token Prediction) denominado 1207 MTP.

El modelo está orientado a usos soberanos europeos, con especial énfasis en finlandés, código y tareas de visión, y se distribuye sin censura (tag "uncensored") mediante una técnica quirúrgica de eliminación de residuos llamada SOMA-LAST. La publicación incluye tres niveles de cuantización QuantWise 4.1 (Good, Medium y Small) y los archivos auxiliares de visión (mmproj) y de embeddings por capa (engram/--ple).

Su relevancia radica en que permite ejecutar un modelo MoE de 35B con activación de 3B parámetros en GPUs de consumo (desde 12 GB de VRAM) gracias a la cuantización agresiva de expertos y a la carga perezosa de engram desde RAM/SSD, lo que lo hace accesible para despliegues locales en idiomas europeos poco representados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), multimodal image-text-to-text, con cabezal especulativo MTP |
| Parametros totales | 35.896.231.808 (35,9B) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de arranque usa `-c 32768`) |
| Tipos de cuantizacion | QuantWise 4.1 en tres niveles: Good (17,86 GiB), Medium (13,50 GiB), Small (10,50 GiB); cuantizaciones IQ1_M/IQ2_S en expertos intermedios de Small; Engram en IQ4_NL y Q5_1; mmproj en Q8_0 y f16 |
| Idiomas soportados | Finés (fi), inglés (en), sueco (sv), alemán (de), francés (fr) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible para este derivado cuantizado) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del base Qwen/Qwen4-35B-A3B, con 35,9B parámetros totales y enrutamiento que activa únicamente ~3B parámetros por token. El derivado Sovereign-v2 añade un cabezal de decodificación especulativa MTP (1207 MTP), tres "cartuchos" de dominio disjuntos y una tabla de engram/Per-Layer Embedding (`--ple`) que se lee de forma perezosa desde RAM o SSD, sin ocupar VRAM.

El proceso de cuantización QuantWise 4.1 se denomina Cholesky GPTQ con Ridge SwiGLU unificado, rotación de Hadamard de Paley y eliminación de signos de cero en llama.cpp; sobre las 160/160 proyecciones densas siempre activas se aplica GPTQ de Cholesky enrutado a los expertos MoE. Además, se aplica SOMA-LAST para eliminar el residuo de censura sin tocar ninguno de los expertos enrutados. Los datos de entrenamiento del modelo base (tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional y razonamiento multilingüe en finés, inglés, sueco, alemán y francés.
- Comprensión de imagen-texto (pipeline image-text-to-text) mediante proyector de visión mmproj; la model card reporta OCR de banner verificado en 98 ms con mmproj-Q8_0.
- Generación de código y tareas técnicas, orientado a "Finnish + European + Coding".
- Decodificación especulativa mediante cabezal MTP (1207 MTP).
- Modo sin censura (SOMA-LAST) que elimina residuos de censura en los últimos componentes.
- Compatible con llama.cpp y LM Studio (100% stock de llama.cpp, según la model card).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling y agentes: no disponible en la información proporcionada (no se menciona explícitamente).

## Casos de uso

- Atención al cliente en finés y otros idiomas nórdicos: el modelo puede gestionar conversaciones multi-turno en finés, sueco, alemán, francés e inglés, cubriendo mercados europeos sin depender de modelos propietarios.
- OCR y extracción de información de documentos: el proyector de visión Q8_0 permite leer texto en imágenes (la model card reporta OCR verificado en 98 ms) para digitalización de facturas, formularios o banners.
- Generación de código en pipelines locales: orientado a "Coding", puede desplegarse con llama-server y consumirse vía API compatible con endpoints para tareas de autocompletado o asistencia.
- Despliegue soberano en infraestructura europea: la cuantización QuantWise 4.1 permite correr el modelo en una sola RTX 5090 a 204 tok/s (nivel Good), o en GPUs de 12 GB con el nivel Small, facilitando cumplimiento de residencia de datos.
- Prototipado rápido con LM Studio: el modelo se distribuye en GGUF con offload GPU y se puede dividir entre VRAM y RAM del sistema (8–12 GB de VRAM + 24–32 GB de RAM), útil para desarrolladores con hardware de consumo.
- Análisis multimodal de imágenes técnicas: clasificación o descripción de capturas, diagramas o documentos escaneados mediante image-text-to-text.
- Modelo base para experimentación en investigación de cuantización: el repo sirve como referencia de QuantWise 4.1 con métricas de MSE y PPL comparadas con RTN en los tres niveles.

## Benchmarks y rendimiento

La model card reporta métricas internas de QuantWise 4.1 (no benchmarks estándar como MMLU o HumanEval):

| Tier | Tamano de pesos | MSE vs RTN (held-out) | PPL finés vs RTN | Tokens/s (1x RTX 5090) |
|---|---:|---:|---:|---:|
| Good | 17,86 GiB | 0,0294 → 0,0237 (-19,5%) | 3,1903 vs 3,2638 | 204,1 |
| Medium | 13,50 GiB | 0,1096 → 0,0892 (-18,6%) | 3,3089 vs 3,4199 | 200,8 |
| Small | 10,50 GiB | 0,3195 → 0,2650 (-17,1%) | 3,6902 vs 4,1002 (-10,0%) | 197,2 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Nivel Good (17,86 GiB): 24 GB de VRAM para 100% GPU (RTX 3090, 4090, 5090) a 204 tok/s; o 12 GB de VRAM + 32 GB de RAM en modo híbrido.
- Nivel Medium (13,50 GiB, recomendado): 16 GB de VRAM para 100% GPU (RTX 4060 Ti 16G, 5060 Ti 16G, 5070 Ti); o 8 GB de VRAM + 24–32 GB de RAM en híbrido.
- Nivel Small (10,50 GiB): 12 GB de VRAM (RTX 3060 12G, 4070, 5070); o 6–8 GB de VRAM + 24 GB de RAM en híbrido.
- Engram (`--ple`, 10,7 GiB IQ4_NL): se lee desde RAM/SSD y no consume VRAM; opcionalmente 14,7 GiB en Q5_1.
- Proyector de visión opcional: 586 MiB (Q8_0) o 858 MiB (f16).
- Despliegue: llama.cpp (b13029 o superior, según la model card) y LM Studio; la model card no menciona vLLM ni TGI.
- Al ser un modelo MoE con ~3B parámetros activos, el desglose GPU/RAM híbrido mantiene velocidad razonable incluso con 8–12 GB de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---:|---|---|
| Qwen4-35B-A3B (base) | ~3B | No disponible | Apache 2.0 | Safetensors/GPTQ | Base sin finetuning europeo ni cuantización QuantWise |
| Kataguru Sovereign-v2 QuantWise Good (17,86 GiB) | ~3B | No disponible | Apache 2.0 | GGUF | Incluye MTP, visión y SOMA |
| Kataguru Sovereign-v2 QuantWise Medium (13,50 GiB) | ~3B | No disponible | Apache 2.0 | GGUF | Aproxima la calidad del Good en 4,35 GiB menos |
| Kataguru Sovereign-v2 QuantWise Small (10,50 GiB) | ~3B | No disponible | Apache 2.0 | GGUF | Cabe en GPUs de 12 GB; PPL finés -10% frente a RTN |

No se dispone de datos de comparación con modelos externos como Llama o Mistral en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks publicados son métricas internas de cuantización y perplejidad en finés, no resultados estándar (MMLU, HumanEval) que permitan comparación directa con otros modelos.
- El modelo está etiquetado como "uncensored"; la eliminación de censura vía SOMA-LAST puede aumentar el riesgo de alucinación o de respuestas inapropiadas, por lo que se recomienda supervisión en producción.
- Aunque la licencia es Apache 2.0, el modelo base Qwen4-35B-A3B debe verificarse con su licencia original antes de uso comercial.
- El idioma soportado está limitado a finés, inglés, sueco, alemán y francés; no se garantiza calidad fuera de esos idiomas.
- El nivel Small usa cuantizaciones agresivas (IQ1_M/IQ2_S) en expertos intermedios, con un aumento del 10% en PPL finés frente a RTN; para máxima precisión se recomienda Good o Medium.
- El repo completo pesa 73,3 GB, pero el despliegue requiere seleccionar un solo tier y los archivos auxiliares; el engram puede ocupar 10,7–14,7 GiB de RAM/SSD.
- Los datos de entrenamiento del modelo base no se detallan en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kataguru/Qwen4-35B-A3B-Sovereign-v2-QuantWise-v4.1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- DOI QuantWise 4.1: https://doi.org/10.5281/zenodo.25700661
- Zenodo: https://zenodo.org/record/25700661
