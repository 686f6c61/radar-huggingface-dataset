# Muoniolalusta/Ling-3.2-Flash-Uncensored-Radiance-UD-IQ6KDA

## Resumen

Ling-3.2-Flash-Uncensored-Radiance-UD-IQ6KDA es un contenedor de inferencia cuantizado de forma dinámica (formato propietario RAD2) construido por el usuario Muoniolalusta sobre el checkpoint abliterado OpenUncensored/Ling-3.2-flash-Uncensored, que a su vez deriva de inclusionAI/Ling-3.2-flash. El modelo base es un MoE multimodal (image-text-to-text) con arquitectura híbrida de atención lineal y mecanismo MLA, orientado a tareas de razonamiento y visión en inglés y chino.

La ficha destaca por su cuantización agresiva en tiers: los 70.656 expertos MoE enrutados se almacenan en 4 bits con transformada de Hadamard (w4nl64), mientras que capas críticas (stem denso, expertos compartidos, capas MLA, puertas KDA y capas finales) se protegen en 8 bits IQ8R y las capas KDA intermedias en 6 bits IQ6R. El contenedor está optimizado exclusivamente para doble AMD Radeon AI PRO R9700 (gfx1201, RDNA 4, 2×31,86 GiB) con TP=2, mediante un fork específico del motor Radiance.

Su relevancia es limitada pero técnica: demuestra técnicas de cuantización por tiers con preservación de calidad en un MoE multimodal grande sobre hardware AMD consumer/prosumer, aunque su despliegue está restringido a un runtime concreto y no es compatible con llama.cpp, vLLM ni SGLang.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida con atención lineal (KDA), MLA, MTP y visión; arch_id `bailinghybrid` |
| Parámetros totales | no disponible (repo de 171,8 GB en HF; 282,28 GiB en 8 partes de 40 GiB) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (se menciona prefill de 130,1K tokens en benchmarks del runtime) |
| Tipos de cuantización | UD-IQ6KDA-W4NL64: w4nl64 (4 bits Hadamard) en expertos MoE, IQ8R (8 bits) en capas protegidas, IQ6R (6 bits) en KDA intermedias, BF16 en routers, i8 en lm_head |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | RAD2 (contenedor propietario Radiance); no GGUF ni safetensors estándar |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE híbrida denominada `bailing_moe_v3_vl` con 72 capas de tronco más una capa 72 de MTP (multi-token prediction). Combina atención lineal KDA (con puertas de decaimiento recurrente `attn_forget`), capas MLA (en los bloques 7, 15, 23, 31, 39, 47, 55, 63, 71 y 72) y un cabezal de visión para entrada image-text-to-text. El checkpoint incluye 70.656 expertos MoE enrutados y 69 expertos compartidos.

No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo original. La variante "Uncensored" procede de un proceso de abliteración aplicado por OpenUncensored sobre Ling-3.2-flash. La cuantización UD-IQ6KDA-W4NL64 aplica precisión dinámica por tiers: w4nl64 con códigos u4, escalas fp8_e4m3 1×64 y fwht128 para los expertos enrutados; IQ8R con grupo 128 y escala bf16 para capas críticas; IQ6R para KDA intermedias; y routers MoE en BF16 sin error de cuantización. El runtime Radiance v3.2.0 añade decodificación especulativa vía MTP con aceptación de borrador del 60,05 % (77,12 % en pos0), checkpointing KDA+conv en paso y fusión KDA sin spills.

## Capacidades

- Generación de texto y razonamiento multilingüe en inglés y chino.
- Comprensión de imágenes (pipeline image-text-to-text) con cabezal de visión integrado.
- Soporte de tool calling y function calling (se mencionan guardas DRY para agentes Hermes).
- Razonamiento multi-paso con modo de pensamiento (etiquetas think) y decodificación especulativa MTP.
- Ejecución de agentes con prevención de truncamiento en JSON de herramientas.
- Contexto largo con caché de prefijo (96,73 % de acierto en multi-turno según el runtime).
- Capacidad "uncensored" por abliteración, con menor rechazo en contenidos sensibles.

## Casos de uso

- Atención al cliente multilingüe en inglés y chino: el modelo gestiona conversaciones multi-turno con caché de prefijo y contexto largo, adecuado para soporte técnico con historial extenso.
- Análisis de documentos con imágenes: al ser image-text-to-text, permite extraer información de capturas, diagramas o documentos escaneados en pipelines de automatización.
- Agentes de automatización con tool calling: las guardas DRY del runtime evitan truncamientos en JSON de herramientas, útil en flujos de agentes con múltiples llamadas encadenadas.
- Generación de código asistida en entornos con hardware AMD: el modelo puede integrarse en asistentes de programación siempre que se despliegue en el runtime Radiance sobre RDNA 4.
- Investigación sobre cuantización extrema en MoE: sirve como caso de estudio reproducible de tiering dinámico (w4/IQ6/IQ8) con receta y checksums publicados.
- Evaluación de modelos abliterados: útil para estudiar el impacto de la abliteración en calidad y seguridad en un MoE multimodal grande.
- Despliegue en estaciones de trabajo AMD con doble R9700: escenario objetivo del contenedor, con TP=2 y offload a CPU vía AVX-512BW.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor reporta métricas internas del runtime Radiance v3.2.0:

