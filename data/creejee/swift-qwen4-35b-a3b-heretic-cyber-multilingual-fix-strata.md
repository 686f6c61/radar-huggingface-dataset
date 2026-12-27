# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Strata

## Resumen

Swift-Qwen4-35B-A3B Heretic-Cyber-Multilingual-Fix-Strata es un modelo derivado por merge de multiples variantes de la familia Qwen4-35B-A3B, publicado por el usuario CreeJee en Hugging Face. Combina un tronco de razonamiento conciso (Swift) con reduccion direccional de rechazos (Heretic), dos ajustes finos de ciberseguridad ofensiva y defensiva (Cyber-Frost y Qwen4-Cyber v3) y correcciones multilingues (langleak-fix y Multilingual-Fix v3.2). El resultado es un modelo MoE de aproximadamente 20.480 millones de parametros totales, con 3B activos segun la nomenclatura A3B, orientado a tareas de seguridad autorizada, red-team, blue-team y AppSec.

La relevancia del modelo radica en su empaquetado nativo en formato Strata (`strata-0-2-35`, geometria `q4s-v6`), que permite ejecutarlo en el motor principal Strata `0.2.35+` sobre CUDA, HIP, SYCL y Metal, ademas de ofrecer una ruta alternativa de importacion GGUF. Incluye soporte multimodal (image-text-to-text), modulos MTP, `dflash2` y cuantizacion `S8_K` con transformada FWHT. Su licencia Apache 2.0 y su caracter "uncensored" lo hacen atractivo para laboratorios de investigacion en seguridad, aunque con caveats importantes de responsabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida con Gated DeltaNet (linear attention recurrente) + QSA, segun los tags y la model card |
| Parametros totales | 20.480.395.008 |
| Parametros activos | 3B (indicado por la nomenclatura A3B; no se detalla en la informacion disponible) |
| Longitud de contexto | 1M (mencionado como "1M-context recurrence" en la model card) |
| Tipos de cuantizacion | `q4s-v6`, `S8_K` con FWHT128, Q4 y BF16 (mencionados); `PLE-Q4.gguf` y `PLE-Q8_0.gguf` |
| Idiomas soportados | Multilingue con enfasis en coreano y CJK (por los modulos langleak-fix y Multilingual-Fix); lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Strata v3 (`.strata`), GGUF (repositorio hermano), safetensors no confirmado |

## Arquitectura y entrenamiento

El modelo es un merge multi-fuente construido sobre `ukisai/Swift-Qwen4-35B-A3B`, con 150 modulos `linear_attn` recurrentes completamente congelados (134 intactos y 16 con modificaciones Heretic+Baguvics en `out_proj`) y 40 modulos QSA. La arquitectura combina atencion lineal recurrente (Gated DeltaNet) con modulos QSA y expertos compartidos, lo que permite mantener contexto de 1M tokens sin bucles. Los tags confirman que se trata de un MoE con arquitectura hibrida.

El proceso de merge es un "Frozen-GDN Purple-Team Dual-Cyber v4" que aplica proyeccion ortogonal en FP64 (`max_orth_res = 1.53e-16`) sobre dos subespacios: uno de reduccion de rechazos (44 escritores BF16 en capas L18..39, con las top-6 direcciones SVD de Heretic protegidas mediante `(I - Q Q^T)`) y otro de ciberseguridad dual (160 matrices no recurrentes con escala 0.80 para el ancla GRPO de rezraf v3, y pesos 0.35/0.25 para QSA y shared_expert de Cyber-Frost). El ajuste `rezraf/Qwen4-35B-A3B-Cyber@v3` emplea Fable-5 Coding/Tool-Use y Dr. GRPO, con resultados reportados por el autor de SecBench EN 83.0% en Q4, Rook-SecOps 96.1% y SecLog-Bench 36.1% con 0 loops. Los modulos de correccion multilingue provienen de Baguvics (langleak-fix LoRA) y LPFchan (Multilingual-Fix v3.2), con 190 matrices modificadas en `u_lang`.

## Capacidades

- Generacion de texto y razonamiento conciso con trazas de razonamiento (etiquetas think) acotadas.
- Capacidades de ciberseguridad ofensiva y defensiva: red-team, blue-team, purple-team, AppSec, reglas YARA, analisis de vulnerabilidades.
- Soporte multimodal (image-text-to-text) segun el pipeline tag.
- Capacidades multilingues reforzadas, con enfasis en coreano y CJK (correccion de fuga de idioma).
- Tool calling / function calling implicito en el ajuste Fable-5 Coding/Tool-Use.
- Razonamiento multi-paso y comportamiento anti-bucle (0 loops en benchmarks reportados).
- Modo "uncensored" / abliterated: reduccion direccional de rechazos.
- Contexto largo de hasta 1M tokens mediante recurrencia linear attention.
- Soporte MTP (multi-token prediction) y `dflash2`.

