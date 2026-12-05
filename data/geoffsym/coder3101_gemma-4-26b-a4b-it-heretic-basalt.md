# geoffsym/coder3101_gemma-4-26B-A4B-it-heretic-basalt

## Resumen

Gemma 4 26B A4B Heretic for Basalt es un empaquetado cuantizado del modelo coder3101/gemma-4-26B-A4B-it-heretic, una variante "heretic" (sin los rechazos de seguridad típicos del ajuste original) del modelo Gemma 4 de Google en su configuración 26B con 4B de parámetros activos. El autor del empaquetado es geoffsym, que lo publica en formato Basalt, un runtime de inferencia especializado. Se trata, por tanto, de una distribución de pesos optimizada para un motor concreto más que de un modelo entrenado desde cero.

El modelo subyacente es un transformer de mezcla de expertos (MoE) con 26 mil millones de parámetros totales y 4 mil millones activos por token, lo que permite un rendimiento cercano a un modelo denso grande con un coste de cómputo mucho menor. Incluye una torre de visión en BF16, lo que indica capacidades multimodales. El pack está pensado para ejecutarse en GPUs NVIDIA Blackwell (sm_120) con Basalt 0.6.0 o superior.

La relevancia de esta ficha radica en que documenta un artefacto muy específico: una cuantización NVFP4/FP8 de un modelo afinado para eliminar restricciones de seguridad, empaquetada para un runtime propietario. Es útil para quienes ya trabajan con Basalt o quieren evaluar el modelo heretic en hardware Blackwell, pero no es un modelo de propósito general ni está pensado para despliegues estándar con vLLM o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con torre de vision |
| Parametros totales | 26B (26 mil millones) |
| Parametros activos | 4B (4 mil millones) |
| Longitud de contexto | Hasta 262144 tokens en la verificacion del autor (sujeto al runtime Basalt) |
| Tipos de cuantizacion | NVFP4 en expertos enrutados, FP8 en atencion/MLP/head, BF16 en torre de vision |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pack Basalt (.basalt, 17.2 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 26B parámetros totales y 4B activos, lo que implica que solo una fracción de los expertos se activa por token. La torre de visión en BF16 confirma que el modelo es multimodal (texto e imagen). El pack Basalt aplica una cuantización mixta: NVFP4 para los expertos enrutados, FP8 para atención, MLP y cabeza de salida, y BF16 para la torre de visión. Además, incorpora un drafter de decodificación especulativa (google/gemma-4-26B-A4B-it-assistant), lo que acelera la generación.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en la información proporcionada. La variante "heretic" del modelo base sugiere un ajuste fino orientado a eliminar comportamientos de rechazo, pero no se detallan los datos ni el método. El empaquetado se realizó con Basalt 0.6.2.560.g9c51e137b mediante la herramienta de conversión convert.py, tomando el checkpoint original y el drafter como entradas.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo Gemma 4 26B A4B.
- Capacidades de visión: la torre de visión en BF16 permite procesar imágenes junto con texto.
- Decodificación especulativa integrada mediante el drafter assistant, con una tasa de aceptación del 47,2 % según la verificación del autor.
- Soporte de contexto largo: hasta 262144 tokens en la configuración verificada.
- Capacidad multimodal (texto e imagen) por la presencia de la torre de visión.
- No se dispone de información sobre tool calling, function calling, agentes o modo thinking en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Inferencia de contexto largo en hardware Blackwell: el pack está verificado con 262144 tokens de contexto en una RTX 5060 Ti de 16 GB, por lo que es adecuado para procesar documentos extensos o conversaciones multi-turno largas en GPUs de consumo de la generación Blackwell.
- Evaluación de modelos sin rechazos: al ser una variante heretic, sirve para estudiar el comportamiento del modelo cuando se eliminan las restricciones de seguridad, en entornos de investigación controlados.
- Procesamiento multimodal en local: la torre de visión en BF16 permite tareas de descripción de imágenes o respuesta a preguntas visuales en una GPU de consumo, algo poco habitual en modelos de 26B.
- Prototipado con decodificación especulativa: el drafter integrado y la tasa de aceptación del 47,2 % lo hacen útil para medir el impacto de la decodificación especulativa en throughput real.
- Despliegue en pipelines Basalt: para equipos que ya usan el runtime Basalt, este pack se integra directamente sin conversión adicional, con un tamaño de 17,2 GB.
- Benchmarking de cuantización NVFP4/FP8: permite comparar la calidad y velocidad de esta cuantización mixta frente al modelo en BF16 en tareas de texto e imagen.
- Investigación sobre alineación y seguridad: la variante heretic es un caso de estudio para analizar cómo el ajuste fino altera los comportamientos de rechazo.

## Benchmarks y rendimiento

El autor proporciona métricas de rendimiento en inferencia, no de calidad:

| Metrica | Valor | Hardware |
|---|---|---|
| Throughput de prefill (PP) | 1622,2 t/s | RTX 5060 Ti 16 GB |
| Throughput de generación (TG) | 102,0 t/s | RTX 5060 Ti 16 GB |
| Aceptación del drafter | 47,2 % | RTX 5060 Ti 16 GB |
| VRAM usada | 11,28 GiB | RTX 5060 Ti 16 GB |
| RAM usada | 12,26 GiB | RTX 5060 Ti 16 GB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 11,28 GiB en la configuración verificada (contexto 262144, KV en fp16, visión dinámica) en una RTX 5060 Ti de 16 GB.
- RAM del sistema: 12,26 GiB en la misma configuración.
- GPU recomendadas: NVIDIA Blackwell (sm_120) por requisito del runtime Basalt 0.6.0+. La verificación se hizo en RTX 5060 Ti 16 GB; GPUs Blackwell de gama superior (RTX 5070 Ti, 5080, 5090) deberían funcionar con más margen.
- Cabe en GPU de consumo: sí, al menos en RTX 5060 Ti 16 GB con la configuración indicada.
- Opciones de despliegue: exclusivamente Basalt 0.6.0+ (runtime propietario). No es compatible con vLLM, llama.cpp, Ollama ni TGI en el formato .basalt.
- Latencia y throughput: 1622,2 t/s de prefill y 102,0 t/s de generación en RTX 5060 Ti 16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Runtime |
|---|---|---|---|---|---|---|
| geoffsym/coder3101_gemma-4-26B-A4B-it-heretic-basalt | 26B | 4B | 262144 (verificado) | Apache 2.0 | .basalt | Basalt 0.6.0+ |
| coder3101/gemma-4-26B-A4B-it-heretic (base) | 26B | 4B | no disponible | Apache 2.0 | safetensors (presumible) | estandar (vLLM, TGI, etc.) |
| jesdga/Gemma-4-Basalt 26B-A4B | 26B | 4B | no disponible | Apache 2.0 | .basalt | Basalt 0.6.0+ |
| google/gemma-4-26B-A4B-it | 26B | 4B | no disponible | Gemma license | safetensors | estandar |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de benchmarks de calidad para comparar con alternativas de otros fabricantes. La diferencia clave frente al base es el formato Basalt y la cuantización NVFP4/FP8, que reducen el tamaño a 17,2 GB y habilitan la ejecución en GPUs de consumo Blackwell.

## Limitaciones y advertencias

- La variante "heretic" está diseñada para eliminar los rechazos de seguridad del modelo original; puede generar contenido que el modelo base rechazaría, con implicaciones éticas y legales.
- El pack solo funciona con Basalt 0.6.0+ en NVIDIA Blackwell (sm_120); no es portable a otros runtimes ni a GPUs no Blackwell.
- No se dispone de información sobre sesgos, tasas de alucinación ni evaluación de calidad en la información proporcionada.
- Los idiomas soportados no están documentados.
- Aunque la licencia es Apache 2.0, el modelo base Gemma 4 puede estar sujeto a la licencia Gemma de Google; conviene verificar la compatibilidad antes de uso comercial.
- El contexto de 262144 tokens está verificado en una configuración concreta; en GPUs con menos VRAM habrá que reducirlo.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día; no hay evidencia de uso en producción ni validación independiente.
- El SHA-256 del pack está publicado, pero no hay verificación de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/geoffsym/coder3101_gemma-4-26B-A4B-it-heretic-basalt
- Modelo base: https://huggingface.co/coder3101/gemma-4-26B-A4B-it-heretic
- Pack oficial Basalt Gemma 4: https://huggingface.co/jesdga/Gemma-4-Basalt
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Documentación Basalt para Gemma 4: https://github.com/jesdga95/basalt/blob/main/docs/models/gemma4.md
- Drafter: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
