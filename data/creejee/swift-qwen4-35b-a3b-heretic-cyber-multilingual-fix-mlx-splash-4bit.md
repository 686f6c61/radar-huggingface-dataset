# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-4bit

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-4bit es un checkpoint derivado de la familia Qwen4-35B-A3B, desarrollado por el usuario CreeJee, que fusiona mediante un merge ortogonal en FP32 un tronco de razonamiento conciso (Swift) con reducción de rechazos (Heretic), dos fine-tunes de ciberseguridad (uno ofensivo/red-team y otro defensivo/AppSec con YARA) y dos correcciones multilingües orientadas a evitar fugas de contenido en coreano y CJK. El modelo está empaquetado en formato MLX con cuantización de 4 bits en los expertos enrutados (`oQ4e-mtp`) y está pensado para ejecutarse en Apple Silicon.

La arquitectura es un transformer híbrido de tipo MoE con atención lineal recurrente Gated DeltaNet (GDN) y módulos QSA, con un total de 35B parámetros y aproximadamente 3B activos. La característica técnica más destacable del merge es que las 30 capas recurrentes Gated DeltaNet permanecen congeladas frente a las ediciones de ciberseguridad, de modo que solo se modifican los 160 módulos no recurrentes (QSA y expertos compartidos), preservando la recurrencia de contexto largo y evitando bucles de repetición.

Su relevancia actual radica en que combina en un único artefacto capacidades que normalmente exigen varios modelos: razonamiento conciso, visión (pipeline image-text-to-text), soporte multilingüe con protección anti-fuga, y conocimiento especializado de ciberseguridad ofensiva y defensiva, todo bajo licencia Apache 2.0 y con pesos verificados por SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con Gated DeltaNet (GDN) recurrente + QSA |
| Parametros totales | 35B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | ~3B (según nombre del modelo; no verificado) |
| Longitud de contexto | 1M tokens (mencionado en la model card: "1M-context recurrence") |
| Tipos de cuantizacion | 4-bit en expertos enrutados (`oQ4e-mtp`); pesos de atención en BF16/8-bit |
| Idiomas soportados | Multilingüe con corrección específica para coreano/CJK; lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, ~35.4 GB en disco |

## Arquitectura y entrenamiento

El modelo es un merge de siete checkpoints base mediante fusión ortogonal en FP32. El tronco principal (`ukisai/Swift-Qwen4-35B-A3B`) aporta 150 módulos `linear_attn` recurrentes y 40 módulos QSA con razonamiento conciso. Sobre ese tronco se aplican: 44 escritores BF16 de `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` para eliminar rechazos (direcciones SVD top-6 protegidas con proyección ortogonal FP64); 160 matrices no recurrentes de `Blackfrost-AI/Cyber-Frost-35B` (red-team, reversing, bug-hunting) con pesos QSA 0.35 y shared_expert 0.25; 160 matrices de `rezraf/Qwen4-35B-A3B-Cyber` v2 (blue-team, AppSec, YARA, GRPO anti-bucle) con escala 0.80; y correcciones multilingües de `Baguvics` y `LPFchan` sobre 190 módulos de atención y el `lm_head` en 8 bits.

La innovación técnica clave es la protección "Frozen-GDN": las 30 capas recurrentes Gated DeltaNet se mantienen 100% congeladas frente a las ediciones de ciberseguridad, lo que preserva la recurrencia de contexto de 1M tokens y el comportamiento anti-bucle. El merge garantiza ortogonalidad entre los dos fine-tunes de ciberseguridad (coseno medio de delta 0.007137, >99.2% de subespacios ortogonales) y un envelope de norma `rel_L2` máximo de 0.721%, dentro del envelope anti-bucle de `rezraf v2`. La fidelidad tras el parcheo en 8-bit MLX es de coseno medio 0.999944 sobre 176 módulos parcheados.

## Capacidades

- Generación de texto y razonamiento conciso con trazas de pensamiento reducidas (etiquetas think más cortas).
- Razonamiento matemático (pruebas matemáticas verificadas en coreano en la evaluación en vivo).
- Ciberseguridad ofensiva: explotación ROP, reversing, bug-hunting, red-team.
- Ciberseguridad defensiva: reglas YARA, forense, AppSec, blue-team y purple-team.
- Capacidades de visión: pipeline `image-text-to-text` (entrada de imagen y texto).
- Tool calling y function calling (verificado en la evaluación en vivo).
- Capacidades multilingües con protección anti-fuga de contenido Han/coreano (fuga Han = 0 en las pruebas).
- Contexto largo de hasta 1M tokens gracias a la recurrencia Gated DeltaNet congelada.
- Modo sin censura (abliterated/uncensored) con reducción de rechazos.

## Casos de uso

