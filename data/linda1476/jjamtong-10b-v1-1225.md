# linda1476/JjamTong-10B-v1-1225

## Resumen
JjamTong-10B-v1-1225 (nombre interno `Tri-Strata-10.1B-A4.4B`) es un modelo de lenguaje experimental de tipo Mixture of Experts (MoE) publicado por el usuario linda1476 en Hugging Face. El nombre `짬통` (JjamTong) es jerga coreana de cuartel para el cubo donde se tira la comida sobrante de platos no relacionados; describe literalmente el método de construcción: injertar expertos de tres familias distintas sobre una columna vertebral intacta de google/gemma-4-E4B-it de 42 capas, a la que se añaden 672 expertos dispersos SWE procedentes de Qwen/Qwen4-35B-A3B y 336 expertos de razonamiento e ingeniería de thinkingmachines/Inkling-2-Mini-Base en las 21 capas pares.

El resultado es un modelo de 10,1B parámetros totales con 4,4B activos, comprimido en 4 bits mediante cuantización Walsh-Hadamard `H_128 MXINT4` (`G=128`), con vocabulario podado de 262.144 a 65.536 tokens y un pico de 5,07 GB de VRAM reservada en una única GPU de consumo AMD Radeon RX 7600 de 8 GB. Su relevancia actual es la de una demostración de injerto horizontal entre familias (cross-family grafting) orientada a entornos con recursos limitados: mantiene decodificación nativa CUDA sin dependencia de ROCm.

El autor advierte explícitamente de que se trata de una versión experimental construida bajo restricciones de una sola GPU de 8 GB, con un presupuesto de alineación de aproximadamente 100 pasos, y que todavía no se han recuperado las pérdidas de fidelidad y alineación respecto a los modelos upstream en precisión completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con injerto cross-family: columna vertebral densa de 42 capas (Gemma 4 E4B IT) + dos bancos MoE sparse acoplados en las 21 capas pares (L00..L40) + KV sharing nativo en las 18 capas superiores (L24..L41) + TriStrataHub con StrataCrossMLA en L23 |
| Parametros totales | 10,1B |
| Parametros activos | 4,4B (MoE Top-2 por banco, `k=2`) |
| Longitud de contexto | No disponible (la model card detalla ventana deslizante `W = 512` y patrón 5:1 deslizante/completo, pero no indica la longitud máxima de contexto) |
| Tipos de cuantizacion | Hadamard `H_128 MXINT4` (`G=128`) en 4 bits para FFNs anfitrión y expertos congelados; atención y normas en BF16; tabla PLE cuantizada a 4 bits |
| Idiomas soportados | en, ko |
| Licencia | other (`license_name: gemma`, enlace a los términos de Google Gemma) |
| Formato de pesos | PyTorch (librería `pytorch`; tamaño del repo 7,6 GB) |

Datos adicionales de arquitectura:

| Componente | Detalle |
|---|---|
| Columna vertebral anfitriona | google/gemma-4-E4B-it, 42 capas, `d_host = 2560`, `h_host = 10240` (GeGLU `tanh`), 8Q / 2KV heads |
| Patrón de atención | 5:1 deslizante/completo repetido 7 veces; completas en L05, L11, L17, L23, L29, L35, L41; deslizante `W = 512`, `head_dim = 256`, `θ = 1e4`; completa `head_dim = 512`, RoPE proporcional 0.25 (128 rot + 384 nope), `θ = 1e6` |
| KV sharing | 18 capas superiores (L24..41) reutilizan KV cacheados de L22 (deslizante) y L23 (completa); 0 B extra de KV cache en esas capas |
| Vocabulario | Podado de 262.144 a 65.536 tokens BPE (8.316 ASCII de 1-2 caracteres, 4.678 tokens coreanos, 53.342 de código y matemáticas, 140.924 merges retenidos) |
| Banco donante A | Qwen/Qwen4-35B-A3B: 32 expertos por capa seleccionados por diversidad de router (672 en total de 256/capa), Top-2, `d_qwen = 2048`, `h_qwen = 512`, routing softmax top-k, SwiGLU |
| Banco donante B | thinkingmachines/Inkling-2-Mini-Base: 16 expertos por capa (336 de 128/capa), decodificados desde NVFP4/MXFP8, Top-2, `d_ink = 2304`, `h_ink = 1152`, sigmoid sesgada normalizada top-k, SwiGLU con clamping |
| Puentes y compuertas | Alineación de subespacio por Top-256 valores singulares principales + completado ortogonal QR de rango completo, `in_norm` de RMS unitario, `γ_Q = 0`, `γ_I = 0` |
| TriStrataHub | L23 comprime estados ocultos a `(Z_C = 512, Z_R = 64)`; las 18 capas superiores consultan el hub mediante Cross-MLA de 8 cabezas (Q/K = 128d, V = 64d) con `strata_gate = 0` |

