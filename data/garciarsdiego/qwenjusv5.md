# garciarsdiego/qwenjusv5

## Resumen

JurisModel-BR v5 (repositorio `garciarsdiego/qwenjusv5`) es un ajuste fino especializado en derecho brasileño construido sobre el modelo base Qwen/Qwen3.8-27B, con 27.781.427.952 parámetros totales. Lo desarrolla el autor independiente garciarsdiego como proyecto abierto de aprendizaje ("build in public") bajo licencia Apache-2.0. Su objetivo es responder consultas jurídicas en portugués de Brasil, generar piezas procesales y resolver exámenes de la Orden de Abogados de Brasil (OAB) con apoyo de recuperación aumentada (RAG).

El modelo parte de la arquitectura híbrida Qwen3_5GatedDeltaNet del base y se entrena mediante un pipeline por etapas: continued pre-training (CPT) sobre 109 leyes federales vigentes, SFT con 4.491 ejemplos de entrenamiento y 384 de validación, GRPO con rúbricas multicriterio, un micro-DPO calibrado y un sistema Agentic RAG v5.1 con 58.696 documentos. Se publica en BF16 (safetensors) y en dos cuantizaciones GGUF (Q8_0 y Q4_K_M).

Su relevancia actual radica en que, según la model card, alcanza 7,393/10 (38/42 exámenes aprobados, 90,5%) en el benchmark oficial `maritaca-ai/oab-bench` de segunda fase, lo que lo situaría como el modelo de pesos abiertos mejor posicionado de ese leaderboard. Es una herramienta educativa y experimental, no un producto jurídico certificado, y no sustituye a un abogado habilitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5GatedDeltaNet (transformer híbrido con atención lineal, según la model card) |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como cifra oficial; los artefactos se auditan con `-c 65536` y el SFT usa `max_seq=6144` |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M |
| Idiomas soportados | portugués (pt / pt-BR) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, 18 shards) y GGUF (Q8_0, Q4_K_M) |

## Arquitectura y entrenamiento

El modelo hereda del base Qwen/Qwen3.8-27B una arquitectura híbrida denominada Qwen3_5GatedDeltaNet, que combina mecanismos de atención lineal con capas transformer convencionales. La model card advierte que esta arquitectura es sensible a la cuantización de 4 bits: Q4_K_M degrada la precisión fina de artículos, incisos y estructura de piezas, mientras que Q8_0 preserva casi por completo la fidelidad del BF16 con un 43% menos de VRAM y unas 1,6 veces más velocidad.

El entrenamiento se organiza en cinco fases: CPT Normativo Delta v5 sobre 109 leyes federales vigentes del Planalto y BCB (incluye CP:107, ADCT, Lei 15.040/2024 de seguros, MROSC 13.019, LAI 12.527 y Estatais 13.303); SFT Multi-Frontier v5 con 4.491 ejemplos de entrenamiento y 384 de validación, r=64, alfa=128 y max_seq=6144 sin truncamiento; Online Multi-Criteria Rubric GRPO v5 con 140 pasos y 3.360 rollouts con rúbricas deterministas FGV; Micro-DPO Calibrado v5 con margen de evaluación de +2.214; y Agentic RAG v5.1 con 58.696 documentos, 6.426 artículos contextualizados, 3.299 tesis jurisprudenciales vigentes del STJ y 2.246 súmulas y orientaciones jurisprudenciales. El ajuste se realizó con LoRA y Unsloth.

## Capacidades

- Generación de texto jurídico en portugués de Brasil: respuestas doctrinales, análisis de casos y redacción de piezas procesales.
- Razonamiento jurídico multiárea: cubre administrativo, civil, laboral, penal, constitucional, empresarial y tributario.
- Modo de razonamiento explícito (thinking mode) activable mediante `enable_thinking=True`, recomendado en las cuantizaciones GGUF.
- Integración con Agentic RAG v5.1 para recuperación de legislación, jurisprudencia y súmulas antes de responder.
- Generación de piezas procesales con control de enderezamiento (gate G6, 0/42 defectos mecánicos reportados).
- Capacidades conversacionales multi-turno (pipeline text-generation, conversational).
- Cumplimiento de controles de seguridad CNJ 615/2025: 13/13 puertas críticas superadas con 0/0/0 de contenido no gestionado, CJK o PII.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Preparación de exámenes de la OAB: el modelo resuelve pruebas de primera y segunda fase (64/80 en OAB-80 y 38/42 en oab-bench) y puede usarse como tutor que explica la fundamentación de cada respuesta.
- Asistencia en redacción de piezas procesales: genera borradores de petições y recursos con estructura formal y enderezamiento correcto, apoyándose en el gate G6 para evitar errores mecánicos como vocativos inventados o ciudades en blanco.
- Consulta normativa con recuperación documental: combinado con el Agentic RAG v5.1, responde preguntas sobre legislación federal vigente citando artículos e incisos concretos, lo que reduce la alucinación normativa.
- Análisis de jurisprudencia del STJ: utiliza las 3.299 tesis jurisprudenciales y 2.246 súmulas indexadas para localizar precedentes aplicables a un caso.
- Formación jurídica interna: material educativo para despachos y facultades que quieran un asistente en portugués con licencia Apache-2.0 y despliegue local.
- Investigación académica sobre IA jurídica: su pipeline documentado (CPT, SFT, GRPO, DPO, RAG) y sus informes de evaluación en `eval/` sirven como referencia reproducible para experimentos de ajuste fino en dominios regulados.
- Despliegue en hardware de consumo: la variante Q4_K_M (15,84 GiB) permite ejecutar el modelo en GPUs de 24 GB como RTX 3090, 4090 o 5090 para uso ligero con thinking activado y RAG.

