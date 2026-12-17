# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF es un paquete de cuantizaciones GGUF publicado por el usuario CreeJee que fusiona (merge) nueve modelos derivados de la familia Qwen4-35B-A3B, un modelo de arquitectura MoE con atención híbrida (Gated DeltaNet lineal más QSA) y capacidades de visión. El resultado combina tres líneas de trabajo: reducción de rechazos mediante técnicas de abliteration ("Heretic"), especialización en ciberseguridad ofensiva y defensiva (red-team, blue-team, YARA, AppSec) y correcciones multilingües orientadas a evitar fugas de caracteres CJK y coreano.

El repositorio distribuye nueve niveles de cuantización pre-fusionados (desde IQ2_S de 2,75 bpw hasta UD-Q8_K_XL), un proyector multimodal `mmproj-BF16.gguf` y una LoRA independiente de rango 96 de 227,3 MiB. Está pensado para ejecutarse en llama.cpp, LM Studio y Ollama, y su relevancia radica en ofrecer un modelo de ~35B totales con solo ~3B activos por token, ventana de contexto declarada de 1M tokens y un pipeline de cuantización dinámica que permite desplegarlo en GPUs de consumo con 16-24 GB de VRAM.

La licencia es Apache 2.0 y el uso previsto, según el autor, es exclusivamente para ingeniería de seguridad autorizada, análisis de vulnerabilidades y laboratorios controlados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con módulos recurrentes Gated DeltaNet (`linear_attn`) y QSA (atención cuadrática dispersa) |
| Parametros totales | ~35B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | ~3B (A3B, según el nombre del modelo) |
| Longitud de contexto | 1M tokens (declarado en la model card) |
| Tipos de cuantizacion | IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S, UD-IQ4_XS, UD-Q4_K_XL, UD-Q5_K_XL, UD-Q6_K_XL, UD-Q8_K_XL; PLE en IQ4_NL |
| Idiomas soportados | No disponible (menciona correcciones para coreano y CJK, sin lista completa) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (shards de 2 partes por tier) + LoRA independiente + mmproj BF16 |

Tamaños de bundle por tier (según la model card): GSQ-RCO-IQ2_S 23,91 GiB, GSQ-RCO-Q2_K_XL 24,85 GiB, GSQ-RCO-IQ3_XXS 25,81 GiB, GSQ-RCO-IQ3_S 26,75 GiB, UD-IQ4_XS 30,21 GiB (el resto de tiers no aparece completo en la información proporcionada). Tamaño total del repositorio: 255,9 GB.

## Arquitectura y entrenamiento

El modelo base es un MoE híbrido de la familia Qwen4 con 150 módulos `linear_attn` (Gated DeltaNet) recurrentes y 40 módulos QSA. Según la model card, los 150 módulos `linear_attn` permanecen congelados al 100 % frente a las ediciones de ciberseguridad, lo que preserva la recurrencia de contexto largo sin bucles. El merge ortogonal combina:

- Reducción de rechazos de `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` sobre 44 escritores 2D BF16 (L18..39), protegiendo las 6 direcciones SVD principales de Heretic mediante proyección FP64 `(I - Q Q^T)`.
- Ajuste red-team/reversing de `Blackfrost-AI/Cyber-Frost-35B` sobre 160 matrices no recurrentes (QSA + `shared_expert`), con escala 0,35 en QSA y 0,25 en `shared_expert`.
- Ajuste blue-team/AppSec/YARA con GRPO anti-bucle de `rezraf/Qwen4-35B-A3B-Cyber` v2, con escala 0,80 como ancla principal.
- Correcciones multilingües de `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` v3.2 sobre 190 módulos de atención y `lm_head`, más una proyección `u_lang` en FP64 sobre 50 escritores no recurrentes.

La model card reporta métricas de ortogonalidad: `rel_L2` combinado mínimo 0,091 %, mediana 0,303 % y máximo 0,721 %; coseno delta medio de 0,007137 entre Cyber-Frost y rezraf v2 (más del 99,2 % de subespacios ortogonales); y residuo máximo de proyección de 1,63e-16 en FP64. No se detallan el número de tokens de entrenamiento ni la composición del dataset de los modelos base.

## Capacidades

- Generación de texto y razonamiento con trazas concisas (etiquetas think).
- Capacidades multimodales de imagen a texto mediante el proyector `mmproj-BF16.gguf`.
- Especialización en ciberseguridad: red-team, blue-team, purple-team, AppSec, reglas YARA y análisis de vulnerabilidades.
- Reducción de rechazos ("uncensored"/"abliterated") para consultas técnicas sensibles en contextos autorizados.
- Corrección de fugas de caracteres CJK y coreano en la generación.
- Contexto largo de hasta 1M tokens gracias a los módulos Gated DeltaNet congelados.
- Soporte de cuantización dinámica Unsloth y GSQ-RCO para despliegue en llama.cpp, LM Studio y Ollama.
- Soporte de LoRA independiente (`--lora`) de rango 96 para ajuste adicional.
- Tool calling y razonamiento multi-paso: no disponible explícitamente en la información proporcionada.

