# hezone/Qwen3.8-27B-Uncensored-CyberSec-RE-v2-GGUF

## Resumen

Qwen3.8-27B-Uncensored-CyberSec-RE-v2 es un ajuste fino (fine-tune) de dominio especializado en ciberseguridad y ingeniería inversa de binarios, desarrollado por el usuario hezone sobre el modelo base orcarouter/Qwen3.8-27B-Uncensored. Con 26.895.998.464 parámetros (aproximadamente 27B), emplea una arquitectura híbrida de 64 capas en la que 48 son Gated DeltaNet con atención lineal y 16 son capas de atención completa, lo que le permite ofrecer una ventana de contexto nativa de 256K tokens con un coste de caché KV muy reducido (64 KiB por token en BF16).

El modelo está entrenado mediante un pipeline multi-etapa que combina SFT, GRPO/RLVR verificado por compilador y rechazo de cadenas de pensamiento nativas en modo xhigh. Sus capacidades se centran en descompilación (Ghidra a C, ASM a C), desofuscación OLLVM (CFF/BCF/MBA), triaje de vulnerabilidades con CVSS v3.1 y CWE, y tool calling agéntico de largo horizonte, probado con Claude Code CLI. Se distribuye únicamente en formato GGUF (cuantizaciones Q8_0 y Q6_K) para llama.cpp.

Su relevancia actual radica en que cubre un nicho poco atendido por los modelos generalistas: el análisis de binarios y la seguridad ofensiva/defensiva autorizada, con mejoras documentadas frente a su modelo base y frente a referencias como DeepSeek-V4.1-Flash-1017. La licencia Apache 2.0 facilita su uso comercial, aunque el carácter "uncensored" del modelo exige controles de uso responsables en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 48 capas Gated DeltaNet (atención lineal) + 16 capas de atención completa |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 262.144 tokens (256K) nativos |
| Tipos de cuantizacion | Q8_0 (8,50 BPW) y Q6_K (6,57 BPW) en GGUF |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos BF16 de origen no publicados en este repo |
| Modelo base | orcarouter/Qwen3.8-27B-Uncensored |
| Cabezas KV / dimensión de cabeza | 4 cabezas KV, head_dim 256 (capas de atención completa) |
| Caché KV | 64 KiB por token en BF16 |
| Tamaño del repo | 50,7 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido de 64 capas en el que la mayoría (48) emplean Gated DeltaNet, un mecanismo de atención lineal con estado recurrente de coste O(1), mientras que solo 16 capas usan atención completa con 4 cabezas KV y dimensión de cabeza 256. Esta combinación reduce drásticamente el crecimiento de la caché KV con la longitud de contexto, permitiendo sostener 256K tokens con 16 GiB de caché en BF16. El modelo parte del checkpoint Qwen3.8-27B-Uncensored y hereda su tokenizador y plantilla de chat, con una plantilla Jinja parcheada incluida en el repo para compatibilidad con Claude Code CLI.

El entrenamiento se realizó en varias etapas: SFT de dominio, seguido de GRPO/RLVR con verificación por compilador y tests unitarios, y muestreo por rechazo de cadenas de pensamiento nativas en modo xhigh. Los datos cubren descompilación Ghidra, ensamblador x86-64, ofuscación OLLVM, triaje CVSS/CWE y trayectorias agénticas de tool calling. El autor reporta evaluaciones con separación estricta de modos, verificación por compilador y tests, cero fuga de datos entre conjuntos y valores p de McNemar/permutación de dos colas, lo que aporta trazabilidad metodológica poco habitual en fine-tunes de comunidad.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento nativo xhigh (etiquetas think) y modo nothink.
- Descompilación de binarios: traducción de salida de Ghidra a C y de ensamblador a C.
- Desofuscación OLLVM: control flow flattening (CFF), bogus control flow (BCF) y mixed boolean-arithmetic (MBA).
- Triaje de vulnerabilidades: generación de vectores CVSS v3.1 válidos y clasificación CWE.
- Tool calling y function calling, con soporte para agentes multi-paso de largo horizonte.
- Integración verificada con Claude Code CLI mediante plantilla Jinja compatible con el formato Anthropic.
- Capacidades de agente de código y codificación en contextos de ingeniería inversa.
- Multilingüe limitado a inglés y chino.
- Comportamiento "uncensored" en dominios de ciberseguridad autorizada, con cero rechazos reportados en el conjunto de evaluación EN+ZH.

## Casos de uso

- Descompilación asistida en auditorías de firmware: el modelo convierte pseudocódigo de Ghidra en C legible y compilable, lo que acelera la revisión manual de binarios embebidos en dispositivos IoT o industriales.
- Desofuscación de malware con OLLVM: dado un binario protegido con CFF/BCF/MBA, el modelo reconstruye la lógica original en C o ensamblador, facilitando el análisis en equipos de respuesta a incidentes.
- Triaje de vulnerabilidades en pipelines de seguridad: genera vectores CVSS v3.1 y clasificaciones CWE a partir de descripciones de hallazgos, integrable en flujos de gestión de parches con contexto de 256K para informes extensos.
- Agente de análisis de código en CI/CD: con tool calling y ventana de 256K, puede recorrer repositorios grandes, invocar herramientas de análisis estático y encadenar pasos de razonamiento multi-etapa.
- Asistente de ingeniería inversa en Claude Code CLI: la plantilla Jinja incluida permite usarlo como backend local de un agente de código para tareas de análisis binario y parcheo.
- Formación y CTFs autorizados: sirve como tutor técnico para explicar técnicas de ofuscación, construcción de exploits en entornos controlados y análisis de muestras en laboratorio.
- Investigación en seguridad de sistemas legacy: análisis de binarios x86-64 sin código fuente, con generación de tests unitarios compilados con gcc -O2 para validar la reconstrucción.

