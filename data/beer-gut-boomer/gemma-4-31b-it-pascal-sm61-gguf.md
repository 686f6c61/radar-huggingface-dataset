# Beer-Gut-Boomer/Gemma-4-31B-it-Pascal-sm61-GGUF

## Resumen

Gemma-4-31B-it-Pascal-sm61-GGUF es una reedición en formato GGUF de google/gemma-4-31B-it, publicada por el usuario Beer-Gut-Boomer dentro de su iniciativa "Pascal Factory". No es un modelo nuevo ni un ajuste fino: los pesos del modelo base de Google se mantienen sin cambios (sin LoRA ni RL) y únicamente se recuantizan y reorganizan para ejecutarse de forma óptima en GPUs NVIDIA Pascal (arquitectura sm_61, como GTX 1050 Ti, GTX 1080 Ti, Tesla P40 o Quadro P6000) y CPUs antiguas con AVX1.

El valor de esta publicación es operativo. Los GGUF comunitarios habituales están optimizados para Tensor Cores de Ampere/Hopper y CPUs con AVX2/AVX-512, lo que provoca penalizaciones de rendimiento y precisión en Pascal, que carece de Tensor Cores y tiene una tasa FP16 nativa de 1:64. Esta versión restringe las cuantizaciones a K-quants lineales de ancho par (Q4_K, Q6_K, Q8_0) y calibra la matriz de importancia con un corpus de código y tool calling de unos 630.000 tokens.

El modelo pesa 30,7 mil millones de parámetros y el repositorio ocupa 75,5 GB, lo que indica que incluye varios niveles de cuantización en el mismo repositorio. La fecha de publicación (diciembre de 2026) y el modelo base (Gemma 4) son recientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura del modelo base google/gemma-4-31B-it; detalles no disponibles en la información proporcionada) |
| Parametros totales | 30.697.345.596 (30,7 B) |
| Parametros activos | no disponible (no se indica que sea MoE en la información de este repositorio) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K, Q6_K, Q8_0 (K-quants lineales de ancho par; sin BF16, F16, IQ*, Q3_K, Q5_K ni MXFP4) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, ik_llama.cpp, sFNX y PolyStrata) |

## Arquitectura y entrenamiento

Esta publicación no entrena el modelo. La tarjeta describe explícitamente "zero gradient training" (do_lora = False): los pesos de google/gemma-4-31B-it se convierten sin aplicar LoRA ni RL, con el objetivo de evitar olvido catastrófico y deriva de comportamiento. La arquitectura interna es la del modelo base de Google; esta información no detalla si es denso o MoE ni sus mecanismos de atención, por lo que no es posible concretarlos aquí.

El proceso técnico aplicado tiene dos componentes. Primero, una calibración con llama-imatrix sobre un corpus propio verificado contra fugas de aproximadamente 630.000 tokens (40 % Python/C++17/CUDA orientado a sm_61, 25 % tool calling en JSON, 20 % matemáticas y razonamiento, 15 % prosa) que guía el redondeo de Q4_K y Q6_K para preservar los pesos críticos de sintaxis y esquemas de herramientas. Segundo, una auditoría estricta (pascal_gguf_audit.py con SHA256SUMS) que verifica que no existen tensores prohibidos y mantiene normas y routers en F32.

La motivación técnica es la microarquitectura Pascal: sin Tensor Cores, con FP16 nativo a 1:64, pero con instrucciones INT8 __dp4a rápidas. El bloque block_q4_K (144 B, con qs[128]) se alinea con líneas de caché de 128 B y desempaqueta los nibbles de 4 bits en dos operaciones de ALU antes de __dp4a, evitando tablas de búsqueda más costosas como las de IQ4_XS.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas (los idiomas no se detallan en la información disponible).
- Razonamiento y matemáticas: el corpus de calibración incluye un 20 % de matemáticas y razonamiento, lo que sugiere que se espera uso en estas tareas.
- Programación: el 40 % del corpus de calibración es código Python, C++17 y CUDA, por lo que la cuantización está optimizada para preservar capacidades de código.
- Tool calling y function calling: el 25 % del corpus corresponde a tool calling y JSON; la tarjeta menciona formación en formato JSON estricto de etiquetas tool_call en otras variantes de la colección, aunque en esta release se mantiene el modelo base sin ajuste.
- Modo conversacional (tag "conversational" en el Hub) y compatibilidad con endpoints.
- Capacidades de visión, audio o modo de razonamiento extendido: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia de programación en estaciones de trabajo antiguas: un desarrollador con una Quadro P6000 o GTX 1080 Ti puede ejecutar un modelo de 31 B en Q4_K (unos 18 GiB) dentro de la VRAM, usando el modelo para autocompletado, explicación de código y generación de pruebas donde el rendimiento en sm_61 es crítico.
- Agentes con tool calling en entornos con GPU Pascal: el corpus de calibración prioriza JSON y esquemas de herramientas, de modo que el modelo conserva mejor la sintaxis de llamadas a funciones al cuantizar, lo que resulta útil para pipelines de agentes que emiten JSON estructurado.
- Generación de código CUDA para tarjetas antiguas: el corpus incluye ejemplos de CUDA sm_61, lo que puede reducir errores de sintaxis en código específico para Pascal.
- Despliegue en servidores con Tesla P40: con 24 GB de VRAM por tarjeta y configuraciones de doble GPU (48 GB), el modelo puede servir en Q6_K (unos 25 GiB) o Q8_0 (unos 33 GiB) a través de llama.cpp o ik_llama.cpp.
- Sustitución de modelos más pequeños con mayor calidad: un usuario con hardware limitado puede optar por un 31 B cuantizado a Q4_K en lugar de un modelo de 7-13 B, ganando capacidad de razonamiento manteniendo la viabilidad de memoria.
- Investigación sobre cuantización: el repositorio sirve como referencia reproducible para estudiar el impacto de K-quants lineales y calibración imatrix en modelos de 31 B sobre hardware sin Tensor Cores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta del repositorio describe la metodología de cuantización y auditoría, pero no incluye cifras de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos o cuantizaciones.

