# Beer-Gut-Boomer/LFM3-1.7B-Pascal-sm61-GGUF

## Resumen

LFM3-1.7B-Pascal-sm61-GGUF es una conversion y ajuste fino del modelo LiquidAI/LFM3-1.7B, publicada por Beer-Gut-Boomer dentro de su iniciativa Pascal Factory. Su razon de ser es ofrecer cuantizaciones GGUF optimizadas especificamente para GPU NVIDIA Pascal (sm_61, de GP108 a GP102) y CPUs antiguas con AVX1, donde las cuantizaciones comunitarias habituales rinden mal por carecer de Tensor Cores y de tasas FP16 elevadas.

La publicacion aplica un LoRA de SFT orientado a codigo y tool calling (100 pasos, r=16) sobre 3.783 ejemplos verificados en ejecucion, seguido de una calibracion imatrix de unos 630K tokens y una cuantizacion estricta en formato lineal K-quant (Q4_K, Q6_K y Q8_0). El resultado son pesos que evitan formatos prohibidos en el perfil de auditoria (BF16, F16, IQ, Q3_K, Q5_K, MXFP4) y que se alinean con lineas de cache de 128 B para aprovechar las instrucciones INT8 dp4a de Pascal.

El modelo mantiene los 1.700 millones de parametros del base y un pipeline de text-generation conversacional. Con 2.140 descargas y un repositorio de 2,9 GB, esta pensado para equipos de homelab con tarjetas como GT 1030, GTX 1050 Ti o Tesla P40 que no pueden ejecutar cuantizaciones modernas con buen rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de LiquidAI/LFM3-1.7B (detalles internos no disponibles) |
| Parametros totales | 1.700 millones (segun nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K, Q6_K, Q8_0 (lineales, sin formats IQ ni Q3_K/Q5_K); normas y routers en F32 |
| Idiomas soportados | No disponible |
| Licencia | Other (hereda LFM Open License de LiquidAI/LFM3-1.7B) |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a LiquidAI/LFM3-1.7B, un transformer de 1,7 mil millones de parametros. La informacion proporcionada no detalla innovaciones internas del base (atencion, capas recurrentes o kernel), por lo que no se pueden confirmar caracteristicas especificas del diseño original.

El proceso de adaptacion del autor consta de tres pasos: primero, un SFT con LoRA dirigido a codigo y tool calling (100 pasos, r=16, lora_alpha=32, lr=2e-5 con scheduling coseno) entrenado sobre 3.783 ejemplos de codigo y etiquetas tool_call verificados por ejecucion, sin solapamiento con el conjunto de evaluacion coding_eval_v1; segundo, una calibracion con llama-imatrix sobre un corpus de unos 630K tokens compuesto por 40% Python/C++17/CUDA sm_61, 25% tool_call y JSON, 20% matematicas y razonamiento y 15% prosa; tercero, una cuantizacion estricta a Q4_K/Q6_K/Q8_0 con auditoria pascal_gguf_audit.py que verifica cero tensores prohibidos y sumas SHA256.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas segun el modelo base (el listado de idiomas no se proporciona).
- Generacion de codigo reforzada mediante el LoRA SFT, orientada a Python, C++17 y CUDA sm_61.
- Soporte de tool calling y function calling con formato JSON estricto, reforzado en el entrenamiento.
- Razonamiento matematico y de varios pasos al nivel del modelo base.
- Capacidad conversacional multi-turno heredada de LFM3-1.7B.
- Perfil de cuantizacion optimizado para inferencia en Pascal sm_61 y hosts AVX1 (sin AVX2).

## Casos de uso

- Asistente de codigo en estaciones de trabajo legacy: developers con GPU Pascal o CPUs Ivy Bridge pueden ejecutar el modelo en locales con llama.cpp usando cuantizacion Q4_K o Q8_0, aprovechando el LoRA de codigo para autocompletado y generacion de funciones Python o C++.
- Automatizacion de tool calling en pipelines de datos: el refuerzo de formato JSON y tool_call permite usar el modelo como planificador de acciones en agents internos que invocan APIs, con menor tasa de salida mal formada que una cuantizacion sin calibrar.
- Homelab y servidores domesticos: con 2,9 GB de repositorio, cabe en tarjetas de 2 a 4 GB (GT 1030, GTX 1050 Ti) y se puede servir con llama.cpp o PolyStrata para tareas de chat y resumen.
- Generacion de codigo CUDA sm_61: el corpus de calibracion incluye 40% codigo CUDA sm_61, lo que orienta los pesos hacia sintaxis de kernels y APIs relevantes para este tipo de hardware.
- Prototipado de agentes multi-paso en entornos con poca VRAM: el modelo base admite razonamiento iterativo y el LoRA refuerza tool_call, permitiendo ciclos de observacion-accion en maquinas con 4-8 GB.
- Educacion y experimentacion: el paquete resulta util para probar inferencia local cuantizada y evaluar el impacto de imatrix y LoRA en un modelo pequeño sin necesidad de GPU de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con Q4_K el modelo ocupa aproximadamente 1 a 1,5 GB; con Q8_0, aproximadamente 2 a 2,5 GB (estimacion basada en el tamano del repositorio y la cuantizacion, no en mediciones oficiales).
- GPU recomendadas: GT 1030 2 GB, P400, P620 (tier 0 del autor); GTX 1050 Ti 4 GB para Q8_0; GTX 1070/1080, Quadro P2000/P2200, Tesla P40 y P6000 como opciones de mayor margen.
- Compatibilidad consumer GPU: si, en todas las tarjetas Pascal con 2 GB o mas; el autor clasifica el modelo en el tier de 2 GB (GP108).
- Opciones de despliegue: llama.cpp (build sm_61), ik_llama.cpp en sm_61, Pascal-GP102-sFNX-Port de Hypo30285 y PolyStrata (strata-poly) para ejecucion con offload a RAM del host.
- Latencia y throughput: no disponibles; dependera del motor y de la GPU, pero se espera bajo rendimiento en GP108 por su ancho de banda limitado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizaciones | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Pascal-sm61-GGUF | 1,7B | No disponible | Q4_K, Q6_K, Q8_0 | Other (LFM Open License) | Optimizado para Pascal sm_61 y AVX1; LoRA de codigo y tool calling |
| LiquidAI/LFM3-1.7B (base) | 1,7B | No disponible | BF16, safetensors | LFM Open License | Modelo original, sin adaptacion a Pascal ni LoRA de codigo |
| Cuantizaciones comunitarias estandar de LFM3-1.7B | 1,7B | No disponible | Habitualmente IQ, Q3_K, Q5_K | Segun contribuidor | Orientadas a Tensor Cores y CPUs modernas; peor rendimiento en Pascal |

## Limitaciones y advertencias

- El LoRA de codigo y tool calling fue entrenado con 3.783 ejemplos; puede degradar ligeramente capacidades generales del base que no se cubrieron.
- La calibracion imatrix se realizo con un corpus propio de unos 630K tokens; su sesgo hacia Python, C++17 y CUDA sm_61 puede afectar la precision en otros dominios.
- El modelo base alucina y no se han publicado evaluaciones de seguridad ni de sesgo para esta adaptacion.
- La licencia "other" remite a la LFM Open License de LiquidAI; es necesario revisar sus restricciones comerciales antes de usar el modelo en produccion.
- No se indica la longitud de contexto soportada ni la lista de idiomas; no se debe asumir un contexto largo ni cobertura multilingue amplia.
- La cuantizacion Q4_K puede introducir perdida de precision en tareas sensibles; se recomienda validar con Q6_K o Q8_0 si el hardware lo permite.
- El modelo tiene 1,7B parametros, por lo que no compite en razonamiento complejo con modelos de mayor tamano.
- El paquete esta orientado a inferencia en llama.cpp o motores compatibles; no incluye pesos safetensors ni binarios para otros frameworks.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/LFM3-1.7B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Guia de arquitectura Pascal sm_61: https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide
- Coleccion completa Pascal Factory: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Coleccion Starter HomeLab: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-starter-homelab-tier-26-gb-6b28a1ba8bb41edf8ce0929f
- Estudio economico: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/economics.html
- Paper de filosofia: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/philosophy.html
- Monitor cloud en vivo: https://hypo30285.github.io/pascal-factory-monitor/
- Motor Pascal-GP102-sFNX-Port: https://github.com/Hypo30285/Pascal-GP102-sFNX-Port
- PolyStrata (strata-poly): https://github.com/Hypo30285/PolyStrata-on-13-year-old-Z420-with-RTX-1050Ti-4GB
