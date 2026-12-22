# Beer-Gut-Boomer/Qwen3-8B-Pascal-sm61-GGUF

## Resumen

Qwen3-8B-Pascal-sm61-GGUF es una recuantización en formato GGUF del modelo Qwen/Qwen3-8B, publicada por el usuario Beer-Gut-Boomer dentro de su proyecto "Pascal Factory". El objetivo no es crear un modelo nuevo, sino ofrecer pesos optimizados específicamente para GPUs NVIDIA Pascal (arquitectura sm_61: GT 1030, GTX 1050 Ti, 1060, 1070, 1080, 1080 Ti, Tesla P40, Quadro P6000) y hosts x86 antiguos con AVX1/F16C, que carecen de Tensor Cores y penalizan las cuantizaciones no lineales basadas en tablas de búsqueda.

El modelo conserva la arquitectura y el conocimiento del Qwen3-8B original (modelo de 8B parámetros de la familia Qwen3 de Alibaba), pero sus pesos se han recuantizado con un pipeline de cuatro etapas que incluye upcast a BF16 en FP64, adaptación QAT con LoRA y estimador straight-through sobre Q4_K, calibración con llama-imatrix en BF16 y cuantización lineal final a Q4_K, Q6_K y Q8_0. Se publican tres ficheros GGUF estándar v3 (4,60 GiB, 6,54 GiB y 8,11 GiB) compatibles con Ollama, llama.cpp y LM Studio.