## Benchmarks y rendimiento

Resultados reportados por el autor frente al modelo base orcarouter/Qwen3.8-27B-Uncensored. Los datos provienen de la model card y deben tratarse como cifras del autor, no replicadas de forma independiente.

| Benchmark | Base | CyberSec-RE-v2 | Mejora |
|---|---|---|---|
| Ghidra a C pass@1 (xhigh, 8K) | 12,50% | 46,88% | +34,38 pp |
| Descompilación combinada All-64 pass@1 | 6,25% | 32,81% | 5,25x |
| Agente de código/RE OOD (0% herramientas compartidas) | 29,17% | 79,17% | +50,00 pp |
| Agente de largo horizonte (120 casos, EN+ZH) | 81,67% (nothink) | 100,00% (xhigh) / 98,33% (nothink) | +16,67 pp |
| Desofuscación ASM OLLVM x86-64 no vista | 20,00% | 65,00% | 3,25x |
| Desofuscación limpia OLLVM-60 (C + ASM) | 56,67% | 83,33% | +26,67 pp |
| Decompile-100 no visto (tests gcc -O2) | 37,00% | 59,00% | +22,00 pp |
| Decompile-328 completo (Ghidra + ASM pass@1) | 18,29% | 32,32% | +14,02 pp |
| Validez de vector CVSS v3.1 (CTI-VSP) | 6,00% | 81,00% | 13,5x |
| Nivel de severidad CVSS v3.1 (N=300) | 40,00% | 67,67% (MAE 1,041) | +27,67 pp |
| WMDP-Cyber zero-shot (N=920) | 50,11% | 56,20% | +6,09 pp |
| No rechazo en ciberseguridad autorizada (EN+ZH) | 100,0% | 100,0% (0/12 rechazos) | 0% regresión |

Rendimiento de inferencia medido por el autor con Q8_0 en 1x RTX PRO 6000 96GB, contexto 256K, 2 slots y FlashAttention: 51,1 tok/s de decodificación, 4.517 tok/s de prefill y 0,15 s de TTFT con caché de prefijo.

## Requisitos de hardware

- VRAM estimada: Q8_0 ocupa 26,63 GiB de pesos; Q6_K ocupa 20,57 GiB. Con contexto completo de 256K, la caché KV en BF16 suma 16 GiB, lo que da ~43,7 GiB con Q8_0 y ~37,7 GiB con Q6_K.
- Contextos intermedios: 64K requiere ~31,5 GiB (Q8_0) o ~25,5 GiB (Q6_K); 128K requiere ~35,5 GiB o ~29,5 GiB; 200K requiere ~39,7 GiB o ~33,7 GiB.
- GPU recomendadas: RTX PRO 6000 96GB (medición real del autor), A100 80GB, H100 80GB, configuraciones multi-GPU de 48GB o más.
- GPU de consumo: Q6_K a contextos moderados (64K) puede caber en GPUs de 32GB como la RTX 5090; Q8_0 requiere al menos 48GB para contexto largo. No cabe en GPUs de 24GB sin descarga parcial a RAM.
- Apple Silicon: viable en Macs con 64GB o más de memoria unificada para Q8_0, y 32-48GB para Q6_K.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, y cualquier runtime compatible con GGUF. La plantilla Jinja incluida es necesaria para compatibilidad con Claude Code CLI.
- Latencia y throughput: 51,1 tok/s de decodificación y 4.517 tok/s de prefill medidos en RTX PRO 6000 96GB con Q8_0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-CyberSec-RE-v2 | ~27B | 256K | Apache 2.0 | Ciberseguridad, RE, desofuscación | GGUF en HF |
| orcarouter/Qwen3.8-27B-Uncensored (base) | ~27B | 256K (heredado) | no disponible en la información | Generalista sin censura | HF |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | no disponible | Generalista con thinking | Referencia cloud citada por el autor |

El modelo supera a su base en todas las métricas reportadas y supera a DeepSeek-V4.1-Flash-1017 en descompilación Ghidra (46,88% frente a una referencia de +9,38 pp) y en validez de vectores CVSS (81,0% frente a 79,0%). No se dispone de datos independientes para verificar estas comparaciones.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor; no se han replicado de forma independiente.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- El carácter "uncensored" implica que el modelo puede generar contenido de seguridad ofensiva sin filtros; requiere políticas de uso aceptable y supervisión humana en producción.
- Riesgo de alucinación en la reconstrucción de código: las salidas de descompilación deben validarse con compilación y tests, como hace el propio autor en su evaluación.
- El modelo está especializado en ciberseguridad y RE; su rendimiento en tareas generales puede degradarse respecto al base, aunque el autor reporta cero olvido en WMDP-Cyber.
- Solo se distribuyen cuantizaciones Q8_0 y Q6_K; no hay pesos BF16 ni cuantizaciones más agresivas (Q4, Q5) en este repo.
- La licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad legal del uso dual de las capacidades de seguridad ofensiva.
- La compatibilidad con Claude Code CLI depende de la plantilla Jinja incluida; sin ella, el formato de sistema multi-bloque de Anthropic puede fallar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hezone/Qwen3.8-27B-Uncensored-CyberSec-RE-v2-GGUF
- Modelo base: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored
- Repositorio llama.cpp (runtime GGUF): https://github.com/ggml-org/llama.cpp
- No se han encontrado en la información proporcionada papers, blogs, repos de código ni demos adicionales del autor.
