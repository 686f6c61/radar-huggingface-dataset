# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ5e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ5e-mtp es un checkpoint derivado y fusionado (merge) creado por el usuario CreeJee sobre la familia Qwen4-35B-A3B, publicado en formato MLX y orientado a Apple Silicon. Combina varias fuentes: el tronco de razonamiento conciso Swift-Qwen4-35B-A3B, una variante "Heretic" sin censura (reducción de rechazos), dos fine-tunes de ciberseguridad (Cyber-Frost y rezraf Cyber v2/v3) y dos LoRA de corrección multilingüe (anti-fuga de CJK/coreano). El resultado es un modelo MoE multimodal (pipeline image-text-to-text) con capacidades de visión, razonamiento y tool calling.

La arquitectura es un transformer híbrido con atención QSA (no recurrente) y capas recurrentes Gated DeltaNet (GDN), con expertos enrutados en estilo MoE. El autor indica que las capas recurrentes GDN se mantienen congeladas frente a las ediciones de ciberseguridad para preservar la recurrencia de contexto largo y evitar bucles, y que la cuantización a 5 bits de los expertos enrutados se realiza directamente desde BF16 con `group_size=64` (affine), con cuantización lossless de PLE a 5 bits, visión en BF16, MTP en 8 bits y fusión multilingüe en 8 bits.

