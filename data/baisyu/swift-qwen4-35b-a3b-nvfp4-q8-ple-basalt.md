# Baisyu/Swift-Qwen4-35B-A3B-NVFP4-Q8-PLE-Basalt

## Resumen
Swift-Qwen4-35B-A3B-NVFP4-Q8-PLE-Basalt es un empaquetado cuantizado en un unico fichero `.basalt` del modelo Swift-Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parametros totales y unos 3.000 millones activos por token. Lo publica el usuario Baisyu como derivado del pack NVFP4 de ukisai/Swift-Qwen4-35B-A3B-Basalt, con la particularidad de que los tensores PLE (per-layer embedding) se han recuantizado a Q8_0 en lugar de mantenerlos en NVFP4.

El modelo resuelve el problema de desplegar un MoE de 35B en hardware con memoria limitada: al mantener los pesos principales en NVFP4 (formato de 4 bits de NVIDIA para inferencia en GPU Blackwell) y elevar solo los embeddings por capa a Q8_0, se reduce el tamano del pack a unos 42 GB con una perdida de precision acotada en las capas mas sensibles. Es relevante ahora porque muestra el ecosistema emergente de runtimes alternativos a llama.cpp y transformers (basalt, exllamav3) para formatos de cuantizacion de baja precision especificos de hardware.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su licencia figura como "other" sin texto de licencia disponible.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Swift-Qwen4-35B-A3B), 40 capas, 256 expertos, enrutado top-8, hidden size 2048 |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | ~3.000 millones por token (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (pesos principales) y Q8_0 (tensores PLE) |
| Idiomas soportados | no disponible |
| Licencia | other (sin texto especificado) |
| Formato de pesos | `.basalt` (pack de fichero unico, ~42 GB); no es safetensors ni GGUF |
| Tamano del repositorio | 44,6 GB |
| Runtime requerido | basalt / exllamav3 (incompatible con transformers y llama.cpp) |

## Arquitectura y entrenamiento
Swift-Qwen4-35B-A3B es un modelo Qwen4 de mezcla de expertos con 35B de parametros totales, aproximadamente 3B activos por token, 40 capas, 256 expertos con enrutado top-8 y tamano oculto de 2048. La capa MoE permite escalar la capacidad del modelo sin incrementar proporcionalmente el coste de inferencia, ya que cada token solo atraviesa 8 de los 256 expertos.

Esta ficha corresponde a una recuantizacion, no a un modelo entrenado desde cero. Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO y cualquier innovacion tecnica como decodificacion especulativa o atencion lineal) no estan disponibles en la informacion proporcionada. La aportacion tecnica de este repositorio es la cuantizacion mixta: pesos principales en NVFP4 y tensores PLE en Q8_0, lo que mantiene los embeddings por capa con 8 bits de precision mientras el resto del modelo ocupa 4 bits. El pack se distribuye como un unico fichero `.basalt` autocontenido que solo cargan runtimes compatibles con basalt (basalt o exllamav3).

## Capacidades
- Generacion de texto autoregresiva en tareas generales de lenguaje (pipeline declarado: text-generation).
- Razonamiento y conocimiento factual, condicionados por las capacidades del modelo base Swift-Qwen4-35B-A3B (no documentadas en la model card).
- Generacion de codigo y matematicas: no disponible como capacidad verificada; la model card no lo detalla.
- Capacidades de agente y razonamiento multi-paso: no disponibles como capacidad verificada en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el campo de idiomas del repositorio esta vacio.
- Capacidad especial destacable: cuantizacion mixta NVFP4 + Q8_0 para PLE, orientada a inferencia de baja precision en GPU NVIDIA compatibles con NVFP4.

