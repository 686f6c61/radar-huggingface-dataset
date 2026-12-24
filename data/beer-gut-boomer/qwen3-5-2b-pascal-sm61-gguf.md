# Beer-Gut-Boomer/Qwen3.5-2B-Pascal-sm61-GGUF

## Resumen

Qwen3.5-2B-Pascal-sm61-GGUF es una cuantizacion GGUF del modelo base Qwen/Qwen3.5-2B, publicada por el usuario Beer-Gut-Boomer dentro del proyecto "Pascal Factory". No se trata de un modelo nuevo, sino de una redistribucion optimizada del checkpoint original de Qwen, cuantizado con el algoritmo llama-imatrix y orientado especificamente a GPU NVIDIA Pascal (compute capability sm_61) y a hosts antiguos con AVX1.

El problema que resuelve es doble: por un lado, los GGUF comunitarios convencionales suelen estar ajustados a Tensor Cores Ampere/Hopper y a instrucciones AVX2/AVX-512, lo que penaliza su rendimiento en tarjetas como GT 1030, GTX 1050 Ti, GTX 1080 Ti o Tesla P40; por otro, la ausencia de calibracion especifica para codigo y tool calling degrada la precision en cargas de trabajo estructuradas. Esta release aplica una calibracion imatrix sobre un corpus de aproximadamente 630 000 tokens (40 % Python/C++17/CUDA, 25 % tool calls y JSON, 20 % matematicas, 15 % prosa) y restringe los pesos a cuantizaciones K-quant lineales de ancho par.

Con 1 942 653 248 parametros totales y un repositorio de 3,3 GB que incluye varias cuantizaciones, el modelo se posiciona en el segmento de inferencia local de 2 a 4 GB de VRAM, con foco en texto, razonamiento, codigo y llamadas a herramientas. La licencia Apache 2.0 y la compatibilidad con llama.cpp lo hacen directamente desplegable en entornos de desarrollo e investigacion con hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen/Qwen3.5-2B (detalles de capas no disponibles) |
| Parametros totales | 1 942 653 248 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K, Q6_K, Q8_0 (K-quants lineales de ancho par) con normas y routers en F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no incluido en esta release) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al checkpoint Qwen/Qwen3.5-2B, un transformer de 1 942 653 248 parametros. Esta publicacion no entrena pesos con gradiente: el autor indica explicitamente `do_lora = False`, de modo que no se aplicaron ajustes LoRA ni refuerzo por RL sobre el modelo base, con el objetivo de evitar olvido catastrofico y deriva de comportamiento. El proceso se limita a conversion y cuantizacion.

La innovacion tecnica esta en el pipeline de cuantizacion. Primero se genera una matriz de importancia con `llama-imatrix` sobre un corpus de calibracion de unos 630 000 tokens ya filtrado contra fugas, con la distribucion citada de codigo, tool calling, matematicas y prosa. Despues se cuantiza exclusivamente a K-quants lineales de ancho par (Q4_K, Q6_K, Q8_0), evitando formatos como BF16, F16, IQ*, Q3_K, Q5_K y MXFP4, y se mantienen normas y routers en F32. El motivo es especifico para Pascal: sm_61 carece de Tensor Cores y tiene una tasa nativa FP16 de 1:64, mientras que las instrucciones INT8 `__dp4a` son rapidas; ademas, `block_q4_K` (144 bytes, `qs[128]`) encaja con lineas de cache de 128 bytes y se desempaqueta en dos operaciones de ALU antes de `__dp4a`, sin las tablas de busqueda del formato IQ4_XS.

El autor publica dos puertas de auditoria: `pascal_quantize.py` para el proceso y `pascal_gguf_audit.py` para verificar que no aparezcan tensores prohibidos, junto con `SHA256SUMS`. La release ademas menciona pipelines complementarios (LoRA de codigo en "Worker Bees", QAT-LoRA falso Q4_K y GRPO con recompensas verificadas por compilador y `DFlash2` para borradores especulativos) que, segun la model card, se aplican a modelos MoE flagships y no a este base model.

## Capacidades