Es relevante ahora porque ejemplifica una tendencia creciente: checkpoints comunitarios "abliterated"/uncensored especializados en ciberseguridad (red-team, blue-team, AppSec, YARA) y optimizados para ejecución local en hardware de consumo Apple (36-48 GB de memoria unificada). El autor reporta un checkpoint de ~39,1 GiB en disco y ~24,7 GiB residentes con offload de N-gramas en SSD. Advertencia importante: el propio autor lo restringe a investigación de seguridad autorizada y no lo recomienda exponerlo sin filtros a usuarios finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención QSA (no recurrente) y capas recurrentes Gated DeltaNet (GDN); multimodal (visión) |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | A3B (aprox. 3B activos, según nombre del modelo; no verificado) |
| Longitud de contexto | 1M (mencionado en la model card: "1M-context recurrence") |
| Tipos de cuantizacion | 5-bit (expertos enrutados, `group_size=64`, affine); 5-bit lossless en PLE (`gs=32`); 8-bit en MTP, QSA/GDN/`lm_head` (`gs=64`) y `shared_expert` (`gs=128`); visión en BF16 |
| Idiomas soportados | No disponible (se mencionan correcciones para coreano/CJK y "multilingual-fix", pero no hay lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 10 shards, ~48,7 GB de payload tensorial |

## Arquitectura y entrenamiento

El modelo es un merge de múltiples checkpoints y LoRA. El tronco base es `ukisai/Swift-Qwen4-35B-A3B`, con 150 módulos recurrentes `linear_attn` (Gated DeltaNet) y 40 módulos QSA. Sobre ese tronco se fusionan: `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` (44 writers 2D en BF16, capas L18..39, con las top-6 direcciones SVD de Heretic protegidas mediante proyección FP64 `(I - Q Q^T)`); `Blackfrost-AI/Cyber-Frost-35B` (160 matrices no recurrentes, SVD de rango 32, con pesos QSA 0.35 y shared_expert 0.25); `rezraf/Qwen4-35B-A3B-Cyber` (v2/v3, 160 matrices no recurrentes, escala 0.80, con GRPO anti-bucle); y los LoRA `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` para mitigar fugas de contenido coreano/CJK.

Las innovaciones técnicas reportadas por el autor incluyen: congelación del 100% de las capas recurrentes GDN (16/16 `linear_attn.out_proj` byte-identical) frente a las ediciones de ciberseguridad, proyección ortogonal de subespacios en FP64 con residuo máximo de 1,63e-16, fusión de un solo paso en 8 bits con fidelidad de coseno de peso mínima 0,999885 y media 0,999944 sobre 176 módulos parcheados, y un "Zero-Loop Norm Envelope" con `rel_L2` combinado de 0,091% (mínimo), 0,303% (mediana) y 0,721% (máximo). Se menciona además soporte de MTP (multi-token prediction) en 8 bits y un mecanismo "dflash2" en las etiquetas. No se detallan el número de tokens de entrenamiento ni la composición del dataset. No se confirma explícitamente si hubo RLHF/DPO, aunque se cita "Dr. GRPO" en el fine-tune de rezraf v3.

## Capacidades

- Generación de texto y razonamiento conciso (traza de razonamiento más corta, con etiquetas think).
- Capacidades de visión (pipeline image-text-to-text, visión en BF16).
- Ciberseguridad ofensiva y defensiva: red-team, reversing, bug-hunting, blue-team, AppSec, reglas YARA y análisis de logs de seguridad.
- Tool calling / function calling (mencionado "Fable-5 Coding/Tool-Use" en el upstream rezraf v3).
- Razonamiento multi-paso y soporte de agentes (implícito en el uso de tool calling y GRPO anti-bucle).
- Capacidades multilingües con corrección anti-fuga de coreano/CJK.
- Modo sin censura ("abliterated"/"heretic") con reducción de rechazos.
- Contexto largo (hasta 1M tokens según la model card) mediante recurrencia GDN.
- Soporte de MTP (multi-token prediction) para decodificación acelerada.

## Casos de uso

- Investigación de seguridad ofensiva autorizada: el modelo puede asistir en análisis de vulnerabilidades, reversing y desarrollo de exploits en entornos controlados (CTF, laboratorios de red-team), gracias a su fine-tune dual de ciberseguridad y a la ausencia de rechazos.
- Detección defensiva y AppSec: generación de reglas YARA, firmas de detección y revisión de código en busca de vulnerabilidades, aprovechando el fine-tune blue-team y el GRPO anti-bucle que reduce salidas repetitivas.
- Análisis de logs de seguridad (SecOps): el modelo reporta un rendimiento de 96,1% en Rook-SecOps y 36,1% en SecLog-Bench, lo que lo hace adecuado para triaje y resumen de eventos en pipelines de SIEM.
- Asistente de desarrollo con tool calling: integración en flujos de CI/CD para revisión de código y generación de parches, con soporte de function calling y visión para capturas o diagramas.
- Ejecución local en Apple Silicon: despliegue en Mac con 36-48 GB de memoria unificada usando MLX, con offload de N-gramas en SSD para mantener ~24,7 GiB residentes, útil para investigación privada sin enviar datos a la nube.
- Procesamiento multimodal de documentos técnicos: al soportar image-text-to-text, puede extraer información de capturas de terminal, diagramas de red o informes escaneados en tareas de análisis de seguridad.
- Experimentación en investigación sobre alineación y censura: al ser un modelo "abliterated", sirve para estudiar el comportamiento de modelos sin rechazos y comparar con variantes alineadas.

## Benchmarks y rendimiento

Los únicos datos de benchmarks disponibles provienen del upstream `rezraf/Qwen4-35B-A3B-Cyber` v3, no del checkpoint fusionado final:

| Benchmark | Resultado | Modelo de referencia |
|---|---|---|
| SecBench EN (Q4) | 83,0% | rezraf Cyber v3 |
| SecBench EN (BF16) | 78,0% | rezraf Cyber v3 |
| Rook-SecOps | 96,1% | rezraf Cyber v3 |
| SecLog-Bench | 36,1% | rezraf Cyber v3 |
| Bucles (loops) | 0 | rezraf Cyber v3 |

No se han publicado resultados de benchmarks del checkpoint fusionado final en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: ~39,1 GiB en disco para el checkpoint completo; ~24,7 GiB residentes con offload de N-gramas en SSD.
- Hardware objetivo: Apple Silicon con 36-48 GB de memoria unificada (punto óptimo según el autor).
- GPU recomendadas: no disponible para CUDA; el formato es MLX, orientado a Apple Silicon (no se mencionan A100, H100 ni RTX 4090).
- ¿Cabe en GPU de consumo? En Apple Silicon de 36-48 GB sí; en GPUs NVIDIA de consumo no se indica compatibilidad (formato MLX).
- Opciones de despliegue: MLX (librería declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se menciona MTP y "dflash2" como mecanismos de aceleración, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (CreeJee merge) | 35B MoE (A3B) | 1M (según card) | Ciberseguridad + uncensored + multilingüe, MLX | Apache 2.0 | Hugging Face, formato MLX |
| ukisai/Swift-Qwen4-35B-A3B | 35B MoE (A3B) | 1M (según card) | Razonamiento conciso base | No disponible | Hugging Face |
| rezraf/Qwen4-35B-A3B-Cyber | 35B MoE (A3B) | No disponible | Ciberseguridad blue-team/AppSec | No disponible | Hugging Face |
| Blackfrost-AI/Cyber-Frost-35B | 35B MoE (A3B) | No disponible | Ciberseguridad red-team | No disponible | Hugging Face |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B MoE (A3B) | No disponible | Sin censura (Heretic) | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativos directos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin censura ("abliterated"/"heretic"): puede generar contenido dañino o ilegal; el autor lo restringe a investigación de seguridad autorizada y desaconseja exponerlo sin filtros a usuarios finales.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad general del checkpoint fusionado; los benchmarks disponibles son del upstream rezraf v3.
- Sesgos conocidos: no disponibles; los merges de múltiples fuentes pueden heredar sesgos de cada upstream.
- Limitaciones de idioma: aunque se mencionan correcciones para coreano/CJK, no hay lista oficial de idiomas soportados ni evaluación multilingüe publicada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado por un modelo sin censura puede incumplir políticas de uso en producción; se recomienda revisión legal.
- Caveat de producción: el checkpoint está en formato MLX (Apple Silicon); no hay confirmación de compatibilidad con ecosistemas CUDA (vLLM, TGI) ni de latencia/throughput medidos.
- El recuento de parámetros (35B/A3B) proviene del nombre del modelo y no está verificado; no se deben inferir tamaños de pesos ni VRAM a partir de él.
- La fusión de fine-tunes de ciberseguridad con un modelo base puede degradar capacidades generales no evaluadas (razonamiento, matemáticas, código general).

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ5e-mtp
- Base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Base (Heretic): https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Base (Cyber-Frost): https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Base (rezraf Cyber): https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Base (MLX oQ5e-mtp): https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ5e-mtp
- LoRA (langleak-fix): https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA (Multilingual-Fix): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Checkpoint previo del autor: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ5e-mtp
