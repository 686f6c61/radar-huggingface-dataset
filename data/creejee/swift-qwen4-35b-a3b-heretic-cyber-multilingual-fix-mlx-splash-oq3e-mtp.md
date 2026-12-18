# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ3e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ3e-mtp es un modelo derivado de la familia Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos) publicado por el usuario CreeJee en Hugging Face. Se trata de un merge ortogonal de siete modelos base que combina una reducción direccional de rechazos ("Heretic"), dos fine-tunes de ciberseguridad ofensiva y defensiva (Cyber-Frost-35B y Qwen4-35B-A3B-Cyber) y correcciones multilingües anti-fuga de caracteres CJK, todo ello sobre el tronco Swift de UkisAI.

El resultado es un modelo cuantizado en 3 bits para expertos (`oQ3e-mtp`) en formato MLX, pensado para ejecutarse en Apple Silicon mediante los motores oMLX/Splash con decodificación especulativa DFlash2 y descarga de la tabla PLE a SSD. El repositorio ocupa 31,3 GB y requiere aproximadamente 17,1 GiB de memoria residente con `qwen4_ple_ssd_offload: true`, lo que lo hace viable en Macs de 16 a 24 GB.

Su relevancia radica en que empaqueta en un único artefacto capacidades que normalmente exigen varios modelos: razonamiento conciso con trazas think, generación de reglas YARA y análisis de vulnerabilidades, supresión de rechazos para investigación autorizada y soporte multilingüe con corrección de fugas de idioma. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE híbrida con módulos `linear_attn` recurrentes (Gated DeltaNet congelado) y QSA; 150 módulos `linear_attn` + 40 QSA |
| Parametros totales | 35B (según nomenclatura del modelo; recuento no verificado) |
| Parametros activos | 3B (según nomenclatura A3B; no verificado) |
| Longitud de contexto | 1M tokens (recurrencia zero-loop del tronco Frozen-GDN) |
| Tipos de cuantizacion | 3-bit para expertos (`oQ3e-mtp`), `lm_head` en 8-bit/S8_K, KV cache en int8 |
| Idiomas soportados | Multilingüe con corrección específica de fuga CJK/coreano; lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (7 shards, 31.283.548.794 B de payload tensorial, 3.260 claves) |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura MoE híbrida de Qwen4 con 150 módulos de atención lineal recurrente (`linear_attn`, Gated DeltaNet) y 40 módulos QSA. El merge se construyó en una pasada única en FP32/BF16 sobre el tronco Swift de UkisAI, congelando al 100 % los módulos `linear_attn` frente a las ediciones de ciberseguridad para preservar la recurrencia de contexto de 1M tokens y las trazas de razonamiento concisas. Los 44 escritores 2D en BF16 de las capas L18..39 (28 no recurrentes y 16 `linear_attn.out_proj`) provienen del modelo Heretic y protegen las seis direcciones SVD principales mediante proyección FP64 `(I - Q Q^T)`.

Sobre esa base se superponen 160 matrices no recurrentes (QSA y `shared_expert`) procedentes de Cyber-Frost-35B con rango SVD 32 tras sustracción Arm-1 (ratio mediano 0,28852; mediana `s[31]/s[32] = 2,5972x`) y de rezraf Qwen4-35B-A3B-Cyber v2 con escala 0,80 como ancla GRPO anti-bucle. La corrección multilingüe aplica 190 atenciones a escala 1,0, `lm_head` en 8-bit/S8_K a 0,80 y una proyección FP64 `u_lang` sobre 50 escritores no recurrentes. Los módulos Dual-Cyber presentan un `rel_L2` ortogonal combinado de mínimo 0,091 %, mediana 0,303 % y máximo 0,721 %, con coseno delta medio de 0,007137 entre Cyber-Frost y rezraf v2 (más del 99,2 % de subespacios ortogonales). La proyección residual máxima sobre `u_lang` y los ejes Heretic es de 1,63e-16.

Se verificó estáticamente que 176 módulos (528 arrays) fueron parcheados y que los 2.159 arrays restantes más `lm_head` permanecen idénticos byte a byte (SHA-256 en los 7 shards).

## Capacidades

- Generación de texto y razonamiento conciso con modo thinking y trazas think acotadas.
- Capacidades de visión (pipeline `image-text-to-text`).
- Ciberseguridad ofensiva: red-team, reversing, bug-hunting y análisis de vulnerabilidades.
- Ciberseguridad defensiva: blue-team, AppSec y generación de reglas YARA.
- Modo purple-team con supresión direccional de rechazos ("abliterated") para investigación autorizada.
- Soporte multilingüe con corrección anti-fuga de caracteres CJK y coreano.
- Decodificación especulativa mediante DFlash2 (modelo draft `RadixArk/Qwen4-35B-A3B-Dflash2`).
- Contexto largo de hasta 1M tokens gracias a la recurrencia Gated DeltaNet congelada.
- Compatibilidad con agentes y razonamiento multi-paso (modo Agent con parámetros de muestreo específicos).
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.

## Casos de uso

