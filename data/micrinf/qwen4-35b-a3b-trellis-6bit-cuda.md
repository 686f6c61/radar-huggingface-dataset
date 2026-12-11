# Micrinf/Qwen4-35B-A3B-Trellis-6bit-Cuda

## Resumen

Qwen4-35B-A3B-Trellis-6bit-Cuda es una cuantizacion de alta calidad del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen. La cuantizacion la firma Micrinf (usuario guswns531), autor del motor de inferencia homonimo, y aplica un esquema hibrido: todos los expertos en trellis de 6 bits y el resto de capas (dense, lm_head, tabla n-gram FP8, MTP, tokenizador) en INT8. El objetivo es ofrecer la variante mas fiel al modelo original BF16 dentro de la familia Trellis del autor.

El modelo resuelve el problema de desplegar un MoE de gran tamano en hardware con memoria limitada, incluida la placa NVIDIA Jetson Thor con memoria unificada de 128 GB, sin renunciar practicamente a calidad respecto al original. Segun las metricas de divergencia KL publicadas, la variante de 6 bits queda a 0,034 en coreano, 0,018 en ingles, 0,008 en codigo y 0,031 en WikiText-2 respecto al BF16.

Es relevante ahora porque demuestra un pipeline de cuantizacion especifico para MoE con decodificacion multi-token (MTP) y tablas n-gram, empaquetado en un formato propietario que solo abre el motor Micrinf v0.1.2 o superior en Linux con CUDA. No es un modelo nuevo: es una distribucion de pesos cuantizados del Qwen4-35B-A3B base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) del modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (segun nomenclatura del modelo base) |
| Parametros activos | A3B, aproximadamente 3B activos por token (segun nomenclatura del modelo base) |
| Longitud de contexto | Hasta 256K tokens en configuracion resident; 64K–128K en modo offload segun VRAM |
| Tipos de cuantizacion | Expertos en trellis de 6 bits; capas dense, lm_head, tabla n-gram (FP8) y MTP en INT8 |
| Idiomas soportados | Coreano (ko) e ingles (en); tokens de chino y japones bloqueados en la salida |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario Trellis (no compatible con safetensors, GGUF ni otros formatos estandar) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y aproximadamente 3B activos por token. Esta distribucion no entrena el modelo: cuantiza los pesos del base. La innovacion tecnica reside en el esquema de cuantizacion Trellis, que representa cada experto con una rejilla de 6 bits (frente a los 3,8 o 5,2 bits medios de las otras variantes de la familia) y mantiene el resto de componentes en INT8. El paquete incluye ademas una tabla n-gram en FP8 y el modulo MTP (multi-token prediction) del modelo original, que se activa cuando hay VRAM suficiente.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo RLHF o DPO, ya que la model card de esta distribucion no lo detalla. Tampoco se documenta el proceso exacto de calibracion de la cuantizacion mas alla de las metricas KL publicadas. La decodificacion especulativa via MTP es la unica tecnica de aceleracion documentada, y su activacion depende automaticamente del motor segun la VRAM disponible.

## Capacidades

- Generacion de texto en coreano e ingles, con bloqueo de tokens en chino y japones en la salida.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B.
- Soporte de decodificacion multi-token (MTP) cuando el motor detecta VRAM suficiente, lo que acelera la generacion.
- Contexto largo de hasta 256K tokens en modo resident y 64K–128K en modo offload.
- API compatible con OpenAI y Anthropic a traves del servidor `micrinf serve`.
- Capacidades de tool calling y agentes: no confirmadas en la informacion disponible; dependen de las capacidades del modelo base, no documentadas en esta ficha.
- Capacidades de vision o audio: no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Despliegue en Jetson Thor: el modelo cabe completo en los 128 GB de memoria unificada con contexto de 256K y MTP activo, lo que permite ejecutar un MoE de 35B en un dispositivo de borde sin offload.
- Asistencia en coreano e ingles en produccion: el modelo esta optimizado para ambos idiomas y bloquea salidas en otros alfabetos, lo que reduce ruido en aplicaciones de atencion al cliente bilingues coreano-ingles.
- Procesamiento de documentos largos: con 256K tokens de contexto en configuracion resident, se pueden analizar contratos, informes o bases de codigo extensas en una sola pasada.
- Generacion de codigo asistida: la variante de 6 bits mantiene una divergencia KL de 0,008 en codigo respecto al BF16, por lo que es adecuada para autocompletado y generacion en IDE sin perdida apreciable de calidad.
- Servicio de inferencia local con API compatible OpenAI/Anthropic: `micrinf serve` expone el modelo como endpoint, lo que permite integrarlo en aplicaciones existentes sin cambiar el cliente.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir el impacto de la cuantizacion de 6 bits frente a 3,8 y 5,2 bits en tareas reales sobre hardware de borde.
- Prototipado en GPU de consumo con offload: en GPUs de 16–24 GB, el motor coloca en VRAM solo los expertos mas usados y mantiene el resto en RAM, permitiendo probar el modelo en estaciones de trabajo convencionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, GSM8K, KMMLU-Pro, etc.) en la informacion disponible. La model card solo aporta metricas de divergencia KL respecto al BF16 original:

