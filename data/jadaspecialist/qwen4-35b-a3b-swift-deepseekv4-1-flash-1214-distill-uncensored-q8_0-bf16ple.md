# jadaspecialist/Qwen4-35B-A3B-Swift-DeepSeekV4.1-FLASH-1214-Distill-Uncensored-Q8_0-BF16PLE

## Resumen

Qwen4-35B-A3B-Swift-DeepSeekV4.1-FLASH-1214-Distill-Uncensored-Q8_0-BF16PLE es un GGUF derivado del modelo base `ukisai/Swift-Qwen4-35B-A3B`, publicado por el usuario jadaspecialist. Se trata de un ajuste fino (LoRA con `r=32`, `alpha=64`, rsLoRA) destilado a partir de trayectorias verificadas de DeepSeek-V4.1-Flash-1214 sobre las 40 capas del modelo base, con cuantización `Q8_0` en expertos y proyecciones densas y la tabla de Per-Layer Embeddings (PLE) mantenida en `BF16` sin pérdida. El resultado se distribuye como un único archivo GGUF de 72,91 GiB.

El modelo es un MoE de 35B parámetros totales y 3B activos, con arquitectura híbrida: 30 capas de atención lineal Gated DeltaNet (GDN) y 10 capas de atención completa. Su orientación es agentic, coding y seguridad, con un modo "uncensored" implementado mediante ablación de dirección de rechazo de rango 1. La licencia es Apache 2.0 y el único idioma declarado es inglés.

Es relevante porque propone un pipeline de destilación de un profesor propietario de frontera (DeepSeek-V4.1-Flash) sobre un MoE abierto de 35B, con cuantización de alta precisión para preservar la señal del LoRA en los expertos enrutados, y porque reporta mejoras medidas en un harness propio de 46 tareas de ejecución. No obstante, la mayor parte de las cifras de benchmarks públicos son estimaciones del autor, no ejecuciones oficiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 30 capas de atención lineal Gated DeltaNet (GDN) + 10 capas de atención completa |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `Q8_0` en expertos enrutados y proyecciones densas; `BF16` en `per_layer_token_embd.weight` (PLE) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único de 72,91 GiB) |

## Arquitectura y entrenamiento

El modelo parte de `ukisai/Swift-Qwen4-35B-A3B`, un MoE de 35B/3B con arquitectura híbrida que combina 30 capas de atención lineal Gated DeltaNet (con proyecciones `in_proj_qkv`, `in_proj_z` y `out_proj`) y 10 capas de atención completa (`q/k/v/o_proj`). El ajuste se aplicó sobre el modelo Swift y no sobre Qwen4 base, lo que según el autor elimina la deriva de pesos entre base y Swift. El LoRA se entrenó en todas las capas: atención lineal, atención completa y expertos MoE compartidos y enrutados (`gate/up/down_proj`), con rango `r=32`, `alpha=64` y rsLoRA.

El conjunto de entrenamiento consistió en 1.583 trayectorias verificadas por ejecución, repartidas en 13 dominios: `agentic_debug`, `backend`, `bughunt`, `feature_build`, `frontend`, `game_logic`, `geometry3d`, `motion`, `ops_cli`, `reasoning`, `secure_coding`, `security_reasoning` y `svg`. Además se aplicó un Style LoRA a escala 0,5 para fijar una voz técnica directa, y una ablación de dirección de rechazo de rango 1 a escala 1,1 para el comportamiento "uncensored", fusionada en BF16. La cuantización `Q8_0` en expertos se eligió para preservar la señal del LoRA en los expertos enrutados, y la tabla PLE de 20,5B parámetros se mantuvo en `BF16` sin pérdida. El autor declara 2.080 tok/s de prefill en su equipo local.

## Capacidades