## Casos de uso

- Análisis de vulnerabilidades en laboratorio: el modelo puede revisar fragmentos de código y proponer hipótesis de explotación en entornos controlados, aprovechando su ajuste específico en reversing y bug-hunting.
- Generación de reglas YARA y detección blue-team: útil para redactar firmas de detección a partir de indicadores y muestras descritas por el analista, gracias al ajuste GRPO anti-bucle de rezraf v2.
- Ejercicios de red-team y CTF: la reducción de rechazos permite explorar técnicas ofensivas sin fricción en entornos formativos autorizados.
- Auditoría de código AppSec: con contexto de 1M tokens puede procesar repositorios completos o ficheros extensos para localizar patrones inseguros.
- Asistencia multilingüe en documentación técnica: las correcciones CJK/coreano evitan fugas de caracteres en respuestas en coreano o japonés, útil para equipos internacionales.
- Despliegue local en estaciones de trabajo con GPU de consumo: los tiers IQ3_XXS (25,81 GiB) e IQ4_XS (30,21 GiB) permiten ejecutar el modelo en GPUs de 24-32 GB con llama.cpp u Ollama.
- Investigación sobre merges ortogonales y abliteration: el repositorio documenta métricas de ortogonalidad y protección de subespacios, útil como referencia para experimentos de fusión de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre ~24 GiB (tier IQ2_S, 23,91 GiB de bundle) y ~30 GiB (tier UD-IQ4_XS, 30,21 GiB); los tiers superiores (Q5, Q6, Q8) requieren más VRAM, aunque sus tamaños no aparecen en la información proporcionada.
- GPU recomendadas: A100 40/80 GB, H100, RTX 6000 Ada o GPUs de 32 GB para tiers medios; RTX 4090 (24 GB) puede ejecutar IQ2_S, Q2_K_XL, IQ3_XXS e IQ3_S con offload parcial o total según el margen.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con los tiers bajos (IQ2_S a IQ3_S) y en GPUs de 32 GB con UD-IQ4_XS.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama; el formato GGUF y la LoRA independiente son compatibles con `--lora` en llama.cpp.
- Latencia y throughput: no disponibles. Al ser MoE con ~3B activos, se espera un throughput alto relativo a los 35B totales, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix (este) | ~35B totales / ~3B activos | 1M | Ciberseguridad + uncensored + multilingüe | Apache 2.0 | GGUF, 9 tiers |
| ukisai/Swift-Qwen4-35B-A3B | ~35B / ~3B | 1M | Base concisa con Gated DeltaNet | No disponible | Pesos BF16 y GGUF |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | ~35B / ~3B | 1M | Abliteration / reducción de rechazos | No disponible | Pesos |
| Blackfrost-AI/Cyber-Frost-35B | ~35B / ~3B | No disponible | Red-team / reversing | No disponible | Pesos |
| rezraf/Qwen4-35B-A3B-Cyber | ~35B / ~3B | No disponible | Blue-team / AppSec / YARA | No disponible | Pesos |

La comparativa se limita a los modelos base declarados; no se dispone de datos de benchmarks para establecer diferencias de rendimiento.

## Limitaciones y advertencias

- Modelo "uncensored"/"abliterated": la reducción de rechazos puede producir respuestas inapropiadas o peligrosas fuera de contextos autorizados; el autor declara uso exclusivo para seguridad autorizada.
- Riesgo de alucinación en contenido técnico de ciberseguridad: las respuestas sobre exploits, reglas YARA o vulnerabilidades deben verificarse manualmente.
- La model card no documenta sesgos conocidos ni evaluación de seguridad independiente.
- Idiomas soportados no disponibles; las correcciones CJK/coreano son específicas y no garantizan cobertura multilingüe general.
- El recuento de parámetros (~35B/3B) procede del nombre del modelo y está sin verificar; no debe inferirse VRAM exacta a partir de él.
- El repositorio ocupa 255,9 GB; la descarga completa de los 9 tiers es costosa en almacenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el uso responsable de las capacidades ofensivas recae en el usuario.
- Contexto de 1M tokens declarado por el autor; no hay verificación independiente de la degradación a longitudes extremas.
- El pipeline declarado es `image-text-to-text`, pero no se detallan benchmarks de visión.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
- Base ukisai/Swift-Qwen4-35B-A3B: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Base OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Base Blackfrost-AI/Cyber-Frost-35B: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Base rezraf/Qwen4-35B-A3B-Cyber: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Base Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Base LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Base ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
