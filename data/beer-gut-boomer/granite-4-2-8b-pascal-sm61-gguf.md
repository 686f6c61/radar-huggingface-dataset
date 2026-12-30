# Beer-Gut-Boomer/Granite-4.2-8B-Pascal-sm61-GGUF

## Resumen

Granite-4.2-8B-Pascal-sm61-GGUF es una redistribución en formato GGUF del modelo base ibm-granite/granite-4.2-8b de IBM, publicada por el usuario Beer-Gut-Boomer dentro de su proyecto "Pascal Factory". El objetivo no es crear un modelo nuevo, sino adaptar los pesos de un modelo de 8.000 millones de parámetros para que funcionen de forma eficiente en GPUs NVIDIA Pascal (arquitectura sm_61, GP104: GTX 1070, GTX 1080, Quadro P4 y P5000), carentes de Tensor Cores y con una tasa nativa de FP16 muy baja (1:64) pero con soporte rápido de INT8 mediante la instrucción `__dp4a`.

El repositorio ofrece tres cuantizaciones lineales: Q4_K_M (4,81 GiB), Q6_K (6,81 GiB) y Q8_0 (8,70 GiB), todas verificadas para no contener tensores BF16, F16, IQ*, Q3_K, Q5_K ni MXFP4, y con normas y routers en F32. La model card describe además un ajuste LoRA de 140 pasos sobre 3.783 ejemplos de programación y tool calling, una calibración imatrix con un corpus de aproximadamente 630.000 tokens y una auditoría de seguridad con SHA256SUMS.

Es relevante ahora porque el ecosistema de modelos abiertos suele optimizarse para Ampere, Hopper y CPUs AVX2/AVX-512, dejando sin soporte práctico a un parque abundante de GPUs Pascal de 8 a 16 GB y estaciones de trabajo con CPUs Ivy Bridge (AVX1+F16C). Esta release cubre ese hueco con cuantizaciones estrictamente lineales, compatibles con llama.cpp y con drivers 580 LTS y CUDA 12.6 a 12.9.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de ibm-granite/granite-4.2-8b; detalles de arquitectura no disponibles en la informacion proporcionada) |
| Parametros totales | 8B segun el nombre del modelo base; recuento sin verificar en el repo |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens segun la model card; presupuesto de razonamiento (think) de 8.192 |
| Tipos de cuantizacion | Q4_K_M, Q6_K y Q8_0 (lineales, sin BF16/F16/IQ*/Q3_K/Q5_K/MXFP4); normas y routers en F32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3 (safetensors no disponible; el repo distribuye exclusivamente GGUF) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a ibm-granite/granite-4.2-8b, un transformer denso de aproximadamente 8.000 millones de parámetros. La model card de esta redistribución no detalla la arquitectura interna del modelo base (número de capas, dimensiones, atención lineal o estándar, etc.), por lo que esos datos figuran como no disponibles. Los pesos se ofrecen en GGUF v3 con cuantizaciones lineales Q4_K, Q6_K y Q8_0, y en el repo se mencionan normas, routers y SSM en F32, lo que sugiere presencia de módulos de tipo SSM en el modelo base, aunque no se confirma en la información disponible.

