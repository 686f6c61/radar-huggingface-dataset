# Corpus-Lab/Qwen4-35B-A3B-Korean-v2-GGUF

## Resumen

Qwen4-35B-A3B-Korean-v2-GGUF es un ajuste fino (finetune) en coreano del modelo Qwen/Qwen4-35B-A3B, desarrollado por Corpus-Lab y distribuido en formato GGUF cuantizado en Q4_K_M. El modelo está especializado en tareas de document grounding: extracción literal de citas de documentos, cumplimiento de etiquetas de reserva designadas (cuando la respuesta no está en el documento), y trazabilidad de historiales de revisión y rollback. Se publica como una versión experimental "pre-blind", es decir, con evaluación interna en desarrollo pero sin conjunto de evaluación sellado medido todavía.

El modelo se entrenó en dos etapas (SFT y DPO) mediante LoRA con 390 módulos, 46,4 millones de parámetros entrenables y 1.479 pares de preferencia en 93 pasos, partiendo del modelo base Qwen4-35B-A3B. La arquitectura subyacente es un transformer MoE (el sufijo A3B indica 3B de parámetros activos, con 55,5 mil millones de parámetros totales en los metadatos del Hub). El repositorio incluye, además de los pesos GGUF, un harness de ejecución propio (`qwen4_ko_serve.py` v4.7) con servidor OpenAI-compatible en un solo puerto, scripts de arranque en un clic (`run.sh`/`run.bat`) y 16 grupos de tests de autoverificación.

Su relevancia radica en que ataca un problema concreto de los pipelines RAG y de revisión documental en coreano: reducir la fabricación de citas y respetar de forma estricta etiquetas de "no verificable" cuando el dato no aparece en el documento. Es un modelo de nicho, orientado a despliegue local con llama.cpp, no un modelo generalista.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B; sufijo A3B = 3B activos) |
| Parámetros totales | 55.518.065.792 (según metadatos del Hub) |
| Parámetros activos | 3B (según nomenclatura del modelo base) |
| Longitud de contexto | No disponible en la información proporcionada (el harness menciona configuración de 64K en un solo slot) |
| Tipos de cuantización | Q4_K_M (GGUF); la familia incluye además MXFP8/NVFP4 (Basalt) y MLX 8-bit/4-bit (Splash) en repos separados |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M, ~30,64 GiB / 32,90 GB + mmproj de 586 MiB) |
| Pipeline | image-text-to-text (multimodal) |
| Librería | gguf |
| Tamaño del repo | 33,5 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Relación con el base | finetune |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con 55,5 mil millones de parámetros totales y aproximadamente 3B activos por token. El ajuste fino de Corpus-Lab se realizó en dos etapas: Stage 1 con SFT y Stage 2 con DPO, sobre un adaptador LoRA denominado `core_plus_router` con 390 módulos, 46,4 millones de parámetros entrenables, 1.479 pares de preferencia y 93 pasos de entrenamiento. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

La especialización declarada es el "document grounding": extracción literal de fragmentos, cumplimiento de etiquetas de reserva designadas (por ejemplo, la etiqueta coreana de "no verificable"), y seguimiento de revisiones y rollbacks en documentos con múltiples versiones. El repo también incluye un harness propio (`qwen4_ko_serve.py` v4.7) que expone un servidor OpenAI-compatible en un único puerto, con perfiles `document` (temperatura 0 por defecto, guardas desactivadas) y `writing` (eliminación automática de caracteres hanja entre paréntesis mediante Unihan `kHangul`), autenticación por `QWEN4_API_KEY`/`LLAMA_API_KEY` y protección frente a Slowloris. El modelo también se publica en variantes Basalt (MXFP8/NVFP4) y Splash (MLX 8-bit/4-bit) en repositorios separados, con capacidades de DFlash 2, MTP y visión integradas en el formato `.basalt`.

## Capacidades