- Generacion de texto conversacional, con soporte de turnos multiples segun el tag `conversational` y el pipeline `text-generation`.
- Codigo en Python, C++17 y CUDA, con calibracion imatrix especifica para preservar pesos sensibles a sintaxis.
- Tool calling y salida JSON estructurada, reforzados mediante la calibracion sobre etiquetas tool_call/JSON.
- Razonamiento y matematicas, presentes en el corpus de calibracion y, segun la model card, con etiquetas think en el proceso de RL de pipelines relacionados.
- Inferencia en hardware Pascal (sm_61) y en hosts con AVX1 sin AVX2, FMA ni BMI2.
- Ejecucion mediante llama.cpp y derivados (`ik_llama.cpp`, `sFNX`).
- Compatibilidad con endpoints del Hub (`endpoints_compatible`).
- Capacidades de vision, audio o multimodalidad: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en estacion de trabajo antigua: con cuantizacion Q4_K (unos 1,2-1,5 GB de pesos) puede ejecutarse en una GTX 1050 Ti de 4 GB y servir autocompletado y generacion de funciones Python o C++ sin depender de la nube.
- Servidor de desarrollo con GPU Tesla P40 o Quadro P5000: las cuantizaciones Q6_K y Q8_0 permiten mayor fidelidad numerica en un unico GPU, con latencia baja para peticiones interactivas de un solo usuario.
- Agente con tool calling en local: la calibracion orientada a JSON y etiquetas tool_call reduce el riesgo de salidas mal formadas al invocar APIs o funciones internas en un bucle multi-paso.
- Generacion de codigo CUDA para sm_61: el corpus de calibracion incluye un 40 % de Python, C++17 y CUDA, lo que hace al modelo especialmente adecuado para tareas de microoptimizacion dirigidas a GPU Pascal.
- Pruebas de integracion en CI sin GPU moderna: al ser un GGUF compatible con llama.cpp y no requerir AVX2, puede ejecutarse en runners antiguos para validar prompts, plantillas y contratos de salida JSON.
- Homelab con presupuesto de memoria de 2-6 GB: la philosofia del proyecto "Starter HomeLab" encaja con modelos de 2 B en GPUs de gama baja como la GT 1030 (2 GB) con Q4_K.
- Prototipado de pipelines especulativos: la model card documento variantes de borrador y `DFlash2` para aceleracion por decodificacion especulativa en `sFNX`, util en entornos que quieran medir aceptacion de borradores con modelos de 2 B.
- Evaluacion academica de cuantizacion: al no aplicar fine-tuning sobre los pesos base, sirve como referencia limpia para medir el impacto aislado de imatrix y K-quants en un modelo Qwen3.5-2B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,2-1,5 GB para Q4_K, 1,8-2,2 GB para Q6_K y 2,2-2,6 GB para Q8_0, calculados sobre 1 942 653 248 parametros y el overhead de normas y routers en F32; no se han publicado mediciones oficiales.
- GPU objetivo segun el autor: Tier 0 y Tier 1 de Pascal, es decir, GT 1030 (2 GB) para Q4_K y GTX 1050 Ti (4 GB) para Q8_0.
- GPUs compatibles por familia: sm_61 completo (GT 1030, GTX 1050 Ti, Quadro P2000/P2200, GTX 1070/1080, Quadro P5000, GTX 1080 Ti, Tesla P40, Quadro P6000).
- Cabe en GPU de consumo: si, en tarjetas de 2 GB o superiores con las cuantizaciones adecuadas.
- Hosts con AVX1 sin AVX2: soportados segun el diseño del pipeline, aunque el rendimiento en CPU no se detalla.
- Opciones de despliegue: llama.cpp, ik_llama.cpp con soporte sm_61, `Pascal-GP102-sFNX-Port` y `PolyStrata` (`strata-poly`) para ejecucion fuera de VRAM con RAM del host.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-Pascal-sm61-GGUF (esta release) | 1 942 653 248 | no disponible | Sin benchmarks publicados; optimizado para sm_61 con imatrix | Apache 2.0 | Hugging Face, formato GGUF |
| Qwen/Qwen3.5-2B (modelo base) | 1 942 653 248 | no disponible | Pesos completos sin cuantizar; sin benchmarks en la informacion disponible | Apache 2.0 | Hugging Face |
| Otros GGUF comunitarios de Qwen3.5-2B para Ampere/Hopper | 1 942 653 248 | no disponible | Sin datos comparativos; orientados a Tensor Cores y AVX2/AVX-512 | Apache 2.0 en el base | Hugging Face |

## Limitaciones y advertencias

- El autor declara explicitamente que no se ha aplicado fine-tuning ni RL sobre los pesos, por lo que la calidad conversacional es la del modelo base Qwen3.5-2B sin refuerzos propios.
- La ventana de contexto no se documenta en la informacion proporcionada; no debe asumirse ningun valor en produccion sin verificarlo en el modelo base.
- Los idiomas soportados no se listan; el corpus de calibracion es mayoritariamente ingles tecnico (Python, C++, CUDA, JSON, prosa), lo que sugiere que el rendimiento en otros idiomas no ha sido optimizado.
- El riesgo de alucinacion es el inherente a un modelo de 2 B; la cuantizacion Q4_K introduce, ademas, degradacion numerica adicional.
- La cuantizacion imatrix prioriza codigo, tool calling y matematicas sobre prosa general; textos creativos o conversacion abierta pueden verse ligeramente penalizados.
- La release esta disenada para sm_61 y hosts AVX1; ejecutarla en GPUs modernas con Tensor Cores o CPUs AVX2/AVX-512 es posible pero no aprovecha las optimizaciones previstas.
- Se recomienda validar la integridad con `SHA256SUMS` y ejecutar `pascal_gguf_audit.py` antes de desplegar en entornos sensibles.
- Con 0 likes y 3 122 descargas en el momento de la consulta, la release es reciente y tiene poca validacion de la comunidad; conviene realizar pruebas propias antes de produccion.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y la atribucion correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Qwen3.5-2B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Guia de arquitectura sm_61: https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide
- Guia de arquitectura (blob): https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide/blob/main/ENGINE_MODEL_MATRIX.md
- Coleccion completa Pascal Factory: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Coleccion Starter HomeLab (2-6 GB): https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-starter-homelab-tier-26-gb-6b28a1ba8bb41edf8ce0929f
- Estudio economico: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/economics.html
- Articulo de filosofia: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/philosophy.html
- Monitor en la nube: https://hypo30285.github.io/pascal-factory-monitor/
- Pascal-GP102-sFNX-Port: https://github.com/Hypo30285/Pascal-GP102-sFNX-Port
- PolyStrata (strata-poly): https://github.com/Hypo30285/PolyStrata-on-13-year-old-Z420-with-RTX-1050Ti-4GB
