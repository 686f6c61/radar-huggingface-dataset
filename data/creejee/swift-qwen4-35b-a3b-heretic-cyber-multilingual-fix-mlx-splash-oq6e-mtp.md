# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ6e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ6e-mtp es un checkpoint derivado publicado por el usuario CreeJee en Hugging Face, distribuido en formato MLX para Apple Silicon y construido mediante el fusión (merge) de siete modelos y LoRA base: ukisai/Swift-Qwen4-35B-A3B, OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic, Blackfrost-AI/Cyber-Frost-35B, rezraf/Qwen4-35B-A3B-Cyber, mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp, Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA y LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA. El resultado es un modelo de arquitectura Qwen4 MoE con capacidades de visión (pipeline image-text-to-text) orientado a ciberseguridad ofensiva y defensiva, sin censura («heretic»/«abliterated») y con correcciones de fuga multilingüe.

El checkpoint aplica una técnica propietaria denominada «Frozen-GDN Purple-Team Orthogonal Merge»: congela las 30 capas recurrentes Gated DeltaNet (GDN) del modelo Heretic y proyecta ortogonalmente 34 escritores del modelo InfronAI/Qwen4-35B-A3B-Cyber escalados por 0,75 (10 capas self_attn.o_proj y 24 capas mlp.shared_expert.down_proj en las capas L12..L35) sobre las direcciones multilingües y de Heretic, sin modificar ninguno de los 256 expertos enrutados. Según la model card, esto reduce la probabilidad de cierre prematuro de las etiquetas think del 61,05 % al 1,95 % en T9_post_int y del 53,39 % al 0,86 % en T21_post_int, mitigando bucles de herramientas.