## Casos de uso
- Inferencia local en GPU Blackwell con VRAM limitada: el pack ocupa ~42 GB, por lo que un MoE de 35B puede cargarse en una unica GPU de 48 GB o en dos GPUs de 24 GB con la perdida de precision de NVFP4 y embeddings en Q8_0.
- Experimentacion con runtimes alternativos (basalt / exllamav3): util para desarrolladores que evaluan formatos `.basalt` frente a GGUF o safetensors y necesitan un modelo MoE de referencia de 35B para pruebas de rendimiento y precision.
- Servicios de generacion de texto de alto rendimiento por parametro activo: con ~3B parametros activos por token, el coste por token es comparable al de un modelo denso de 3B, lo que resulta adecuado para portales de chat con muchas peticiones simultaneas.
- Investigacion sobre cuantizacion de embeddings por capa: el cambio de NVFP4 a Q8_0 en los tensores PLE permite medir el impacto en perplejidad de elevar la precision de los embeddings frente a los pesos lineales.
- Despliegue en entornos con GPU de datacenter (A100/H100 no soportan NVFP4 de forma nativa; se requiere hardware Blackwell) para evaluar el impacto real del formato NVFP4 en la calidad frente a FP8/FP16.
- Evaluacion comparativa de recuantizaciones: permite comparar este pack con el original NVFP4 de ukisai para cuantificar en benchmarks la mejora de precision que aporta Q8_0 en PLE.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: al menos ~42-45 GB de memoria para cargar el pack completo (tamano del fichero `.basalt`), mas el overhead de contexto KV cache no cuantificado.
- GPU recomendadas: GPUs NVIDIA con soporte nativo de NVFP4 (generacion Blackwell, como B100/B200 o RTX 50xx). Las A100 y H100 no soportan NVFP4 de forma nativa.
- Compatibilidad con GPU de consumo: solo cabe en una unica GPU consumer si esta dispone de ~48 GB o mas de VRAM (no disponible en el catalogo consumer actual); en dos RTX 4090 (24 GB cada una) la carga del pack de 42 GB queda al limite y depende del soporte multi-GPU de basalt, dato no disponible.
- Opciones de despliegue: exclusivamente runtime compatible con basalt (basalt o exllamav3). No es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers, segun indica la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Baisyu/Swift-Qwen4-35B-A3B-NVFP4-Q8-PLE-Basalt | 35B totales / ~3B activos | no disponible | `.basalt` (NVFP4 + Q8_0 PLE) | other | Hugging Face, 0 descargas |
| ukisai/Swift-Qwen4-35B-A3B-Basalt | 35B totales / ~3B activos | no disponible | `.basalt` (NVFP4) | no disponible | Hugging Face (modelo base del pack) |
| Alternativas de la misma categoria (MoE ~35B con capsulas de baja precision) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Licencia "other" sin texto especifico: no se puede confirmar si el uso comercial esta permitido; hay que revisar la licencia del modelo base ukisai/Swift-Qwen4-35B-A3B-Basalt y la de Swift-Qwen4-35B-A3B antes de desplegarlo.
- Formato propietario: el pack `.basalt` no es convertible directamente a GGUF ni safetensors segun la model card, y requiere un runtime concreto (basalt / exllamav3), lo que limita la portabilidad.
- Requisito de hardware NVFP4: sin soporte nativo de NVFP4 en GPU, la cuantizacion puede degradarse o no ejecutarse; no es un modelo apto para A100, H100 ni GPUs consumer antiguas.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como cualquier modelo generativo de texto, puede producir contenido incorrecto.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: longitud de contexto e idiomas soportados no disponibles; el campo de idiomas del repositorio esta vacio.
- Repositorio sin validacion de la comunidad: 0 descargas y 0 likes; no hay evidencia publica de pruebas independientes.
- Recuantizacion no verificada: no se han publicado mediciones de la perdida de precision introducida por pasar los tensores PLE de NVFP4 a Q8_0.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento; no asumirlas en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/Baisyu/Swift-Qwen4-35B-A3B-NVFP4-Q8-PLE-Basalt
- Modelo base (pack NVFP4): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-Basalt
- Runtime basalt: https://github.com/jesdga95/basalt
