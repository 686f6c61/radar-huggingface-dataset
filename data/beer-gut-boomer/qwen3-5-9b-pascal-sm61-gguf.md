# Beer-Gut-Boomer/Qwen3.5-9B-Pascal-sm61-GGUF

## Resumen
Repositorio GGUF de `Qwen/Qwen3.5-9B` publicado por el usuario Beer_Gut_Boomer dentro de su colección "Pascal Factory", orientado a acelerar la inferencia del modelo base en GPU NVIDIA Pascal (`sm_61`: GTX 1050 Ti, GTX 1070/1080, Quadro P5000, Tesla P40). El paquete no es un modelo nuevo, sino una receta de cuantización y ajuste fino reproducible: LoRA SFT de 120 pasos sobre 3.783 ejemplos verificados de código y llamadas a herramientas, calibración con `llama-imatrix` sobre un corpus de unos 630 mil tokens y cuantización K-quant estricta (`Q4_K`, `Q6_K`, `Q8_0`) con auditoría que garantiza la ausencia de tensores `BF16`, `F16`, `IQ*`, `Q3_K`, `Q5_K` y `MXFP4`.

La motivación técnica es concreta: las GPU Pascal carecen de Tensor Cores y presentan una tasa nativa FP16 muy baja (1:64), mientras que sí disponen de instrucciones INT8 `__dp4a` rápidas. Al restringir los pesos a K-quants lineales (`block_q4_K` de 144 bytes, alineado con líneas de caché de 128 bytes) se evita el coste de las tablas de búsqueda de `IQ4_XS` y el tráfico adicional de máscaras de `Q5_K`, usando dos operaciones ALU para desempaquetar los nibbles de 4 bits antes de `__dp4a`.

El repositorio ocupa 22,7 GB, se distribuye bajo licencia Apache 2.0 y está etiquetado para `text-generation` y modo conversacional. No se han publicado datos de contexto, idiomas ni benchmarks en la información disponible; además, el recuento de parámetros está marcado como no verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (depende del modelo base Qwen/Qwen3.5-9B; el paquete solo documenta cuantización GGUF) |
| Parámetros totales | No disponible (recuento sin verificar en el Hub) |
| Parámetros activos | No disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K, Q6_K, Q8_0 (restringidos a K-quant lineales de ancho de bits par; se prohíben BF16, F16, IQ\*, Q3_K, Q5_K y MXFP4 en los pesos; normas y routers en F32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con `llama.cpp`, `ik_llama.cpp` y PolyStrata) |

