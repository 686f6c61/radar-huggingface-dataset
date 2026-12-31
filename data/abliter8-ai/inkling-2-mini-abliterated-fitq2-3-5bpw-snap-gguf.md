# abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw-SNAP-GGUF

## Resumen

Inkling-2-Mini-abliterated-FITQ2-3.5bpw-SNAP-GGUF es una cuantizacion GGUF del modelo Inkling 2 Mini de Thinking Machines, un modelo de lenguaje de arquitectura mixture-of-experts (MoE) con 26.390 millones de parametros y capacidades multimodales de entrada (texto e imagen). Esta build concreta parte de la version abliterated de 3MPER0RR (reduccion de rechazos) y aplica cuantizacion FITQ 2.0 a 3,5 bits por peso, empaquetada para el motor snapFIT en maquinas Snapdragon X.

El modelo resuelve el problema de ejecutar un MoE de ~26.000 millones de parametros con ventana de 1.048.576 tokens en hardware ARM con memoria unificada limitada: el archivo GGUF ocupa 11,43 GB (10,65 GiB) y permite inferencia a ~20 tok/s en un Snapdragon X de 32 GB. Es relevante porque demuestra que tecnicas de cuantizacion agresiva (3,5 bpw) con kernels especificos pueden mantener la fidelidad respecto al BF16 de referencia (perplejidad 5,4853 frente a 5,5891) mientras reducen drasticamente el uso de memoria.

No es ejecutable con llama.cpp estandar: requiere el motor snapFIT, que anade los kernels FITQ 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE en bucle (inkling2_loop); 128 expertos enrutados por capa, 8 seleccionados por token |
| Parametros totales | 26.390 millones (metadatos del Hub: 26.070.385.152) |
| Parametros activos | 8 expertos de 128 segun la model card (cifra total no disponible) |
| Longitud de contexto | 1.048.576 tokens configurados |
| Tipos de cuantizacion | FITQ 2.0 a 3,5 bpw; tensores internos: 181 FITQ 2.0, 478 F32, 69 Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo de 10,65 GiB; peso completo 11,43 GB) |

## Arquitectura y entrenamiento

El modelo base es Inkling 2 Mini de Thinking Machines, un mixture-of-experts con 26.390 millones de parametros y 128 expertos enrutados por capa de expertos, de los que se activan 8 por token. Acepta entrada de texto e imagen (pipeline image-text-to-text) y tiene una ventana de contexto configurada de 1.048.576 tokens. La model card describe un MoE con estructura "en bucle" (looped-MoE). No se proporcionan datos sobre el corpus de entrenamiento, el numero de tokens empleados ni si se aplicaron etapas de RLHF o DPO.

Sobre esa base, 3MPER0RR publico una version abliterated (reduccion de rechazos) en BF16, y abliter8-ai aplica encima cuantizacion FITQ 2.0 a 3,5 bits por peso. Los tensores de pesos conservan los codigos FITQ 2.0 del progenitor; el embedding de tokens y los tensores auxiliares pequenos se almacenan en 8 bits. La fidelidad medida frente a la referencia BF16 es: perplejidad 5,4853 (mejor que 5,5891 del BF16), KLD medio 0,0394, KLD mediano 0,0173 y p90 de 0,0898. El empaquetador verifico capas frente a una copia de 8 bits de los mismos pesos con coseno superior a 0,999. Los kernels FITQ 2.0 incluyen repacking de CPU filtrado por prioridad y compuerta Vulkan de KV.

## Capacidades

- Generacion de texto conversacional y razonamiento en multiples turnos.
- Procesamiento de entrada multimodal texto e imagen (el pipeline del Hub es image-text-to-text; esta build GGUF concreta se describe como solo texto).
- Contexto muy largo: hasta 1.048.576 tokens.
- Arquitectura MoE con 8 expertos activos por token, orientada a eficiencia computacional por token.
- Modelo "abliterated", con reduccion de comportamiento de rechazo respecto a la version original.
- Decodificacion especulativa soportada en el motor (medida con modelo draft).
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue local en portatiles con Snapdragon X: el archivo cabe en 11,43 GB y corre a 16,71-20,17 tok/s en 32 GB de memoria unificada, adecuado para asistentes personales sin conexion a la nube.
- Analisis de documentos extensos: la ventana de 1.048.576 tokens permite cargar contratos, expedientes o libros completos en un solo prompt para resumen y extraccion de informacion.
- Asistentes conversacionales de larga duracion: el contexto de 1M tokens mantiene coherencia en sesiones prolongadas sin reenganchar informacion.
- Prototipado de aplicaciones sobre ARM: el modelo viene empaquetado y probado en una build de llama.cpp para ARMv8.6-A con extensiones Oryon, i8mm y dotprod, util como referencia de despliegue.
- Investigacion sobre cuantizacion: el par de perplejidad y KLD frente al BF16 de referencia sirve para estudiar el impacto de 3,5 bpw en un MoE de 26B.
- Evaluacion de versiones abliterated: util para comparar comportamiento de rechazo frente a la version original antes de integrar en aplicaciones de generacion de contenido.
- Uso offline en entornos sin GPU dedicada: ejecucion CPU con optimizaciones de kernels FITQ 2.0 en hardware ARM con memoria compartida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento publicados son las metricas de fidelidad de la cuantizacion y la velocidad de inferencia:

| Metrica | Valor | Referencia |
|---|---|---|
| Perplejidad | 5,4853 | 5,5891 (BF16) |
| KLD medio | 0,0394 | - |
| KLD mediano | 0,0173 | - |
| KLD p90 | 0,0898 | - |
| Velocidad con modelo draft | 20,17 tok/s | Snapdragon X X1-26-100, 32 GB, contexto 36.864 |
| Velocidad sin modelo draft | 16,71 tok/s | mismo dispositivo |

## Requisitos de hardware

- VRAM/memoria para inferencia: el archivo pesa 10,65 GiB; a eso hay que sumar la cache de contexto y los buffers del engi, por lo que 32 GB de memoria unificada es el unico requisito verificado en pruebas.
- GPU recomendadas: no disponible; el modelo esta probado en CPU ARM con compuerta Vulkan de KV en Snapdragon X X1-26-100 Oryon.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible; solo se ha registrado una ejecucion en una plataforma.
- Opciones de despliegue: obligatoriamente snapFIT (llama.cpp 1.2.0-dev con kernels FITQ 2.0). llama.cpp estandar no puede ejecutar este archivo. vLLM, Ollama y TGI no estan soportados segun la informacion disponible.
- Latencia y throughput: 16,71 tok/s sin draft y 20,17 tok/s con draft en Snapdragon X de 32 GB con contexto de 36.864 tokens (una ejecucion registrada).
- Plataforma probada: Ubuntu 26.04.1 LTS, kernel 7.2.2-jg1-memlat, ARMv8.6-A+oryon-1+i8mm+dotprod. Hardware distinto del indicado no esta probado (no se declara no soportado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor |
|---|---|---|---|---|---|
| Inkling-2-Mini abliterated FITQ2 3.5bpw (este) | 26,39B MoE (8 de 128 expertos activos) | 1.048.576 | FITQ 2.0 3,5 bpw, 10,65 GiB | Apache 2.0 | snapFIT |
| Inkling 2 Mini BF16 original (Thinking Machines) | 26,39B MoE | 1.048.576 | BF16 | no disponible | llama.cpp/varios |
| 3MPER0RR/Inkling-2-mini-BF16-3MPER0RR-Abliterated | 26,39B MoE | 1.048.576 | BF16 | no disponible | llama.cpp/varios |

No se dispone de otros modelos comparables en la informacion proporcionada; las unicas alternativas documentadas son las fases anteriores del mismo modelo (BF16 original y version abliterated de 3MPER0RR), que sirven como referencia de fidelidad y comportamiento.

## Limitaciones y advertencias

- Requiere snapFIT: llama.cpp estandar no puede cargar el archivo; los kernels FITQ 2.0 son necesarios.
- Solo 1 ejecucion registrada en 1 dispositivo y 1 build del motor; el rendimiento en otras plataformas es desconocido.
- Esta build GGUF se describe como solo texto (text only), aunque el modelo base acepta imagenes; la capacidad multimodal no esta disponible en este paquete.
- La version base es abliterated (reduccion de rechazos), lo que puede afectar a la seguridad y al comportamiento en produccion frente a restricciones de contenido.
- Riesgo de alucinacion: no cuantificado con benchmarks en la informacion disponible.
- Idiomas soportados no documentados.
- El tamano de descarga (10,65 GiB) no es el requisito de memoria: hay que anadir cache de contexto y buffers del motor.
- El estado abliterated no debe interpretarse como garantia de ausencia de sesgos; no se aportan mediciones de sesgo.
- Licencia Apache 2.0 del paquete, pero las condiciones del modelo base de Thinking Machines no estan documentadas en la informacion disponible.

## Enlaces

- [Hugging Face: abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw-SNAP-GGUF](https://huggingface.co/abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw-SNAP-GGUF)
- [Modelo base abliterated: 3MPER0RR/Inkling-2-mini-BF16-3MPER0RR-Abliterated](https://huggingface.co/3MPER0RR/Inkling-2-mini-BF16-3MPER0RR-Abliterated)
- [Coleccion FITQ2: Qwen 3.8 e Inkling 2](https://huggingface.co/collections/abliter8-ai/fitq2-qwen-38-and-inkling-2-6b2e6164acf6dcaacef2426a)
- [Motor snapFIT (GitHub)](https://github.com/abliter8-ai/snapFIT)
- [Archivo de pesos inkling-2-mini-fitq2-3.5bpw-snap.gguf](https://huggingface.co/abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw-SNAP-GGUF/blob/bca51c9cb220d99c9713aa2fc2b70e17152e1c7a/inkling-2-mini-fitq2-3.5bpw-snap.gguf)
