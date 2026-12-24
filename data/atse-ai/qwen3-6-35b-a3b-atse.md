# atse-ai/qwen3.6-35b-a3b-atse

## Resumen
ATSE Qwen3.6 35B-A3B es una conversion al formato ATSE del modelo Qwen/Qwen3.6-35B-A3B, publicada por el usuario atse-ai el 16 de diciembre de 2026. Se trata de un modelo de lenguaje de arquitectura mixture of experts (MoE) con 36.000 millones de parametros totales y 3.000 millones activos por token, disenado para ejecutarse en un PC domestico con una GPU de 6-16 GB y RAM del sistema.

El formato ATSE permite que los expertos que no caben en VRAM se ejecuten en la CPU desde la memoria RAM, de modo que el modelo completo no necesita residir en la GPU. El archivo cuantizado recomendado ocupa 21,7 GB en disco (aproximadamente 5,1 bits por peso de media), frente a los 72 GB del original en bf16. La calidad reportada es de una divergencia KL de 0,021 respecto al bf16 y un 96,7 % de coincidencia en el token top.

Es relevante ahora porque demuestra que un MoE de 36B puede servirse localmente con hardware de consumo moderado (incluso una GTX 1660 Ti de 6 GB mas 32 GB de RAM), con velocidades de 35-46 tok/s en ese caso y 109-124 tok/s en una RTX 5070 Ti, manteniendo un API compatible con OpenAI.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture of experts (MoE), 8 de 256 expertos por capa |
| Parametros totales | 36B (36.000 millones) |
| Parametros activos | 3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Formato ATSE: expertos 5 bits con niveles desiguales y 4 bits calibrados con matriz de importancia; atencion y head en 8 bits; expertos compartidos en bf16; media de 5,1 bits por peso; ademas hay version completa en bf16 sin perdida |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ATSE (archivos .atse + atse.json + .route.json); el modelo base original en SafeTensors |

## Arquitectura y entrenamiento
El modelo es un mixto de expertos de tipo transformer con 8 de 256 expertos activos por capa, 36B parametros totales y 3B activos. Incorpora un head MTP (multi-token prediction) que el runtime ATSE usa para generar borradores de decodificacion especulativa cuando compensa, segun indica la model card. El repositorio incluye un archivo de rutado (.route.json) con la frecuencia de uso de cada experto, calculado sobre texto de calibracion, que determina cuales se mantienen en GPU y cuales pasan a CPU/RAM.

Los detalles de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada. La conversion a ATSE esta verificada byte a byte frente a los SafeTensors originales de Qwen (1.045 tensores, 71,90 GB identicos).

## Capacidades
- Generacion de texto y conversacion (pipeline text-generation/conversational).
- Razonamiento y generacion de codigo, segun los datos de calibracion que incluyen prosa, codigo y chat.
- Decodificacion especulativa mediante head MTP integrado.
- Servidor compatible con OpenAI API (endpoint /v1) via `atse serve`.
- Soporte multilingue: no disponible (los idiomas no estan listados).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso
- Chat local en estacion de trabajo: ejecutar el modelo en una RTX 5070 Ti de 16 GB con 32 GB de RAM y obtener 109-124 tok/s para un usuario y 223-243 tok/s agregados con 8 usuarios, usando `atse serve` como API OpenAI-compatible.
- Asistente de codigo en equipo con GPU de gama media: con 16 GB de VRAM y 32 GB de RAM el modelo puede atender a varios desarrolladores simultaneamente mediante el servidor compatible con OpenAI, integr andose en editores o pipelines internos.
- Prototipado en portatil o PC antiguo: una GTX 1660 Ti de 6 GB con 32 GB de RAM sostiene 35-46 tok/s, suficiente para pruebas de concepto, generacion de documentacion o resumenes sin depender de la nube.
- Razonamiento por lotes en local: procesar prompts de 4K tokens a 4.040-4.420 tok/s de lectura en una RTX 5070 Ti, adecuado para clasificacion, extraccion o analisis de documentos en volumen.
- Evaluacion de cuantizacion: comparar el archivo `quality-v2` (KL 0,021, 96,7 % top token) frente al bf16 completo de 71,9 GB para investigar el impacto de la cuantizacion en tareas propias.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse integramente en hardware local sin llamadas a la nube, resulta apto para datos sensibles en entornos internos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos tecnicos reportados por el autor son:

