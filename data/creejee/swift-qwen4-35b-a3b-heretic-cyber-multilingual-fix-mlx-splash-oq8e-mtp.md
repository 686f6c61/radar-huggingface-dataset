# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ8e-mtp

## Resumen

Swift-Qwen4-35B-A3B Heretic + Dual-Cyber Multilingual-Fix MLX Splash es un checkpoint derivado por merge de múltiples modelos de la familia Qwen4-35B-A3B, publicado por el usuario CreeJee en Hugging Face. Combina una trunk de razonamiento conciso (Swift) con reducción direccional de rechazos (Heretic), dos fine-tunes de ciberseguridad (uno orientado a red-team/reversing y otro a blue-team/AppSec/YARA) y correcciones multilingües anti-fuga para coreano y CJK. El resultado es un modelo MoE de 35B parámetros totales con 3B activos, empaquetado en formato MLX de 8 bits con decodificación especulativa MTP (multi-token prediction) y soporte de visión.

El checkpoint está diseñado específicamente para Apple Silicon, con un peso en disco de aproximadamente 57,8 GiB y unos 36,3 GiB residentes gracias a offload de PLE a SSD. Su arquitectura híbrida combina capas de atención lineal recurrente Gated DeltaNet (congeladas durante las ediciones de ciberseguridad) con módulos QSA y shared-expert no recurrentes. La relevancia actual radica en que ofrece una alternativa local, sin censura y orientada a investigación en seguridad, con contexto de hasta 1M tokens y corrección de fugas multilingües, todo ello bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE híbrido (Gated DeltaNet recurrente + QSA + shared-expert) |
| Parametros totales | 35B (según nomenclatura; recuento no verificado) |
| Parametros activos | 3B (según nomenclatura; recuento no verificado) |
| Longitud de contexto | Hasta 1M tokens (según la model card) |
| Tipos de cuantizacion | 8-bit MLX (oQ8e-mtp); prototipo 4-bit mencionado |
| Idiomas soportados | Multilingüe con corrección específica para coreano/CJK; lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (13 shards, ~62,1 GB de payload tensorial) |

## Arquitectura y entrenamiento

El modelo es un merge ortogonal en precisión FP64 de siete checkpoints base: la trunk Swift-Qwen4-35B-A3B (razonamiento conciso), el fine-tune Heretic (eliminación de rechazos mediante 44 writers 2D en BF16), Cyber-Frost-35B (red-team/reversing, proyección SVD rango 32 sobre 160 matrices no recurrentes), rezraf Cyber v3 (blue-team/AppSec con GRPO anti-bucle, escala 0,80), y dos LoRA de corrección multilingüe (Baguvics langleak-fix y LPFchan v3.2) más el checkpoint MLX oQ8e-mtp de la comunidad. Las 150 capas de atención lineal recurrente Gated DeltaNet permanecen congeladas al 100% frente a las ediciones de ciberseguridad (16 de ellas con out_proj modificado por Heretic+Baguvics), preservando la recurrencia de contexto largo sin bucles.

La fusión emplea proyección ortogonal de doble subespacio en FP64 con residuo máximo de 1,63e-16, y una envolvente de norma rel_L2 combinada entre 0,091% y 0,721% sobre los 160 módulos Dual-Cyber, dentro del rango anti-bucle de rezraf v3 (<0,341%). La cuantización 8-bit MLX sobre 176 módulos parcheados mantiene un coseno de pesos mínimo de 0,999885 y medio de 0,999944. No se dispone de datos sobre el número de tokens de entrenamiento ni la composición del dataset de los modelos base.

## Capacidades

- Generación de texto y razonamiento conciso con trazas de pensamiento acortadas (etiquetas think).
- Razonamiento multi-paso y modo agente con contexto de hasta 1M tokens.
- Capacidades de visión (pipeline image-text-to-text).
- Conocimiento de ciberseguridad dual: red-team (reversing, bug-hunting) y blue-team (AppSec, reglas YARA, SecOps).
- Reducción direccional de rechazos (uncensored/abliterated) para investigación local.
- Soporte multilingüe con corrección anti-fuga para coreano y CJK.
- Decodificación especulativa MTP (multi-token prediction) y compatibilidad con Dflash2.
- Tool calling y function calling: no confirmado explícitamente en la información disponible, aunque el modelo base rezraf v3 menciona tool-use.

## Casos de uso