## Arquitectura y entrenamiento
La arquitectura es un transformer MoE con una forma de escalado distinta a la del Depth Up-Scaling clásico (como SOLAR-10.7B): en lugar de clonar capas verticalmente y reparar la costura, mantiene una columna vertebral de 42 capas sin modificar de Gemma 4 E4B IT y añade anchura dispersa horizontal injertando dos bancos MoE extranjeros en las 21 capas pares. El banco A aporta 672 expertos con routing softmax Top-2 extraídos de Qwen4-35B-A3B; el banco B aporta 336 expertos con routing sigmoide sesgado Top-2 extraídos de Inkling-2-Mini-Base, decodificados desde NVFP4/MXFP8. Cada banco se conecta al anfitrión mediante puentes de subespacio de rango completo (Top-256 SVD + completado ortogonal QR con `1.000×` de error RMS de ida y vuelta) y compuertas inicializadas a cero, de modo que el choque en el paso 0 es del 0,0 %.

El entrenamiento descrito en la model card se limita a un presupuesto de alineación de aproximadamente 100 pasos sobre el dataset `aimar00/OpenFrontier-10K`, con las etiquetas rlvr, grpo, sdpo, swe y luffy presentes en el modelo. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO más allá de esas etiquetas. Las innovaciones técnicas destacables son la cuantización Hadamard `H_128 MXINT4` para todos los expertos congelados, el KV sharing nativo en 18 capas (0 B de KV cache adicional), el hub latente `TriStrataHub` consultado mediante `StrataCrossMLA` y la poda de vocabulario de 262.144 a 65.536 tokens.

## Capacidades
- Generación de texto en inglés y coreano.
- Razonamiento y resolución de tareas de ingeniería de software (etiqueta `swe`) mediante los expertos injertados de Qwen4-35B-A3B orientados a SWE.
- Razonamiento de tipo ingenieril y matemático mediante el banco de expertos procedente de Inkling-2-Mini-Base.
- Capacidad de código y matemáticas reforzada por la poda de vocabulario, que retiene 53.342 tokens de código y matemáticas.
- Routing MoE disperso Top-2 con 4,4B parámetros activos por token sobre 10,1B totales.
- No se documenta en la información disponible soporte de tool calling, function calling, uso de agentes ni modos de razonamiento tipo thinking.
- No se documenta en la información disponible visión, audio ni modalidad distinta de texto.

