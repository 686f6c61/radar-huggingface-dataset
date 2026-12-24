# johnrobinsn/CogCore-Qwen3.5-4B

## Resumen
CogCore-Qwen3.5-4B (release v0.1) es un ajuste fino de investigación de Qwen/Qwen3.5-4B, desarrollado por el usuario johnrobinsn, orientado a lo que el autor denomina "cognición ejecutiva libre de trivia": lógica fluida, planificación multi-paso, memoria de trabajo, control inhibitorio, humildad epistémica y disciplina en el uso de etiquetas think. La propuesta es renunciar a parte del conocimiento enciclopédico memorizado para depender más de herramientas y memoria externas, ejecutando razonamiento de forma más concisa en tokens.

El modelo mantiene la arquitectura del Qwen3.5-4B base (4.539.265.536 parámetros) y se entrena con SFT sintético filtrado por concisión más RLVR on-policy con Dr. GRPO y guía de política mixta LUFFY, sobre entornos programáticos disjuntos. La relevancia actual radica en que es un modelo de 4B con licencia Apache 2.0, contexto muy largo (128K), despliegue viable en 11,4 GiB en BF16 y variantes cuantizadas (GGUF Q4_K_M de 2,54 GiB, FP8 de 5,14 GiB) verificadas con benchmarks, lo que lo hace apto para despliegues en un único GPU consumer.

Los resultados publicados muestran ganancias notables frente al modelo base en pruebas de razonamiento con "thinking mode": +15,26 puntos en CognitiveBench v0.3.0-rfc y +22,89 puntos en CognitiveBench v0.2.0-rfc, con reducciones de tokens del 38,7 % y 58,9 %, respectivamente. A cambio, el autor reconoce un trade-off medible en modo directo (sin thinking) y en tareas conversacionales/herramientas no thinking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen/Qwen3.5-4B (arquitectura qwen3_5 según el Hub) |
| Parametros totales | 4.539.265.536 (~4,54 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la ficha; el autor evalua con ventana de 128K en BF16 (Deployment VRAM @128K) y runs de 8K/24K en MATH-500 |
| Tipos de cuantizacion | GGUF Q8_0 y Q4_K_M (repo CogCore-Qwen3.5-4B-GGUF); FP8 E4M3 block-128 (repo CogCore-Qwen3.5-4B-FP8); BF16 nativo |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers); GGUF en el repo cuantizado |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal (la ficha del Hub declara pipeline image-text-to-text en sus tags) de 4,54 B de parámetros. El autor no reconstruye la arquitectura base; el trabajo se centra en post-entrenamiento. El proceso combina SFT sintético filtrado por concisión seguido de RLVR on-policy con Dr. GRPO, con guía de política mixta LUFFY y modelado explícito para penalizar bucles y truncamientos. El entrenamiento se realizó sobre entornos programáticos disjuntos y sin solapamiento con las tareas Tier-3 de CognitiveBench v0.3.0-rfc, cuyos pesos se congelaron antes de que se crearan esas pruebas (información relevante para evaluar contaminación).

El objetivo declarado del ajuste es reducir el exceso de verbosidad en la fase de thinking y mejorar el control ejecutivo: el autor reporta reducciones del 38,7 % y 58,9 % en tokens de thinking por caso en las dos versiones de CognitiveBench, además de un 52,6 % relativo de reducción en fallos de integridad/bucle (de 28,9 % a 13,7 %). No se han publicado detalles sobre el número total de tokens de entrenamiento, composición del dataset, ni sobre etapas adicionales de RLHF convencional.

## Capacidades
- Generación de texto y conversación multi-turno.
- Razonamiento con "thinking mode" controlable (activación por el parámetro enable_thinking) y modo directo.
- Disciplina en el uso de etiquetas think, con reducción de tokens de razonamiento respecto al base.
- Razonamiento lógico, inducción, planificación multi-paso y re-planificación.
- Uso de herramientas (tool-use) y diagnóstico activo en entornos estructurados; el autor subraya gains en τ²-bench Thinking (+15,8 %) y BFCL.
- Memoria de trabajo y teoría de la mente (ToM) evaluados en CognitiveBench P5 (+41,7 puntos frente al base).
- Control ejecutivo y "humildad epistémica" (auditorías y seguridad, sección P6 +16,1).
- Razonamiento matemático (MATH-500 en 8K y 24K por encima del base).
- Capacidad multimodal heredada del base (tags image-text-to-text en el Hub), aunque no se detalla en la ficha su estado tras el fine-tuning.
- Multilingüe: no; el modelo declara únicamente inglés.

