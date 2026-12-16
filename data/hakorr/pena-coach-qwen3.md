# Hakorr/pena-coach-qwen3

## Resumen

Pena Chess Coach LoRA (v5) es un conjunto de adaptadores LoRA en formato GGUF cuantizado `q8_0` desarrollado por Hakorr para convertir a los modelos Qwen3 (4B e 8B de la familia Instruct-2507) en entrenadores de ajedrez conversacionales. El problema que aborda es concreto: Qwen3 sin ajuste alucina jugadas ilegales, confunde piezas bloqueadoras y mezcla qué bando tiene una pieza colgada en aproximadamente el 68% de los casos, incluso cuando se le pasan líneas de Stockfish en el prompt (puntuación de 38,8/100).

La solución combina el adaptador LoRA con las herramientas deterministas de tablero y un verificador del proyecto PenaChessCoach, logrando pasar de 34,1/100 a 89,5/100 en posiciones no vistas extraídas de ocho libros de ajedrez, con 0 fallos duros sobre 58 posiciones. El adaptador no enseña ajedrez por sí solo: corrige la capa lingüística y de conversación del modelo base para que use correctamente las herramientas externas y respete el modo pista, el chat casual y las peticiones sin notación.

El modelo está pensado para ejecutarse localmente: la variante de 4B corre en una pestaña de navegador vía WebGPU (wllama) y la de 8B en escritorio con llama.cpp. Es un ejemplo representativo de ajuste fino con SFT + DPO sobre modelos pequeños para dominios especializados con verificación externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Qwen3 (adaptador de bajo rango) |
| Parametros totales | No disponible (adaptador de 70,2 MB y 92,8 MB; el modelo base Qwen3-4B/8B no se especifica en la información) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (valor usado en el ejemplo de llama-server) |
| Tipos de cuantizacion | Adaptadores en `q8_0`; el modelo base referenciado en `Q4_K_M` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptadores LoRA) |
| Rango LoRA | `r=32`, `alpha=64`, sobre las 7 proyecciones de atención y MLP |
| Modelos base compatibles | `Qwen3-4B-Instruct-2507-Q4_K_M` y `Qwen3-8B-Q4_K_M` (cada adaptador solo carga en su base exacta) |

## Arquitectura y entrenamiento

El adaptador se entrena en dos etapas sobre el modelo base Qwen3: primero un ajuste supervisado (SFT) con diálogos de coaching sin relleno y después un DPO contrastivo. El rango LoRA es `r=32` con `alpha=64`, aplicado a las siete proyecciones de atención y MLP. El objetivo del entrenamiento no es que el modelo calcule geometría de tablero por su cuenta, sino que aprenda a llamar a las herramientas deterministas de PenaChessCoach mediante etiquetas `tool_call`, a actuar como verificador de entailment de unos 10 tokens contra hechos de tablero ya verificados, y a mantener conversaciones multi-turno coherentes sin repetir el mismo motivo.

La evaluación se hizo sobre conjuntos retenidos sin solapamiento con los datos de entrenamiento: un vault de 58 posiciones de ocho libros de ajedrez, 120 turnos multi-turno (Conv40), 81 turnos de slang/erratas/pánico (WeirdStress30) y 50 turnos tácticos profundos (GM Deep20). La instrucción explícita del autor es ejecutar siempre con el modo de pensamiento desactivado (`enable_thinking: false`, `--reasoning-budget 0`): el modo no-thinking es más rápido, evita fugas de etiquetas think y puntuó mejor en todas las suites.

## Capacidades

- Conversación de coaching de ajedrez multi-turno (más de 10 turnos de seguimiento sin repetir motivos).
- Llamada a herramientas deterministas de tablero de PenaChessCoach mediante etiquetas `tool_call`, en lugar de inferir geometría a partir de un FEN.
- Verificación rápida de hechos de tablero (entailment de ~10 tokens contra hechos verificados).
- Modo pista con 0 spoilers: no revela la jugada cuando se solicita una pista.
- Chat casual: respuestas sociales sin volcar análisis de ajedrez (0 volcados de ajedrez en las suites de evaluación).
- Explicaciones en inglés sin notación cuando se pide lenguaje natural.
- Razonamiento táctico y posicional profundo asistido por herramientas (evaluado en GM Deep20).
- Capacidades multilingües: solo inglés.

## Casos de uso

- Entrenador de ajedrez en navegador: la variante 4B con LoRA v5 se ejecuta en una pestaña vía WebGPU (wllama) y ofrece coaching interactivo con flechas en vivo y voz a través de A.C.A.S, sin servidor.
- Análisis de posiciones a partir de un FEN: el modelo llama a las herramientas de tablero para obtener hechos verificados y luego explica la posición, evitando las jugadas ilegales y confusiones de bando que produce Qwen3 sin ajustar.
- Revisión de partidas comentadas: dado un conjunto de posiciones de un libro, el modelo genera explicaciones con un 89,5/100 de puntuación frente a la línea base humana de 85,71/100, útil para generar material didáctico.
- Coaching multi-turno en escritorio: la variante 8B con llama.cpp (8+ GB de VRAM) mantiene conversaciones largas con 7,83/10 en Conv40 y 8,02/10 en GM Deep20, adecuada para sesiones de entrenamiento prolongadas.
- Modo pista para principiantes: el adaptador respeta 0 spoilers, por lo que puede usarse en ejercicios interactivos donde el usuario debe encontrar la jugada por sí mismo.
- Tutor con peticiones informales: WeirdStress30 (slang, erratas, mensajes de pánico) obtiene 7,58/10 en 4B y 7,74/10 en 8B, lo que lo hace viable para usuarios no técnicos que escriben sin notación.
- Integración en pipelines de análisis: el adaptador actúa como verificador de entailment de ~10 tokens contra hechos de tablero, útil como capa de control de calidad en sistemas que generan comentarios de ajedrez.

