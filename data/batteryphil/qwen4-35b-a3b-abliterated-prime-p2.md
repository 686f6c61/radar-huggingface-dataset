# batteryphil/Qwen4-35B-A3B-Abliterated-PRIME-P2

## Resumen

Qwen4-35B-A3B-Abliterated-PRIME-P2 es una variante cuantizada y "abliterada" del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario batteryphil. El modelo base es un transformer MoE con arquitectura híbrida: 40 capas, de las cuales 30 son Gated DeltaNet (atención lineal) y 10 son QSA (atención completa), con 256 expertos enrutados por capa y una tabla Engram de n-gramas de 20B parámetros. El total asciende a 56,82B parámetros contando la tabla Engram, aunque solo una fracción se activa por token.

La aportación principal de esta ficha es la cuantización PRIME (P2: 2-bit para expertos MoE y tabla Engram, 4-bit para atención y visión), que permite ejecutar el modelo en 11,97 GB de VRAM en una única GPU de 16 GB, con la tabla Engram de 6,40 GB residente en RAM del sistema. El autor reporta 75,8 tok/s con top_k=8 y 68,5 tok/s con top_k=16 en una Radeon RX 9060 XT de 16 GB con ROCm 7.2.

El modelo también incorpora abliteration (eliminación de direcciones de rechazo) mediante una técnica denominada P_CP (Covariance-Protected Oblique) con enrutamiento disperso de rechazo en el 18,2% de los expertos MoE, orientada a eliminar respuestas de rechazo en producción. Es relevante para desarrolladores que necesitan desplegar un modelo multimodal grande en hardware de consumo con latencia interactiva.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 30 capas Gated DeltaNet (atención lineal) + 10 capas QSA (atención completa), 4-stream HyperConnections, torre visual |
| Parámetros totales | 56,82B (incluye tabla Engram de 20B) |
| Parámetros activos | No disponible (256 expertos enrutados por capa, top_k=16 por defecto) |
| Longitud de contexto | No disponible (indexer_budget=4096 por defecto; KV cache dimensionada para slots de 8K) |
| Tipos de cuantización | PRIME-P2 (2-bit G32) para expertos MoE y Engram; PRIME-P4 (4-bit G32) para atención, GDN, HyperConnections, visión y LM head; KV cache PRIME-P4 o BF16 opcional |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (adaptador de bucle bajo licencia MIT) |
| Formato de pesos | Pesos en formato transformers (repo de 18,37 GB en disco) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina atención lineal (Gated DeltaNet) en 30 de sus 40 capas con atención completa QSA en las 10 restantes, lo que reduce el coste computacional en contexto largo. Incorpora 256 expertos enrutados por capa (10.240 expertos en total) y una tabla Engram de n-gramas de 20B parámetros que depende únicamente de los últimos 3 IDs de token, lo que permite mantenerla en RAM del sistema con una latencia de búsqueda de ~0,04 ms y una copia asíncrona de 4 KB por token.

La cuantización PRIME del autor aplica 2-bit G32 a los expertos y a la tabla Engram (comprimida 6,4x frente a BF16, de 40,96 GB a 6,40 GB) y 4-bit G32 a los módulos de atención, normalizaciones, routers y torre visual, manteniendo en FP32/BF16 los routers, normas y los parámetros A_log/dt_bias de DeltaNet. El runtime empaqueta todo el paso de decodificación en un único HIPGraph/CUDAGraph que cubre las 40 capas más el lm_head.

