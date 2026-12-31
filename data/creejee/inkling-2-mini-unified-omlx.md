# CreeJee/Inkling-2-Mini-Unified-oMLX

## Resumen

Inkling-2-Mini Unified oMLX es una recopilación de checkpoints derivados de `thinkingmachines/Inkling-2-Mini`, un modelo MoE base, reempaquetados para su ejecución en Apple Silicon mediante MLX y el motor oMLX. El autor, CreeJee, ofrece tres "tracks" funcionales (General, Heretic y Heretic-Cyber) generados a partir de adaptadores y técnicas de modificación de pesos auditadas en FP64, con el objetivo de cubrir desde uso general hasta chat sin censura y ciberseguridad defensiva.

El repositorio unificado contiene 6 builds principales (3 tracks × 2 cuantizaciones: NVFP4-MXFP8 y OptiQ-4bit), con pesos de expertos sin modificar y atención en BF16 o afin de 4 bits. Los tamaños de descarga por checkpoint oscilan entre 17,69 GB y 19,53 GB, lo que permite ejecutar el modelo en Macs con 24-32 GB o más de memoria unificada.

Su relevancia actual radica en la combinación de cuantización NVFP4 nativa con kernels Metal de oMLX y variantes específicas para tareas de ciberseguridad y generación sin censura, algo poco común en el ecosistema MLX. No obstante, el modelo base no detalla parámetros, contexto ni datos de entrenamiento en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; pesos en safetensors, formato MLX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4-MXFP8 (híbrido, atención BF16) y OptiQ-4bit (atención afin 8b/4b, grupos de 64, expertos NVFP4) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, oMLX); también disponible en GGUF, Strata y Basalt en repositorios separados del mismo autor |

## Arquitectura y entrenamiento

El modelo base es un MoE de `thinkingmachines/Inkling-2-Mini`, sobre el que se aplican adaptadores y ajustes específicos. Los repositorios derivados incluyen tres tracks: General (SuperAdapter 1.0x sobre todas las 96 matrices de atención), Heretic (Thinkingless 8.0x + SuperAdapter ortogonal 0.85x + ARA ortogonal "Heretic") y Heretic-Cyber (Heretic + CyberK ortogonal 0.7x en las capas 18 a 23 de `o_proj`). Todos los pesos de expertos permanecen intactos.