| Metrica (KL, menor es mejor) | 3.8bit | 4bit | 5.2bit | 6bit |
|---|---|---|---|---|
| Coreano | 0,048 | 0,041 | 0,035 | 0,034 |
| Ingles | 0,028 | 0,027 | 0,018 | 0,018 |
| Codigo | 0,012 | 0,011 | 0,007 | 0,008 |
| WikiText-2 | 0,044 | 0,040 | 0,032 | 0,031 |

La variante de 6 bits mejora la de 3,8 bits en aproximadamente un 30 % en coreano, un 35 % en ingles, un 33 % en codigo y un 30 % en WikiText-2. Frente a 5,2 bits, la diferencia es pequena y solo WikiText-2 supera el margen de error de medida. La model card indica que los resultados de benchmarks de tareas de la variante 3.8bit estan en su propia ficha y que todas las metricas quedan dentro del margen de error respecto al original.

## Requisitos de hardware

- VRAM estimada: el modelo ocupa 28,8 GB sin contar tabla n-gram ni MTP; el almacen de expertos son 25,35 GB; la descarga total ronda los 52 GB.
- GPU recomendadas: Jetson Thor (128 GB de memoria unificada, todos los componentes residentes con 256K y MTP) y GPUs con 32–40 GB o mas para modo resident.
- GPU de consumo: en 24 GB funciona en modo offload con 128K, MTP y 48 GB de RAM; en 16 GB, offload con 128K, MTP y 48 GB de RAM; en 8–12 GB, offload con 128K y 48 GB de RAM; en 6 GB, offload con 64K y 48 GB de RAM.
- RAM: el modo offload exige al menos 48 GB de RAM en esta variante (frente a los 32 GB de la de 3,8 bits) para alojar el almacen de expertos.
- Opciones de despliegue: exclusivamente el motor Micrinf v0.1.2 o superior en Linux con CUDA. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no medidos; la model card advierte que la generacion puede ser mas lenta que en 3,8 y 5,2 bits porque cada token lee expertos de mayor tamano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Trellis-6bit-Cuda | 35B (3B activos) | 256K resident / 64K–128K offload | Trellis 6 bits + INT8 | Apache 2.0 | Micrinf v0.1.2+ |
| Qwen4-35B-A3B-Trellis-5.2bit-Cuda | 35B (3B activos) | 256K resident / 64K–128K offload | Trellis 5,2 bits + INT8 | Apache 2.0 | Micrinf v0.1.2+ |
| Qwen4-35B-A3B-Trellis-3.8bit-Cuda | 35B (3B activos) | 256K resident / 64K–128K offload | Trellis 3,8 bits + INT8 | Apache 2.0 | Micrinf v0.1.2+ |
| Qwen/Qwen4-35B-A3B (BF16) | 35B (3B activos) | No disponible | BF16 | Apache 2.0 | Multiples (vLLM, TGI, etc.) |

Las tres variantes Trellis comparten arquitectura y licencia; difieren en tamano (43,5 GB, 49 GB y 52 GB de descarga total) y en fidelidad al original. La de 6 bits es la mas fiel y la mas exigente en RAM en modo offload. El modelo BF16 original es la referencia de calidad pero requiere hardware considerablemente mayor.

## Limitaciones y advertencias

- Formato propietario: los pesos solo se abren con el motor Micrinf v0.1.2 o superior en Linux con CUDA; no hay soporte para vLLM, llama.cpp, Ollama ni otros runners.
- Cobertura idiomatica restringida: solo coreano e ingles; los tokens de chino y japones se bloquean en la salida, lo que puede degradar tareas multilingues mixtas.
- Requisito de RAM elevado en modo offload: 48 GB de RAM frente a los 32 GB de la variante de 3,8 bits, lo que limita su uso en equipos modestos.
- Rendimiento no medido: no hay datos de latencia ni throughput, y la model card advierte que puede ser mas lento que las variantes de menor precision.
- Benchmarks de tareas ausentes: solo se publican metricas KL; no hay resultados de MMLU, GSM8K u otras pruebas de capacidad para esta variante.
- Riesgo de alucinacion: inherente al modelo base; la cuantizacion introduce una divergencia adicional pequena pero no nula respecto al BF16.
- Sesgos: no documentados en la informacion disponible; dependen del modelo base Qwen4-35B-A3B.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y del motor Micrinf antes de desplegar en produccion.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que implica poca validacion externa del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-6bit-Cuda
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 3.8bit: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Cuda
- Variante 5.2bit: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-5.2bit-Cuda
- Repositorio del motor: https://github.com/Micrinf/micrinf
- Documentacion CUDA del motor: https://github.com/Micrinf/micrinf/blob/main/docs/cuda.md
- Perfil del autor: https://github.com/guswns531