## Casos de uso
- Agentes de planificación multi-paso con presupuesto de tokens limitado: el modelo reduce tokens de thinking un 38,7 % frente al base, lo que abarata inferencias encadenadas con tool-calling en pipelines de automatización.
- Sistemas de diagnóstico activo y fuzzing lógico: el ajuste se ha entrenado sobre entornos programáticos con recompensas verificables (RLVR), lo que lo hace adecuado para tareas que exigen elegir acciones para discriminar hipótesis (Active Diagnosis, P2 +7,1 puntos).
- Evaluación de políticas y planificación bajo incertidumbre: casos como Sensorless Conformant Belief-State Planning, Domineering o 2-Thread Race Reachability están alineados con la especialización del modelo y podrían integrarse en simuladores o juegos de dos jugadores.
- Auditorías de protocolos y razonamiento epistemológico: se puede usar para revisar trazas ejecutables, identificar contradicciones y emitir juicios de seguridad, apoyándose en la mejora de +16,1 en la dimensión P6.
- Asistente de matemáticas con contexto largo: dispone de ventana de 128K y supera al base en MATH-500 en 8K y 24K, lo que permite resolver problemas extensos o series de ejercicios con el enunciado completo en el prompt.
- Atención a cliente con perfil técnico en inglés: admite conversación multi-turno y tool calling; aunque el modo directo cae un 15 % en τ²-bench, en modo thinking es donde se obtiene la mayor ganancia (0 errores en 238 pruebas del suite), por lo que el escenario debe configurarse con thinking activado.
- Generación de código asistida con verificación de herramientas: la combinación de RLVR y tool-use permite integrarlo en pipelines de CI/CD como evaluador que propone parches y comprueba resultados; no obstante, los benchmarks específicos de código de esta ficha no están publicados, así que debe validarse en el caso concreto.
- Investigación académica sobre post-entrenamiento eficiente: es útil como referencia reproducible (Apache 2.0) de SFT + Dr. GRPO + LUFFY en un 4B.

## Benchmarks y rendimiento

| Metrica (CognitiveBench v0.3.0-rfc, 168 casos, thinking) | Qwen/Qwen3.5-4B | CogCore-Qwen3.5-4B v0.1 | Delta |
|---|---|---|---|
| Overall | 42,73 | 57,99 | +15,26 pts |
| Non-Loop accuracy | 56,2 % | 66,4 % | +10,2 % |
| Integridad / tasa de fallos por bucle | 28,9 % | 13,7 % | −52,6 % relativo |
| Tool & path efficiency | 47,9 % | 58,2 % | +10,3 % |
| Tokens de thinking / caso | 6.007 | 3.684 | −38,7 % |
| Cómputo total / caso (Eff-B × Tok) | 24,03 T | 14,74 T | −38,7 % |
| Memoria de despliegue (BF16 + KV @128K) | 11,4 GiB (4,0 GiB KV) | 11,4 GiB (4,0 GiB KV) | #1 Featherweight (Score/GiB 5,06) |
| Overall Direct Mode (enable_thinking=false) | 49,89 | 45,75 | −4,14 pts |
| P1 · Lógica fluida, inducción y estrategia | 44,3 | 50,0 | +5,7 |
| P2 · Tool-use óptimo y diagnóstico activo | 49,7 | 56,8 | +7,1 |
| P3 · Planificación de largo alcance | 55,4 | 64,3 | +8,9 |
| P4 · Control ejecutivo | 38,7 | 50,8 | +12,1 |
| P5 · Memoria de trabajo y Teoría de la Mente | 21,9 | 63,6 | +41,7 |
| P6 · Humildad epistémica, auditorías y seguridad | 46,4 | 62,5 | +16,1 |

| Metrica (CognitiveBench v0.2.0-rfc, 150 casos, thinking) | Qwen/Qwen3.5-4B | CogCore-Qwen3.5-4B v0.1 | Delta |
|---|---|---|---|
| Overall (mediana 2 semillas) | 57,55 | 80,44 | +22,89 pts |
| Semilla no vista s202699 | — | 80,05 (114/150) | Δ −0,39 |
| Direct Mode (mediana 2 semillas) | 60,58 (1.174 tok) | 57,25 (350 tok) | −3,33 pts (3,4× menos tokens) |

| Retención declarada de variantes cuantizadas (v0.3.0-rfc) | Thinking | Direct |
|---|---|---|
| GGUF Q8_0 (4,16 GiB) | 100,3 % | 100,6 % |
| GGUF Q4_K_M (2,54 GiB) | 94,2 % | 95,0 % |
| FP8 block-128 E4M3 (5,14 GiB) | 95,7 % | 96,4 % (Non-Loop 100,5 %) |

El autor afirma además mejoras frente al base en MATH-500 (8K y 24K), τ²-bench Thinking (+15,8 %, 0 errores en 238 pruebas), ZebraLogic, IFEval Thinking y BBH-Reasoning. No se han publicado en esta ficha los valores absolutos de esos benchmarks, solo los deltas y afirmaciones cualitativas; consúltese el repositorio del autor para las cifras completas. Los resultados comparados de código (HumanEval/MBPP) no aparecen en la información disponible.