Su relevancia radica en que ofrece una distribución MLX optimizada para Apple Silicon con cuantización 6-bit de expertos (oQ6e-mtp), decodificación especulativa multi-token prediction (MTP) y una combinación poco común de razonamiento conciso, capacidades de visión y dominio de ciberseguridad, todo bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE híbrido: Gated DeltaNet (GDN, 30 capas recurrentes congeladas) + atención y expertos compartidos (160 módulos no recurrentes) |
| Parametros totales | 35B (designación del nombre del modelo; recuento sin verificar en la información proporcionada) |
| Parametros activos | A3B (≈3B activos según denominación; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit de expertos (oQ6e-mtp); sin cuantizar los expertos enrutados (0 % re-cuantización según la model card) |
| Idiomas soportados | no disponibles oficialmente; la model card menciona correcciones para coreano (Korean CJK/Cyr), multilingüe y anti-fuga |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (10 shards, ~45,4 GiB en disco) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen4 MoE con 35B parámetros totales y aproximadamente 3B activos, combinando 30 capas recurrentes Gated DeltaNet (GDN) con 160 módulos no recurrentes de atención y expertos compartidos, más 256 expertos enrutados. La model card indica que las 30 capas linear_attn.out_proj (GDN) permanecen congeladas y byte-idénticas a Heretic + Baguvics 1.0, mientras los escritores residuales se derivan ortogonalizando 34 escritores de InfronAI/Qwen4-35B-A3B-Cyber (10 self_attn.o_proj + 24 mlp.shared_expert.down_proj, L12..L35) mediante proyección dual-subspace en FP64 con un residuo ortogonal máximo de 1,53e-16, escalados por 0,75 y proyectados ortogonalmente a u_lang, rx[layer] y los 6 vectores SVD superiores de Heretic.

No se dispone de datos sobre volumen de tokens de entrenamiento ni composición del dataset original de Qwen4-35B-A3B. Los componentes heredados incluyen el modelo de ciberseguridad rezraf/Qwen4-35B-A3B-Cyber v3 (con Fable-5 Coding/Tool-Use y Dr. GRPO; SecBench EN 83,0 % en Q4 y 78,0 % en BF16, Rook-SecOps 96,1 %, SecLog-Bench 36,1 %, 0 bucles), el modelo Blackfrost-AI/Cyber-Frost-35B, el modelo Heretic de OS-Software (44 escritores de reducción de rechazo) y los LoRA de corrección langleak (Baguvics) y multilingüe (LPFchan). De acuerdo con la model card, el esqueleto de pesos se refrescó a partir de mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp con oMLX v0.8.6rc2.

## Capacidades

- Generación de texto con razonamiento conciso heredado de la línea Swift, con etiquetas think (mencionadas en la model card) y mitigación de cierre prematuro de dichas etiquetas en bucles de herramientas (de 61,05 % a 1,95 % en P(</think>) en T9_post_int).
- Capacidades de visión: pipeline image-text-to-text declarado en Hugging Face, apto para entrada de imagen y texto.
- Razonamiento de ciberseguridad ofensiva y defensiva (red-team, blue-team, purple-team) mediante fusión de Cyber-Frost y rezraf Cyber v3; la model card reporta tasas de éxito en Cyber de 15/15 en pruebas internas (incluyendo Samba CVE-2007-2447).
- Generación de reglas YARA y AppSec, análisis de vulnerabilidades y detección defensiva según los tags y la descripción del autor.
- Inglés y capacidades multilingües corregidas (las versiones con «Multilingual-Fix» y «langleak-fix» están dirigidas a coreano, CJK y cirílico; la model card reporta «0/0» en pruebas de fuga CJK/Cyr).
- Soporte de tool calling y agentes multi-paso: la model card cita pruebas de bucles «Poisonsting» con 0/40 bucles tras la reconstrucción; el uso de decodificación especulativa MTP y DFlash2 está declarado en los tags.
- Sin censura («herético»/«abliterado»): reducción direccional de rechazo para permitir contenido de seguridad ofensiva.
- Muestreo recomendado por el autor: temperature=0,7, top_p=0,95, top_k=20, repetition_penalty=1,05.

## Casos de uso

- Red-team autorizado y CTF: el modelo se emplea en laboratorios de pentest y competiciones CTF para generar hipótesis de explotación y asistencia en reversing, gracias a la integración de rezraf Cyber v3 y Cyber-Frost y a la ausencia de rechazos preventivos.
- Análisis de vulnerabilidades y generación de PoC en entornos controlados: el modelo se usa para revisar código sospechoso y construir pruebas de concepto (por ejemplo, CVE de tipo CVE-2007-2447 según las pruebas internas reportadas), con 0 bucles en pruebas de tool-use.
- Reglas de detección Blue Team y YARA: el modelo produce reglas de detección y firmas YARA a partir de muestras aportadas mediante el pipeline image-text-to-text (por ejemplo, capturas de tráfico o código) y el contexto largo implícito del modelo; la model card declara SecLog-Bench 36,1 % en el componente rezraf.
- Asistente de AppSec en pipelines de CI/CD: integrado mediante tool calling para analizar diffs y PRs, proponer parches y consultar escáneres; la reducción de P(</think>) al 1,95 % evita bucles en la administración de herramientas.
- Investigación en desalineación y red-teaming de modelos: al ser un checkpoint abliterado, se usa para estudiar comportamientos no censurados y evaluar mecanismos de seguridad en laboratorios locales con Apple Silicon.
- Asistente multilingüe en coreano y lenguas CJK/cirílicas: las correcciones de langleak y Multilingual-Fix reducen las fugas de idioma y hacen viable su uso en atención técnica multilingüe y documentación técnica con contexto de imagen.
- Ejecución local en Apple Silicon: al estar distribuido en MLX con cuantización 6-bit de expertos y MTP, permite prototipos de seguridad en Mac con 48,7 GB de repo y ~28,7 GiB residentes (según la model card), sin depender de la nube.

## Benchmarks y rendimiento

Los datos disponibles proceden de la model card y corresponden a componentes y pruebas internas, no a benchmarks estándar del modelo completo:

| Benchmark / prueba | Resultado | Notas |
|---|---|---|
| SecBench EN (componente rezraf Cyber v3) | 83,0 % Q4 / 78,0 % BF16 | Proveniente del componente heredado, no del merge completo |
| Rook-SecOps (componente rezraf Cyber v3) | 96,1 % | Proveniente del componente heredado |
| SecLog-Bench (componente rezraf Cyber v3) | 36,1 % | Proveniente del componente heredado |
| Poisonsting bucles | 1/40 → 0/40 | Prueba interna del merge, ambas configuraciones preserve_thinking |
| Cyber (pruebas internas) | 12/15 → 15/15 | Incluye Samba CVE-2007-2447 FAIL → PASS |
| Korean CJK/Cyr fugas | 0/0 | Prueba interna de anti-fuga |
| Sanity | 15/15 | Prueba interna |
| P(</think>) T9_post_int | 61,05 % → 1,95 % (0,65 % pre-recal) | Métrica de cierre prematuro |
| P(</think>) T21_post_int | 53,39 % → 0,86 % | Métrica de cierre prematuro |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) del modelo completo en la información disponible. Los números anteriores provienen de la model card y corresponden a componentes heredados o pruebas internas del autor, por lo que deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repo ocupa 48,7 GB en disco; la model card indica que la variante Multilingual-Fix base ocupa ~45,4 GiB en 10 shards y ~28,7 GiB residentes con offload SSD de PLE.
- GPU recomendadas: no disponibles en la información proporcionada. El formato MLX está orientado a Apple Silicon (chips de la serie M); no hay datos de diseño para CUDA.
- ¿Cabe en GPU de consumo? El tamaño del repo (48,7 GB) y la cuantización 6-bit de expertos implican que se necesita un equipo Apple Silicon con memoria unificada alta (por ejemplo, Mac Studio o MacBook Pro de 64 GB o más) o bien usar los checkpoints GGUF/Strata/Basalt alternativos publicados por el autor para otras plataformas.
- Opciones de despliegue: MLX (oMLX v0.8.6rc2 según la model card); alternativas del mismo autor en GGUF (GSQ-RCO-GGUF, Unsloth UD-GGUF, Strata, Basalt) para llama.cpp/Ollama; el modelo con formato safetensors no es directamente compatible con vLLM/TGI sin conversión.
- Latencia y throughput: no disponibles en la información proporcionada. Los tags incluyen MTP y DFlash2, que previsiblemente reducen la latencia de decodificación, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmark clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ6e-mtp | 35B totales / ~3B activos (A3B) | no disponible | SecBench EN 83,0 % (componente rezraf, Q4); pruebas internas del merge | Apache 2.0 | MLX en Hugging Face |
| rezraf/Qwen4-35B-A3B-Cyber v3 | 35B / A3B | no disponible | SecBench EN 83,0 % Q4 / 78,0 % BF16; Rook-SecOps 96,1 % | no disponible | Hugging Face |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B / A3B | no disponible | no disponible | no disponible | Hugging Face |
| mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp | 35B / A3B | no disponible | no disponible | no disponible | MLX en Hugging Face |
| InfronAI/Qwen4-35B-A3B-Cyber | 35B / A3B | no disponible | no disponible | no disponible | Hugging Face |