| Métrica | Valor |
|---|---|
| Aceptación de borrador MTP | 60,05 % (77,12 % en pos0) |
| TTFT en caliente a 130,1K tokens | 0,46 s (mejora de 59,7× frente a 27,44 s) |
| Acierto de caché de prefijo multi-turno | 96,73 % |
| Slots de expertos por tarjeta | 5.671 tronco / 5.720 total |
| Pruebas IQ en GPU-only | 10/10 |
| Pruebas IQ con CPU-TAIL | 10/10 |
| Error relativo IQ8R | 6,34e-03 |
| Error relativo IQ6R | 2,38e-02 |

## Requisitos de hardware

- VRAM estimada: 2×31,86 GiB (doble AMD Radeon AI PRO R9700, gfx1201, RDNA 4) como configuración objetivo con TP=2; el repo ocupa 171,8 GB en HF y 282,28 GiB en 8 partes de 40 GiB.
- GPU recomendadas: exclusivamente AMD Radeon AI PRO R9700 (gfx1201); no hay soporte documentado para NVIDIA (A100, H100, RTX 4090).
- No cabe en GPU consumer convencional; requiere el par de R9700 o hardware equivalente con el runtime específico.
- Opciones de despliegue: solo `drwolfen/ling-3.2-flash-r9700-radiance` v3.2.0 (fork de Radiance v2.6.0); no compatible con llama.cpp, vLLM ni SGLang. Imagen Docker en `ghcr.io/drwolfen/ling-3.2-flash-r9700-radiance:v3.2.0`.
- CPU de apoyo: doble Intel Xeon Platinum 8160 (48C/96T, 754,5 GiB DDR4, AVX-512BW) para CPU-TAIL.
- Latencia y throughput: TTFT de 0,46 s a 130,1K tokens en caliente; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ling-3.2-Flash-Uncensored-Radiance-UD-IQ6KDA | MoE multimodal cuantizado RAD2 | no disponible | MIT | Solo runtime Radiance en AMD RDNA 4 |
| inclusionAI/Ling-3.2-flash | MoE multimodal original | no disponible | no disponible | Hugging Face, ecosistema estándar |
| OpenUncensored/Ling-3.2-flash-Uncensored | MoE multimodal abliterado | no disponible | no disponible | Hugging Face |
| Alternativas de la misma categoría (MoE multimodal abliterado) | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a las variantes del mismo linaje; no se dispone de datos de rendimiento comparativo con otros modelos de la categoría.

## Limitaciones y advertencias

- Despliegue restringido: solo funciona en el fork Radiance v3.2.0 sobre AMD RDNA 4; no es portable a llama.cpp, vLLM ni SGLang.
- La abliteración reduce los rechazos de seguridad, lo que implica mayor riesgo de generar contenido sensible o inapropiado en producción.
- Riesgo de alucinación inherente a modelos de lenguaje; no hay benchmarks publicados que cuantifiquen su fiabilidad.
- Soporte idiomático limitado a inglés y chino; no se garantiza calidad en castellano.
- Longitud de contexto no documentada en la ficha; el dato de 130,1K proviene de métricas del runtime, no de especificación oficial.
- La cuantización de 4 bits en expertos MoE puede degradar calidad en tareas específicas; el autor documenta un caso de flip en `linux_cmd` con la variante de 5 bits.
- Licencia MIT declarada, pero el modelo base y la variante abliterada tienen condiciones propias no detalladas.
- Repo sin descargas ni likes en el momento de la consulta; madurez y soporte comunitario limitados.
- Tamaño de descarga muy elevado (282,28 GiB en 8 partes) y requisitos de hardware especializados.

## Enlaces

- Hugging Face: https://huggingface.co/Muoniolalusta/Ling-3.2-Flash-Uncensored-Radiance-UD-IQ6KDA
- Modelo base abliterado: https://huggingface.co/OpenUncensored/Ling-3.2-flash-Uncensored
- Modelo original: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Repositorio del runtime: https://github.com/drwolfen/ling-3.2-flash-r9700-radiance
- Release v3.2.0: https://github.com/drwolfen/ling-3.2-flash-r9700-radiance/releases/tag/v3.2.0
- Fork Radiance original: https://codeberg.org/StillDeadcode/radiance
- Script de auditoría de formatos: https://github.com/drwolfen/ling-3.2-flash-r9700-radiance/blob/v3.2.0/scripts/audit_ling32_model_formats.py
- Imagen Docker: ghcr.io/drwolfen/ling-3.2-flash-r9700-radiance:v3.2.0