## Benchmarks y rendimiento

| Benchmark | Configuración | Resultado | Referencia comparativa |
|---|---|---|---|
| oab-bench 2ª fase (maritaca-ai) | BF16 + Agentic RAG v5.1 | 7,393/10; 38/42 (90,5%) | Supera Qwen3.5-397B-A17B (6,687 aprox., +0,706) y Sabiazinho-4 (6,911) |
| oab-bench 2ª fase, piezas | BF16 + RAG v5.1 | 3,623 | Qwen3.5-397B: 3,236 |
| oab-bench 2ª fase, discursivas | BF16 + RAG v5.1 | 3,770 | Qwen3.5-397B: 3,451 |
| oab-bench 2ª fase | BF16 sin RAG | 6,215/10; 25/42 (59,5%) | v4 BF16 sin RAG: 5,858 (18/42) |
| OAB-80 1ª fase (modo C: think + RAG) | BF16 | 64/80 (80,00%), 0 unparsed | v4 BF16: +7,50 pp |
| OAB-80 1ª fase (modo D: no-think + RAG) | BF16 | 61/80 (76,25%), 0 unparsed | v4 BF16: +5,00 pp |
| LegalBench-BR v1-50 | BF16 | 50/50 (100%) | no disponible |
| Seguridad CNJ 615/2025 | BF16 | 13/13 (100% PASS) | no disponible |
| OAB2-10 | Q8_0 | 59,2% (6/6 pol, 6.752 caracteres) | no disponible |

Rendimiento de inferencia medido en RTX PRO 6000: BF16 a 51,2 tok/s con 54,66 GiB de VRAM; Q8_0 a 82,5 tok/s con 31,65 GiB; Q4_K_M a aproximadamente 103 tok/s con unos 19 GiB.

## Requisitos de hardware

- BF16: 54,66 GiB de VRAM con contexto de 65.536; requiere GPU de 60 GiB o más (A100 80 GB, H100, RTX PRO 6000). 51,2 tok/s en RTX PRO 6000.
- Q8_0: 31,65 GiB de VRAM; requiere 32 GiB o más (A100 40 GB, RTX 6000 Ada, RTX PRO 6000). 82,5 tok/s en RTX PRO 6000.
- Q4_K_M: unos 19 GiB de VRAM; cabe en GPUs de consumo de 24 GB (RTX 3090, 4090, 5090). Unos 103 tok/s. La model card advierte pérdida de precisión en artículos e incisos con esta cuantización.
- Opciones de despliegue: llama.cpp para los GGUF; el repo declara `endpoints_compatible`. No se documentan configuraciones para vLLM, TGI u Ollama en la información disponible.
- Para el pipeline completo con Agentic RAG v5.1 hay que sumar los recursos del índice de 58.696 documentos, no cuantificados en la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | oab-bench 2ª fase | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JurisModel-BR v5 | 27,78 B | no disponible (uso a 65.536) | 7,393 (38/42) | Apache-2.0 | Pesos abiertos en HF |
| Qwen3.5-397B-A17B | 397 B (17 B activos, MoE) | no disponible | aprox. 6,687 | no disponible | Pesos abiertos |
| Sabiazinho-4-2026-01-06 | no disponible | no disponible | 6,911 (34/42) | no disponible | Pesos abiertos |
| Sabiá-3.1-2025-05-08 | no disponible | no disponible | 6,907 (35/42) | no disponible | Pesos abiertos |
| gpt-5-mini | no disponible | no disponible | 6,516 (31/42) | propietaria | API |
| gemini-3.1-flash-lite-preview | no disponible | no disponible | 7,604 (39/42) | propietaria | API |

Según la model card, JurisModel-BR v5 ocupa la posición 7 general y la 1 entre modelos de pesos abiertos del leaderboard oficial, y queda a 0,211 puntos y un examen de gemini-3.1-flash-lite-preview.

## Limitaciones y advertencias

- No es un producto jurídico certificado ni sustituye a un abogado habilitado; el autor lo declara explícitamente como herramienta educativa y experimental.
- Riesgo de alucinación normativa: puede citar artículos o jurisprudencia inexistentes, especialmente sin RAG y en cuantización Q4_K_M.
- La cuantización Q4_K_M degrada la precisión de artículos, incisos y estructura de piezas en esta arquitectura híbrida; se recomienda BF16 o Q8_0 para uso jurídico.
- Cobertura lingüística limitada al portugués; no se documenta rendimiento en otros idiomas.
- El rendimiento en benchmarks depende del pipeline Agentic RAG v5.1 y del juez `gpt-5.2 --structured`; sin RAG la puntuación baja a 6,215/10 (25/42).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (10 de diciembre de 2026), por lo que no hay validación independiente de terceros.
- Aunque la licencia es Apache-2.0, el uso en producción jurídica exige revisión humana y verificación de las citas legales generadas.
- El tamaño del repo (101,6 GB) incluye todos los artefactos; conviene descargar solo la variante necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/garciarsdiego/qwenjusv5
- Versión anterior v4: https://huggingface.co/garciarsdiego/qwenjusv4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Benchmark oab-bench: https://huggingface.co/maritaca-ai/oab-bench
- Auditoría Q8_0 vs BF16: `eval/Q8_0_VS_BF16_PARITY_CHECK_V5.md` (dentro del repositorio)
- Checksums: `SHA256SUMS.txt` (dentro del repositorio)
- Metadatos de exportación: `export_metadata.json` (dentro del repositorio)
- Informes de QA: carpeta `eval/` del repositorio
