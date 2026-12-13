# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-4bit

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-4bit es un checkpoint derivado y cuantizado a 4 bits para MLX de la familia Qwen4, publicado por el usuario CreeJee. Se construye mediante un merge ortogonal de múltiples fine-tunes sobre una base Qwen4-35B-A3B de arquitectura MoE con atención híbrida: combina un tronco de razonamiento conciso (Swift), reducción de rechazos (Heretic/abliterated), especialización dual en ciberseguridad ofensiva y defensiva (Cyber-Frost y rezraf Cyber v2) y correcciones anti-fuga multilingües para coreano y CJK. El resultado es un modelo orientado a investigación de seguridad autorizada, red-team, blue-team y auditoría de aplicaciones, con capacidades de visión y una ventana de contexto declarada de hasta 1M tokens.

El modelo se distribuye en formato MLX con cuantización de expertos de 4 bits (esquema `oQ4e-mtp`), pensado para ejecutarse en Apple Silicon. El repositorio ocupa aproximadamente 35,4 GB y contiene 56.823.261.843 parámetros totales según los safetensors. La model card detalla un merge con capas recurrentes Gated DeltaNet congeladas (30 capas) y 160 módulos no recurrentes (QSA y shared-expert) modificados, con protección de subespacios en FP64 para evitar fugas de idioma y colapsos de bucle.

La relevancia actual radica en su enfoque de "purple-team": un único checkpoint que cubre tanto explotación ofensiva como detección defensiva y reglas YARA, con razonamiento conciso y soporte multilingüe. No obstante, es un modelo derivado de un ecosistema de fine-tunes comunitarios con escasa validación independiente, cero descargas y cero likes en el momento de la ficha, por lo que debe tratarse como experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención QSA y capas recurrentes Gated DeltaNet (Qwen4) |
| Parametros totales | 56.823.261.843 (según safetensors); la nomenclatura del modelo indica 35B-A3B |
| Parametros activos | A3B (aproximadamente 3B activos, según la nomenclatura del modelo) |
| Longitud de contexto | Hasta 1M tokens (declarado en la model card vía recurrencia Gated DeltaNet) |
| Tipos de cuantizacion | 4 bits en expertos (`oQ4e-mtp`), 8 bits en `lm_head`, shards MLX |
| Idiomas soportados | Multilingüe; se destaca coreano y CJK con corrección anti-fuga. Lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, ~35,4 GB de repo |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura Qwen4 MoE con 30 capas recurrentes Gated DeltaNet y 160 módulos no recurrentes compuestos por atención QSA y shared-expert. El merge se realizó de forma ortogonal y por componentes: el tronco de razonamiento conciso y las capas recurrentes Gated DeltaNet se mantuvieron congeladas frente a las ediciones de ciberseguridad (150 módulos `linear_attn` congelados), mientras que los 160 módulos no recurrentes recibieron las contribuciones de Cyber-Frost (red-team, reversing, bug-hunting, con pesos 0.35 en QSA y 0.25 en shared-expert) y de rezraf Cyber v2 (blue-team, AppSec, YARA, anti-loop GRPO, con escala 0.80). La eliminación de rechazos se aplicó mediante 44 escritores 2D BF16 en las capas L18..L39, protegiendo las top-6 direcciones SVD de Heretic con proyección FP64.

Las correcciones multilingües anti-fuga se aplicaron sobre 190 módulos de atención y el `lm_head` en 8 bits, con una proyección FP64 `u_lang` sobre 50 escritores no recurrentes. La model card reporta métricas internas de fidelidad: coseno de pesos mínimo 0.999885 y medio 0.999944 en 176 módulos parcheados, residual máximo de proyección de 1.63e-16, y ortogonalidad media entre Cyber-Frost y rezraf v2 de 0.007137 en coseno delta. El esquema de cuantización `oQ4e-mtp` aplica 4 bits solo a expertos enrutados, con 0% de re-cuantización de expertos enrutados según el autor. No se detallan volúmenes de tokens de entrenamiento ni composición del dataset en la información disponible.

## Capacidades

- Generación de texto y razonamiento conciso con trazas de pensamiento más cortas (etiquetas think).
- Razonamiento matemático y resolución de problemas multi-paso, con pruebas matemáticas en coreano verificadas en la evaluación en vivo.
- Ciberseguridad ofensiva: explotación ROP, reversing, bug-hunting y análisis de vulnerabilidades en laboratorios autorizados.
- Ciberseguridad defensiva: generación de reglas YARA, forense, detección blue-team y auditoría AppSec.
- Modo "uncensored"/abliterated: reducción de rechazos en consultas de seguridad y crítica no alineada.
- Soporte de tool calling y function calling, verificado en la evaluación en vivo del autor.
- Capacidades de visión e image-text-to-text (pipeline declarado).
- Multilingüe con protección anti-fuga para coreano y CJK (Han leak 0 en las pruebas reportadas).
- Contexto largo de hasta 1M tokens mediante recurrencia Gated DeltaNet con diseño anti-bucle.
- Capacidad de agente multi-paso y razonamiento encadenado.

## Casos de uso

