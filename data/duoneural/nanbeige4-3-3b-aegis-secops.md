# DuoNeural/Nanbeige4.3-3B-Aegis-SecOps

## Resumen

Nanbeige4.3-3B-Aegis-SecOps es un ajuste fino (fine-tune) de tipo LoRA fusionado sobre el modelo base Nanbeige4.3-3B, desarrollado por DuoNeural. Está orientado a ciberseguridad defensiva (blue team), respuesta a incidentes y análisis forense digital (DFIR), así como a tareas de administración de sistemas y agentes de código locales. El modelo se distribuye bajo licencia Apache-2.0 y está pensado para despliegue en el borde (edge), incluyendo portátiles de consumo y GPUs individuales.

El modelo hereda la arquitectura del base: un transformer denso con "looped layers" (22 capas físicas ejecutadas dos veces, 44 pasadas efectivas), 4.170B parámetros totales almacenados, 3.149B no-embedding, y una ventana de contexto nativa de 512K tokens con RoPE (`rope_theta = 120,000,000`). El fine-tune se entrenó a 16.384 tokens sin truncamiento. Su relevancia radica en cubrir un hueco poco atendido en modelos abiertos: asistentes defensivos locales que no envían logs ni artefactos sensibles a APIs de terceros, con soporte para dos harnesses de agentes (Nous Hermes Agent y Claude Code) y modo de razonamiento híbrido.

Es importante señalar que se trata de una versión preview (`v1-preview`) con advertencias explícitas del autor sobre alucinaciones severas y ausencia de pruebas en despliegues autónomos de larga duración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con capas en bucle (looped transformer): 22 capas físicas ejecutadas 2 veces (44 pasadas efectivas) |
| Parametros totales | 4.170B almacenados (3.149B no-embedding; 7.319B activos por pasada) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512K nativa (RoPE `theta = 120,000,000`); entrenado a 16.384 tokens sin truncamiento |
| Tipos de cuantizacion | BF16 fusionado (7.8G), LoRA adapter (183M), GGUF `Q8_0` (4.2G) a `Q4_K_M` (2.4G), imatrix GGUF `IQ4_XS` (2.3G) a `IQ2_XXS` (1.3G) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers), GGUF |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura de transformer denso con reciclaje de capas: 22 capas físicas de decodificador que se ejecutan dos veces (`num_loops = 2`), lo que da 44 pasadas efectivas. Configuración interna: `hidden_size = 3072`, `intermediate_size = 10752`, 48 cabezas de atención con 8 cabezas KV en GQA (`kv_channels = 128`). La tabla de embeddings y la LM head están destadas (untied) con 166.144 tokens, sumando 1.021B parámetros. La huella KV con doble bucle es de 176,0 KiB por token en FP16.

El ajuste fino se realizó con LoRA completo en BF16 (`r=32`, `alpha=32`, `dropout=0.05`, `lr=4e-5`), con embeddings y `lm_head` congelados y `assistant_only_loss=True`. Se entrenó durante 380 pasos de optimizador (1 época) en una única RTX 3090 (24 GiB, pico de 18,78 GiB, media de 1.001,0 tok/s), con un tiempo total de 128,94 minutos y un coste estimado de 0,56 USD en cómputo. El corpus se presupuestó por tokens de asistente, con firewall de fuga (holdout determinista IPI-v1 y deduplicación ARVO/CVE frente a evaluación): 36,9% parcheo de seguridad y agentes, 27,8% sysadmin Linux/Windows/PowerShell, 22,2% blue team/SOC/DFIR/malware, 9,7% replay anti-olvido con razonamiento híbrido y 3,3% endurecimiento frente a inyección de prompt indirecta.

## Capacidades

