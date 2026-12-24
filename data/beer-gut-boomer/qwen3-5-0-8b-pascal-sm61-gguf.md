# Beer-Gut-Boomer/Qwen3.5-0.8B-Pascal-sm61-GGUF

## Resumen

Qwen3.5-0.8B-Pascal-sm61-GGUF es una distribucion cuantizada en formato GGUF del modelo base Qwen/Qwen3.5-0.8B, publicada por el usuario Beer-Gut-Boomer dentro de su proyecto "Pascal Factory". Su proposito no es mejorar el modelo original, sino adaptarlo a GPUs NVIDIA Pascal (arquitectura sm_61, familia GP108-GP102) y a equipos con CPU antiguas AVX1 sin AVX2, donde las cuantizaciones comunitarias habituales rinden mal o directamente no son eficientes. El modelo base tiene 772.845.888 parametros (unos 0,8B) y esta orientado a generacion de texto conversacional.

La relevancia practica de esta ficha radica en que demuestra un flujo de cuantizacion muy especifico: K-quants lineales de ancho de bits par (Q4_K, Q6_K y Q8_0), calibracion con matriz de importancia (imatrix) sobre un corpus centrado en codigo y tool calling, y una auditoria que garantiza la ausencia de tensores problemticos para Pascal. El repo ocupa 0,8 GB, lleva unas 1470 descargas y se distribuye con licencia Apache 2.0, la misma del modelo base.