- Análisis de vulnerabilidades en entornos autorizados: el modelo puede revisar fragmentos de código y binarios para señalar debilidades explotables, apoyándose en el fine-tune Cyber-Frost y en su contexto de 1M tokens para manejar repositorios completos en una sola pasada.
- Generación de reglas YARA y firmas de detección: el componente rezraf Qwen4-35B-A3B-Cyber aporta entrenamiento GRPO específico para reglas defensivas, útil en pipelines de detección de malware.
- Ejercicios de red-team y CTF: la reducción direccional de rechazos permite explorar técnicas ofensivas en laboratorios controlados sin que el modelo bloquee consultas legítimas de seguridad.
- Auditoría AppSec en CI/CD: integrado en un servidor Splash local, puede analizar pull requests y emitir informes de riesgo con trazas de razonamiento concisas que facilitan la revisión humana.
- Documentación técnica multilingüe: la corrección anti-fuga CJK y coreano evita mezclas de alfabetos en respuestas en español, inglés o coreano, algo crítico en documentación de producto.
- Investigación en interpretabilidad y merges: el modelo es un caso de estudio reproducible de merge ortogonal con protección de subespacios FP64, útil para quienes diseñan técnicas de composición de fine-tunes.
- Asistente local en Mac de 16–24 GB: con `qwen4_ple_ssd_offload: true` y KV cache int8, puede ejecutarse como asistente de seguridad en un portátil Apple Silicon sin GPU dedicada.
- Análisis de imágenes técnicas: el pipeline image-text-to-text permite describir capturas de paneles de seguridad, diagramas de red o interfaces de herramientas de pentesting.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 17,1 GiB residentes con `qwen4_ple_ssd_offload: true`; el repositorio completo ocupa 31,3 GB en disco.
- Hardware objetivo: Apple Silicon con 16–24 GB de memoria unificada (recomendado por el autor); también viable en Macs de 32 GB.
- No está pensado para GPU NVIDIA; el formato es MLX y requiere los motores oMLX o Splash.
- Despliegue: `splash serve CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ3e-mtp --kv-format int8`, con `trust_remote_code: true` y decodificación especulativa DFlash2 (`RadixArk/Qwen4-35B-A3B-Dflash2`).
- Parámetros de muestreo recomendados: modo thinking/agent con `temperature=0.75`, `top_p=0.90`, `top_k=20`, `repetition_penalty=1.05`, `presence_penalty=0.7`; modo no-thinking con `temperature=0.70`, `top_p=0.80`, `top_k=20`, `repetition_penalty=1.05`, `presence_penalty=1.5`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ3e-mtp | 35B totales / 3B activos | 1M | 3-bit expertos, MLX | Apache 2.0 | Hugging Face, 257 descargas |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35B / 3B | 1M | FP32/BF16 | no disponible | Hugging Face |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B / 3B | 1M | no disponible | no disponible | Hugging Face |
| Blackfrost-AI/Cyber-Frost-35B | 35B / 3B | no disponible | no disponible | no disponible | Hugging Face |
| rezraf/Qwen4-35B-A3B-Cyber | 35B / 3B | no disponible | no disponible | no disponible | Hugging Face |
| mlx-community/Swift-Qwen4-35B-A3B-oQ3e-mtp | 35B / 3B | 1M | 3-bit expertos, MLX | no disponible | Hugging Face |

La ventaja diferencial frente a los modelos base es la combinación en un único artefacto de supresión de rechazos, doble fine-tune de ciberseguridad y corrección multilingüe, con pesos verificados byte a byte en los módulos no parcheados.

## Limitaciones y advertencias

- Modelo "uncensored" y "abliterated": la reducción direccional de rechazos puede aumentar la probabilidad de respuestas dañinas o inexactas en dominios sensibles; el autor exige uso exclusivamente en investigación autorizada de seguridad.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados que permitan estimar la degradación introducida por el merge.
- La cuantización a 3 bits en expertos puede degradar tareas de razonamiento fino y generación de código; no se han publicado evaluaciones comparativas.
- El contexto de 1M tokens depende de la recurrencia Gated DeltaNet congelada; no se documenta el comportamiento real en ventanas extremas.
- La licencia Apache 2.0 permite uso comercial, pero el propio autor declara que el modelo se distribuye "AS IS" y que el usuario asume toda la responsabilidad sobre las salidas.
- Solo es ejecutable en Apple Silicon con oMLX/Splash; no hay pesos GGUF ni safetensors estándar para vLLM, llama.cpp u Ollama.
- El recuento de parámetros no está verificado y no debe inferirse VRAM a partir de la nomenclatura 35B-A3B.
- Los parámetros de muestreo recomendados son específicos de este build; usar otros valores puede romper el equilibrio del merge.
- Las etiquetas de idioma no están listadas oficialmente; el soporte multilingüe se basa en las correcciones aplicadas, no en una evaluación publicada.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ3e-mtp
- Base ukisai: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Cyber-Frost: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- rezraf Cyber: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- langleak-fix LoRA: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Multilingual-Fix LoRA: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- MLX oQ3e-mtp base: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ3e-mtp
- Variante 4-bit: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit
- Modelo draft DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