- Generación de texto y razonamiento en el dominio de ciberseguridad defensiva (triaje de alertas, análisis de logs, autoría de reglas YARA/Sigma).
- Respuesta a incidentes y análisis forense digital (DFIR): interpretación de artefactos y evidencia.
- Administración de sistemas: hardening y operación en Linux, Windows y PowerShell.
- Programación general y ejecución en terminal (capacidades heredadas del base y reforzadas con datos de agentes).
- Soporte de tool calling / function calling mediante formato XML `<tool_call>` nativo de Qwen3-Coder, compatible con dos harnesses: Nous Hermes Agent y Claude Code.
- Modo de razonamiento híbrido: 86,8% de las muestras de entrenamiento usan etiquetas think y 13,2% modo rápido (`enable_thinking=False`) para triaje veloz.
- Endurecimiento frente a inyección de prompt indirecta (IPI).
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Triaje de alertas SOC: el modelo puede clasificar y priorizar alertas de seguridad a partir de logs y contexto, ejecutándose localmente para no exponer datos sensibles a APIs externas, con modo rápido (`enable_thinking=False`) para volumen alto.
- Análisis de logs y DFIR: interpretación de artefactos forenses y evidencia de incidentes en entornos con requisitos de confidencialidad, aprovechando la ventana de contexto nativa de 512K tokens para volcar logs extensos.
- Autoría de reglas de detección: generación y revisión de reglas YARA y Sigma para detección de malware y comportamiento anómalo, con revisión humana obligatoria dado el riesgo de alucinación.
- Hardening de sistemas: generación de comandos y configuraciones de endurecimiento en Linux, Windows y PowerShell para homelabs y pequeños equipos, donde el modelo actúa como asistente de administración.
- Agente de código local: integración en pipelines de desarrollo mediante tool calling en formato XML compatible con Claude Code y Nous Hermes Agent, para tareas de parcheo y automatización de terminal.
- Asistente de ingeniería cotidiano en el borde: despliegue en portátiles de consumo o GPUs individuales mediante cuantizaciones GGUF (`Q4_K_M`, `IQ3_XXS`, `IQ2`) para asistencia local sin conexión.
- Defensa frente a inyección de prompt: uso como filtro o asistente resistente a IPI en flujos donde se procesan contenidos no confiables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que las suites basadas en Docker (`Terminal-Bench 2.0` y `SWE-bench Verified`) están pendientes y que las ejecuciones de Tier 1 usaron subconjuntos en modo rápido sin razonamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso BF16 fusionado ocupa 7,8 GB; las cuantizaciones GGUF van de 4,2 GB (`Q8_0`) a 2,4 GB (`Q4_K_M`) y 1,3 GB (`IQ2_XXS`). A ello se suma la caché KV, con 176,0 KiB por token en FP16 por el doble bucle; se recomienda caché KV en `Q8_0` en `llama.cpp` para eficiencia en el borde.
- GPU recomendadas: el entrenamiento se realizó en una RTX 3090 (24 GiB). Para inferencia, una GPU de consumo con 8-16 GB es suficiente para cuantizaciones `Q4_K_M` o inferiores con contextos moderados.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060/4060 (8-12 GB) con cuantizaciones agresivas y contextos reducidos; el autor menciona incluso hardware móvil moderno con `IQ2`/`IQ3_XXS`.
- Opciones de despliegue: `llama.cpp` (artefactos GGUF e imatrix publicados), transformers con safetensors, y cualquier runtime compatible con GGUF (Ollama, etc.).
- Latencia y throughput: no se han publicado cifras de inferencia; durante el entrenamiento se registró una media de 1.001,0 tok/s con `num_items_in_batch` en una RTX 3090, dato no extrapolable a inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Aegis-SecOps | 4.170B totales (3.149B no-embedding) | 512K nativa (entrenado a 16.384) | Blue team, DFIR, sysadmin, agentes | Apache-2.0 | Hugging Face, GGUF |
| Nanbeige4.3-3B (base) | 4.170B totales | 512K nativa | Modelo general | Apache-2.0 | Hugging Face |
| Modelos de ciberseguridad abiertos de tamaño similar | no disponible | no disponible | Ciberseguridad general u ofensiva | no disponible | no disponible |

No se dispone de datos comparativos de benchmarks frente a alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte de alucinaciones severas en esta versión preview: no debe usarse más allá de como artefacto de investigación en iteración.
- No se ha probado en despliegues autónomos de agentes a largo plazo; revisar todo comando o regla generada antes de ejecutarla en producción.
- Benchmarks incompletos: pendientes `Terminal-Bench 2.0` y `SWE-bench Verified`.
- Soporte de idiomas limitado al inglés; no se garantiza rendimiento en castellano u otros idiomas.
- La ventana efectiva de entrenamiento es de 16.384 tokens, aunque la arquitectura soporte 512K; el rendimiento fuera de ese rango no está validado.
- Riesgo de sesgos y errores propios de un ajuste fino de dominio con corpus mayoritariamente en inglés y de fuentes diversas.
- Licencia Apache-2.0 permite uso comercial, pero las advertencias sobre fiabilidad desaconsejan su uso en producción sin validación humana.
- El recuento de parámetros no está verificado por la plataforma; las cifras provienen de la model card del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DuoNeural/Nanbeige4.3-3B-Aegis-SecOps
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Repositorio de datos de entrenamiento citados (referencias en la model card): `nvidia/Nemotron-SFT-Agentic-v4`, `nvidia/Nemotron-Terminal-Corpus`, `nvidia/Nemotron-SFT-SWE-v3`, `trendmicro-ailab/Primus-Reasoning`, `k3nn3dy/blueteam-v10`, `benjaminmacklin/IT_Support_V2`, `liangzhidanta/claude-code-glm53-swesmith-trajectories`, `WhitzardAgent/ClaudeCode-Hermes`, `RomilCyber/phantom-dfir-evidence-grounding`
- No se han encontrado papers, blogs o demos adicionales en la información disponible.
