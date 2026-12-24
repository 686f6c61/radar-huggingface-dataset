# Beer-Gut-Boomer/Qwen3.8-27B-Pascal-GP102-GGUF

## Resumen

Qwen3.8-27B-Pascal-GP102-GGUF es una conversión a formato GGUF del modelo Qwen/Qwen3.8-27B, publicada por el usuario Beer-Gut-Boomer dentro del proyecto "Pascal Factory". El objetivo declarado del autor no es entrenar un nuevo modelo, sino ofrecer una cuantización específicamente adaptada al hardware NVIDIA Pascal (`sm_61`), desde tarjetas de gama baja como GT 1030 o GTX 1050 Ti hasta las GP102 de 24 GB como Quadro P6000 o GTX 1080 Ti, y también a equipos con CPU Ivy Bridge sin AVX2. El modelo pesa 27.320.697.856 parámetros (unos 27,3 mil millones) y se distribuye bajo licencia Apache 2.0, con un tamaño de repositorio de 38,8 GB.

La propuesta técnica del release se basa en tres decisiones: cuantización lineal K-quant exclusivamente en formatos de ancho de bits par (`Q4_K`, `Q6_K`, `Q8_0`) con normas y routers en F32, calibración `imatrix` con un corpus de unos 630K tokens orientado a código y llamadas a herramientas, y una auditoría que garantiza cero tensores BF16, F16, IQ*, Q3_K, Q5_K o MXFP4. Esto responde a una limitación concreta de Pascal: no tiene Tensor Cores y su tasa nativa de FP16 es de 1:64, pero sí dispone de INT8 `__dp4a`. El release es relevante para quienes mantienen flotas de GPU de hace casi una década o servidores con teselas Tesla P40 y necesitan inferencia local rápida sin cambiar de hardware.