- Auditoría de seguridad de aplicaciones: el modelo puede revisar código en busca de vulnerabilidades y proponer mitigaciones, apoyándose en su fine-tune AppSec y en el contexto largo para analizar repositorios completos.
- Generación de reglas YARA y firmas de detección: adecuado para equipos blue-team que necesitan producir reglas forenses a partir de muestras o descripciones de malware, con el ancla GRPO anti-bucle que evita repeticiones.
- Laboratorios de red-team y CTF: permite desarrollar cadenas de explotación, análisis de binarios y técnicas de reversing en entornos autorizados, gracias a su especialización ofensiva.
- Análisis forense y respuesta a incidentes: con 1M de contexto puede ingerir logs extensos, volcados y artefactos para correlacionar indicadores y resumir cronologías de ataque.
- Asistente de investigación en seguridad local: al ejecutarse en Apple Silicon con MLX y cuantización de 4 bits, permite desplegar un asistente de análisis sin enviar datos sensibles a la nube.
- Evaluación de robustez y red-teaming de modelos: su naturaleza abliterated y su razonamiento conciso lo hacen útil para probar políticas de seguridad y generar críticas no filtradas en entornos controlados.
- Soporte multilingüe en coreano y CJK: para equipos que necesitan análisis técnico en esos idiomas sin fugas de contenido Han, con correcciones específicas verificadas.
- Automatización de pipelines de revisión de código con tool calling: puede integrarse en CI/CD para invocar herramientas de análisis estático y comentar hallazgos.

## Benchmarks y rendimiento

La model card no presenta resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Solo se reportan métricas internas de verificación del merge y de la evaluación en vivo en Apple Silicon:

| Metrica | Valor |
|---|---|
| Coseno de pesos en 176 módulos parcheados (min / medio) | 0.999885 / 0.999944 |
| Residual máximo de proyección de subespacio | 1.63e-16 |
| Ortogonalidad media Cyber-Frost vs rezraf v2 (coseno delta) | 0.007137 |
| Envolvente de norma zero-loop (min / mediana / max) | 0.091% / 0.303% / 0.721% |
| Velocidad de decodificación (warmup, seed=1) | 216.92 tok/s |
| Fuga Han en contenido (caso warmup) | 0 |
| Fuga Han en contenido (caso ko_math_proof) | 0 (según tabla truncada) |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/residencia estimada: aproximadamente 20,9 GiB residentes con offload de PLE a SSD en Apple Silicon; el repo completo ocupa ~35,4 GB en disco.
- GPU recomendadas: Apple Silicon (M-series) con MLX; no se documenta soporte para CUDA en esta ficha.
- Cabe en consumer GPU: no aplica directamente al ser un formato MLX para Apple Silicon; en Mac con memoria unificada de 32 GB o superior es viable con offload.
- Opciones de despliegue: MLX (Splash 1.7.6 según el autor), con `--kv-format int8`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: 216.92 tok/s en decodificación durante el warmup en el hardware de prueba del autor; el resto de velocidades de la tabla de evaluación no están disponibles por truncamiento de la información.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-4bit | 56,8B totales (A3B activos) | Hasta 1M | MoE híbrido, ciberseguridad dual, abliterated, MLX 4-bit | Apache 2.0 | Hugging Face, 0 descargas |
| ukisai/Swift-Qwen4-35B-A3B | No disponible | No disponible | Base de razonamiento conciso | No disponible | Hugging Face |
| Blackfrost-AI/Cyber-Frost-35B | No disponible | No disponible | Red-team y reversing | No disponible | Hugging Face |
| rezraf/Qwen4-35B-A3B-Cyber | No disponible | No disponible | Blue-team, AppSec y YARA | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated y uncensored: reduce rechazos de forma deliberada, por lo que puede generar contenido ofensivo o peligroso; el autor advierte de no exponerlo sin filtros a usuarios finales no confiables.
- Uso previsto estrictamente para investigación de seguridad autorizada, análisis de vulnerabilidades, laboratorios CTF/red-team y AppSec; el uso malicioso queda fuera de la intención declarada.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por el modo de razonamiento conciso y por la falta de benchmarks independientes.
- Validación limitada: cero descargas y cero likes en el momento de la ficha, sin evaluación externa publicada.
- El checkpoint es un merge complejo de siete modelos base comunitarios; los errores de cualquiera de ellos pueden propagarse.
- La cuantización a 4 bits en expertos y 8 bits en `lm_head` puede degradar ligeramente la calidad frente al modelo en BF16, aunque el autor reporta alta fidelidad de pesos.
- Soporte de hardware restringido a MLX/Apple Silicon; no se documentan rutas para CUDA, vLLM o llama.cpp.
- La lista completa de idiomas soportados no está disponible; las correcciones se centran en coreano y CJK.
- Licencia Apache 2.0 permite uso comercial, pero las implicaciones éticas y legales del contenido generado por un modelo sin filtros recaen en el usuario.
- El contexto declarado de 1M tokens debe validarse empíricamente; no se aportan resultados de recuperación en contexto largo más allá de las pruebas de bucle.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-4bit
- Modelo base MLX: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit
- Base de razonamiento: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Heretic uncensored: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Cyber-Frost: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- rezraf Cyber: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- LoRA anti-fuga: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA multilingüe: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
