# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ6e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ6e-mtp es un checkpoint derivado de la familia Qwen4-35B-A3B, publicado por el usuario CreeJee en Hugging Face. Se trata de un merge ortogonal de siete modelos base (entre ellos ukisai/Swift-Qwen4-35B-A3B, OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic, Blackfrost-AI/Cyber-Frost-35B, rezraf/Qwen4-35B-A3B-Cyber y dos LoRA de correccion multilingue) empaquetado en formato MLX de 6 bits para expertos enrutados (oQ6e-mtp) y orientado a Apple Silicon.

El modelo combina una reduccion de rechazos ("Heretic"), especializacion dual en ciberseguridad ofensiva y defensiva (red-team, blue-team, AppSec, YARA), correccion de fugas multilingues (especialmente coreano) y una arquitectura hibrida con capas recurrentes Gated DeltaNet congeladas (150 modulos linear_attn) mas 40 modulos QSA, lo que le permite mantener contexto largo de hasta 1M tokens sin bucles. La propuesta es un modelo local sin censura para investigacion autorizada en seguridad.

Su relevancia actual radica en que demuestra tecnicas de merge ortogonal con proteccion de subespacios en FP64 y cuantizacion selectiva, publicando verificaciones estaticas de shards y evaluaciones en vivo sobre Apple Silicon. El repo ocupa 48,7 GB y esta bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 150 modulos recurrentes Gated DeltaNet (linear_attn) + 40 modulos QSA + MoE con shared_expert; base qwen4_moe |
| Parametros totales | 35B nominales segun nombre del modelo (no verificado); payload de tensores 48.716.665.466 bytes |
| Parametros activos | A3B nominales (3B activos segun nombre del modelo, no verificado) |
| Longitud de contexto | Hasta 1M tokens (recurrencia Gated DeltaNet; segun model card) |
| Tipos de cuantizacion | oQ6e-mtp: 6 bits en expertos enrutados, 8 bits en trunk y lm_head, PLE con SSD Offload; prototipo 4-bit mencionado para validacion |
| Idiomas soportados | Multilingue con correccion anti-fuga en CJK/coreano; lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (10 shards, 3.260 claves) |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura hibrida Qwen4 MoE que alterna capas recurrentes Gated DeltaNet (150 modulos linear_attn) con capas de atencion QSA (40 modulos) y expertos compartidos (shared_expert). El merge ortogonal congela por completo las 150 capas recurrentes frente a las ediciones de ciberseguridad (solo 16 out_proj reciben ajuste Heretic) para preservar la recurrencia sin bucles en contexto de 1M tokens. Los 160 modulos no recurrentes (QSA y shared_expert) reciben las contribuciones de Cyber-Frost (escala 0.35 en QSA, 0.25 en shared_expert) y de rezraf Cyber v2 (escala 0.80 como ancla principal GRPO anti-bucle), con SVD de rango 32 tras sustraccion Arm-1.

La parte de reduccion de rechazos proviene de 44 escritores 2D en BF16 (capas L18..39) con las top-6 direcciones SVD Heretic protegidas mediante proyeccion FP64. La correccion multilingue aplica 190 modulos de atencion (peso 1.0), lm_head de 8 bits (0.80) y una proyeccion u_lang en FP64 sobre 50 escritores no recurrentes. Segun la model card, el merge mantiene una ortogonalidad superior al 99,2% entre Cyber-Frost y rezraf v2 (coseno medio de delta 0,007137), un residual maximo de proyeccion de 1,63e-16 y una fidelidad coseno de pesos de 0,999944 de media tras el parcheo de 176 modulos en 8 bits. No se detallan volumenes de tokens de entrenamiento ni composicion del dataset original.

## Capacidades

- Generacion de texto y razonamiento conciso (trazas think mas cortas segun la model card).
- Razonamiento de multiples pasos y soporte de agentes, con enfasis en anti-bucle (GRPO anti-loop).
- Tool calling y function calling (validado en la evaluacion en vivo descrita).
- Capacidades de vision (pipeline image-text-to-text y tag vision).
- Ciberseguridad ofensiva: red-team, reversing, explotacion ROP, bug-hunting.
- Ciberseguridad defensiva: blue-team, AppSec, generacion de reglas YARA, forense.
- Multilingue con proteccion anti-fuga en coreano/CJK (Han content leak 0 en las pruebas).
- Modo sin censura (abliterated/Heretic) para investigacion no alineada.
- Contexto largo de hasta 1M tokens gracias a las capas Gated DeltaNet congeladas.
- Decodificacion especulativa mediante MTP (multi-token prediction) y compatibilidad con Dflash2.

## Casos de uso