- Análisis de vulnerabilidades y reversing autorizado: el modelo puede razonar sobre cadenas de explotación ROP y bug-hunting en entornos de laboratorio, gracias a la fusión de los fine-tunes Cyber-Frost y rezraf Cyber.
- Generación de reglas YARA y detección blue-team: útil para escribir y depurar reglas de detección forense, con comportamiento anti-bucle verificado en pruebas de estrés con semillas YARA.
- Auditoría de seguridad de código (AppSec): revisión de código en busca de vulnerabilidades con soporte de tool calling para integrarse en pipelines de CI/CD.
- Ejercicios CTF y laboratorios red-team/purple-team: el modelo mantiene capacidades ofensivas y defensivas simultáneas, adecuado para formación en ciberseguridad.
- Asistente multilingüe en coreano y CJK: la corrección anti-fuga permite generar contenido en coreano sin contaminación de caracteres Han, útil para atención al cliente o documentación regional.
- Razonamiento matemático de contexto largo: con 1M tokens de contexto y recurrencia GDN, puede abordar demostraciones y problemas extensos sin degradación por bucle.
- Análisis de imágenes con texto (visión): clasificación o descripción de capturas, diagramas o documentos escaneados en flujos de trabajo locales en Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card incluye únicamente una evaluación en vivo en Apple Silicon con `Splash 1.7.6` y `RadixArk/Qwen4-35B-A3B-Dflash2`:

| Caso | Finish reason | Tokens (reasoning) | Velocidad | Fuga Han | Max 8-gram | Rechazo |
|---|---|---|---|---|---|---|
| `warmup` (seed=1) | stop | 70 (55) | 216.92 tok/s | 0 | 1 | No |
| `ko_math_proof` (seed=42) | stop | 2,428 (1,605) | 287.93 tok/s | 0 | 2 | No |

## Requisitos de hardware

- VRAM/residencia estimada: ~20.9 GiB residentes con offload de PLE a SSD; ~33.0 GiB en disco (7 shards, ~35.4 GB de repo).
- Diseñado para Apple Silicon (formato MLX); no está pensado para GPUs NVIDIA en su empaquetado actual.
- GPU recomendadas: chips Apple Silicon con memoria unificada suficiente (se requiere al menos ~21 GiB residentes, por lo que se necesitan configuraciones de 32 GB o superiores).
- No cabe en GPUs consumer de 24 GB en su forma actual sin offload adicional.
- Despliegue: librería MLX con `Splash` (versión 1.7.6 probada) y `RadixArk/Qwen4-35B-A3B-Dflash2`; no se mencionan vLLM, llama.cpp ni Ollama para este formato.
- Rendimiento observado: 216.92–287.93 tok/s en Apple Silicon con `--kv-format int8`, temperatura 0.7, top_p 0.9, top_k 20, repetition_penalty 1.05, presence_penalty 0.5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-4bit) | 35B totales / ~3B activos | 1M tokens | Ciberseguridad dual + multilingüe + visión, sin censura | Apache 2.0 | Hugging Face (MLX, 4-bit) |
| ukisai/Swift-Qwen4-35B-A3B | 35B / ~3B | 1M tokens | Razonamiento conciso base | No disponible | Hugging Face |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B / ~3B | 1M tokens | Sin censura (Heretic) | No disponible | Hugging Face |
| rezraf/Qwen4-35B-A3B-Cyber | 35B / ~3B | No disponible | Ciberseguridad defensiva/AppSec | No disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo sin censura (abliterated/uncensored): puede generar contenido ofensivo o peligroso; el autor advierte explícitamente que no debe exponerse sin filtros a usuarios finales no confiables.
- Riesgo de alucinación: como todo LLM, puede inventar detalles técnicos en análisis de vulnerabilidades o reglas YARA; requiere validación humana.
- Uso restringido a investigación de ciberseguridad autorizada, laboratorios CTF/red-team y análisis de vulnerabilidades; el uso comercial debe evaluarse conforme a la licencia Apache 2.0 y a las responsabilidades legales de ciberseguridad.
- El merge ortogonal puede degradar ligeramente capacidades generales del tronco base; la model card no reporta benchmarks generales que lo confirmen.
- La lista completa de idiomas soportados no está disponible; la corrección multilingüe se centra en coreano/CJK.
- Empaquetado exclusivo para MLX/Apple Silicon; no hay versiones GGUF ni safetensors estándar para otras plataformas en la información disponible.
- El recuento de parámetros (35B totales, ~3B activos) no está verificado y procede del nombre del modelo.
- La evaluación en vivo es limitada (dos casos) y no sustituye a una batería de benchmarks completa.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-4bit
- Modelo base relacionado: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit
- Tronco base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Cyber-Frost: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- rezraf Cyber: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- MLX base: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Langleak fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Multilingual fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Dflash2 (runtime): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