- Generación de texto en inglés con razonamiento multi-paso.
- Programación y desarrollo de software: backend, frontend, lógica de juegos, SVG, geometría 3D y movimiento.
- Agentes y flujos multi-paso con llamada a herramientas; el autor reporta una tasa de error de herramientas del 0,42 % (40 de 46 tareas sin errores).
- Depuración agentica (`agentic_debug`) y operaciones de línea de comandos (`ops_cli`).
- Auditoría de seguridad en modo lectura (`bughunt`) y parcheo de código seguro (`secure_coding`).
- Razonamiento de seguridad (`security_reasoning`).
- Modo "uncensored": menor propensión a rechazos mediante ablación de dirección de rechazo.
- Estilo técnico calmado y directo, sin relleno, según el Style LoRA aplicado.
- Capacidad multilingüe: no disponible (solo inglés declarado).
- Visión, audio y modo de pensamiento explícito: no disponibles.

## Casos de uso

- Atención a agentes de programación en producción: el modelo puede actuar como agente que edita repositorios, ejecuta comandos y corrige errores en varios pasos, con una tasa de error de herramientas del 0,42 % y una reducción del 24 % en tokens de salida frente al base en las 34 tareas de código del harness del autor.
- Revisión y parcheo de código seguro: en el harness del autor pasa de 1/6 a 4/6 en parcheo de código seguro, por lo que es adecuado para pipelines de revisión de seguridad asistida donde se requiera proponer parches y auditar código en modo lectura.
- Depuración automatizada de fallos: el dominio `agentic_debug` del entrenamiento y la ventana de contexto (no disponible) permiten integrarlo en flujos de CI que reproducen fallos, inspeccionan trazas y proponen correcciones.
- Asistente de operaciones y CLI: el dominio `ops_cli` lo hace utilizable para generar y encadenar comandos de shell, scripts de despliegue y tareas de administración, con llamada a herramientas para ejecutar y verificar cada paso.
- Generación de componentes frontend y SVG: los dominios `frontend` y `svg` del entrenamiento lo orientan a producir componentes de interfaz y gráficos vectoriales; su uso en pipelines de generación de UI es directo.
- Razonamiento matemático y científico: el autor estima un 95–96 % en AIME 2026 y un 87,5–88,5 % en GPQA-Diamond (estimaciones, no ejecuciones oficiales), lo que lo sitúa como candidato para asistencia en problemas de matemáticas y ciencias, siempre con verificación humana.
- Despliegue local en equipos de gran memoria: al ser un GGUF único de 72,91 GiB, puede ejecutarse en AMD Strix Halo con 128 GB, Apple Silicon con 96–128 GB o configuraciones multi-GPU, lo que permite uso offline en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

El autor publica una comparativa en su harness propio de 46 tareas con calificación por ejecución. Las cifras marcadas como medidas son del harness local; las marcadas como estimación son proyecciones del autor, no ejecuciones oficiales.

| Metrica | Qwen4-35B-A3B base | Qwen4 Swift | Este build | Claude Opus 4.8 | Claude Opus 5 |
|---|---|---|---|---|---|
| Coding, agentic y seguridad (34 repos) | 9/34 (26,5 %) | no disponible | 18/34 (52,9 %) | no disponible | no disponible |
| Suite dura completa (46 tareas) | 11/46 (23,9 %) | no disponible | 20/46 (43,5 %) | no disponible | no disponible |
| Parcheo de código seguro (6 repos) | 1/6 (16,7 %) | no disponible | 4/6 (66,7 %) | no disponible | no disponible |
| Auditorías de seguridad en lectura (`bughunt`, 6) | 0/6 (0,0 %) | no disponible | 2/6 (33,3 %) | no disponible | no disponible |
| Finalizaciones limpias | 8/46 (17,4 %) | no disponible | 21/46 (45,7 %) | no disponible | no disponible |
| Tokens de salida medios (34 tareas de código) | 16,63 ktok | no disponible | 12,65 ktok | no disponible | no disponible |
| Tasa de error de herramientas (44/46) | 1,21 % | no disponible | 0,42 % | no disponible | no disponible |
| Velocidad local (Strix Halo, DFlash2) | 69–87 tok/s | no disponible | 68,9–105 tok/s | no disponible | no disponible |
| Terminal-Bench 2.1 | 70,11 % | 77,12 % | ~82–85 % (est.) | ~74,6–85,0 % (según harness) | ~86–90 % (est.) |
| DeepSWE v1.1 / SWE-Pro | 52,21 % | 53,39 % | ~62–66 % (est.) | ~69,2 % (SWE-Pro) | ~74–78 % (est.) |
| AIME 2026 | 94,00 % | 95,33 % | ~95–96 % (est.) | ~95–96 % (est.) | ~97–98 % (est.) |
| GPQA-Diamond | 87,07 % | 87,17 % | ~87,5–88,5 % (est.) | 93,6–94,2 % | ~90,3–93,7 %+ |