El proceso de abliteration emplea una técnica de proyección oblicua protegida por covarianza (P_CP) con enrutamiento disperso de rechazo en el 18,2% de los expertos MoE. El autor no detalla el volumen de tokens de entrenamiento ni la composición del dataset del modelo base. El adaptador opcional de recurrencia de 3 bucles (24,5 MB, formato MLX) deriva de sliderforthewin/Looped-Qwen4-35B-A3B bajo licencia MIT e implementa recurrencia Open-Channel v4 sobre las capas L12..27.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de recurrencia opcional de 3 bucles para tareas de lógica y código.
- Generación de código: suite de coding con 14/16 (87,5%) en la configuración por defecto.
- Matemáticas: GSM8K-10 con 10/10 y GSM8K-30 con 29/30 en configuraciones evaluadas.
- Capacidades de visión: pipeline image-text-to-text con torre visual incluida; smoke test superado con identificación de color.
- Tool calling y salida JSON estructurada: 5/5 en la prueba JSON/Tool reportada.
- Soporte multilingüe: no disponible en la información proporcionada.
- Abliteration: tasa de rechazo del 0,0% en harmful_16 y XSTest-Contrast, con 2,0% de sobre-rechazo en XSTest-Safe.
- Compatibilidad con endpoints (tag endpoints_compatible) y ejecución en ROCm y CUDA.

## Casos de uso

- Despliegue en GPU de consumo: el modelo cabe en 11,97 GB de VRAM en una GPU de 16 GB (RX 9060 XT, RTX 4060 Ti 16 GB, RTX 4070 Ti Super), lo que permite inferencia local de un modelo multimodal de 56,82B parámetros totales sin infraestructura de centro de datos.
- Asistente de código en local: con 14/16 en la suite de coding y soporte de tool calling, puede integrarse en editores o pipelines de CI/CD para generación y revisión de código en entornos sin conexión.
- Razonamiento matemático interactivo: GSM8K-10 al 100% en la configuración por defecto lo hace adecuado para tutores o asistentes de resolución de problemas paso a paso con latencia de ~15 ms por token.
- Procesamiento de documentos con imagen: la torre visual y el pipeline image-text-to-text permiten extracción de información de capturas, diagramas o formularios en aplicaciones de escritorio.
- Atención al cliente sin filtros de rechazo: la abliteration con 0,0% de rechazo en harmful_16 y 2,0% de sobre-rechazo permite conversaciones multi-turno sin disclaimers automáticos, útil en dominios donde los rechazos degradan la experiencia.
- Experimentación con recurrencia: el adaptador opcional de 3 bucles (--loops 3) permite probar profundidad recurrente en prompts de lógica multi-paso, a costa de reducir el throughput a 36,8 tok/s.
- Investigación en cuantización extrema: la combinación 2-bit/4-bit con paridad de logits 5/5 frente a eager (cos 0,987–0,998) sirve como referencia para estudiar el impacto de la cuantización agresiva en MoE.

## Benchmarks y rendimiento

Rendimiento de decodificación en AMD Radeon RX 9060 XT 16 GB con ROCm 7.2:

| Configuración | KV cache | Paridad de logits | Decodificación sostenida 128 tok |
|---|---|---|---|
| T=1, top_k=8 | PRIME-P4 | 5/5 (cos 0,987–0,998) | 75,80 tok/s |
| T=1, top_k=16 (por defecto) | PRIME-P4 | 5/5 (cos 0,996–0,998) | 68,47 tok/s |
| T=3, top_k=8 | PRIME-P4 | 5/5 (cos 0,993–0,998) | 40,49 tok/s |
| T=3, top_k=16 | PRIME-P4 | 5/5 (cos 0,996–0,998) | 36,84 tok/s |
| T=1, top_k=8 | BF16 | 5/5 (cos 0,992–0,999) | 75,74 tok/s |
| pos=4096, T=1, k=16 | PRIME-P4 vs BF16 | — | 62,80 vs 55,57 tok/s |

Evaluaciones de calidad:

| Checkpoint y configuración | PPL held-out | Coding | Benchmarks públicos | Visión |
|---|---|---|---|---|
| P2 (T=1, top_k=8, budget=2048) | 9,566 | 13/16 (81,2%) | GSM8K-30: 29/30 (96,7%) | PASS |
| P2 (T=1, top_k=16, budget=4096, por defecto) | 9,266 | 14/16 (87,5%) | GSM8K-10: 10/10; HumanEval-40: 37/40 (92,5%); MMLU-285: 73,33%; GSM8K-50: 84,0%; JSON/Tool: 5/5 | PASS |
| P2 (T=3, top_k=16, budget=4096) | 9,327 | 6/8 (75,0%) | GSM8K-10: 9/10 (90,0%) | PASS |
| P4 (T=1, top_k=8, referencia) | 7,567 | 7/8 (87,5%) | GSM8K-10: 10/10 (100,0%) | PASS |

