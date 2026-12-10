# gastonmorixe/Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16

## Resumen

Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16 es un paquete de pesos cuantizados de forma mixta (4 bits g32 / 8 bits g64) derivado de Qwen/Qwen4-35B-A3B, publicado por el usuario gastonmorixe. Su proposito es ejecutar el modelo Qwen4-35B-A3B, de arquitectura MoE con vision y cabeza MTP (multi-token prediction), en Macs con Apple Silicon de generaciones M1 y M2, convirtiendo los tensores en coma flotante de BF16 a FP16 para aprovechar mejor el hardware de esas maquinas. El pack conserva la torre de vision de 333 tensores, la tabla n-gram de 20B que se transmite desde SSD y la cabeza MTP nativa de una capa.

El modelo base Qwen4-35B-A3B es un MoE de Qwen con 35B parametros nominales y 3B activos por token, orientado a tareas multimodales image-text-to-text. Este derivado no es un modelo nuevo: es un artefacto de despliegue que requiere un fork comunitario del runtime MTPLX (rama feat/qwen4-moe, version 2.13.3.1), ya que la version de PyPI (2.13.3) no puede cargarlo. La model card lo marca explicitamente como preview y documenta problemas abiertos de calidad numerica.

La relevancia actual es doble: por un lado, demuestra la viabilidad de servir un MoE multimodal con decodificacion especulativa en hardware de consumo Apple; por otro, expone con inusual franqueza las discrepancias numericas entre rutas de inferencia (FP16 frente a BF16, MTP frente a no-MTP, compilado frente a eager) que afectan a la reproducibilidad bit a bit. El repo ocupa 38 GB y acumula 412 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text) con cabeza MTP de 1 capa y torre de vision de 333 tensores |
| Parametros totales | 7.472.230.803 (segun safetensors del repo); el modelo base se denomina 35B-A3B |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta 4 bits (grupo 32) y 8 bits (grupo 64); tensores en coma flotante en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mtplx) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con aproximadamente 35B parametros totales y 3B activos por token, complementada con una torre de vision para entrada image-text-to-text. Este derivado anade una cabeza nativa de multi-token prediction (MTP) de una capa, que permite decodificacion especulativa: el modelo propone varios tokens por paso y un paso de verificacion los acepta o rechaza. El pack mantiene ademas una tabla n-gram de 20B parametros que se transmite desde SSD en lugar de residir en memoria, una decision de ingenieria orientada a reducir la huella de RAM en equipos Apple Silicon.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si el modelo base uso RLHF o DPO. La model card del derivado no documenta el proceso de entrenamiento, solo el de cuantizacion y conversion: los tensores en coma flotante se convierten de BF16 a FP16, y los tensores lineales se cuantizan de forma mixta a 4 y 8 bits. La innovacion tecnica destacable es el soporte de decodificacion especulativa mediante MTP integrado en el runtime MTPLX, con un ancho de verificacion por defecto de 4 (profundidad 3) en este pack.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), gracias a la torre de vision conservada.
- Decodificacion especulativa con multi-token prediction para acelerar la generacion.
- Razonamiento multi-paso y uso como motor de agentes, siempre que el runtime MTPLX lo soporte.
- Ejecucion local en Apple Silicon (M1 y M2) mediante el runtime MTPLX.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado local de asistentes multimodales en Mac: un desarrollador con un M1 o M2 puede cargar el pack y probar conversaciones con imagenes sin depender de la nube, aprovechando la torre de vision y la cuantizacion mixta para ajustar la huella de memoria.
- Investigacion sobre decodificacion especulativa: el pack sirve para medir la tasa de aceptacion de tokens draft y el impacto en throughput de la cabeza MTP en hardware Apple, comparando profundidades 2 y 3.
- Evaluacion de fidelidad numerica en cuantizacion: los scripts de quality gate incluidos permiten reproducir las mediciones de acuerdo de argmax y solapamiento top-20 entre FP16 y BF16, utiles para estudiar el impacto de la conversion de precision.
- Desarrollo de pipelines de inferencia en macOS: integracion del runtime MTPLX en herramientas locales de generacion de texto e imagen, con la tabla n-gram transmitida desde SSD para mantener la RAM bajo control.
- Pruebas de regresion de runtimes: los replays bit a bit documentados en la model card sirven como caso de estudio para validar bookkeeping de cache y rollback en bucles especulativos.
- Docencia y formacion: como ejemplo real de los compromisos entre velocidad, precision y memoria en el despliegue de MoE multimodales en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta mediciones internas de calidad numerica:

| Medicion | Resultado | Umbral | Estado |
|---|---|---|---|
| Acuerdo de argmax FP16 frente a BF16 | 93,75% | 90% | Pasa |
| Solapamiento top-20 FP16 frente a BF16 | 86,56% | 90% | Falla |
| Diferencia media de logits | 0,243 | no disponible | Informativo |
| Diferencia maxima de logits | 4,93 | no disponible | Informativo |
| KL media frente a referencia float32 (24 prompts) | 0,0058 | no disponible | Mejor que BF16 (0,0104) en 22 de 24 prompts |
| Igualdad de texto greedy con MTP frente a no-MTP (4 prompts) | 1 de 4 (profundidad 2), 2 de 4 (profundidad 3) | no disponible | Informativo |
| Igualdad de texto greedy con MTP frente a no-MTP (24 prompts) | 4 de 24 (profundidad 2), 5 de 24 (profundidad 3) | no disponible | Informativo |

## Requisitos de hardware

- VRAM/RAM unificada estimada: el repo ocupa 38 GB; se requiere un Mac con memoria unificada suficiente para cargar los pesos cuantizados mas la tabla n-gram transmitida desde SSD. No se especifica el minimo exacto en la informacion disponible.
- GPU recomendadas: Apple Silicon M1 y M2 (objetivo explicito del pack). No se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en Macs con Apple Silicon M1/M2 con RAM suficiente; no se indica compatibilidad con GPU NVIDIA de consumo.
- Opciones de despliegue: runtime MTPLX, concretamente el fork gastonmorixe/MTPLX rama feat/qwen4-moe (version 2.13.3.1). La version de PyPI 2.13.3 no puede cargarlo.
- Latencia y throughput: no disponibles como cifras absolutas; la model card menciona que el ancho de verificacion por defecto es 4 (profundidad 3) y que las discrepancias numericas documentadas no alteran las cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16 (este) | 7,47B en safetensors (base 35B-A3B) | no disponible | Apache 2.0 | Hugging Face, 412 descargas | Cuantizacion mixta 4/8 bits, FP16, requiere fork de MTPLX |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | no disponible | Hugging Face | Referencia oficial en BF16 |
| Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Speed | no disponible | no disponible | no disponible | Hugging Face | Pack BF16 usado como referencia del quality gate |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El quality gate de calidad FP16 frente al padre BF16 fallo en el solapamiento top-20 (86,56% frente al umbral del 90%), aunque paso en acuerdo de argmax.
- La salida greedy con MTP no es identica token a token a la de --no-mtp: solo 1 de 4 prompts coinciden a profundidad 2 y 2 de 4 a profundidad 3 en las pruebas de la model card.
- La ruta compilada del servidor no es bit a bit igual a la ruta eager: el byte de logits coincidio en 2 de 21 filas y la mayor diferencia fue de 2,6 logits en ancho 4.
- Requiere un fork comunitario no fusionado (PR youssofal/MTPLX#744) y una version concreta del runtime; la version de PyPI no es compatible.
- Marcado explicitamente como preview por el autor: no recomendado para produccion sin validacion propia.
- No se documentan sesgos conocidos, riesgo de alucinacion especifico ni limitaciones de idioma en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero las restricciones practicas derivadas del fork y de los problemas abiertos desaconsejan su uso en produccion sin pruebas adicionales.
- El modelo base se denomina 35B-A3B, pero el recuento real de parametros en safetensors es de 7,47B; conviene verificar la composicion exacta de los pesos antes de dimensionar el hardware.

## Enlaces

- Hugging Face: https://huggingface.co/gastonmorixe/Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fork del runtime: https://github.com/gastonmorixe/MTPLX (rama feat/qwen4-moe)
- Pull request upstream: https://github.com/youssofal/MTPLX/pull/744
- Runtime original: https://github.com/youssofal/mtplx
- Guia de serving y problemas conocidos: https://github.com/gastonmorixe/MTPLX/blob/feat/qwen4-moe/docs/qwen4-35b-a3b-serving.md#known-issues
