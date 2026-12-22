# Beer-Gut-Boomer/Qwen3-14B-Pascal-sm61-GGUF

## Resumen

Qwen3-14B-Pascal-sm61-GGUF es una recuantización en formato GGUF del modelo Qwen/Qwen3-14B, publicada por el usuario Beer-Gut-Boomer dentro de su colección "Pascal Factory". El objetivo no es entrenar un modelo nuevo, sino producir pesos cuantizados de precisión controlada orientados específicamente a GPUs NVIDIA Pascal (`sm_61`: GTX 1050 Ti, 1060, 1070, 1080, 1080 Ti, Tesla P40, Quadro P6000) y a hosts x86 heredados con AVX1/F16C. El repositorio ocupa 21,2 GB e incluye variantes Q4_K (8,12 GiB) y Q6_K (11,64 GiB) en GGUF v3 estándar.

La relevancia de esta ficha radica en que documenta un pipeline de cuantización poco habitual: upcast a BF16 con escalas en FP64, adaptación QAT-LoRA con STE simulando Q4_K, calibración `llama-imatrix` sobre el maestro BF16 y cuantización lineal final orientada a las instrucciones `dp4a` (INT8×4) de Pascal. El autor afirma que este proceso mitiga la pérdida de precisión de cuantizaciones upstream tipo FP4/FP8 y permite ejecutar el modelo a 60-130+ tok/s en GPUs de 120-300 dólares.