Sobre el modelo base, el autor aplica tres pasos documentados: primero, un ajuste LoRA supervisado de 140 pasos sobre las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`, con rango 16, alpha 32 y tasa de aprendizaje 2e-5 con planificación coseno) usando 3.783 ejemplos verificados de programación y llamadas a herramientas con etiquetas tool_call; después fusiona el adaptador en BF16. En segundo lugar, calibra una imatrix de llama.cpp con un corpus propio de aproximadamente 630.000 tokens compuesto por un 40 % de Python, C++17 y CUDA sm_61, un 25 % de tool calling y JSON, un 20 % de matemáticas y razonamiento y un 15 % de prosa. Por último, cuantiza estrictamente a formatos lineales y audita el resultado con `pascal_gguf_audit.py` y sumas SHA256. Destaca que la cuantización se declara como "Tier-1 · Pascal Requant Only": solo requantización directa, sin imatrix en FP64 ni fusión de adaptadores DoRA en precisión alta, a diferencia de los niveles superiores que describe la propia model card.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Programación: el LoRA de ajuste se entrenó específicamente sobre ejemplos de código verificados y de llamadas a herramientas.
- Tool calling / function calling: soporte explícito mediante etiquetas tool_call presentes en el conjunto de entrenamiento y en la calibración imatrix.
- Razonamiento multietapa: la model card menciona un presupuesto de razonamiento (think) de 8.192 tokens, es decir, modo de pensamiento con etiquetas think.
- Idiomas: no se especifican idiomas soportados en la información disponible.
- Visión y audio: no disponibles.

## Casos de uso

- Asistencia a la programación en estaciones de trabajo antiguas: el ajuste LoRA sobre código verificado y la calibración imatrix con un 40 % de Python, C++17 y CUDA permiten usar el modelo con llama.cpp en una GTX 1080 para autocompletado, explicación y refactorización de código en Q4_K_M (4,81 GiB), que cabe cómodamente en 8 GB de VRAM.
- Llamadas a herramientas locales en agentes: con soporte de tool calling y 32.768 tokens de contexto, el modelo puede orquestar agentes que invocan APIs o ejecutan scripts en un flujo local sin depender de servicios en la nube.
- Chat conversacional en contextos largos: los 32.768 tokens de ventana permiten gestionar conversaciones multiturno o resumir documentos extensos en un servidor con Quadro P5000 o Pascal, manteniendo el modelo en Q6_K (6,81 GiB) para mayor fidelidad.
- Inferencia en GPUs de gama media con cuantización Q8_0: para entornos donde la precisión pesa más que la latencia y se dispone de 16 GB (p. ej., dos GTX 1070 o una tarjeta de 16 GB), Q8_0 (8,70 GiB) ofrece la menor pérdida frente al modelo base.
- Pipeline de CI/CD para revisión de código: el modelo puede integrarse en scripts de análisis que evaluaron pull requests generando comentarios o sugerencias, dado su ajuste específico en código y su licencia Apache-2.0 sin restricciones comerciales.
- Razonamiento matemático y de lógica de nivel intermedio: la calibración incluye un 20 % de matemáticas y razonamiento; el modo think con 8.192 tokens permite problemas que requieren cadenas de razonamiento largas.
- Prototipado docente o de laboratorio en hardware de bajo coste: el repositorio está pensado para equipos con AVX1/F16C sin AVX2, por lo que sirve para enseñar cuantización y despliegue de LLM en un aula con hardware heterogéneo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni equivalentes para esta cuantización, por lo que no se pueden presentar comparativas numéricas fiables.

## Requisitos de hardware

- VRAM estimada (según el tamaño declarado de cada archivo): Q4_K_M 4,81 GiB, Q6_K 6,81 GiB, Q8_0 8,70 GiB, más la sobrecarga de contexto KV (aumenta con la ventana de 32.768 tokens; no se proporcionan cifras exactas).
- GPU recomendadas por la model card: tier GP104 de gama media con 8–16 GB, es decir, GTX 1070 (8 GB), GTX 1080 (8 GB), Quadro P4 (8 GB) y Quadro P5000 (16 GB); la documentación menciona además otras tarjetas sm_61 como GT 1030, GTX 1050 Ti, Quadro P2000/P2200, GTX 1080 Ti, Tesla P40 y Quadro P6000.
- Encaje en GPU de consumo: sí, en GP104 (GTX 1070/1080) con Q4_K_M y Q6_K; Q8_0 requiere una tarjeta de 16 GB o repartir capas en CPU.
- Entorno software: driver NVIDIA 580 LTS (o nvdriver P2P), CUDA 12.6 a 12.9 (siempre inferior a 13.0) y GGUF v3 estándar.
- Opciones de despliegue: llama.cpp (formato GGUF nativo, con calibración llama-imatrix en la cadena de producción del autor); vLLM, Ollama y TGI no se mencionan explícitamente en la información disponible, aunque al ser GGUF estándar son compatibles en principio con llama.cpp y Ollama.
- Latencia y throughput: no disponibles. El autor argumenta que las cuantizaciones lineales con `__dp4a` INT8 son más rápidas en Pascal que las cuantizaciones IQ* o con tensores BF16/F16, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Granite-4.2-8B-Pascal-sm61-GGUF (este repo) | 8B (sin verificar) | 32.768 | Apache-2.0 | GGUF Q4_K_M/Q6_K/Q8_0, optimizado para sm_61 | Ajuste LoRA en código y tool calling, auditoría de formato |
| ibm-granite/granite-4.2-8b (modelo base) | 8B | 32.768 (según esta ficha) | Apache-2.0 | Pesos originales (BF16) | No optimizado para Pascal; requiere conversión |
| Otras cuantizaciones GGUF de Granite-4.2-8B de la comunidad | 8B | 32.768 | Apache-2.0 | GGUF Q4_K_M, Q5_K, Q8_0, IQ* | Orientadas a Ampere/Hopper y CPUs AVX2; pueden incluir IQ* o Q5_K, no aptas para sm_61 según el autor |

No se dispone de datos de rendimiento comparativo (benchmarks) en la información proporcionada, por lo que la comparativa se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias

- Los benchmarks no están publicados: no hay evidencia cuantitativa del impacto del LoRA, la imatrix y la cuantización sobre la precisión respecto al modelo base.
- La optimización es específica de Pascal sm_61 y CPUs AVX1+F16C; en Ampere, Hopper o GPUs modernas no ofrece ventajas sobre cuantizaciones estándar y puede rendir peor.
- El repositorio solo incluye Q4_K_M, Q6_K y Q8_0; no hay cuantizaciones de menor tamaño (Q3_K, Q2_K) ni de mayor precisión (BF16/F16), lo que puede ser limitante en equipos con menos de 6 GB de VRAM.
- La etiqueta "idiomas soportados" no está disponible; no se puede asumir un rendimiento multilingüe fiable sin evaluación.
- El recuento de parámetros es el nominal ("8B") y no está verificado; no debe inferirse VRAM exacta a partir de él, sino del tamaño real de cada archivo.
- Riesgo de alucinación inherente a un modelo de 8B, acentuado por la cuantización Q4_K_M; para tareas críticas se recomienda Q6_K o Q8_0.
- La calibración imatrix se hizo con un corpus predominantemente de código (40 %) y tool calling (25 %); el rendimiento en prosa o idiomas distintos del inglés no está validado.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías sobre la calidad ni sobre la eliminación de sesgos del modelo base.
- La modalidad Tier-1 (solo requantización directa) implica que no se aplicó calibración en FP64 ni fusión de adaptadores en alta precisión, a diferencia de los niveles 2–4 del propio autor; la ganancia del ajuste LoRA puede no reflejarse al máximo en Q4_K_M.
- El repositorio depende de un perfil de drivers y CUDA muy concretos (580 LTS, CUDA 12.6–12.9); versiones superiores a CUDA 13.0 no están soportadas según la model card.
- La model card contiene enlaces de apoyo económico del autor; no afectan a la licencia ni a la calidad técnica, pero conviene tenerlos presentes como contexto del proyecto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Granite-4.2-8B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Guía visual de la arquitectura sm_61 y buscador de GPU: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/index.html
- Espacio del proyecto Pascal Factory: https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide
- Documentación del pipeline FP64: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/training.html
- Colección "Pascal Factory GP104 Mid-Range Tier (8–16 GB)": https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-gp104-mid-range-tier-816-gb-6b28a1b99c724b64abd44f47
- Colección completa "sm_61 Suite": https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