## Requisitos de hardware
- Inferencia en BF16: 11,4 GiB de VRAM en el escenario del autor (pesos BF16 + KV a 128K, 4,0 GiB de KV).
- GGUF Q4_K_M: 2,54 GiB de pesos; apto para GPUs consumer de 6-8 GiB (RTX 3060, RTX 4060, RTX 4070).
- GGUF Q8_0: 4,16 GiB; apto para GPUs de 8 GiB o superiores.
- FP8 (block-128 E4M3): 5,14 GiB; recomendado en GPUs Hopper/Ada (H100, L40S, RTX 4090) con kernels vLLM/SGLang.
- GPU de referencia: el autor clasifica el modelo como "Featherweight ≤ 16 GiB" y cita despliegue en una única GPU; no menciona A100/H100 específicamente.
- Opciones de despliegue: transformers, vLLM, SGLang (para FP8), llama.cpp/Ollama/LM Studio (para GGUF). Se incluye un Space de demo en Hugging Face.
- Latencia y throughput: no disponibles de forma directa; el autor reporta un cómputo total por caso de 14,74 T frente a 24,03 T del base (−38,7 %) en CognitiveBench, lo que da una idea de la eficiencia pero no del throughput absoluto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento relevante |
|---|---|---|---|---|---|
| Qwen/Qwen3.5-4B (base) | 4,54 B | no disponible | Apache 2.0 | Hugging Face | CognitiveBench v0.3.0 thinking 42,73; Direct 49,89 |
| CogCore-Qwen3.5-4B v0.1 | 4,54 B | 128K (según autor) | Apache 2.0 | Hugging Face + GGUF + FP8 | CognitiveBench v0.3.0 thinking 57,99; Direct 45,75 |
| CogCore-Qwen3.5-4B GGUF Q4_K_M | 4,54 B | 128K | Apache 2.0 | Hugging Face | Retención 94,2 % (thinking) / 95,0 % (direct) |
| Otros modelos 4B de la misma familia (p. ej. variantes Qwen3.5) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es frente al modelo base Qwen3.5-4B, ya que no se han publicado en la ficha datos de otros modelos coexistentes de la misma categoría. El trade-off clave es: thinking mode gana +15,26 puntos de precisión con 1,6× menos tokens, pero Direct mode pierde 4,14 puntos en CognitiveBench y hasta un 15 % en τ²-bench Direct.

## Limitaciones y advertencias
- Trade-off medible en modo directo: −4,14 puntos en CognitiveBench v0.3.0 Direct, −15,0 % en τ²-bench Direct, −3,6 % en BFCL v4, −14,8 % en BFCL memory_kv, −5,3 % en GDP.pdf y −5,1 % en IFEval Direct respecto al base. No es una mejora universal.
- Documentado por el autor: en el escenario de mode directo, el modelo es más conciso pero menos preciso; los usos conversacionales y de documentos sin thinking pueden degradarse.
- Riesgo de alucinación: el enfoque "trivia-free" reduce la retención de conocimiento enciclopédico e impulsa a depender de herramientas; si el usuario no aporta herramientas o memoria externas, el modelo puede dar respuestas incompletas o acudir a conocimiento residual del base.
- Sesgos: no hay sección de sesgos en la documentación; el modelo base Qwen3.5-4B arrastra los suyos, no auditados en esta ficha.
- Idioma: solo inglés; usos en castellano u otras lenguas no están evaluados y elevan el riesgo de errores.
- Contexto: la ventana de 128K se cita para el cálculo de VRAM y la evaluación en 8K/24K; no hay validación pública de contexto efectivo extremo a extremo en otras tareas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se marca como "research release" (v0.1) y el autor recomienda fijar la revisión con --revision v0.1 para reproducibilidad.
- Caveat de despliegue: las cifras de retención de las variantes cuantizadas son auto-reportadas; el FP8 requiere kernels específicos (vLLM/SGLang) y GPUs Hopper/Ada.
- Multimodalidad: los tags del Hub indican image-text-to-text, pero el autor no documenta el estado de las capacidades de imagen tras el finetuning; no debe asumirse su funcionamiento en producción.
- Evaluación propia: los benchmarks principales son CognitiveBench, creada por el mismo autor. Aunque se afirma que las tareas Tier-3 son post-training-unseen, no hay evaluación independiente externa publicada.

## Enlaces
- Repositorio principal: https://huggingface.co/johnrobinsn/CogCore-Qwen3.5-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante GGUF: https://huggingface.co/johnrobinsn/CogCore-Qwen3.5-4B-GGUF
- Variante FP8: https://huggingface.co/johnrobinsn/CogCore-Qwen3.5-4B-FP8
- Demo (Space): https://huggingface.co/spaces/johnrobinsn/CogCore-Qwen3.5-4B-Demo
- Benchmarks CognitiveBench: https://johnrobinsn.github.io/cognitive-bench/
- No se han encontrado en la información proporcionada papers, blogs ni repositorios adicionales.