- Investigacion autorizada en seguridad ofensiva: el modelo puede analizar binarios, proponer cadenas ROP y asistir en laboratorios CTF o red-team, ya que el merge incorpora Cyber-Frost y rezraf Cyber v2 con reduccion de rechazos.
- Generacion de reglas YARA y deteccion blue-team: la evaluacion en vivo incluye pruebas de forense YARA con tres semillas, lo que lo hace adecuado para pipelines de deteccion y respuesta.
- Auditoria de codigo AppSec: soporta tool calling y razonamiento multi-paso, por lo que puede integrarse en revisiones de seguridad de codigo dentro de CI/CD con supervision humana.
- Asistente local en Apple Silicon: el empaquetado MLX oQ6e-mtp con PLE SSD Offload permite ejecutarlo en Macs con memoria unificada, con unos 28,7 GiB residentes segun la model card.
- Analisis de documentos largos: el contexto de hasta 1M tokens con recurrencia Gated DeltaNet congelada permite procesar repositorios, logs o informes extensos sin truncar.
- Investigacion multilingue: la correccion anti-fuga en coreano/CJK lo hace util para tareas en esos idiomas donde los modelos base filtran contenido Han.
- Evaluacion de robustez y alineacion: sirve como caso de estudio para comparar tecnicas de abliteration, merge ortogonal y cuantizacion selectiva en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo incluye una evaluacion en vivo sobre Apple Silicon (Splash 1.7.6 + RadixArk/Qwen4-35B-A3B-Dflash2) con casos de regresion, tool calling, explotacion ROP red-team, forense YARA blue-team, auditoria AppSec y critica sin censura, con `--kv-format int8`, temperatura 0,7, top_p 0,9, top_k 20, repetition_penalty 1,05 y presence_penalty 0,5. La tabla de resultados aparece truncada en la informacion proporcionada (solo se ve el encabezado con columnas Finish Reason, Tokens, Speed, Han Leak, Max 8-gram y Refusal), por lo que no se pueden citar cifras concretas.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 28,7 GiB residentes con PLE SSD Offload segun la model card; en disco el repo ocupa 48,7 GB.
- GPU recomendadas: orientado a Apple Silicon (MLX); no se especifican GPUs NVIDIA en la informacion disponible.
- Cabe en consumer GPU: no disponible para NVIDIA; en Apple Silicon requiere equipos con memoria unificada alta (Mac Studio o MacBook Pro de gama alta).
- Opciones de despliegue: MLX (libreria declarada), Splash 1.7.6, decodificacion especulativa con Dflash2 y MTP; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles (la tabla de evaluacion en vivo esta truncada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ6e-mtp | 35B nominales (A3B MoE) | 1M tokens | Merge Heretic + ciberseguridad dual + multilingue, MLX 6-bit | Apache 2.0 | Hugging Face, 285 descargas |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B nominales (A3B MoE) | no disponible | Reduccion de rechazos (Heretic) | no disponible | Hugging Face (base del merge) |
| Blackfrost-AI/Cyber-Frost-35B | 35B nominales (A3B MoE) | no disponible | Ciberseguridad red-team/reversing | no disponible | Hugging Face (base del merge) |
| rezraf/Qwen4-35B-A3B-Cyber | 35B nominales (A3B MoE) | no disponible | Ciberseguridad blue-team/AppSec/YARA | no disponible | Hugging Face (base del merge) |

Los tres modelos base comparten la misma arquitectura Qwen4-35B-A3B MoE, por lo que la diferencia principal del checkpoint de CreeJee es la combinacion ortogonal de todos ellos con correccion multilingue y empaquetado MLX de 6 bits.

## Limitaciones y advertencias

- Modelo sin censura (abliterated/Heretic): la propia model card advierte de no exponerlo sin filtros a usuarios finales no confiables.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; el enfasis en ciberseguridad ofensiva aumenta el riesgo de contenido peligroso o incorrecto en dominios sensibles.
- Restricciones de uso: la model card limita el uso a investigacion autorizada en seguridad, analisis de vulnerabilidades, blue-team, CTF y laboratorios red-team; no debe usarse para actividades ilegales.
- Licencia Apache 2.0: permite uso comercial segun la licencia, pero las condiciones de los modelos base no estan detalladas en la informacion disponible.
- Idiomas: la lista completa de idiomas soportados no esta disponible; la correccion se centra en coreano/CJK.
- Hardware: empaquetado exclusivamente para MLX (Apple Silicon); no hay pesos GGUF ni soporte documentado para CUDA.
- Datos de rendimiento incompletos: la tabla de evaluacion en vivo esta truncada y no hay benchmarks estandar publicados.
- Procedencia del merge: al combinar siete modelos base con pesos y tecnicas propietarias de terceros, la reproducibilidad completa no esta garantizada.
- Parametros: el recuento de parametros no esta verificado; el tamano de pesos y la VRAM no deben inferirse del nombre del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Modelo base ukisai/Swift-Qwen4-35B-A3B: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Modelo base Blackfrost-AI/Cyber-Frost-35B: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Modelo base rezraf/Qwen4-35B-A3B-Cyber: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Modelo base mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp
- LoRA Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Checkpoint previo CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Modelo de decodificacion especulativa RadixArk/Qwen4-35B-A3B-Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Evaluacion en vivo (ruta relativa en el repo): verification/mlx_heretic_cyber_live_eval.json