- Investigación autorizada en seguridad ofensiva: análisis de vulnerabilidades, reversing y desarrollo de exploits en laboratorios aislados, aprovechando el fine-tune Cyber-Frost y la ausencia de rechazos.
- Detección defensiva y AppSec: generación de reglas YARA, análisis de logs y triaje de alertas SecOps gracias al anclaje GRPO anti-bucle de rezraf v3.
- Evaluación de modelos sin censura en entornos controlados: estudio de sesgos y comportamientos de modelos abliterated para investigación académica.
- Procesamiento de documentos largos en coreano o CJK: resumen y extracción sobre contextos extensos con la corrección anti-fuga langleak.
- Asistentes de código locales en Apple Silicon: generación y revisión de código con decodificación especulativa MTP para reducir latencia.
- Análisis multimodal de capturas o diagramas de infraestructura: descripción y extracción de información de imágenes gracias al pipeline image-text-to-text.
- Despliegue en estaciones de trabajo Mac con memoria unificada: inferencia local de un MoE de 35B en 8 bits con offload PLE a SSD.

## Benchmarks y rendimiento

Los únicos datos numéricos publicados corresponden a los modelos base, no al checkpoint fusionado:

| Modelo / Metrica | Resultado |
|---|---|
| rezraf Cyber v3 — SecBench EN (Q4) | 83,0% |
| rezraf Cyber v3 — SecBench EN (BF16) | 78,0% |
| rezraf Cyber v3 — Rook-SecOps | 96,1% |
| rezraf Cyber v3 — SecLog-Bench | 36,1% |
| Fidelidad de cuantización 8-bit MLX (coseno de pesos) | min 0,999885 / medio 0,999944 |
| Envolvente rel_L2 Dual-Cyber (160 módulos) | min 0,091% / mediana 0,303% / max 0,721% |
| Ortogonalidad Cyber-Frost vs rezraf v3 (coseno delta medio) | 0,007137 |
| Residuo de proyección FP64 (u_lang + ejes Heretic) | max 1,63e-16 |

No se han publicado resultados de benchmarks del checkpoint fusionado completo en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: ~36,3 GiB residentes con offload de PLE a SSD; ~57,8 GiB en disco para los 13 shards.
- Hardware objetivo: Apple Silicon (MLX); validado en runtime con Splash 1.7.6 y RadixArk/Qwen4-35B-A3B-Dflash2.
- GPU consumer: no aplicable directamente; el formato MLX está orientado a Mac con memoria unificada (se requiere un equipo con al menos 48-64 GB de memoria unificada para carga completa).
- Opciones de despliegue: MLX (librería nativa), Splash 1.7.6; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles; la decodificación especulativa MTP y Dflash2 están orientadas a reducir latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B Heretic Dual-Cyber (este) | 35B totales / 3B activos | Hasta 1M | Ciberseguridad dual + uncensored + multilingüe | Apache 2.0 | MLX 8-bit |
| ukisai/Swift-Qwen4-35B-A3B | 35B / 3B | Hasta 1M | Razonamiento conciso base | No disponible | Safetensors |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B / 3B | No disponible | Eliminación de rechazos | No disponible | Safetensors |
| rezraf/Qwen4-35B-A3B-Cyber | 35B / 3B | No disponible | Blue-team/AppSec con GRPO | No disponible | Safetensors |
| Blackfrost-AI/Cyber-Frost-35B | 35B / 3B | No disponible | Red-team/reversing | No disponible | Safetensors |

## Limitaciones y advertencias

- Modelo sin censura (abliterated): puede generar contenido ofensivo o peligroso; el autor advierte explícitamente de no exponerlo a usuarios finales no confiables.
- Riesgo de alucinación no cuantificado; los benchmarks publicados son de modelos base, no del merge completo.
- Restricción de plataforma: empaquetado en MLX, por lo que no es directamente ejecutable en CUDA sin conversión.
- El recuento de parámetros (35B/3B) no está verificado según la propia metadata de Hugging Face.
- La lista completa de idiomas soportados no está disponible; solo se documenta corrección específica para coreano/CJK.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado por un modelo sin censura puede incumplir políticas de uso aceptable en productos expuestos.
- Tamaño de repo de 72,4 GB y ~36,3 GiB residentes limitan su despliegue a equipos con memoria unificada alta.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Base ukisai/Swift-Qwen4-35B-A3B: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Base OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Base Blackfrost-AI/Cyber-Frost-35B: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Base rezraf/Qwen4-35B-A3B-Cyber: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Base mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp
- Base Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Base LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Checkpoint relacionado: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
