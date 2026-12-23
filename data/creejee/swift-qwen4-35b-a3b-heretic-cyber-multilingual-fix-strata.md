# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Strata

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Strata es un modelo derivado por merge de múltiples fuentes, publicado por el usuario CreeJee sobre la base de la familia Swift-Qwen4-35B-A3B. Combina una arquitectura MoE (Mixture of Experts) de tipo Qwen4 con 20.480.395.008 parámetros totales en pesos, orientada a tareas de ciberseguridad (red-team, blue-team y purple-team), con capacidades multimodales de imagen-texto y un ajuste multilingüe que corrige fugas de idioma (langleak-fix).

El modelo surge de la fusión ortogonal de ocho modelos base y LoRA: la base Swift-Qwen4-35B-A3B de UkisAI, la variante sin censura Heretic de OS-Software, Cyber-Frost-35B de Blackfrost-AI, Qwen4-35B-A3B-Cyber de rezraf, el motor Strata de strata-engine, los LoRA langleak-fix de Baguvics y Multilingual-Fix de LPFchan, y Dflash2 de RadixArk. Se distribuye en formato propietario `.strata` v3 con cuantización Q4S v6 y requiere el motor Strata 0.2.35+ para su ejecución nativa, o bien la importación de los GGUF hermanos.

Su relevancia radica en ser un ejemplo de merge especializado en ciberseguridad ofensiva y defensiva con eliminación de rechazo (abliterated/uncensored), congelación de los módulos recurrentes Gated DeltaNet (Frozen-GDN) para preservar el contexto largo de 1M tokens y una corrección multilingüe que evita la fuga hacia el coreano. La licencia es Apache 2.0, aunque el autor advierte de que el modelo se distribuye "AS IS" para investigación autorizada en seguridad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) Qwen4 con Gated DeltaNet (SSM híbrido) y QSA; 150 módulos `linear_attn` recurrentes + 40 QSA |
| Parámetros totales | 20.480.395.008 (según metadatos del Hub) |
| Parámetros activos | no disponible (etiqueta A3B sugiere ~3B activos, no confirmado en la información) |
| Longitud de contexto | 1M tokens (contexto recurrente sin bucles, según la model card) |
| Tipos de cuantización | Q4S v6 (formato `.strata` v3), PLE-Q4.gguf (10,73 GiB), PLE-Q8_0.gguf (20,27 GiB), S8_K, BF16 |
| Idiomas soportados | Multilingüe con corrección anti-fuga (CJK/coreano); lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` v3 (nativo), GGUF (repo hermano de 2 shards), safetensors no confirmado |

## Arquitectura y entrenamiento

El modelo es un merge de tipo MoE construido sobre la arquitectura Qwen4, que combina módulos de atención lineal recurrente (Gated DeltaNet, 150 módulos `linear_attn`) con atención QSA (40 módulos) y expertos compartidos (`shared_expert`). La innovación clave es la congelación total de los módulos recurrentes GDN (Frozen-GDN): 16 de 16 `linear_attn.out_proj` permanecen byte-idénticos tras el merge, lo que preserva la recurrencia sin bucles y el contexto de 1M tokens. El merge se realiza mediante proyección ortogonal en FP64 de doble subespacio (`max_orth_res = 1.53e-16`), protegiendo las direcciones SVD Top-6 del componente Heretic mediante `(I - Q Q^T)`.

El entrenamiento procede de la fusión de componentes especializados: el tronco de razonamiento conciso de UkisAI Swift; la eliminación de rechazo de OS-Software Heretic (44 writers 2D BF16 en capas L18..39); el componente red-team/reversing de Blackfrost-AI Cyber-Frost-35B (160 matrices no recurrentes, SVD rango-32, pesos QSA 0.35 y shared_expert 0.25); el componente blue-team/AppSec/YARA/anti-loop de rezraf Qwen4-Cyber@v3 (r=32, alpha=32, Fable-5 + Dr. GRPO, escala 0.80); y las correcciones multilingües de Baguvics y LPFchan v3.2 (190 módulos). El modelo incluye además los paquetes `dflash2/*.pack`, MTP canónico `1207`, visión y tokenizador, con sumas de verificación SHA256SUMS (16/16 GDN congelados, 160 matrices Dual-Cyber S8_K en una pasada desde BF16, `s8_k_fwht128_176_min = 0.9999821`).

## Capacidades

- Generación de texto y razonamiento conciso con trazas de pensamiento (etiquetas think) de baja longitud.
- Capacidades multimodales de imagen-texto (`pipeline: image-text-to-text`, módulo Vision incluido).
- Ciberseguridad ofensiva (red-team): análisis de vulnerabilidades, reversing, bug-hunting.
- Ciberseguridad defensiva (blue-team): generación de reglas de detección, YARA, AppSec, SecOps.
- Modo purple-team: combinación de perspectivas ofensiva y defensiva en un mismo modelo.
- Soporte de tool calling / function calling (según el componente Fable-5 Coding/Tool-Use de rezraf).
- Razonamiento multi-paso y anti-bucles (GRPO con `0` loops reportados).
- Capacidades multilingües con corrección de fuga de idioma (anti-langleak, coreano/CJK).
- Contexto largo de 1M tokens mediante recurrencia GDN congelada.
- Modo sin censura (abliterated/uncensored) con reducción direccional de rechazo.

## Casos de uso

- Análisis de vulnerabilidades en entornos controlados: el modelo puede revisar código y configuraciones para identificar debilidades explotables, aprovechando su ajuste red-team (Blackfrost-AI) y su contexto de 1M tokens para analizar repositorios completos en una sola pasada.
- Generación de reglas YARA y detecciones blue-team: el componente rezraf Qwen4-Cyber@v3 (SecBench EN 83.0% Q4, Rook-SecOps 96.1%) permite redactar firmas de detección y reglas de AppSec directamente desde indicadores de compromiso.
- Laboratorios de CTF y red-team autorizado: el modo uncensored elimina rechazos en tareas de explotación dentro de entornos de laboratorio, con trazas de razonamiento concisas que reducen el consumo de tokens.
- Automatización de SecOps con tool calling: integración en pipelines de CI/CD para invocar herramientas de escaneo (SAST/DAST) mediante function calling y resumir hallazgos en informes estructurados.
- Análisis multimodal de capturas y diagramas de red: el módulo Vision permite interpretar capturas de pantalla de consolas, diagramas de arquitectura o registros visuales junto con texto.
- Asistencia multilingüe en documentación de seguridad: la corrección langleak-fix y Multilingual-Fix evita fugas al coreano/CJK, útil para equipos que trabajan en varios idiomas simultáneamente.
- Razonamiento de contexto largo sobre logs y trazas: con 1M tokens de ventana, el modelo puede correlacionar eventos de seguridad dispersos en grandes volúmenes de logs sin truncar.

## Benchmarks y rendimiento

Los únicos datos de benchmarks presentes en la información proporcionada son los del componente upstream rezraf Qwen4-35B-A3B-Cyber@v3, no del merge final:

| Benchmark | Resultado (rezraf v3, upstream) | Notas |
|---|---|---|
| SecBench EN | 83.0% (Q4) / 78.0% (BF16) | Componente blue-team/AppSec |
| Rook-SecOps | 96.1% | Componente blue-team |
| SecLog-Bench | 36.1% | Componente blue-team |
| Bucles (loops) | 0 | Anti-loop GRPO |

No se han publicado resultados de benchmarks del modelo final fusionado en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 172.1 GB en total (incluye múltiples tieres y formatos). Los archivos PLE-Q4.gguf (10,73 GiB) y PLE-Q8_0.gguf (20,27 GiB) son los componentes cuantizados; el peso completo en BF16 de un modelo de ~20.5B parámetros requiere aproximadamente 40 GB en BF16.
- GPU recomendadas: NVIDIA CUDA 12/13 (A100, H100 para BF16 completo; RTX 4090 para cuantización Q4), AMD HIP (RDNA2/3/3.5/4, Strix Halo, Radeon 890M), Intel Arc SYCL y Apple Silicon Metal.
- Cabe en GPU de consumo: sí, en cuantización Q4S v6 o PLE-Q4 (10,73 GiB) cabe en GPUs de 16-24 GB como RTX 4090 o RTX 4080; el PLE-Q8_0 (20,27 GiB) requiere 24 GB o más.
- Opciones de despliegue: motor Strata 0.2.35+ nativo (vía `qwen4_strata_to_gguf.py` + `iq_pack.py --compat-bf16` + `qwen4_strata_pack_fix.py --q4s --strata`), o importación directa de GGUF de 2 shards en Strata 0.2.35+ desde el repo hermano. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Strata (este) | 20.480.395.008 | 1M | Ciberseguridad + uncensored + multimodal | Apache 2.0 | HF (formato `.strata` + GGUF hermano) |
| ukisai/Swift-Qwen4-35B-A3B | no disponible | 1M (heredado) | Base de razonamiento conciso | no disponible | HF |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | no disponible | no disponible | Eliminación de rechazo | no disponible | HF |
| Blackfrost-AI/Cyber-Frost-35B | no disponible | no disponible | Red-team / reversing | no disponible | HF |
| rezraf/Qwen4-35B-A3B-Cyber | no disponible | no disponible | Blue-team / AppSec / YARA | no disponible | HF |

Los modelos comparables son los propios componentes base del merge; no se dispone de datos de benchmarks ni de parámetros exactos de los mismos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo es uncensored/abliterated, por lo que puede producir contenido sensible o peligroso sin filtros; el autor lo restringe a investigación autorizada en seguridad.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación del merge final; los modelos de razonamiento conciso con trazas cortas pueden omitir matices.
- Limitaciones de contexto o idioma: aunque el contexto es de 1M tokens, la recurrencia GDN congelada puede degradar la recuperación en ventanas muy largas; la lista completa de idiomas no está disponible y la corrección anti-fuga se centra en coreano/CJK.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor advierte de que el modelo se distribuye "AS IS" y el usuario asume toda la responsabilidad por las salidas; el uso para ciberseguridad ofensiva debe ser autorizado.
- Caveats para producción: el formato `.strata` v3 requiere el motor Strata 0.2.35+ y un proceso de preparación local (`q4s-v6`) no trivial; el repo de 172.1 GB incluye múltiples tieres y formatos, lo que complica el despliegue; la ejecución nativa en el motor principal retiró el ejecutable `strata-q4-lite` independiente.
- El pipeline declarado es `image-text-to-text`, pero no se detallan métricas de calidad multimodal.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Strata
- Repo GGUF hermano: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
- Base UkisAI Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Heretic uncensored: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Cyber-Frost-35B: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- rezraf Qwen4-Cyber: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Strata engine: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Baguvics langleak-fix LoRA: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LPFchan Multilingual-Fix LoRA: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- RadixArk Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
