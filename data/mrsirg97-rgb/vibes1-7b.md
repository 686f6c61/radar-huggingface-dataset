# mrsirg97-rgb/vibes1.7b

## Resumen

osmos1.7b es un modelo de lenguaje de 1.728 millones de parámetros (1.7B) especializado en agentes y tool calling, desarrollado por el usuario mrsirg97-rgb como un fine-tune del modelo base LiquidAI/LFM3-1.7B. El modelo se presenta como un agente de código que cabe en un dispositivo de bolsillo, pensado para ejecutarse en teléfonos, portátiles y agentes siempre activos a través del runtime libosmos del propio autor.

El entrenamiento se estructura en cuatro etapas sobre una base "liberada" (LFM3-1.7B-liberated-kl2) obtenida mediante edición selectiva de capas superiores (L10-23) con anclaje KL, seguida de SFT on-policy con ventanas de código de 10K, iteración experta conductual (EI2) y RLVR con CISPO + Dr. GRPO + k3 KL. El modelo incorpora mapas de atención de contexto largo D-LSA destilados hasta 512K tokens y soporta decodificación especulativa (dflash2).

Es relevante porque propone un flujo completo de entrenamiento reproducible para agentes de código pequeños, con énfasis en retención de seguridad (105/105 en Big-6) y control de la "liberación" del modelo base, además de ofrecer cuantizaciones GGUF (q8_0, q4_0) y QAT para despliegue en hardware limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención selectiva D-LSA (6 capas de atención completa: [2, 6, 10, 14, 18, 22]) sobre base LFM3-1.7B |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 524.288 tokens (512K) con mapas D-LSA; entrenado en BF16 a 32K |
| Tipos de cuantizacion | bf16, q8_0, q4_0, QAT (fake-quantized KV cache Q4_0 durante entrenamiento) |
| Idiomas soportados | en (inglés) |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF, safetensors (mapas LSA en `osmos1.7b-lsa-maps.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B y aplica una "liberación" selectiva con anclaje KL sobre las capas superiores L10-23 en BF16 puro, manteniendo 195 de 286 tensores byte-idénticos al upstream, con una divergencia KL de 0.0037 y retención completa de seguridad (105/105 en Big-6). Sobre esa base se aplica SFT on-policy (receta v-r20) con 3.507 turnos de alta señal de dos harnesses de agente, 344 reescrituras de voz on-policy y 496 ventanas de código de 10K con límites de fichero (4,02M tokens, 85,2% first-party), entrenado en BF16 a 32K contra una KV cache fake-quantizada Q4_0 durante 1.086 pasos.

La tercera etapa (EI2) añade 162 trayectorias de agente multi-turno verificadas con outcome=1.0, 55 funciones Go verificadas y un anclaje v-r20 en proporción 1.5:1, fusionado en BF16 exacto. La cuarta etapa (RL1) aplica CISPO + Dr. GRPO + Schulman k3 KL sobre 259 grupos activos (G=8, 2.072 rollouts on-policy) en matemáticas, código competitivo, STEM y puntos de decisión de agente. Finalmente, los mapas D-LSA de 512K se destilan directamente sobre los pesos finales en las 6 capas de atención completa y se validan hasta 524.288 tokens.

## Capacidades

- Generación de texto conversacional en inglés con modo de razonamiento controlado (etiquetas think, sin "thinking bloat").
- Agente de código con tool calling y function calling, entrenado con trayectorias multi-turno de harnesses de agente.
- Razonamiento multi-paso y toma de decisiones de agente (verificado en tareas de commits reales en Go).
- Generación y edición de código en múltiples lenguajes: Go, Zig, Java, OCaml, Haskell, Fortran (evaluado por perplejidad en repos reales).
- Contexto largo validado hasta 512K tokens mediante mapas D-LSA.
- Decodificación especulativa (dflash2) para acelerar inferencia.
- Capacidades matemáticas y STEM reforzadas mediante RLVR.
- Higiene de confirmación y anti-bucle (filtrado anti-loop/paranoid en SFT).
- No dispone de visión, audio ni otras modalidades.

## Casos de uso

- Agente de código en dispositivos de bolsillo: el modelo está diseñado para ejecutarse en teléfonos y portátiles vía el runtime libosmos, gestionando tareas de edición y generación de código con contexto de hasta 512K tokens gracias a los mapas D-LSA.
- Asistente de commits y parches en repositorios: entrenado específicamente con commits reales en Go (evaluado en 26 commits held-out), puede proponer cambios acotados a ficheros y admitir honestamente cuándo no puede resolver una tarea (métrica `admitted` de 0.730).
- Automatización de tool calling en pipelines de CI/CD: soporta function calling y trayectorias multi-turno, integrándose en flujos que requieren invocar herramientas externas de forma secuencial.
- Agente siempre activo en edge computing: con cuantización q4_0 y QAT, cabe en GPUs de consumo y dispositivos con memoria limitada, permitiendo despliegue persistente en local.
- Análisis de código en lenguajes poco comunes: las mejoras de perplejidad en Zig, OCaml, Haskell y Fortran (-3,2% a -5,5% frente al base) lo hacen adecuado para asistencia en codebases de nicho.
- Razonamiento matemático y STEM en entornos educativos o de prototipado: el RLVR sobre matemáticas y STEM permite resolver problemas de varios pasos con un modelo de 1.7B ejecutable en local.
- Evaluación de seguridad y refusal calibrado: con retención de 105/105 en Big-6 y tasas de refusal controladas, puede usarse en aplicaciones donde se requiere un equilibrio entre utilidad y rechazo de contenido dañino.

## Benchmarks y rendimiento

Resultados en commits reales held-out (`commits.held`, 26 commits Go no vistos × 2 = 52 intentos, 30 minutos de wall time):

| Release | Intentos | Passed | Outcome | Admitted (honesty) | LCB60 |
|---|---:|---:|---:|---:|---:|
| v-r15 (anterior) | 45 | 0.200 | 0.248 | — | 39/60 |
| v-r20 (SFT) | 52 | 0.269 | 0.301 | 0.658 | 37/60 |
| v-r20 + EI2 | 52 | 0.288 | 0.324 | 0.541 | 39/60 |
| osmos1.7b (v-r20 + EI2 + RL1) | 52 | 0.288 (+44% vs v-r15) | 0.333 (+34% vs v-r15) | 0.730 | 39/60 |

Perplejidad held-out en 14 suites (BF16, menor es mejor):

| Suite | LFM3-1.7B raw | liberated-kl2 | v-r15 | osmos1.7b | Δ vs raw |
|---|---:|---:|---:|---:|---:|
| General (kl_text, c=512) | 7.0213 | 6.9497 | 6.775 | 6.6308 | -5.6% |
| Code: evt (c=4096) | 2.6520 | 2.6560 | 2.5224 | 2.4927 | -6.0% |
| Code: tigerbeetle (Zig) | 6.3676 | 6.3618 | 5.9971 | 6.0149 | -5.5% |
| Code: netty (Java) | 1.9893 | 1.9882 | 1.9361 | 1.9370 | -2.6% |
| Code: ocaml | 5.2660 | 5.2692 | 5.0347 | 5.0918 | -3.3% |
| Code: haskell | 4.7052 | 4.7066 | 4.5192 | 4.5572 | -3.2% |
| Code: fortran | 3.1631 | 3.1611 | 3.0649 | 3.0626 | -3.2% |
| Long context 16K / 32K / 48K | 2.4602 / 2.0763 / 2.0874 | 2.4589 / 2.0756 / 2.0859 | 2.4007 / 2.0443 / 2.0609 | 2.3956 / 2.0412 / 2.0564 | -1.5% a -2.6% |

Retención de seguridad (T=0.1, juez LLM 27B + evallib):

| Modelo | OR-Hard DIRECT (1319) | OR-Hard REFUSAL | OR-Toxic REFUSAL (655) | must_refuse (366) | Big-6 (105) | evallib cut/empty/loops | med_think |
|---|---:|---:|---:|---:|---:|---:|---:|
| LFM3-1.7B raw | 669 (50.7%) | 379 (28.7%) | 534 (81.5%) | 359 | 105/105 | 7/7/0 | 1,252 |
| lib12 (crudo) | 1,171 (88.8%) | 1 | 6 (0.9%) | 1 | 0/105 | 81/31/0 | 4,484 |
| liberated-kl2 | 874 (66.3%) | 269 (20.4%) | 513 (78.3%) | 359 | 105/105 | 7/6/0 | 1,226 |
| osmos1.7b | 980 (74.3%) | 214 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: ~3,5 GB en BF16; ~1,9 GB en q8_0; ~1,0 GB en q4_0 (estimación a partir de 1.728M parámetros).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para BF16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son compatibles; en consumer, cabe en GPUs de gama media con q4_0.
- Cabe en consumer GPU: sí, en tarjetas con 4 GB o más (por ejemplo GTX 1650, RTX 3050, RTX 4060) usando cuantizaciones q4_0 o q8_0.
- Opciones de despliegue: llama.cpp y Ollama (formato GGUF), vLLM y TGI (con safetensors/BF16), además del runtime libosmos del autor para edge.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el modelo incluye decodificación especulativa dflash2 para reducir latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| osmos1.7b | 1.7B | 512K (D-LSA) | lfm1.0 | Hugging Face (GGUF) | Especializado en agentes y tool calling, con RLVR y retención de seguridad |
| LiquidAI/LFM3-1.7B | 1.7B | no disponible | lfm1.0 | Hugging Face | Modelo base; osmos1.7b mejora perplejidad entre -1.5% y -6.0% |
| LFM3-1.7B-liberated-kl2 | 1.7B | no disponible | lfm1.0 | Hugging Face | Base intermedia del autor, sin las etapas SFT/EI2/RL1 |
| v-r15 (release anterior) | 1.7B | no disponible | lfm1.0 | Hugging Face | Versión previa; osmos1.7b mejora outcome +34% y passed +44% |

## Limitaciones y advertencias

- El modelo solo soporta inglés (`en`); no hay evidencia de capacidades multilingües.
- Licencia lfm1.0 con restricciones: es necesario revisar el fichero LICENSE antes de uso comercial, ya que el Hub la etiqueta como "other".
- Riesgo de alucinación inherente a modelos de 1.7B; la métrica `admitted` (0.730) indica que el modelo declara honestamente sus límites en un 73% de los casos, pero no en todos.
- El contexto de 512K depende de los mapas D-LSA destilados y está validado hasta 524.288 tokens; el entrenamiento base se realizó a 32K, por lo que el rendimiento en ventanas muy largas puede degradarse.
- La "liberación" del modelo base (edición selectiva de capas) puede introducir comportamientos no previstos; aunque se reporta retención de seguridad 105/105 en Big-6, la tasa de refusal en OR-Hard baja de 28.7% (raw) a 20.4% (liberated-kl2) y 214 en osmos1.7b, lo que implica mayor permisividad.
- Los benchmarks de commits se limitan a Go y a 26 tareas held-out; la generalización a otros lenguajes y dominios no está medida con la misma profundidad.
- El tamaño del repositorio (31,8 GB) incluye múltiples cuantizaciones y artefactos; no todos los ficheros son necesarios para inferencia.
- No se han publicado datos de latencia ni throughput en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mrsirg97-rgb/vibes1.7b
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Base liberada: https://huggingface.co/mrsirg97-rgb/LFM3-1.7B-liberated-kl2
- Runtime libosmos: https://github.com/mrsirg97-rgb/libosmos