- Generación de texto en coreano e inglés, con especialización en tareas de document grounding.
- Extracción literal de citas: en la evaluación interna H1, 99,44% de coincidencia literal (179/180 slots, cero citas fabricadas).
- Cumplimiento estricto de etiquetas de reserva designadas: 100% en la evaluación H2 (40/40), frente al 17,5% del modelo base en sentido estricto.
- Trazabilidad de revisiones y rollbacks: 100% en la evaluación H5 (40/40), con 0% de valores de versiones obsoletas.
- Cumplimiento de restricciones de relaciones densas y vinculación de entidades: 100% / 85% en H3.
- Capacidad multimodal (pipeline image-text-to-text), con mmproj de 586 MiB en el paquete GGUF.
- Soporte de tool calling / function calling a través del servidor OpenAI-compatible del harness.
- Capacidades multilingües limitadas a coreano e inglés.
- Modo de escritura con limpieza automática de hanja entre paréntesis (perfil `writing`).

## Casos de uso

- **Revisión de contratos y políticas en coreano**: el modelo puede extraer citas literales de cláusulas con una tasa de coincidencia verbatim del 99,44% en la evaluación interna, lo que reduce el riesgo de paráfrasis no fiel en contextos legales o de compliance.
- **Pipelines RAG con verificación de citas**: al mantener cero fabricaciones en 180 slots de evaluación, es adecuado para sistemas donde cada afirmación debe ir acompañada de un fragmento textual verificable del documento fuente.
- **Seguimiento de versiones y rollbacks documentales**: en documentos con múltiples revisiones y cambios revertidos, el modelo logra un 100% de precisión en la evaluación H5, reflejando solo los valores de la versión vigente.
- **Atención al cliente con base documental**: el cumplimiento del 100% de la etiqueta de reserva designada permite que el modelo responda "no verificable" en lugar de inventar datos cuando la información no está en la base de conocimiento.
- **Generación de informes estructurados en JSON**: el harness incluye un perfil `document` con temperatura 0 por defecto y validación de esquemas, adecuado para extracción estructurada en pipelines de datos.
- **Despliegue local en macOS/Linux/Windows con llama.cpp**: el repo incluye `run.sh`/`run.bat` y un servidor OpenAI-compatible en un solo puerto, lo que permite conectar Open WebUI, Cursor o SDKs de OpenAI sin configuración adicional.
- **Extracción multimodal de documentos**: al ser un modelo image-text-to-text con mmproj incluido, puede procesar documentos escaneados o con componentes visuales junto con texto.

## Benchmarks y rendimiento

Evaluación interna de desarrollo (`Hard v2.12`, guardas desactivadas, GGUF puro). Los conjuntos sellados `Blind-v2.0` y `Blind-Hard-v2.1` no han sido medidos todavía.

| Evaluación | Q4 base | Temporada 1 (imatrix) | Temporada 2 (Step D-93) |
|---|---:|---:|---:|
| H1 Verbatim (coincidencia literal, 180 slots) | 95,56% | 96,11% | 99,44% (179/180) |
| H1 Full (aprobación JSON por documento, 60 docs) | 61,67% | 71,67% | 78,33% (47/60) |
| H5 Revision (seguimiento de revisiones, 40 casos) | 92,5% | 95,0% | 100,0% (40/40) |
| H2 strict (etiqueta de reserva designada, 40 casos) | 17,5% | 100,0% | 100,0% (40/40) |
| H3 (restricciones de relación / vinculación de entidades) | 100% / 92,5% | 95,0% / 93,75% | 100,0% / 85,0% |
| KorQuAD (subconjunto interno 278 preguntas, EM/F1) | 76,26 / 89,39 | 78,78 / 90,78 | 80,94 / 93,23 |
| Belebele (subconjunto interno 200 preguntas, libre/forzado) | 87,0% / 77,5% | 87,5% / 86,5% | 89,0% / 87,5% |
| LongSum (36 preguntas, ≤5,5K §, reproducción factual / anclaje numérico) | 24,07% / 83,33% | 25,00% / 80,56% | 32,41% / 91,67% |