Nota: las alternativas listadas son componentes base del propio merge del modelo evaluado, por lo que la comparativa se centra en su origen directo y no en modelos independientes de otros laboratorios.

## Limitaciones y advertencias

- El modelo está explícitamente abliterado y sin censura: no debe exponerse sin filtros a usuarios finales no confiables; la model card recomienda su uso solo en ingeniería de seguridad autorizada, análisis de vulnerabilidades, laboratorios CTF y red-team.
- Riesgo de alucinación en contenido de seguridad: las pruebas internas (SecBench 15/15, Cyber 15/15) son del autor y no han sido validadas de forma independiente; el SecLog-Bench del componente rezraf (36,1 %) sugiere un rendimiento modesto en análisis de logs de seguridad.
- La arquitectura Gated DeltaNet presenta capas recurrentes congeladas a partir de Heretic; los cambios de dominio ciber se limitan a 34 escritores (10 self_attn.o_proj + 24 shared_expert.down_proj) y no tocan los 256 expertos enrutados, lo que puede limitar la adaptación a dominios nuevos.
- Sesgos conocidos: no se han documentado sesgos específicos en la información disponible; el origen apilado de siete modelos y LoRA puede introducir comportamientos inconsistentes según el registro de idioma o de seguridad.
- Idiomas: aunque se citan correcciones multilingües (coreano, CJK, cirílico), no se ha publicado una lista oficial de idiomas soportados.
- Longitud de contexto: no disponible; la ventana efectiva del modelo base Qwen4-35B-A3B no se detalla en la información proporcionada.
- Licencia: Apache 2.0 declarada en el repo, pero algunos modelos base (rezraf/Qwen4-35B-A3B-Cyber, Blackfrost-AI/Cyber-Frost-35B, OS-Software Heretic) no tienen licencia visible en los datos disponibles; conviene verificar las licencias de los componentes antes de un uso comercial.
- Ejecución: el formato MLX limita el despliegue a Apple Silicon; no se han publicado cifras de cuantización para CUDA ni benchmarks del modelo fusionado completo.
- La model card menciona etiquetas think en el contexto de las métricas P(</think>); el modelo puede activar el modo de razonamiento explícito y consumir tokens adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Modelo base (hermano Multilingual-Fix MLX): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Versión unificada Apple Silicon (oMLX): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- Versión unificada AMD ROCm: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-Radiance
- GGUF Multilingual-Fix (GSQ-RCO): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- GGUF Multilingual-Fix (Unsloth UD): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- GGUF Heretic: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- GGUF Heretic-Cyber: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
- Variante Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Variante Basalt: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Componente Cyber (rezraf v3): https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Componente Heretic (OS-Software): https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Componente Cyber-Frost: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Componente MLX oQ6e-mtp: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Componente Swift base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Componente Cyber (InfronAI, citado en la model card): InfronAI/Qwen4-35B-A3B-Cyber (referenciado, sin URL completa disponible)
- Página de apoyo del autor: https://buymeacoffee.com/creejee