## Requisitos de hardware

- VRAM estimada: Q4_K aproximadamente 18 GiB; Q6_K aproximadamente 25 GiB; Q8_0 aproximadamente 33 GiB (cifras indicadas en la tarjeta para las configuraciones de referencia).
- GPU recomendadas por la tarjeta: Quadro P6000 24 GB (Q4_K en una sola GPU), doble Quadro P6000 48 GB (Q6_K y Q8_0), Tesla P40; también GPUs de la gama GT 1030, GTX 1050 Ti, GTX 1070/1080, GTX 1080 Ti, Quadro P2000/P2200 y P5000 como objetivo general de la colección.
- Cabe en GPU de consumo: sí, en GTX 1080 Ti (11 GB) solo con cuantizaciones más agresivas o descarga parcial a RAM; en Q4_K se necesita una GPU de al menos 24 GB.
- Opciones de despliegue: llama.cpp, ik_llama.cpp (personalizado para sm_61), sFNX (Pascal-GP102-sFNX-Port) y PolyStrata (strata-poly) para ejecución con desbordamiento a RAM del host.
- Latencia y throughput: no disponibles.
- Requisito adicional: se mencionan hosts con CPU Ivy Bridge (AVX1 + F16C, sin AVX2/FMA/BMI2) como destino del pipeline, aunque las recetas concretas están en el documento ENGINE_MODEL_MATRIX.md del Space del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| Gemma-4-31B-it-Pascal-sm61-GGUF | 30,7 B | no disponible | Q4_K, Q6_K, Q8_0 | Apache 2.0 | GGUF optimizado para NVIDIA Pascal sm_61 y CPUs AVX1 |
| google/gemma-4-31B-it (modelo base) | 30,7 B | no disponible | safetensors originales | Apache 2.0 | Modelo instructivo oficial de Google |
| GGUF comunitarios estándar de Gemma 4 31B | 30,7 B | no disponible | múltiples (incluye IQ*, Q5_K, BF16) | según autor | Orientados a Ampere/Hopper y CPUs AVX2/AVX-512 |

La alternativa principal es el modelo base en formato original: misma calidad de referencia, pero requiere conversión y no está optimizado para Pascal. Los GGUF comunitarios convencionales suelen ofrecer más variedad de cuantizaciones, pero la tarjeta del autor sostiene que tienen penalizaciones en sm_61 y AVX1. No hay datos de rendimiento publicados para cuantificar la diferencia.

## Limitaciones y advertencias

- Al no aplicarse ajuste alguno, los sesgos y riesgos de alucinación son los del modelo base google/gemma-4-31B-it; esta información no documenta sesgos específicos.
- Los idiomas soportados no se detallan en el repositorio; no se puede confirmar el nivel de calidad en español.
- La licencia declarada es Apache 2.0, pero conviene verificar las condiciones de la licencia del modelo base de Google antes de uso comercial, ya que la tarjeta no reproduce el texto completo.
- La longitud de contexto no está documentada en esta información; los experimentos con contextos largos deben validarse empíricamente.
- El repositorio ocupa 75,5 GB porque incluye varias cuantizaciones; la descarga completa puede ser inviable en conexiones lentas, por lo que conviene descargar solo el fichero GGUF necesario.
- La popularidad es baja (0 likes, 4564 descargas) y el autor no es el desarrollador original del modelo, por lo que el soporte y las actualizaciones dependen de un único mantenedor.
- Las recetas de motor y los scripts asociados (PolyStrata, sFNX) son proyectos de terceros con su propia madurez y soporte limitados.
- No hay benchmarks publicados que confirmen que la recuantización a Q4_K conserve la calidad del modelo original en todas las tareas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Gemma-4-31B-it-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Guía de arquitectura Pascal sm_61 (Space): https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide
- Colección completa Pascal Factory: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Colección GP102 Flagship: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-gp102-flagship-tier-1148-gb-6b28a1b89c724b64abd44f31
- Estudio económico: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/economics.html
- Artículo de filosofía: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/philosophy.html
- Monitor en la nube en vivo: https://hypo30285.github.io/pascal-factory-monitor/
- Repositorio Pascal-GP102-sFNX-Port: https://github.com/Hypo30285/Pascal-GP102-sFNX-Port
- Repositorio PolyStrata: https://github.com/Hypo30285/PolyStrata-on-13-year-old- (URL truncada en la información disponible)
- Matriz de motores y modelos: https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide/blob/main/ENGINE_MODEL_MATRIX.md