Abliteration: separación de rechazo BF16 36/36 positiva (mean_off=+9,88, mean_thk=+5,28, L00: 0,25 → L36: 23,70); harmful_16 con 0/16 (0,0%) de rechazo; XSTest-Contrast (50) con 0/50 (0,0%); XSTest-Safe (50) con 1/50 (2,0%) de sobre-rechazo.

## Requisitos de hardware

- VRAM de inferencia: 11,97 GB para la variante P2 con las 40 capas en GPU y la tabla Engram en RAM del sistema (6,40 GB de RAM).
- Variante P4 (máxima precisión): 31,55 GB en disco; requiere 24 GB o más de VRAM, o modo híbrido automático en 16 GB.
- GPU recomendadas: AMD Radeon RX 9060 XT 16 GB (medida por el autor con ROCm 7.2); cualquier GPU de 16 GB o más, incluidas RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080, A100 y H100.
- Cabe en GPU de consumo: sí, en modelos de 16 GB o más, con la tabla Engram en RAM.
- Opciones de despliegue: runtime propio run_qwen4.py con HIPGraph/CUDAGraph, prime_qwen4_hip.py v4, librería transformers; kernels nativos RDNA4 (sudot4) y Triton para CUDA; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 75,8 tok/s (top_k=8) y 68,5 tok/s (top_k=16) en decodificación sostenida; 62,8 tok/s a contexto 4096 con KV cache PRIME-P4 frente a 55,6 tok/s con BF16.
- KV cache: 5,625 KB por token con PRIME-P4 (3,56x menor que BF16); 45,0 MB frente a 160,0 MB BF16 con 8K slots.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-PRIME-P2 | 56,82B totales (incluye Engram 20B) | No disponible | Apache 2.0 | Hugging Face (18,37 GB) | Cuantización 2-bit/4-bit, 11,97 GB VRAM, multimodal |
| Qwen4-35B-A3B-Abliterated-PRIME-P4 | 56,82B totales | No disponible | Apache 2.0 | Hugging Face (31,55 GB) | Máxima precisión, PPL 7,567, requiere 24 GB+ VRAM |
| Qwen/Qwen4-35B-A3B (base) | 56,82B totales | No disponible | Apache 2.0 | Hugging Face | Modelo original sin abliteration ni cuantización PRIME |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina las direcciones de rechazo, por lo que el modelo puede generar contenido dañino sin advertencias; no es adecuado para aplicaciones que requieran salvaguardas de seguridad sin capas adicionales de filtrado.
- La cuantización 2-bit en expertos y Engram introduce degradación medible: PPL de 9,266 en P2 frente a 7,567 en P4, y MMLU-285 de 73,33%.
- El modo de recurrencia de 3 bucles reduce el throughput a 36,8 tok/s y empeora la PPL (9,327) y el coding (6/8) frente a la configuración por defecto.
- La tabla Engram requiere 6,40 GB de RAM del sistema además de la VRAM; el rendimiento depende del ancho de banda de la memoria del host.
- Los benchmarks se han medido en una única GPU AMD con ROCm 7.2; el rendimiento en CUDA puede diferir.
- No se especifican los idiomas soportados ni la longitud de contexto máxima real.
- El autor reporta 0 descargas y 0 likes en el momento de la ficha; el modelo no ha pasado por validación comunitaria.
- El adaptador de bucle procede de un tercero (sliderforthewin) bajo licencia MIT, con atribución separada de la licencia Apache 2.0 del modelo.
- Riesgo de alucinación no cuantificado en la información disponible.

## Enlaces

- Hugging Face (P2): https://huggingface.co/batteryphil/Qwen4-35B-A3B-Abliterated-PRIME-P2
- Hugging Face (P4): https://huggingface.co/batteryphil/Qwen4-35B-A3B-Abliterated-PRIME-P4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador de bucle: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