Al estar construido sobre Qwen3-14B, hereda la licencia Apache 2.0 del modelo base y es compatible con motores estándar como Ollama, llama.cpp y LM Studio, sin formatos propietarios ni tensores F64 en disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3-14B; detalles finos no disponibles en la ficha) |
| Parametros totales | No disponible (el recuento del Hub no esta verificado; el modelo base se denomina 14B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K, Q6_K, Q8_0; fallback automatico a Q4_1/Q8_0 cuando `ne[0] % 256 != 0 && ne[0] % 32 == 0`; routers, norms, SSM y matrices sensibles en F32 o Q8_0 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (pesos base); tooling GNU AGPL-3.0-or-later |
| Formato de pesos | GGUF v3 estandar (sin F64 en disco) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/Qwen3-14B, un transformer de la familia Qwen3. La model card no detalla la arquitectura interna (número de capas, cabezas de atención, tipo de atención o si incorpora componentes SSM/Mamba-2), aunque menciona que se mantienen en F32 los estados SSM/Mamba-2, routers, norms y controladores de bucle, lo que sugiere que el autor trabaja con variantes que incluyen esos componentes. No se especifican tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO en la información disponible.

El proceso de recuantización se describe en cuatro etapas: (1) upcast sin pérdida a BF16 maestro, dequantizando entradas NVFP4/MXFP4/FP8 con escalas en FP64 y `NVIDIA_TF32_OVERRIDE=0`; (2) adaptación QAT-LoRA con STE simulando Q4_K (grupo 32) durante 40-64 pasos SFT sobre datos de código y razonamiento, con merge en FP64; (3) calibración `llama-imatrix` en BF16/F32 sobre un corpus de tres dominios (código, Python y general); y (4) cuantización lineal de pasada única con auditoría final. El autor afirma que este enfoque recupera error de redondeo de checkpoints upstream FP4/FP8 y que `IQ4_NL` degrada la divergencia KL 3,2× respecto a Q8_0 mientras cuesta 9 operaciones ALU por lookup en Pascal.

## Capacidades

- Generación de texto conversacional e instrucciones generales, según el autor orientado a "general instruction following".
- Asistencia en programación (coding assistance), con datos de calibración específicos de código y Python.
- Soporte de tool calling / function calling, mencionado explícitamente en los usos sugeridos.
- Chat local de contexto largo (long-context chat), aunque la longitud exacta de contexto no se detalla.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de razonamiento y modo "thinking": no se detallan en la ficha, aunque el modelo base Qwen3 las incorpora habitualmente; no se confirma su presencia efectiva en esta recuantización.
- Visión y audio: no disponibles.
- Ejecución en GPUs Pascal mediante instrucciones `dp4a` (IDP4A, INT8×4) y soporte de tensor-split en configuraciones de doble tarjeta.

## Casos de uso

- Asistencia de programación en estación de trabajo local: el modelo puede integrarse en editores o CLIs sobre una GTX 1080 Ti (11 GB) con el archivo Q4_K de 8,12 GiB, ofreciendo sugerencias de código y refactorizaciones sin depender de la nube.
- Chat conversacional multi-turno en hardware heredado: con Q4_K y `llama.cpp` u Ollama, se puede desplegar un asistente local en equipos con Pascal o x86 con AVX1/F16C, aprovechando el formato GGUF estándar.
- Agentes con tool calling en entornos con presupuesto limitado: el soporte de function calling permite construir pipelines de automatización (consulta de APIs, ejecución de comandos) sobre GPUs de 120-300 dólares, con throughput declarado de 60-130+ tok/s.
- Servicio de inferencia en Tesla P40 o Quadro P6000: con Q6_K (11,64 GiB) y cabecera KV, estas tarjetas de 16-24 GB pueden servir múltiples peticiones concurrentes mediante `llama.cpp` o `pf-engine`.
- Despliegue con tensor-split en doble GTX 1080 Ti: usando `-sm row -ts 1,1` en `llama.cpp`, se reparte el modelo entre dos tarjetas de 11 GB para disponer de 22 GB agregados y ejecutar el Q6_K con margen.
- Evaluación comparativa de cuantizaciones: investigadores pueden usar este repo para medir el impacto de QAT-LoRA + imatrix frente a cuantizaciones estándar (Q4_K_M, IQ4_NL) en tareas de código y razonamiento sobre Pascal.
- Integración en pipelines de CI/CD para generación de documentación o revisión de código: el formato GGUF v3 estándar permite invocar el modelo desde scripts con `llama-cli` o mediante la API compatible de Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta cifras de rendimiento declaradas por el autor (60-130+ tok/s en GTX 1080 Ti, P40 y P6000) y una comparación cualitativa de divergencia KL entre IQ4_NL y Q8_0 (0,0095 frente a 0,0030 en "Inkling-2-Mini"), sin tablas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K ocupa 8,12 GiB en disco, por lo que con cabecera KV se recomienda una tarjeta de 11-12 GB (GTX 1080 Ti, TITAN Xp). Q6_K ocupa 11,64 GiB, recomendado para 16 GB (Quadro P5000, doble GTX 1080) o más.
- GPUs recomendadas por el autor: GT 1030, GTX 1050 Ti, 1060, 1070, 1080, 1080 Ti (simple o doble), Tesla P40, Quadro P6000, Quadro P5000, TITAN Xp.
- Cabe en GPU consumer: sí, en GTX 1080 Ti (11 GB) con Q4_K y en configuraciones de doble GTX 1080/1080 Ti con Q6_K mediante tensor-split.
- Opciones de despliegue: `pf-engine` / `strata-poly` (herramientas propias del autor), Ollama (`ollama run hf.co/Beer-Gut-Boomer/Qwen3-14B-Pascal-sm61-GGUF`), `llama.cpp` (`llama-cli -m ... -ngl 99`), LM Studio. Compatible con endpoints estándar.
- Latencia y throughput estimados: 60-130+ tok/s según el autor en GTX 1080 Ti, Tesla P40 y Quadro P6000; no se aportan mediciones independientes.
- Nota de precisión: el autor indica que el modelo cabe en VRAM Pascal (`<=44,5 GiB`) con tensor-split de una o dos tarjetas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen3-14B-Pascal-sm61-GGUF (este) | No disponible (base 14B) | No disponible | GGUF v3 (Q4_K, Q6_K) | Apache 2.0 | Cuantizacion optimizada para Pascal sm_61 con QAT-LoRA e imatrix |
| Qwen/Qwen3-14B (upstream) | 14B (segun denominacion) | No disponible en esta ficha | Safetensors (BF16/FP8 segun checkpoint) | Apache 2.0 | Modelo base original de Qwen |
| Cuantizaciones GGUF estandar de Qwen3-14B (p. ej. Q4_K_M, IQ4_NL) | 14B | No disponible | GGUF | Apache 2.0 | Cuantizacion generica sin optimizacion Pascal ni QAT |

La comparativa se limita a lo que la información proporcionada permite afirmar: el modelo base es Qwen/Qwen3-14B y las alternativas naturales son sus cuantizaciones GGUF estándar. No se dispone de datos de benchmarks que permitan comparar rendimiento numérico entre ellas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al heredar Qwen3-14B, arrastra los sesgos del modelo base, no evaluados aquí.
- Riesgo de alucinación: no se han publicado evaluaciones específicas para esta recuantización; el proceso QAT-LoRA e imatrix busca preservar fidelidad, pero no elimina el riesgo inherente del modelo base.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados en la ficha; conviene verificar la model card de Qwen/Qwen3-14B antes de usarlo en producción multilingüe o con contextos extensos.
- Restricciones de licencia: los pesos base son Apache 2.0 (uso comercial permitido), pero el tooling asociado (`pf-engine`, `strata-poly`) se distribuye bajo GNU AGPL-3.0-or-later, lo que puede afectar a integraciones que enlacen con esas herramientas.
- Caveats de producción: las cifras de rendimiento (60-130+ tok/s) y las afirmaciones sobre mejora de fidelidad proceden del propio autor y no están verificadas de forma independiente. El proceso QAT-LoRA se describe como adaptación de 40-64 pasos SFT, no como un reentrenamiento completo; los beneficios deben validarse en la tarea concreta.
- El repositorio tiene 594 descargas y 0 likes en el momento de la consulta, lo que indica una adopción limitada y poca validación comunitaria.
- El autor advierte que el recuento de parámetros del Hub no está verificado; no deben inferirse tamaños de pesos ni VRAM a partir de él.
- Requiere GPUs Pascal o arquitecturas compatibles para aprovechar las optimizaciones `dp4a`; en GPUs más modernas funcionará como GGUF estándar, pero sin las ventajas específicas descritas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Qwen3-14B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Guía de arquitectura Pascal sm_61: https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide
- Colección completa Pascal Factory: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Colección GP104 Mid-Range (8-16 GB): https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-gp104-mid-range-tier-816-gb-6b28a1b99c724b64abd44f47
- Estudio económico: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/economics.html
- Documento de filosofía: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/philosophy.html
- Monitor cloud en vivo: https://hypo30285.github.io/pascal-factory-monitor/