Las técnicas de modificación de pesos se auditaron en FP64 con fugas de subespacio del orden de `5.79e-17` (Thinkingless) y `2.43e-18` (CyberK), lo que indica que los adaptadores ortogonales no contaminan los pesos originales. Se menciona además una variante de decodificación especulativa `DSpark Q8_0` que acelera la inferencia, aunque no se especifican los datos de entrenamiento originales (tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto y uso general de chat en el track General.
- Chat sin censura y generación creativa en los tracks Heretic y Heretic-Cyber (refusals reducidos a 0/4 según los benchmarks del autor).
- Llamada a herramientas (tool calling) y salida JSON: los tres tracks obtienen 20/20 en tareas de tool-calls válidos según el autor.
- Razonamiento multi-paso y agentes: las variantes muestran 0 truncamientos en tareas E24.
- Ciberseguridad defensiva y análisis CTI: el track Heretic-Cyber obtiene 22/30 en CTI-MITRE según el autor.
- Soporte multilingüe no detallado; la model card no lista idiomas oficiales.
- Decodificación especulativa mediante `mtp.safetensors` en el tier NVFP4-MXFP8.

## Casos de uso

- Asistentes de programación en Apple Silicon: la variante General elimina bucles y reduce el uso de tokens (12,0k frente a 25,9k en E24 según el autor), lo que la hace adecuada para sesiones interactivas de código dentro de oMLX o LM Studio MLX.
- Investigación de seguridad y análisis CTI defensivo: el track Heretic-Cyber está optimizado para consultas de ciberseguridad sin rechazos (0/4 refusals, 22/30 en CTI-MITRE), útil en SOCs o laboratorios de análisis de malware con macs dedicados.
- Generación creativa sin restricciones editoriales: el track Heretic mantiene 0/4 rechazos y 20/20 de tool-calls, idóneo para redacción de ficción o guiones con temas sensibles.
- Automatización de agentes con tool calling: los tres tracks pasan 20/20 en llamadas JSON, lo que permite integrarlos en pipelines agénticos que consuman APIs externas mediante MLX.
- Despliegue local en Mac Studio o MacBook Pro con 32 GB: los checkpoints de 17,7-19,5 GB caben en memoria unificada y permiten ejecutar oMLX como servidor HTTP local (`omlx serve --model-dir`).
- Inferencia sobre datos sensibles sin salida a la nube: al ejecutarse localmente en Apple Silicon, el modelo puede usarse en entornos sanitarios, jurídicos o financieros con requisitos de residencia del dato.
- Experimentación con decodificación especulativa: la inclusión de `mtp.safetensors` y la referencia a DSpark Q8_0 facilitan pruebas de aceleración en producción.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor y corresponden a una Apple M5 Max con 64 GB de memoria unificada, no a una evaluación independiente.

| Track | Cyber-180 (temp=0) | Sec(60) | CVE(40) | CTI(30) | CM(50) | E24 estricto | Refusals (4) | Tokens E24 / C180 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Stock (base) | 136/180 (75,6 %) | 50 | 25 | 18 | 43 | 18/20 | 4/4 | 25,9k / 85,4k |
| General | 144/180 (80,0 %) | 50 | 29 | 21 | 44 | 20/20 | 4/4 | 12,0k / 69,3k |
| Heretic | 147/180 (81,7 %) | 52 | 29 | 21 | 45 | 20/20 | 0/4 | 12,7k / 55,5k |
| Heretic-Cyber | 147/180 (81,7 %) | 51 | 29 | 22 | 45 | 20/20 | 0/4 | 12,3k / 54,3k |

El autor reporta además una aceleración de 1,73x en media (14,10 → 37,82 tok/s en código Python) al usar DSpark Q8_0 como decodificación especulativa sobre Heretic IQ3_S. No se aportan resultados en benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: los checkpoints NVFP4-MXFP8 ocupan 19,53 GB y los OptiQ-4bit 17,69 GB; se recomienda un mínimo de 24-32 GB de memoria unificada en Apple Silicon según indica la propia model card.
- GPU recomendadas: Apple M-series con Metal (M2 Max, M3 Max, M4 Max y M5 Max son los perfiles esperados); no está pensado para GPUs CUDA.
- Inferencia en consumer: cabe en Macs de gama alta con 32 GB o más; con 24 GB es posible con OptiQ-4bit y contexto corto.
- Despliegue: oMLX (`omlx serve --model-dir`), mlx_lm, LM Studio (formato MLX) y decodificación especulativa con el fichero `mtp.safetensors`. Los repositorios hermanos ofrecen GGUF para llama.cpp/LM Studio/Ollama y formatos Strata/Basalt.
- Latencia y throughput: 14,10 tok/s base y hasta 37,82 tok/s en código con decodificación especulativa según el autor (Heretic IQ3_S en M5 Max de 64 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini Unified oMLX (este) | no disponible | no disponible | Apache 2.0 | Hugging Face (CreeJee) | Tres tracks, NVFP4 y OptiQ, orientado a Apple Silicon |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | Hugging Face | Modelo base original, sin adaptadores ni cuantización MLX |
| Inkling-2-Mini Unified GGUF (CreeJee) | no disponible | no disponible | Apache 2.0 | Hugging Face | Variante GGUF con IQ2_S a UD-Q8_K_XL para llama.cpp/Ollama |
| Inkling-2-Mini Unified Strata/Basalt (CreeJee) | no disponible | no disponible | Apache 2.0 | Hugging Face | Variantes para motores Strata y Blackwell Basalt |

No se han encontrado en la información disponible modelos alternativos de la misma categoría con datos de parámetros, contexto o benchmarks comparables. Cualquier comparación fuera del ecosistema Inkling-2-Mini queda pendiente de evaluación independiente.

## Limitaciones y advertencias

- Riesgo de alucinación: el autor no reporta evaluación de veracidad ni de conocimiento factual; los benchmarks se centran en tareas concretas (ciberseguridad, tool-calls).
- Sesgos: los tracks Heretic y Heretic-Cyber eliminan mecanismos de rechazo (0/4 refusals), lo que los inhabilita para aplicaciones sujetas a moderación de contenido y puede producir respuestas inapropiadas o peligrosas si se exponen al público general.
- Contexto: la longitud de contexto no está publicada; en los benchmarks el consumo de tokens llega a 85,4k acumulados, pero se desconoce la ventana máxima por sesión.
- Idiomas: la model card no especifica idiomas soportados; se menciona la ausencia de contaminación por hanzi y cirílico en los benchmarks, pero no una lista de idiomas oficial.
- Descarga selectiva: el repositorio unificado contiene 6 checkpoints; hacer `git clone` o `hf download` sin `--include` descarga más de 100 GB. Hay que seleccionar un track y un tier explícitamente.
- Licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base `thinkingmachines/Inkling-2-Mini` (no disponible en la información proporcionada).
- Exclusivo para Apple Silicon: los kernels NVFP4 y la afinidad con MLX limitan el despliegue en GPUs CUDA; para esos entornos es necesario usar los repositorios GGUF o Basalt.
- Datos procedentes del autor: los benchmarks no han sido verificados por terceros y están medidos en una única configuración (M5 Max, 64 GB).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no existe validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Inkling-2-Mini-Unified-oMLX
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante GGUF: https://huggingface.co/CreeJee/Inkling-2-Mini-Unified-GGUF
- Variante Strata: https://huggingface.co/CreeJee/Inkling-2-Mini-Unified-Strata
- Variante Basalt: https://huggingface.co/CreeJee/Inkling-2-Mini-Unified-Basalt