## Casos de uso

- Analisis de vulnerabilidades en laboratorios autorizados: el modelo puede asistir en revision de codigo y generacion de hipotesis de explotacion en entornos controlados, gracias al ajuste Cyber-Frost y Qwen4-Cyber.
- Redaccion de reglas de deteccion (YARA, Sigma): el ajuste blue-team permite generar y refinar reglas de deteccion a partir de descripciones de amenazas.
- Investigacion en seguridad ofensiva (CTF, red-team labs): el caracter uncensored y el contexto de 1M tokens permiten mantener cadenas de razonamiento largas sobre binarios o trazas.
- Analisis de logs de seguridad: el modelo puede procesar ventanas extensas de logs y correlacionar eventos, apoyandose en el ajuste SecLog-Bench y la ventana de 1M.
- Asistente de AppSec en pipelines de revision: integrable mediante tool calling para consultar repositorios y generar informes de hallazgos.
- Traduccion y normalizacion multilingue de informes tecnicos: los modulos langleak-fix y Multilingual-Fix reducen fugas de idioma en contenido tecnico en coreano, CJK y otros idiomas.
- Experimentacion local en consumer GPU: el empaquetado Strata q4s-v6 permite ejecutar el modelo en GPUs de consumo con cuantizacion agresiva.

## Benchmarks y rendimiento

Los unicos datos numericos disponibles provienen de la model card y corresponden al ajuste upstream `rezraf/Qwen4-35B-A3B-Cyber@v3`, no necesariamente al modelo final:

| Benchmark | Resultado reportado (rezraf v3) | Notas |
|---|---|---|
| SecBench EN (Q4) | 83.0% | Reportado por el autor upstream |
| SecBench EN (BF16) | 78.0% | Reportado por el autor upstream |
| Rook-SecOps | 96.1% | Reportado por el autor upstream |
| SecLog-Bench | 36.1% | Reportado por el autor upstream |
| Bucles | 0 | Anti-loop GRPO |

No se han publicado resultados de benchmarks del modelo final en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 103.6 GB en total (incluye multiples tier y formatos). Para inferencia con cuantizacion Q4 (`PLE-Q4.gguf`, 10.73 GiB) se estima un minimo de 12-16 GB de VRAM; con Q8 (`PLE-Q8_0.gguf`, 20.27 GiB) se necesitan al menos 24 GB.
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB) para Q4/Q8; GPUs con menos VRAM pueden usar cuantizaciones mas agresivas.
- Cabe en consumer GPU: si, en RTX 4090 con Q4, y potencialmente en GPUs de 16 GB con cuantizaciones mas bajas.
- Opciones de despliegue: motor Strata `0.2.35+` (CUDA 12/13, AMD HIP, Intel Arc SYCL, Apple Silicon Metal), importacion GGUF directa en Strata, y el repositorio hermano `Heretic-Cyber-Multilingual-Fix-GGUF` para llama.cpp/Ollama si se convierte a GGUF estandar.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Strata | 20.48B totales / 3B activos | 1M | Ciberseguridad + uncensored + multilingue | Apache 2.0 | Hugging Face (Strata, GGUF hermano) |
| ukisai/Swift-Qwen4-35B-A3B | No disponible | 1M | Razonamiento conciso base | No disponible | Hugging Face |
| Blackfrost-AI/Cyber-Frost-35B | No disponible | No disponible | Red-team / reversing | No disponible | Hugging Face |
| rezraf/Qwen4-35B-A3B-Cyber (v3) | No disponible | No disponible | Blue-team / AppSec | No disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo "uncensored" / abliterated: la reduccion de rechazos puede incrementar la generacion de contenido sensible o peligroso. Uso restringido a investigacion autorizada.
- Riesgo de alucinacion: como todo LLM, puede fabricar comandos, reglas o exploits plausibles pero incorrectos; requiere validacion humana.
- El modelo es un merge de 8 fuentes; los benchmarks reportados son del upstream `rezraf v3`, no del modelo final, por lo que el rendimiento real puede diferir.
- La licencia Apache 2.0 permite uso comercial, pero el autor declara que el modelo se distribuye "AS IS" y que los usuarios asumen total responsabilidad sobre las salidas.
- El despliegue requiere el motor Strata `0.2.35+` o conversion a GGUF; no es un formato estandar de safetensors directo.
- La informacion sobre idiomas soportados y parametros activos es incompleta en la model card.
- El tamano del repo (103.6 GB) y la multiplicidad de tier y formatos complican la gestion de artefactos en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Strata
- Repositorio GGUF hermano: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
- Base upstream: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Cyber-Frost: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Qwen4-Cyber: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Strata engine base: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