El autor indica que DeepSeek-V4.1 Cloud obtuvo 37/46 (30/34 en código y seguridad, 9/12 en seguridad) en el mismo harness. No hay resultados oficiales publicados en suites públicas como SWE-bench Verified, LiveCodeBench o Terminal-Bench 2.1 para este build; las cifras de esas suites son estimaciones.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el GGUF ocupa 72,91 GiB, por lo que se necesita al menos esa cantidad de memoria unificada o VRAM, más margen para la caché KV y el contexto.
- GPU recomendadas: configuraciones multi-GPU (por ejemplo, 2× A100 80 GB, 2× H100 80 GB o 4× RTX 4090 24 GB con reparto de capas). El autor lo ejecuta en AMD Strix Halo con 128 GB de memoria unificada.
- Cabe en GPU de consumo: no en una sola GPU de consumo; sí en equipos con memoria unificada de 96–128 GB (Apple Silicon con 96–128 GB o AMD Strix Halo con 128 GB).
- Opciones de despliegue: llama.cpp y derivados compatibles con GGUF (Ollama, LM Studio); el autor menciona DFlash2 como backend de inferencia en Strix Halo. vLLM y TGI no están confirmados para este GGUF.
- Latencia y throughput: 68,9–105 tok/s en Strix Halo con DFlash2, 155 tok/s agregados con 4 agentes y 2.080 tok/s de prefill, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (`Swift-Max-v3`) | 35B totales / 3B activos | no disponible | 20/46 en el harness del autor; 18/34 en código y seguridad | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B base | 35B / 3B | no disponible | 11/46 en el harness del autor; Terminal-Bench 2.1 70,11 % | no disponible | Hugging Face |
| `ukisai/Swift-Qwen4-35B-A3B` | 35B / 3B | no disponible | Terminal-Bench 2.1 77,12 %; DeepSWE v1.1 53,39 % | no disponible | Hugging Face |
| DeepSeek-V4.1-Flash (profesor, en la nube) | no disponible | no disponible | 37/46 en el harness del autor | propietaria | servicio en la nube |

## Limitaciones y advertencias

- Las cifras de benchmarks públicos (Terminal-Bench 2.1, DeepSWE v1.1, AIME 2026, GPQA-Diamond) son estimaciones del autor, no ejecuciones oficiales; no deben usarse como garantía en decisiones de producción.
- El harness de 46 tareas es propio del autor y no ha sido validado de forma independiente; las mejoras reportadas (2,00× en código y seguridad, 4,00× en parcheo seguro) proceden de ese harness.
- El modelo está ajustado para "uncensored" mediante ablación de dirección de rechazo; puede producir contenido que otros modelos rechazarían y requiere filtros y políticas de uso en producción.
- Solo se declara inglés; el rendimiento en otros idiomas no está verificado.
- La longitud de contexto no está disponible, lo que impide planificar usos con ventanas largas sin pruebas previas.
- Riesgo de alucinación no cuantificado; las tareas de seguridad y parcheo de código deben verificarse con pruebas y revisión humana.
- El tamaño de 72,91 GiB limita el despliegue a equipos de memoria unificada grande o multi-GPU; no es viable en una GPU de consumo individual.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, sin validación de la comunidad ni resultados reproducibles de terceros.
- La licencia Apache 2.0 permite uso comercial, pero la procedencia de los datos de destilación desde un profesor propietario (DeepSeek-V4.1-Flash) puede plantear dudas legales que conviene revisar antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/jadaspecialist/Qwen4-35B-A3B-Swift-DeepSeekV4.1-FLASH-1214-Distill-Uncensored-Q8_0-BF16PLE
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