## Benchmarks y rendimiento

Resultados de evaluación retenida publicados por el autor:

| Suite | Qwen3-4B-2507 + LoRA v5 | Qwen3-8B + LoRA v5 | Raw Qwen3 | Raw Qwen3 + Stockfish |
|---|---|---|---|---|
| Book Vault 58 (58 posiciones) | 89,53/100 | 88,84/100 | 34,10/100 | 38,80/100 |
| Fallos duros (Book Vault 58) | 0/58 | 0/58 | 68% (34/50) | 23/58 |
| Conv40 (120 turnos) | 7,69/10 (1,67 s) | 7,83/10 (2,04 s) | no disponible | no disponible |
| WeirdStress30 (81 turnos) | 7,58/10 (1,43 s) | 7,74/10 (1,68 s) | no disponible | no disponible |
| GM Deep20 (50 turnos) | 7,50/10 (1,51 s) | 8,02/10 (1,79 s) | no disponible | no disponible |
| Spoilers de pista / volcados sociales | 0 / 0 | 0 / 0 | no disponible | no disponible |
| Pase de física final | 58/58, 120/120, 81/81, 100% | 58/58, 120/120, 81/81, 100% | no disponible | no disponible |

Referencias adicionales: la línea base humana de los ocho libros obtiene 85,71/100 con 4/58 fallos duros; la versión anterior v3 con Qwen3-8B obtenía 84,71/100; la v4 con Qwen3-4B-2507 obtenía 85,79/100. En GM Deep20, el 8B con LoRA v5 alcanza un 84% de turnos valorados en 8+/10, un 88% de verdad ajedrecística y un 86% de capacidad de respuesta directa.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 70,2 MB (4B) y 92,8 MB (8B); el modelo base en `Q4_K_M` requiere aproximadamente 4-8 GB de VRAM en el caso de 4B y 8+ GB en el caso de 8B, según indica el autor.
- GPU recomendadas: cualquier GPU con WebGPU para la variante 4B en navegador; para escritorio con llama.cpp, GPU con 8+ GB de VRAM para la variante 8B.
- Cabe en GPU de consumo: sí, la variante 4B en GPUs de consumo con 4-8 GB y la variante 8B en GPUs de 8+ GB.
- Opciones de despliegue: llama.cpp (`llama-server` con `--lora`), wllama en navegador vía WebGPU; el autor no menciona vLLM, TGI ni Ollama.
- Latencia y throughput: latencias medias por turno de 1,43-1,67 s en 4B y 1,68-2,04 s en 8B según las suites de evaluación; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Book Vault 58 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pena Chess Coach LoRA v5 (4B) | Base Qwen3-4B + LoRA | 4096 | 89,53/100, 0 fallos duros | Apache-2.0 | GGUF en Hugging Face |
| Pena Chess Coach LoRA v5 (8B) | Base Qwen3-8B + LoRA | 4096 | 88,84/100, 0 fallos duros | Apache-2.0 | GGUF en Hugging Face |
| Qwen3 sin ajustar | 4B / 8B | no disponible | 34,10/100, 68% fallos | Apache-2.0 | GGUF en Hugging Face |
| Qwen3 + líneas de Stockfish en prompt | 4B / 8B | no disponible | 38,80/100, 23/58 fallos | Apache-2.0 | GGUF en Hugging Face |

No se dispone de comparativas con otros adaptadores de coaching de ajedrez en la información proporcionada.

## Limitaciones y advertencias

- El adaptador solo funciona con su modelo base exacto: el de 4B no carga en 8B y viceversa.
- Está entrenado exclusivamente en inglés; no hay soporte multilingüe.
- El rendimiento depende del runtime completo de PenaChessCoach (herramientas deterministas de tablero y verificador); sin él, el modelo no alcanza las puntuaciones publicadas.
- Debe ejecutarse con el modo de pensamiento desactivado; el autor indica que el modo thinking produce fugas de etiquetas think y peor puntuación.
- La ventana de contexto usada en los ejemplos es de 4096 tokens, insuficiente para análisis de partidas completas.
- Riesgo de alucinación en geometría de tablero si el modelo no invoca las herramientas; el diseño asume que siempre se dispone de verificación externa.
- Licencia Apache-2.0 compatible con GPL-3.0-or-later en A.C.A.S y PenaChessCoach, pero conviene revisar las obligaciones de atribución en uso comercial.
- El modelo tiene 125 descargas y 0 likes en el momento de la consulta; es un proyecto reciente con poca validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Hakorr/pena-coach-qwen3
- Repositorio PenaChessCoach: https://github.com/Hakorr/PenaChessCoach
- Demo en navegador (A.C.A.S): https://acaschess.com/coach/
- Modelo base 4B: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-GGUF
- Modelo base 8B: https://huggingface.co/unsloth/Qwen3-8B-GGUF