El autor indica que no se aplicó ningún fine-tuning ni LoRA al modelo base: `do_lora = False`, sin gradiente actualizado, para evitar olvido catastrófico o deriva de comportamiento. Conviene tener en cuenta que este es un GGUF de terceros y no un lanzamiento oficial de Qwen, lo que conviene verificar antes de usarlo en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no detallada en la información disponible; se trata de un GGUF conversión de Qwen/Qwen3.8-27B) |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K, Q6_K, Q8_0 (linear K-quants de ancho par; normas y routers en F32) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (librería `gguf`; compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo procede del checkpoint `Qwen/Qwen3.8-27B` de Qwen y se convierte a GGUF mediante un pipeline propio del autor. No se especifica en la información disponible la arquitectura interna del modelo base (tipo de atención, número de capas, uso de decodificación especulativa, etc.). Lo que sí se detalla es el proceso de cuantización: primero se aplica calibración con `llama-imatrix` sobre un corpus de aproximadamente 630K tokens revisado frente a fugas de datos, compuesto por un 40% de Python, C++17 y CUDA para `sm_61`, un 25% de `<tool_call>` y JSON, un 20% de matemáticas y razonamiento, y un 15% de prosa. Esta calibración sirve para que el redondeo de `Q4_K` y `Q6_K` preserve los pesos con mayor sensibilidad en sintaxis de código y esquemas de herramientas.

A continuación, la cuantización se restringe a K-quants lineales de ancho de bits par, con `block_q4_K` de 144 bytes y `qs[128]` alineado con las líneas de caché de 128 bytes de la GPU. El autor subraya que una descompresión lineal de nibbles de 4 bits requiere dos operaciones ALU antes de una instrucción `__dp4a`, frente a las nueve operaciones que exigen las tablas de búsqueda de `IQ4_XS` o los caminos adicionales de `Q5_K`. La auditoría `pascal_gguf_audit.py` verifica que no haya tensores `BF16`, `F16`, `IQ*`, `Q3_K`, `Q5_K` ni `MXFP4`, y se acompaña de sumas SHA256. Las recetas de motores de inferencia recomendados para `sm_61` son builds personalizados de `ik_llama.cpp` y `llama.cpp`, además de `Pascal-GP102-sFNX-Port` y `PolyStrata` (`strata-poly`) para los casos en que los pesos superan la VRAM.

## Capacidades

- Generación de texto y conversación multi-turno, con la etiqueta de pipeline `text-generation` y `conversational`.
- Generación de código Python, C++17 y CUDA, reforzada por la calibración `imatrix` centrada en un 40% de código.
- Formato estructurado y llamadas a herramientas: el corpus de calibración incluye un 25% de `<tool_call>` y JSON, y la etiqueta incluye `endpoints_compatible`.
- Razonamiento matemático básico, presente en un 20% del corpus de calibración; el autor menciona el uso de etiquetas think en RL para modelos MoE emblemáticos, aunque no se confirma que aplique a este release concreto.
- Compatibilidad con llama.cpp, al ser un archivo GGUF estándar.
- Multilingüe: no disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo con Pascal: el modelo se puede cargar con un build personalizado de llama.cpp o `ik_llama.cpp` en tarjetas como Quadro P6000 de 24 GB o GTX 1080 Ti, donde las cuantizaciones `Q4_K` y `Q6_K` encajan en VRAM y aprovechan `__dp4a`.
- Servidores con Tesla P40: el autor contempla el despliegue en tarjetas de datacenter Pascal de 24 GB para atender cargas internas de procesamiento de texto sin amortizar hardware Ampere u Hopper.
- Asistencia de código en entornos sin GPU moderna: gracias a la calibración con corpus de Python, C++17 y CUDA y a la alineación de `block_q4_K` con líneas de caché de 128 bytes, el modelo es apto para autocompletado y explicación de código en equipos heredados.
- Automatización con salida JSON: el 25% de `<tool_call>` y JSON en el corpus `imatrix` lo hace adecuado para tareas de extracción de campos, generación de esquemas y calificación de respuestas estructuradas.
- Completado de razón o cadena de pensamiento en servidores con RAM host abundante: para los casos en que los pesos superan la VRAM, la receta `PolyStrata` permite descargar capas a memoria del sistema.
- Repositorio para replicar la cuantización: el release documenta el pipeline completo (`pascal_quantize.py`, `pascal_gguf_audit.py`, `llama-imatrix`, sumas SHA256), lo que resulta útil para quienes quieran aplicar el mismo método a otros modelos base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 38,8 GB e incluye varias cuantizaciones; para un modelo de 27,3B parámetros, `Q4_K` rondaría aproximadamente 15-16 GB, `Q6_K` alrededor de 22-24 GB y `Q8_0` cerca de 29 GB. El autor clasifica este release como "Tier 4 (GP102 / GP104 Dual o 24 GB Single)" y menciona la franja de 11-48 GB en la colección de GP102.
- GPU recomendadas: Quadro P6000 24 GB, GTX 1080 Ti (en configuración dual), Tesla P40, QC P5000 y P2200; también se citan GT 1030, GTX 1050 Ti, GTX 1070/1080 y Quadro P2000 para la familia `sm_61`.
- En GPU de consumo: sí, en GTX 1070/1080 y GTX 1080 Ti con cuantizaciones `Q4_K`; una GTX 1050 Ti de 4 GB queda fuera salvo en modos con gran descarga a RAM host (la guía del autor menciona `PolyStrata` para una estación RTX 1050 Ti de 4 GB).
- Opciones de despliegue: builds personalizados de `ik_llama.cpp` y `llama.cpp` (`sm_61`), `Pascal-GP102-sFNX-Port` y `PolyStrata` (`strata-poly`) para el modo fuera de VRAM. No se indican recetas oficiales de vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B-Pascal-GP102-GGUF | 27,3B | No disponible | Apache 2.0 | Hugging Face, GGUF para `sm_61` |
| Qwen/Qwen3.8-27B (base) | 27,3B | No disponible | Apache 2.0 | Hugging Face, pesos completos |
| GGUF comunitarios de Qwen3.8-27B | 27,3B | No disponible | Apache 2.0 | Hugging Face, cuantizaciones orientadas a Ampere/Hopper y AVX2 |

La diferencia con el modelo base y con otros GGUF comunitarios reside en el público objetivo: la variante de Pascal Factory restringe los tipos de cuantización a K-quants lineales de ancho par y calibra el `imatrix` con un corpus de código y llamadas a herramientas, mientras que otros GGUF estándar suelen usar formatos como `Q5_K`, `IQ*` o `MXFP4` y están optimizados para Tensor Cores y CPU `AVX2`/`AVX-512`. No se dispone de datos de rendimiento comparativo ni de la longitud de contexto para elaborar una comparativa más detallada.

## Limitaciones y advertencias

- Es un release de terceros: la conversión a GGUF y la cuantización no las ha realizado Qwen, por lo que conviene validar el comportamiento antes de usarlo en producción.
- La información disponible no detalla la arquitectura interna, el contexto máximo ni los idiomas soportados; el modelo puede tener limitaciones en lenguas distintas del inglés o el chino que no se han documentado.
- Riesgo de alucinación propio de un modelo de 27B en tareas de conocimiento factual y generación libre; no se han publicado evaluaciones de fiabilidad en la información disponible.
- No se han publicado benchmarks (MMLU, HumanEval, GSM8K ni similares) en este release; las afirmaciones de mejora se apoyan en el método de calibración, no en medidas.
- La cuantización introduce pérdida de precisión: `Q4_K` es más compacta pero con mayor error que `Q8_0`, y los casos con salida JSON estricta o código sensible a sintaxis pueden verse afectados.
- El modelo está pensado para hardware Pascal y CPU sin AVX2: no es la opción óptima en GPUs Ampere, Hopper o Blackwell, donde otros GGUF y motores aprovecharían Tensor Cores.
- Licencia Apache 2.0: permite uso comercial y modificaciones, con las obligaciones habituales de atribución y avisos; conviene revisarla antes de redistribuir el archivo.
- El repositorio ocupa 38,8 GB, por lo que la descarga completa puede ser pesada para entornos con ancho de banda limitado; seleccionar solo la cuantización necesaria.

## Enlaces

- Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Qwen3.8-27B-Pascal-GP102-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Guía de arquitectura Pascal sm_61: https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide
- Colección completa Pascal Factory: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Colección GP102 Flagship (11-48 GB): https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-gp102-flagship-tier-1148-gb-6b28a1b89c724b64abd44f31
- Estudio económico: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/economics.html
- Artículo de filosofía del proyecto: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/philosophy.html
- Monitor en vivo: https://hypo30285.github.io/pascal-factory-monitor/
- Matriz de motores y modelos: https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide/blob/main/ENGINE_MODEL_MATRIX.md
- Pascal-GP102-sFNX-Port: https://github.com/Hypo30285/Pascal-GP102-sFNX-Port
- PolyStrata: https://github.com/Hypo30285/PolyStrata-on-13-year-old-Z420-with-RTX-1050Ti-4GB