Nota: los subconjuntos de KorQuAD, Belebele y LongSum son internos y no son directamente comparables con los benchmarks completos.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el GGUF Q4_K_M ocupa 30,64 GiB (32,90 GB) más 586 MiB del mmproj; se necesita al menos ~32 GB de VRAM/RAM unificada para cargarlo completo.
- **GPU recomendadas**: NVIDIA Blackwell (RTX 5090, DGX Spark, PRO 6000) para la variante Basalt; Apple Silicon de 96 GB o más para Splash 8-bit; Apple Silicon de 48–64 GB para Splash 4-bit.
- **Consumer GPU**: el Q4_K_M de 30,64 GiB no cabe en GPUs consumer de 24 GB; requiere RTX 5090 (32 GB) o configuraciones con memoria unificada de 32 GB o más.
- **Opciones de despliegue**: llama.cpp (b12977+), con harness propio `qwen4_ko_serve.py` v4.7 que expone servidor OpenAI-compatible en `http://127.0.0.1:18480/v1`; también vía `run.sh`/`run.bat`. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- **Rendimiento medido**: RTX 5090 con Basalt NVFP4 alcanza 263,6 tok/s (pico 896,4); DGX Spark 67,0/57,0 tok/s; M4 Max con Splash 8-bit 89,71 tok/s (pico H1 287,9) y con Splash 4-bit 122,81 tok/s (pico H1 362,8). No hay datos de rendimiento del GGUF Q4_K_M en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Korean-v2-GGUF | 55,5B totales / 3B activos | No disponible | Document grounding en coreano | Apache 2.0 | Hugging Face (GGUF, Basalt, Splash) |
| Qwen/Qwen4-35B-A3B (base) | 55,5B totales / 3B activos | No disponible | Generalista multimodal | Apache 2.0 | Hugging Face |
| Temporada 1 (imatrix) de Corpus-Lab | 55,5B totales / 3B activos | No disponible | Document grounding en coreano (versión previa) | Apache 2.0 | Hugging Face |
| Variantes Basalt / Splash del mismo modelo | 55,5B totales / 3B activos | No disponible | Document grounding en coreano, optimizadas por hardware | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- **Versión experimental pre-blind**: los conjuntos de evaluación sellados `Blind-v2.0` y `Blind-Hard-v2.1` no han sido medidos, por lo que las cifras publicadas son de evaluación interna de desarrollo y pueden no generalizar.
- **Aprobación por documento del 78,33%**: aunque la coincidencia literal es del 99,44%, la tasa de aprobación completa por documento es del 78,33% (47/60); se recomienda usar un harness de verificación contra el documento fuente.
- **Regresión en vinculación de entidades**: H3 baja de 92,5% (base) a 85,0% (temporada 2), una caída de 8,75 puntos porcentuales.
- **LongSum con reproducción factual baja**: 32,41% en reproducción factual, aunque el anclaje numérico sube al 91,67%; no es fiable para resumen de documentos largos.
- **Idiomas limitados**: solo coreano e inglés; no hay soporte declarado de español.
- **Escritura libre y ensayos**: el autor recomienda mantener la temporada 1 para escritura libre y ensayos, y el modelo base Qwen4-35B-A3B para programación; este finetune no está optimizado para esas tareas.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia que debe verificarse por separado.
- **Riesgo de alucinación**: aunque la evaluación interna reporta cero citas fabricadas, el modelo sigue siendo un LLM y puede alucinar fuera de los dominios evaluados; se recomienda validación posterior.
- **Dependencia del harness**: el servidor incluido fija temperatura 0 por defecto en el perfil `document` y desactiva guardas; el comportamiento puede variar si se usa llama.cpp directamente sin el harness.

## Enlaces

- Hugging Face: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-GGUF
- Variante Basalt (MXFP8 + NVFP4): https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Basalt
- Variante Splash MLX 8-bit: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Splash-8bit
- Variante Splash MLX 4-bit: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Splash-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