| Metrica | Valor |
|---|---|
| Divergencia KL frente al bf16 | 0,021 (96 ventanas de texto) |
| Coincidencia de token top con bf16 | 96,7 % |
| Decodificacion, RTX 5070 Ti 16 GB, 1 usuario | 109-124 tok/s |
| Decodificacion, RTX 5070 Ti 16 GB, 4 usuarios | 173-181 tok/s totales |
| Decodificacion, RTX 5070 Ti 16 GB, 8 usuarios | 223-243 tok/s totales |
| Decodificacion, GTX 1660 Ti 6 GB + 32 GB RAM | 35-46 tok/s (archivo quality v1) |
| Lectura de prompt 4K tokens (RTX 5070 Ti) | 4.040-4.420 tok/s |
| Primer token (RTX 5070 Ti) | 0,15 s |

## Requisitos de hardware
- Memoria: la VRAM de la GPU mas la RAM libre deben sumar al menos unos 22 GB; la GPU debe tener 6 GB o mas.
- GPU recomendadas: RTX 5070 Ti 16 GB (109-124 tok/s por usuario), GTX 1660 Ti 6 GB (35-46 tok/s). Con 24 GB o mas casi todo cabe en GPU, aunque el rendimiento no se ha medido.
- Cabe en GPU de consumo: si, en tarjetas de 6, 8, 12 o 16 GB combinadas con RAM del sistema (16-32 GB).
- No cabe en un PC con 6 GB de GPU y solo 16 GB de RAM (quedan ~12 GB libres, por debajo del umbral).
- El archivo bf16 completo (71,9 GB) requiere ~72 GB de VRAM + RAM combinados y ATSE 0.1.7 o superior.
- Opciones de despliegue: motor ATSE (CLI `atse run`, servidor `atse serve` con API OpenAI en http://127.0.0.1:8080/v1, app de escritorio para Windows y Linux). Requiere drivers NVIDIA 580 o superiores. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Version requerida: ATSE 0.1.8 para el archivo quality-v2; 0.1.4-0.1.8 para el archivo quality v1.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6 35B-A3B (bf16 original) | 36B totales / 3B activos | no disponible | Referencia de calidad (lossless) | Apache 2.0 | Hugging Face, 71,9 GB |
| atse-ai/qwen3.6-35b-a3b-atse (este) | 36B totales / 3B activos | no disponible | KL 0,021, 96,7 % top token, 109-124 tok/s en 16 GB VRAM | Apache 2.0 | Hugging Face, formato ATSE, 21,7 GB |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La informacion sobre sesgos, idiomas y contextos soportados no esta disponible en la model card; debe consultarse la del modelo base Qwen/Qwen3.6-35B-A3B.
- Riesgo de alucinacion inherente al modelo y al proceso de cuantizacion: un 3,3 % de tokens top distintos frente al bf16 y una KL de 0,021 implican pequenas divergencias.
- Requiere el motor ATSE propietario del proyecto (repositorio GitHub atse-ai/ATSE); no se ofrece version para otros runtimes como Ollama o llama.cpp.
- La ejecucion es dependiente de NVIDIA (drivers 580+); no hay soporte para GPU AMD o macOS por ahora (la app de escritorio esta pendiente en macOS).
- El archivo quality-v2 exige ATSE 0.1.8; versiones anteriores descargan el archivo v1.
- El archivo bf16 completo no se ha ejecutado a tamano completo en el PC de pruebas del autor.
- Licencia Apache 2.0: permite uso comercial con las obligaciones estandar de atribucion.
- Contexto alto "necesita un poco mas" de memoria segun la model card, sin cifra concreta.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/atse-ai/qwen3.6-35b-a3b-atse
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Revision de referencia del modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/tree/345d467b117d1fd5eda9b879a5988de9ae5f47a7
- Motor ATSE (GitHub): https://github.com/atse-ai/ATSE
- Instalador Windows: https://raw.githubusercontent.com/atse-ai/ATSE/main/install.ps1
- Instalador Linux: https://raw.githubusercontent.com/atse-ai/ATSE/main/install.sh
- SHA-256 quality-v2: 22eb1d57f71bbe1f36c15583a5a8913712d7805dfa197336c3648bca1afcae3f
- SHA-256 quality v1: 080d404c6957f8e62bf911ffc2c2d75d3ec1aa6324596636d3b82004bbc31dac