No se trata de un modelo nuevo ni de un fine-tuning: es una conversion para inferencia local de bajo consumo, pensada para tarjetas de 2 GB de VRAM como la GT 1030 o la Quadro P400, y para estaciones de trabajo con Quadro P2000/P2200, GTX 1050 Ti, GTX 1070/1080 o Tesla P40.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-0.8B; detalles de atencion no disponibles) |
| Parametros totales | 772.845.888 (aproximadamente 0,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K, Q6_K y Q8_0 (K-quants lineales de ancho par; normas y routers en F32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repositorio | 0,8 GB |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Perfil de hardware objetivo | NVIDIA Pascal sm_61 (GT 1030, P400, GTX 1050 Ti, P2000/P2200, GTX 1070/1080, Tesla P40) y CPU AVX1+F16C |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura y los pesos del Qwen3.5-0.8B original, un transformer de aproximadamente 772,8 millones de parametros orientado a generacion de texto conversacional. Segun la model card, no se aplico ningun fine-tuning: se indica explicitamente `do_lora = False`, es decir, no hubo actualizaciones LoRA ni RL sobre el checkpoint, con el objetivo declarado de evitar deriva de comportamiento y borrado catastrofico. Los detalles internos de atencion, composicion del dataset original y proceso de entrenamiento (RLHF, DPO, etc.) no estan disponibles en la informacion proporcionada.

La innovacion de esta distribucion esta en el pipeline de cuantizacion. En primer lugar, se calibro una matriz de importancia con `llama-imatrix` sobre un corpus de unos 630K tokens compuesto por un 40% de codigo Python, C++17 y CUDA para sm_61, un 25% de tool calling y JSON, un 20% de matematicas y razonamiento y un 15% de prosa, para que el redondeo de Q4_K y Q6_K preserve los pesos sensibles a sintaxis, esquemas de herramientas y salidas estructuradas. En segundo lugar, se restringieron las cuantizaciones a K-quants lineales de bits pares, justificandolo porque Pascal sm_61 carece de Tensor Cores, tiene una tasa nativa de FP16 de 1:64 y dispone de instrucciones `__dp4a` para INT8; el bloque `block_q4_K` (144 bytes, `qs[128]`) alinea con lineas de cache GPU de 128 bytes y se desempaqueta en dos operaciones ALU antes del `__dp4a`, evitando tablas de lookup de IQ4_XS y el trafico de bitmasks de Q5_K. Finalmente, una auditoria verifico cero tensores BF16, F16, IQ*, Q3_K, Q5_K y MXFP4, con sumas SHA256 publicadas.

## Capacidades

- Generacion de texto conversacional multirrondo (pipeline `text-generation`, etiqueta `conversational`).
- Generacion de codigo, con enfasis en Python, C++17 y CUDA sm_61 segun el corpus de calibracion.
- Soporte de tool calling y function calling con salidas JSON estructuradas; la model card menciona etiquetas think para razonamiento.
- Razonamiento matematico basico (presente en el corpus de calibracion con un 20%).
- Inferencia local en hardware antiguo gracias a cuantizaciones Q4_K, Q6_K y Q8_0 compatibles con llama.cpp y variantes para sm_61.
- Capacidades multilingues: no disponibles (no se declaran idiomas en los metadatos).
- Capacidades de vision, audio o agentes: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente local en una GT 1030 o Quadro P400 de 2 GB: el modelo cabe en VRAM con Q4_K y permite ejecutar un chatbot de texto sin conexion en un equipo de escritorio de bajo coste.
- Autocompletado o generacion de codigo en estaciones de trabajo antiguas: la calibracion imatrix prioriza sintaxis Python, C++17 y CUDA, por lo que el modelo es adecuado para asistencia de codigo en entornos sin GPU moderna.
- Formateo de tool calling en pipelines ligeros: la calibracion sobre un 25% de tool calling y JSON busca mantener la estructura de invocaciones a funciones en produccion con un modelo de 0,8B.
- Prototipado y educación sobre cuantizacion: sirve como referencia reproducible del flujo imatrix mas K-quants lineales y auditoria de tensores, con scripts y chequeos publicados.
- Inferencia en servidores con Tesla P40 o Quadro P6000: los Q6_K y Q8_0 permiten mayor fidelidad cuando hay mas de 2 GB de VRAM disponible.
- Despliegue con PolyStrata en configuraciones con menos VRAM que pesos: la model card indica PolyStrata como motor recomendado cuando los pesos exceden la VRAM de una sola tarjeta.
- Generacion de texto en CPU AVX1 con F16C: el perfil de cuantizacion evita formatos que dependen de instrucciones modernas mal soportadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el pipeline de cuantizacion, las cuantizaciones producidas y las auditorias de integridad (por ejemplo, cero tensores BF16, F16, IQ*, Q3_K, Q5_K y MXFP4), pero no incluye metricas de MMLU, HumanEval, GSM8K ni comparativas numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada: con Q8_0 por debajo de 1 GiB segun la model card, lo que permite ejecutarlo en tarjetas de 2 GB; Q4_K y Q6_K reducen aun mas el consumo.
- GPU objetivo declaradas: NVIDIA Pascal sm_61, incluyendo GT 1030, P400/P620, GTX 1050 Ti, Quadro P2000/P2200, GTX 1070/1080, Tesla P40 y Quadro P6000.
- Cabe en GPU de consumo: si, en GPUs de 2 GB o mas; el modelo esta disenado para el tier de 2 GB.
- Procesadores: tambien se menciona soporte para Ivy Bridge con AVX1 y F16C, sin AVX2, FMA ni BMI2.
- Motores de despliegue recomendados: llama.cpp personalizado para sm_61, ik_llama.cpp, el port Pascal-GP102-sFNX y PolyStrata (strata-poly) cuando los pesos exceden la VRAM de una sola GPU. La compatibilidad con vLLM, TGI u Ollama no se indica en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Objetivo |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Pascal-sm61-GGUF | 772.845.888 | no disponible | GGUF (Q4_K, Q6_K, Q8_0) | Apache 2.0 | Pascal sm_61 y CPU AVX1 |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | safetensors (presumible) | Apache 2.0 | Uso general en GPU modernas |
| Otras cuantizaciones GGUF de Qwen3.5-0.8B | 0,8B | no disponible | GGUF | Apache 2.0 | Ampere/Hopper y CPU AVX2/AVX-512 |

La comparativa se limita al modelo base y a cuantizaciones comunitarias genericas; no se dispone de datos de rendimiento para comparar numericamente. La diferencia clave de esta distribucion es el perfil de cuantizacion especifico para sm_61 y su auditoria de tensores.

## Limitaciones y advertencias

- Es un modelo de 0,8B: el techo de razonamiento, conocimiento y calidad de codigo es el del Qwen3.5-0.8B original, no el de modelos de mayor tamano.
- No hay fine-tuning ni RL: cualquier mejora proviene solo de la calibracion de cuantizacion; no cabe esperar capacidades nuevas respecto al modelo base.
- Riesgo de alucinacion: como cualquier modelo de lenguaje de pequeno tamano, puede generar contenido plausible pero incorrecto, especialmente en tool calling y JSON.
- Idiomas soportados no declarados: no se garantiza un rendimiento multilingue adecuado sin verificacion previa.
- Longitud de contexto no disponible: no se puede planificar el uso en conversaciones largas sin comprobarla en el modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y atribuir la autoria correspondiente.
- El pipeline de cuantizacion esta optimizado para Pascal sm_61; en GPU modernas con Tensor Cores puede ser mas lento o menos preciso que cuantizaciones estandar de la comunidad.
- La model card menciona etiquetas think para el modo de razonamiento; su comportamiento y calidad no se documentan.
- Descargas moderadas (1470) y 0 likes: la adopcion y el mantenimiento del repo no estan garantizados a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Qwen3.5-0.8B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Guia de la arquitectura Pascal sm_61: https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide
- Coleccion completa Pascal Factory: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Starter HomeLab (2-6 GB): https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-starter-homelab-tier-26-gb-6b28a1ba8bb41edf8ce0929f
- Estudio economico: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/economics.html
- Articulo de filosofia: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/philosophy.html
- Monitor en la nube: https://hypo30285.github.io/pascal-factory-monitor/
- Repositorio Pascal-GP102-sFNX-Port: https://github.com/Hypo30285/Pascal-GP102-sFNX-Port
- Repositorio PolyStrata: https://github.com/Hypo30285/PolyStrata-on-13-year-old-Z420-with-RTX-1050Ti-4GB