## Arquitectura y entrenamiento
El artefacto hereda la arquitectura de `Qwen/Qwen3.5-9B`, que no se detalla en la información disponible. Sobre ese modelo base se aplica un LoRA SFT de 120 pasos sobre las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`) con rango 16, `lora_alpha` 32, tasa de aprendizaje 2e-5 y planificación coseno. El conjunto de entrenamiento contiene 3.783 ejemplos de código y llamadas a herramientas, verificados por ejecución y con solapamiento cero respecto a los conjuntos de evaluación `coding_eval_v1`; tras entrenar, el adaptador se fusiona en BF16.

La cuantización se calibra con `llama-imatrix` usando un corpus propio de aproximadamente 630 mil tokens con la siguiente composición: 40 % de código Python/C++17/CUDA para `sm_61`, 25 % de llamadas a herramientas y JSON, 20 % de matemáticas y razonamiento, y 15 % de prosa. La importancia de activaciones guía el redondeo de `Q4_K` y `Q6_K` hacia pesos sensibles a sintaxis, esquemas de herramientas y salidas estructuradas. El resultado se pasa por `pascal_gguf_audit.py` con comprobación de `SHA256SUMS` y verificación de cero tensores no permitidos. Para otros modelos de la colección (MoE dispersos como `Q4R 35B`, `Gemma-4-26B-A4B`, `Flint-v1.1` y `Ornith-1.5-35B`) se emplean además técnicas de QAT-LoRA con cuantización simulada, GRPO con recompensa de ejecución y destilación de borradores `DFlash2`; esta ficha, específica del 9B, no documenta el uso de esas técnicas sobre el modelo base.

## Capacidades
- Generación de texto conversacional, con etiqueta `conversational` en el Hub.
- Generación de código en Python, C++17 y CUDA para `sm_61`, reforzada mediante LoRA y calibración `imatrix` específica.
- Llamadas a herramientas y function calling con formato JSON y etiquetas `tool_call`, reforzadas en el conjunto de ajuste fino.
- Razonamiento y matemáticas, presentes en un 20 % del corpus de calibración, con etiquetas think mencionadas por la model card.
- Salidas estructuradas en JSON, entrenadas junto a los ejemplos de tool calling.
- No se documentan capacidades de visión, audio, agentes multi-paso o multilingüismo específico; deben considerarse no disponibles.

## Casos de uso
- Ejecución en GPU Pascal con presupuesto de VRAM ajustado: el formato lineal `Q4_K`/`Q6_K`/`Q8_0` está pensado para GTX 1070/1080 (8 GB), GTX 1080 Ti (11 GB) y Quadro P5000 (16 GB), de modo que el modelo cabe en la GPU sin descarga a RAM huésped.
- Generación de código en estaciones de trabajo antiguas: los ejemplos de código CUDA `sm_61`, Python y C++17 que sirvieron de ajuste fino hacen al modelo adecuado para asistencia de código en equipos con GPU Pascal o CPU Ivy Bridge (`AVX1+F16C`), donde otros paquetes optimizados para `AVX2`/`AVX-512` rinden mal.
- Asistentes con tool calling: la combinación de LoRA con ejemplos `<tool_call>` y calibración con un 25 % de JSON refuerza el formato de esquemas, útil para agentes que invocan APIs externas mediante `llama.cpp`.
- Despliegue en servidores con hardware heredado: Tesla P40 y Quadro P6000 pueden servir el GGUF con motores de la colección aptos para `sm_61`, aprovechando `__dp4a` para INT8 en lugar de Tensor Cores inexistentes.
- Calibración y benchmarking reproducibles: el audit gate y los `SHA256SUMS` permiten usar el paquete como referencia auditable de cuantización en estudios de rendimiento entre `GP108` y `GP102`.
- Sistemas que requieren descarga parcial a RAM: con PolyStrata (`strata-poly`) se puede servir el modelo en configuraciones de 4-16 GB de VRAM combinando memoria de GPU y del sistema, tal como documenta el autor.
- Uso comercial bajo Apache 2.0: la licencia permite integrar el paquete en productos sin restricciones de uso comercial, siempre que se cumpla la atribución de la licencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta la auditoría de cuantización (cero tensores prohibidos) y una evaluación `coding_eval_v1` mencionada como conjunto retenido sin resultados numéricos. No se ofrecen datos de MMLU, HumanEval, GSM8K, latencia ni throughput.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el repositorio ocupa 22,7 GB y el recuento de parámetros está marcado como no verificado, por lo que no se puede derivar una cifra fiable.
- GPU recomendadas en la documentación del autor:
  - GTX 1070/1080 y Quadro P4 (8 GB): perfil `Q4_K`, inferencia completamente en VRAM.
  - GTX 1080 Ti (11 GB): perfil `Q6_K`.
  - Quadro P5000 (16 GB): perfil `Q8_0`.
  - Tesla P40 y Quadro P6000: fuera del tier 3, pero dentro del ecosistema `sm_61` de la colección.
  - GPU orientadas a Tensor Cores (Ampere, Hopper) no son el objetivo; el paquete está optimizado para Pascal.
- Despliegue: `llama.cpp` e `ik_llama.cpp` con soporte `sm_61`, el puerto `Pascal-GP102-sFNX-Port` para ejecución en KM/sFNX, y PolyStrata (`strata-poly`) cuando los pesos exceden la VRAM disponible en una combinación de 4-16 GB más RAM huésped.
- Latencia y throughput: no disponibles; el autor no publica medidas numéricas en la información proporcionada.

## Comparativa con modelos similares

| Aspecto | Qwen3.5-9B-Pascal-sm61-GGUF | GGUF convencional de Qwen3.5-9B (típico) | Modelos de 9B cuantizados en Q4_K_M (referencia genérica) |
|---|---|---|---|
| Parámetros | No disponible (recuento sin verificar) | No disponible | No disponible |
| Contexto | No disponible | No disponible | No disponible |
| Rendimiento | Sin benchmarks publicados | Sin benchmarks en esta ficha | Sin benchmarks en esta ficha |
| Licencia | Apache 2.0 | Sufijo de licencia no indicado en esta ficha | Variable |
| Disponibilidad | GGUF auditable, 6.276 descargas, 2 likes | No disponible | No disponible |

No se dispone de más información sobre modelos alternativos concretos en los datos proporcionados para elaborar una comparativa con cifras verificables.

## Limitaciones y advertencias
- Ausencia de benchmarks y de especificaciones de contexto e idiomas complica la evaluación antes de producción.
- El recuento de parámetros está sin verificar; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El modelo es una cuantización con ajuste LoRA de un modelo base; las cuantizaciones K-quant lineales pueden introducir degradación en tareas muy sensibles aunque la calibración `imatrix` la mitiga.
- Riesgo de alucinación no cuantificado; no hay datos de evaluación de fidelidad en la información disponible.
- Las capacidades en idiomas distintos del inglés o del castellano no están documentadas; la ficha no garantiza cobertura multilingüe.
- El despliegue en hardware distinto de Pascal (`sm_61`) o de CPUs con `AVX2`/`AVX-512` no está optimizado; en estos entornos la ganancia de rendimiento se reduce o desaparece.
- Requiere motores compatibles con `llama.cpp` y con el perfil K-quant lineal empleado; configuraciones con tipos de tensor distintos del perfil auditado pueden dejar de estar cubiertas por el historial `SHA256SUMS`.
- El uso comercial está permitido por la licencia Apache 2.0 del paquete, pero el repo no documenta holgura adicional sobre las condiciones del modelo base Qwen3.5-9B, que debe verificarse en su propia ficha.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Qwen3.5-9B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Hub Space del autor (guía de arquitectura `sm_61`): https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide
- Colección completa del autor: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Colección GP104 de rango medio (8-16 GB): https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-gp104-mid-range-tier-816-gb-6b28a1b99c724b64abd44f47
- Estudio económico: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/economics.html
- Documento de filosofía: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/philosophy.html
- Monitor en vivo del pipeline: https://hypo30285.github.io/pascal-factory-monitor/
- Matriz de motores y modelos: https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide/blob/main/ENGINE_MODEL_MATRIX.md
- Pascal-GP102-sFNX-Port (motor de inferencia): https://github.com/Hypo30285/Pascal-GP102-sFNX-Port
- PolyStrata (descarga controlada en GPU de 4-16 GB): https://github.com/Hypo30285/PolyStrata-on-13-year-old-Z420-with-RTX-1050Ti-4GB
