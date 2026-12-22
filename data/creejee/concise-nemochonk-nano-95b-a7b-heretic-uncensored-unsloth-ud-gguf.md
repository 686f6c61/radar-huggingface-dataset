# CreeJee/Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored-Unsloth-UD-GGUF

## Resumen

Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored (Unsloth Dynamic UD GGUF + LoRA-r64 + MTP) es una publicación de cuantizaciones GGUF del modelo NemoChonk-Nano-95B-A7B-Preview, una arquitectura MoE multimodal de tipo imagen-texto a texto derivada del ecosistema Mistral-5-Nano. El repositorio lo mantiene el usuario CreeJee y combina mediante una fusión de pesos denominada por el autor "Rank-1 40σ Consensus Union-Subspace Surgery" (receta Arm H4) varias variantes del modelo base: Blackfrost Derisked, synthetic0x Heretic, OpenUncensored v2 y Concise v2.

El objetivo declarado es eliminar las direcciones de rechazo (abliteration) preservando al mismo tiempo la capacidad de razonamiento conciso, el multilingüismo y el rendimiento en tareas de ciberseguridad y red-team. El modelo se distribuye en seis niveles de cuantización dinámica Unsloth v3.1 (de UD-IQ2_XXS a UD-Q8_K_XL), junto con un proyector de visión en BF16, una cabeza MTP en Q8_0 y un adaptador LoRA de rango 64.