Es relevante ahora porque permite ejecutar un modelo de 8B con contexto largo y capacidades de tool calling en hardware Pascal de segunda mano, un nicho con abundante parque instalado (especialmente GTX 1080 Ti y Tesla P40) que normalmente queda excluido de los flujos optimizados para Ampere o superiores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-8B; no se detalla en la model card) |
| Parametros totales | 8B (modelo base Qwen/Qwen3-8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K, Q6_K, Q8_0 (fallback automatico a Q4_1/Q8_0 cuando ne[0] % 256 != 0 y ne[0] % 32 == 0) |
| Idiomas soportados | No disponibles en la model card |
| Licencia | Apache 2.0 (pesos base); tooling AGPL-3.0-or-later |
| Formato de pesos | GGUF v3 estandar (sin F64 en disco, sin BF16/F16 en trunks, sin IQ*/Q3_K/Q5_K) |
| Tamano del repositorio | 20,7 GB |
| Ficheros publicados | qwen3-8b-PF-Q4_K.gguf (4,60 GiB), qwen3-8b-PF-Q6_K.gguf (6,54 GiB), qwen3-8b-PF-Q8_0.gguf (8,11 GiB) |
| Modelo base | Qwen/Qwen3-8B |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-8B original de Alibaba, un transformer denso de 8B parámetros. La model card de esta recuantización no describe cambios arquitectónicos: el trabajo se centra exclusivamente en el proceso de cuantización. Según el autor, el pipeline consta de cuatro etapas: (1) upcast sin pérdida a BF16 maestro, desquantizando entradas NVFP4/MXFP4/FP8 con escalas en FP64 y sin intermedios F16; (2) adaptación QAT con LoRA sobre Q4_K simulado mediante straight-through estimator, fusionada en FP64 shard a shard; (3) calibración con llama-imatrix sobre el maestro BF16/F32 con un corpus de tres dominios (código, Python y general); y (4) cuantización lineal de una sola pasada con normas, routers y tensores SSM/PLE en F32.

El autor indica que el proceso se ejecutó en cómputo cloud efímero (GPU sm_75, CPU Xeon AVX2) y que la inferencia privada se realiza en local sobre GPUs Pascal. No se especifican datos de entrenamiento adicionales, número de tokens, ni si hubo RLHF o DPO más allá de lo que ya incorpora el modelo base.

## Capacidades

- Generación de texto conversacional e instrucciones generales (heredadas de Qwen3-8B).
- Asistencia de programación y generación de código.
- Tool calling / function calling, según la model card ("tool-calling").
- Razonamiento multi-paso y uso en agentes, según la model card.
- Chat de contexto largo en local (la model card menciona "local long-context chat", pero no concreta la ventana).
- Capacidades multilingües: no disponibles en la model card (dependen del modelo base).
- Etiquetas think heredadas de Qwen3 (modo de razonamiento), no mencionadas explícitamente en esta recuantización.

## Casos de uso

- Asistencia de programación en estaciones de trabajo con GTX 1080 Ti o Tesla P40: el fichero Q8_0 (8,11 GiB) cabe en una GTX 1080 Ti de 11 GB con margen para KV cache, permitiendo autocompletado y generación de código en local sin depender de la nube.
- Agentes con tool calling en entornos aislados: el modelo soporta function calling y puede integrarse en pipelines de automatización con llama.cpp u Ollama, manteniendo los datos privados fuera de servicios externos.
- Chat de contexto largo en homelab: la model card lo recomienda para "local long-context chat"; con Q4_K (4,60 GiB) cabe en una GTX 1060 6 GB o Quadro P2200, dejando espacio para KV cache.
- Despliegue en hardware de segunda mano para prototipado: equipos con GT 1030 2 GB o GTX 1050 Ti 4 GB pueden usar el Q4_K con tensor splitting o descarga parcial a RAM (PolyStrata), lo que permite experimentar con un 8B sin comprar GPU nueva.
- Servicio interno de atención al usuario en PYMEs con infraestructura antigua: un Tesla P40 de 24 GB puede servir varias instancias Q6_K o Q8_0 simultáneamente para conversaciones multi-turno.
- Evaluación comparativa de cuantizaciones: el repositorio publica tres niveles (Q4_K, Q6_K, Q8_0) con checksums SHA-256, útil para medir el impacto de la cuantización en calidad y latencia sobre Pascal.
- Recuantización reproducible: investigadores pueden usar el pipeline descrito (upcast FP64, QAT-LoRA, imatrix BF16, cuantización lineal) como referencia para adaptar otros modelos a sm_61.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparativas numéricas frente a otras cuantizaciones del Qwen3-8B.

## Requisitos de hardware

- VRAM estimada para inferencia (según fichero y GPU sugerida por el autor, incluyendo headroom de KV):
  - Q4_K (4,60 GiB): GTX 1060 6 GB o Quadro P2200 (5-6 GB).
  - Q6_K (6,54 GiB): GTX 1070, GTX 1080 o Quadro P4000 (8 GB).
  - Q8_0 (8,11 GiB): GTX 1080 Ti (11 GB) o TITAN Xp (12 GB).
- GPU recomendadas: familia Pascal sm_61 (GT 1030, GTX 1050 Ti, 1060, 1070, 1080, 1080 Ti, Tesla P40, Quadro P6000). El autor indica que el motor recomendado admite hasta 44,5 GiB en VRAM con tensor-split de una o dos tarjetas.
- Cabe en GPU consumer: sí, en GTX 1060 6 GB (Q4_K), GTX 1070/1080 8 GB (Q6_K) y GTX 1080 Ti 11 GB (Q8_0). En GT 1030 2 GB o GTX 1050 Ti 4 GB requeriría descarga parcial a RAM.
- Opciones de despliegue: Ollama (`ollama run hf.co/Beer-Gut-Boomer/Qwen3-8B-Pascal-sm61-GGUF`), llama.cpp (`llama-cli -m qwen3-8b-PF-Q4_K.gguf -ngl 99`), LM Studio y el motor propio pf-engine / strata-poly. Para doble GTX 1080 Ti: `-sm row -ts 1,1`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizaciones | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen3-8B-Pascal-sm61-GGUF (este) | 8B | No disponible | Q4_K, Q6_K, Q8_0 | Apache 2.0 | Recuantización para Pascal sm_61 |
| Qwen/Qwen3-8B (base) | 8B | No disponible en esta ficha | Safetensors BF16 | Apache 2.0 | Modelo original de Alibaba |
| Otras cuantizaciones GGUF de Qwen3-8B (p. ej. de terceros) | 8B | No disponible | Q4_K_M, Q5_K_M, IQ4_XS, etc. | Apache 2.0 | Cuantización generalista para múltiples arquitecturas |

La diferencia clave frente a otras cuantizaciones GGUF de Qwen3-8B es la exclusión deliberada de cuantizaciones IQ*, Q3_K y Q5_K, y el uso de cuantizaciones lineales con normas en F32, orientadas a evitar degradación silenciosa en sm_61. No se dispone de datos de rendimiento comparativos publicados.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; hereda los del Qwen3-8B base.
- Riesgo de alucinación: no evaluado en esta recuantización; el autor prioriza "reliability & recovery" pero no publica métricas.
- Limitaciones de contexto o idioma: la model card no especifica la ventana de contexto ni los idiomas soportados; deben consultarse en la ficha del modelo base Qwen/Qwen3-8B.
- Restricciones de licencia: los pesos base son Apache 2.0 (uso comercial permitido), pero el tooling asociado (Pascal Factory) es AGPL-3.0-or-later, lo que puede afectar a quien redistribuya herramientas derivadas.
- Caveat de producción: el repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un proyecto personal sin validación externa publicada. El pipeline QAT-LoRA modifica los pesos respecto al original, por lo que el comportamiento puede diferir del Qwen3-8B oficial.
- Los ficheros son GGUF v3 estándar, pero el autor recomienda su propio motor (pf-engine) para el mejor rendimiento; en Ollama/llama.cpp/LM Studio funcionan, aunque no se garantiza el mismo rendimiento que en el motor propietario.
- El repositorio ocupa 20,7 GB, lo que puede ser problemático en discos pequeños si se descargan los tres ficheros completos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Qwen3-8B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Space de la guía de arquitectura sm_61: https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide
- Colección completa Pascal Factory: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Colección GP104 Mid-Range (8-16 GB): https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-gp104-mid-range-tier-816-gb-6b28a1b99c724b64abd44f47
- Estudio económico: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/economics.html
- Documento de filosofía: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/philosophy.html
- Monitor cloud en vivo: https://hypo30285.github.io/pascal-factory-monitor/