## Casos de uso
- Asistente de código en local con GPU de consumo: el modelo se ajusta en 5,07 GB de VRAM reservada en una RX 7600 de 8 GB, por lo que puede ejecutar autocompletado y revisión de código en inglés sobre máquinas sin GPU de datacenter.
- Evaluación de técnicas de model merging e injerto cross-family: sirve como banco de pruebas reproducible para investigar puentes de subespacio SVD+QR, compuertas zero-init y cuantización Hadamard MXINT4, dado que el repositorio publica la arquitectura completa y los adaptadores `tri_strata_adapters_v2` (1.052,7 MiB en BF16).
- Prototipado de MoE de bajo presupuesto de VRAM: los 672 + 336 expertos con Top-2 permiten experimentar con routing disperso y ahorro de KV cache (18 capas con KV compartido) en un solo dispositivo de 8 GB.
- Investigación sobre poda de vocabulario: el recorte 262.144 → 65.536 con tokenización mixta en/coreano/código permite medir el impacto de la poda sobre tareas multilingües y de código.
- Servicio de generación en inglés y coreano para prototipos: el pipeline declarado es `text-generation` y los idiomas son en y ko, adecuado para pruebas de generación de texto en coreano con modelos open-weight.
- Referencia negativa/positiva para comparativas de cuantización 4-bit: al estar cuantizado en `H_128 MXINT4` con `G=128`, sirve para estudiar pérdidas de fidelidad frente a modelos BF16 equivalente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente incluye la Tabla A, que compara JjamTong-10B-v1-1225 contra su propia columna vertebral anfitriona con la misma cuantización MXINT4 y poda a 65K (`γ = 0`), no contra modelos upstream en BF16; no se ofrecen cifras concretas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware
- VRAM estimada: 5,07 GB de pico reservado en una AMD Radeon RX 7600 de 8 GB con cuantización `H_128 MXINT4` y vocabulario podado a 65.536.
- GPU recomendadas: AMD Radeon RX 7600 (8 GB, objetivo declarado), NVIDIA T4/L4/A100 (soporte CUDA nativo sin dependencia de ROCm).
- Cabe en GPU de consumo: sí, en una GPU de 8 GB; el autor lo ejecuta en una única RX 7600 de 8 GB.
- Opciones de despliegue: librería `pytorch`, compatible con ROCm y CUDA; no se documentan en la información disponible vLLM, llama.cpp, Ollama ni TGI.
- Repositorio con 7,6 GB de tamaño total; los adaptadores `tri_strata_adapters_v2` ocupan 1.052,7 MiB en BF16.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| JjamTong-10B-v1-1225 (`Tri-Strata-10.1B-A4.4B`) | 10,1B / 4,4B activos | No disponible | `H_128 MXINT4` 4 bits + BF16 en atención | other (gemma) | HF `linda1476/JjamTong-10B-v1-1225`, 0 descargas, 0 likes | Injerto cross-family de tres modelos; pico 5,07 GB en RX 7600 |
| google/gemma-4-E4B-it | No disponible en la información disponible | No disponible | No disponible | Gemma | Modelo upstream del anfitrión y del banco de embeddings | Columna vertebral de 42 capas preservada en JjamTong |
| Qwen/Qwen4-35B-A3B | 35B (MoE; activos no indicados) | No disponible | No disponible | No disponible en la información disponible | Modelo upstream del banco A (672 expertos) | Donante de expertos SWE |
| thinkingmachines/Inkling-2-Mini-Base | No disponible | No disponible | Original en NVFP4/MXFP8 | No disponible en la información disponible | Modelo upstream del banco B (336 expertos) | Donante de expertos de razonamiento e ingeniería |
| SOLAR-10.7B (Depth Up-Scaling) | 10,7B / 10,7B activos (denso) | No disponible | No disponible | No disponible en la información disponible | Referencia citada por el autor | Escalado vertical; el autor lo usa como contraste de su escalado horizontal |

## Limitaciones y advertencias
- Pérdidas de fidelidad no recuperadas: el autor declara que no se han recuperado las pérdidas de fidelidad y alineación respecto a los modelos upstream en precisión completa (Gemma 4 E4B IT, Qwen4-35B-A3B, Inkling-2-Mini-Base) debido al presupuesto de unos 100 pasos y a la constricción de hardware.
- Cuantización agresiva: la cuantización `H_128 MXINT4` a 4 bits y la poda de vocabulario de 262.144 a 65.536 tokens pueden degradar la calidad en idiomas distintos del inglés y del coreano y en dominios poco representados en el vocabulario retenido.
- Repositorio prácticamente sin validación de la comunidad: 0 descargas y 0 likes en el momento de la consulta; el modelo se publicó y actualizó el mismo día, el 26 de diciembre de 2026.
- Licencia restringida: la licencia es `other` con nombre `gemma`, y apunta a los términos de Google Gemma (`https://ai.google.dev/gemma/terms`); es obligatorio revisar esas condiciones antes de cualquier uso comercial, ya que imponen restricciones de uso derivadas del modelo anfitrión.
- Idiomas limitados: según los metadatos, sólo inglés y coreano; no se menciona soporte para castellano.
- Riesgo de alucinación: no se ha publicado evaluación de alineación, seguridad o veracidad, y la alineación declarada es mínima.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; si se necesita eso en producción, el modelo no lo garantiza.
- La ausencia de datos de contexto máximo y de benchmarks impide hacer una evaluación de rendimiento antes de integrarlo en un pipeline.

## Enlaces
- Hugging Face: https://huggingface.co/linda1476/JjamTong-10B-v1-1225
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
- Modelo base anfitrión: https://huggingface.co/google/gemma-4-E4B-it
- Modelo base donante A: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base donante B: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Dataset de alineación: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