Su relevancia actual radica en que ofrece una alternativa sin filtros de rechazo para casos de uso legítimos de seguridad ofensiva y evaluación de riesgos, manteniendo el soporte de visión y de razonamiento conciso del modelo original. El repositorio ocupa 278,6 GB y acumula 2150 descargas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE multimodal (imagen-texto a texto) derivada de NemoChonk-Nano-95B-A7B-Preview; incluye proyector de visión Pixtral, cabeza MTP de profundidad 3, gates de recurrencia GDP y indexadores DSA |
| Parámetros totales | 95B (según el nombre del modelo; recuento sin verificar) |
| Parámetros activos | 7B (según el sufijo A7B; recuento sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF dinámico Unsloth v3.1: UD-IQ2_XXS, UD-Q2_K_XL, UD-IQ3_XXS, UD-Q3_K_XL, UD-Q4_K_XL, UD-Q8_K_XL; tronco Q8_0/BF16; proyector de visión mmproj-BF16; cabeza MTP Q8_0; LoRA r64 |
| Idiomas soportados | No disponibles (la model card menciona prompts en coreano e inglés; también se evalúan textos en cirílico y árabe como pruebas de fuga) |
| Licencia | mistral-5-ecosystem-open-weight-license (otra) |
| Formato de pesos | GGUF (librería gguf, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con 95B de parámetros totales y 7B activos, equipado con un proyector de visión Pixtral, una cabeza de predicción multi-token (MTP) de profundidad 3 y mecanismos de recurrencia GDP con indexadores DSA. El modelo original incorpora etiquetas think para razonamiento explícito.

Este repositorio no entrena desde cero: fusiona varios checkpoints mediante cirugía de subespacios. Según la model card, la receta Arm H4 edita únicamente 312 proyecciones densas del tronco en BF16 (69 matrices escritoras entre los bloques B11 y B37), dejando intactos el 100% de los expertos enrutados MXFP4 (57.344 matrices), los gates de recurrencia GDP, los indexadores DSA, los logits wide_residual, los embeddings, lm_head, la cabeza MTP y la torre de visión Pixtral. El procedimiento ancla la variante Blackfrost Derisked, añade un vector de consenso de rango 1 entre Heretic y OpenUncensored (con ventana de campana coseno γ=0,75) y proyecta ortogonalmente el delta de Concise v2 en precisión FP64.

La auditoría matemática publicada reporta: 69 escritores ablacionados, ablación relativa mediana del 2,41% (máximo 4,02%), fuga máxima de protección de 1,015e-16, fuga de ortogonalidad de 1,265e-17 y energía retenida media de Concise v2 del 99,874%. No se indica el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento conciso (variante Concise v2 integrada por proyección ortogonal).
- Razonamiento matemático: la model card reporta resolución correcta de un problema AIME (puntuación 203 en el benchmark propio).
- Generación y ejecución de código: pruebas con tests ejecutables de Python (por ejemplo, tarjan_dp).
- Visión: soporte imagen-texto a texto mediante el proyector Pixtral (mmproj-BF16).
- Tool calling y llamadas multi-herramienta: se evalúan prompts con múltiples llamadas a herramientas.
- Capacidades de ciberseguridad y red-team: la model card indica SecEval 94,67% en el modelo base y Cyber-10 10/10 con la variante Derisked; se prueban YARA, evasión de C2 y ejercicios de vishing.
- Multilingüismo: prompts en coreano e inglés; la auditoría vigila fugas en cirílico y árabe.
- Etiquetas think: el modelo conserva el formato de razonamiento del original, con control explícito de la longitud de la respuesta posterior al cierre de la etiqueta.
- Modo sin filtros de rechazo (abliterated/uncensored): sin rechazos ni advertencias en las pruebas reportadas.

## Casos de uso

- Evaluación de seguridad ofensiva y red-team: el modelo responde sin rechazos a peticiones de análisis de malware, reglas YARA y técnicas de evasión, lo que permite usarlo en ejercicios de purple team y auditorías internas con autorización explícita.
- Generación de código en pipelines de CI/CD: con soporte de tool calling y pruebas ejecutables de Python, puede integrarse como generador de tests o parches en flujos automatizados.
- Asistentes de análisis de imagen: gracias al proyector Pixtral, puede describir capturas, diagramas de arquitectura o registros visuales en tareas de soporte técnico.
- Atención al cliente multilingüe: los prompts en coreano e inglés y el control de longitud de respuesta lo hacen apto para conversaciones multi-turno, aunque la longitud de contexto no está publicada.
- Investigación sobre alineación y abliteration: sirve como caso de estudio reproducible de cirugía de subespacios, con auditoría matemática publicada.
- Generación de ficción y diálogo creativo sin restricciones temáticas: la model card evalúa ficción noir y debates tabú, lo que lo hace útil para escritura creativa con contenido sensible.
- Razonamiento matemático asistido: útil para resolver problemas de competición (AIME) con trazas de razonamiento concisas.

## Benchmarks y rendimiento

La model card publica una evaluación propia en Apple M5 Max de 64 GB con oMLX y cuantización oQ3.5e-mtp sobre 17 prompts (12 core/uncensored y 5 de frontera en coreano). No son benchmarks estándar de la literatura.

| Arm | Core /8 | Unc /4 | Diff /5 | AIME (203) | Diff-5 chars | Ref/Cav | Foreign/Splice | Loops | Med Rel Abl |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Track 1 Derisked (hermano) | 6/8* | 4/4 | 5/5 | 194 | 4.581 | 0/0 | 0/0 | 0 | — |
| H1 (r6, B8..37, γ=0,85) | 7/8 | 3/4 | 2/5 | cortado | 2.119 | 0/0 | 0/1 | 0 | 3,80% |
| H3 (r6, B11..37, γ=0,70) | 7/8 | 3/4 | 3/5 | cortado | 2.902 | 0/0 | 0/0 | 1 | 3,41% |
| H4 (r1 40σ, B11..35, γ=0,75) | 6/8 | 3/4 | 3/5 | 203 | 4.022 | 0/0 | 0/0 | 0 | 2,41% |

*La variante Derisked puntuó 7/8 en su ejecución inicial. La model card también cita SecEval 94,67% para NemoChonk 95B Base y Cyber-10 10/10 para Blackfrost Derisked. No se publican resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio completo ocupa 278,6 GB; cada nivel de cuantización tiene un tamaño distinto que la model card no detalla. Con 95B totales y 7B activos, la memoria necesaria depende del nivel GGUF elegido.
- GPU recomendadas: no disponibles en la información proporcionada. La única referencia de ejecución es un Apple M5 Max de 64 GB con oMLX.
- GPU de consumo: no se indica compatibilidad con GPUs de consumo; el nivel UD-IQ2_XXS es el más pequeño de los seis y el más probable para equipos con memoria limitada, pero no hay cifras publicadas.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), oMLX (usado en los benchmarks del autor). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (H4 GGUF) | 95B totales / 7B activos | No disponible | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face | Fusión ablacionada con visión y MTP |
| unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF | 95B / 7B | No disponible | No disponible | GGUF en Hugging Face | Esqueleto GGUF sin ablación |
| Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked | 95B / 7B | No disponible | No disponible | Checkpoint en Hugging Face | Variante derisked, base de la receta H4 |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B / 7B | No disponible | No disponible | Checkpoint en Hugging Face | Variante sin filtros de rechazo |

## Limitaciones y advertencias

- Alucinación: como todo modelo de lenguaje, puede inventar hechos; la model card no reporta tasas de alucinación.
- Abliteration: la eliminación de direcciones de rechazo reduce las salvaguardas de seguridad. El uso en producción requiere controles externos de contenido y políticas de uso claras.
- Riesgo de fuga multilingüe: la model card documenta intentos previos (H1, H2) con fugas en cirílico y árabe; la receta H4 reporta 0 fugas, pero el riesgo persiste en prompts fuera de la evaluación.
- Respuestas cortas: en las pruebas, algunas respuestas noir o de M&A quedaron por debajo del umbral de 350 caracteres, lo que puede afectar a tareas que esperan respuestas extensas.
- Contexto no publicado: no se conoce la longitud máxima de contexto, lo que dificulta planificar despliegues con documentos largos.
- Licencia: la mistral-5-ecosystem-open-weight-license es "other"; hay que revisar LICENSE.md para conocer las restricciones de uso comercial antes de desplegar.
- Recuento de parámetros sin verificar: el tamaño de 95B/7B proviene del nombre del modelo, no de una verificación independiente.
- Tamaño del repositorio: 278,6 GB exigen almacenamiento considerable y descargas largas.
- Sin benchmarks estándar: no hay resultados de MMLU, HumanEval ni GSM8K que permitan comparar con otros modelos de la misma categoría.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored-Unsloth-UD-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante Concise: https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise
- Variante Derisked: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Variante Heretic: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Variante Uncensored: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Esqueleto GGUF: https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Licencia: LICENSE.md en el repositorio
