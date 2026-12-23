# eyes-ml/Muse-Glimmer-1.5-30B-assistant

## Resumen

Muse-Glimmer-1.5-30B-assistant es el drafter DFlash-2 en BF16 publicado por eyes-ml para decodificacion especulativa junto al modelo base Muse-Glimmer-1.5-30B de Meta Superintelligence Labs. No es un modelo de lenguaje autonomo: es un modulo auxiliar de unos 2,77 mil millones de parametros (segun los metadatos del Hub) que propone tokens candidatos que el modelo principal verifica en paralelo, acelerando la generacion sin alterar la distribucion de salida.

El modelo base es un transformer causal denso de aproximadamente 29,6 mil millones de parametros con un encoder de percepcion ViT-G/14 de unos 1,8 mil millones, contexto de mas de 1 millon de tokens, atencion con patron [Local, Local, Local, Global] y ventana deslizante de 2048, y soporte nativo de imagen y video como entrada. La ficha del drafter es relevante ahora porque la decodificacion especulativa se ha convertido en la palanca principal para reducir latencia en despliegues locales de modelos de 30B, y este repositorio documenta el emparejamiento exacto drafter-modelo con cuantizacion NVFP4 e INT4.

El repositorio ocupa 5,5 GB, se distribuye en safetensors con licencia Apache 2.0 y esta etiquetado con los papers arXiv:2504.13181 (encoder de percepcion) y arXiv:2609.19969 (cuantizacion de KV cache global). El modelo base tiene fecha de lanzamiento en diciembre de 2026 y corte de conocimiento el 28 de febrero de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter DFlash-2 (5 capas, ~2,8B) para decodificacion especulativa; modelo base: transformer causal denso con encoder de percepcion |
| Parametros totales | 2.772.159.744 (drafter, metadatos del Hub); ~29,6B en el modelo base (incluye encoder de vision) |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | 1M+ tokens (modelo base) |
| Tipos de cuantizacion | BF16 (este repo); el modelo base ofrece NVFP4 e INT4 (INT4w/INT8a), y el drafter dispone de variantes W4A16 NVFP4 y W4A16 INT4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El drafter DFlash-2 tiene 5 capas y unos 2,8 mil millones de parametros, y se entrena con QAT en W4A16 para las variantes cuantizadas (atencion, MLP y proyeccion de caracteristicas, sin cuantizar activaciones ni KV cache). El modelo base sobre el que opera es un transformer causal denso con 52 capas, dimension oculta 6656, 32 cabezas de consulta y 2 de clave/valor (GQA 16:1), dimension de cabeza 128, FFN SwiGLU con dimension intermedia 19.968, atencion con compuerta y patron [Local, Local, Local, Global] con ventana deslizante de 2048. La codificacion posicional es RoPE con theta 500.000 aplicada solo en las capas locales. El vocabulario es de 202.048 tokens (200.000 BPE mas 2.048 especiales).

El encoder de percepcion es un ViT-G/14 de 50 capas, ancho 1536 y patch 14, con hasta 4.096 tokens visuales por imagen. El modelo base se distribuye con dos esquemas cuantizados obtenidos mediante destilacion consciente de cuantizacion (QAD) desde BF16: NVFP4 para GPU Blackwell y INT4 asimetrico (grupo 256, escalas y puntos cero FP16) con activaciones INT8 dinamicas por token para hardware con operaciones INT8 nativas. Segun la model card, NVFP4 presenta una perdida media de precision del 1,3 % frente al 2,0 % de INT4. El entrenamiento del modelo base uso datos multimodales de fuentes publicas, de terceros y de productos de Meta; no se indica el numero de tokens.

## Capacidades

- Generacion de texto autoregresiva acelerada mediante decodificacion especulativa verificada por el modelo base.
- Razonamiento y codigo en el modelo base, con trazas de razonamiento y secuencias de llamadas a herramientas mas concisas que en la version 1.0.
- Soporte de tool calling y function calling, gestionado por el motor muse-inference y por el modelo base.
- Flujos agente multi-paso y tareas de codigo de larga duracion gracias al contexto de 1M+ tokens.
- Entrada multimodal: texto, imagen y video (salida solo texto).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido: no disponible como capacidad declarada del drafter.
- Multi-sesion en el servidor HTTP local de muse-inference.

## Casos de uso

- Aceleracion de inferencia local del modelo base: emparejar este drafter con Muse-Glimmer-1.5-30B en un motor compatible con decodificacion especulativa reduce la latencia por token sin cambiar las salidas, algo critico en equipos de consumo.
- Asistentes de programacion en IDE: el modelo base completa tareas de codigo multi-paso y el drafter mantiene la interactividad en edicion continua, donde la latencia percibida importa mas que el throughput bruto.
- Agentes autonomos de larga duracion: con 1M+ tokens de contexto, el modelo base puede mantener el estado de una tarea de refactorizacion o investigacion extensa mientras el drafter acelera cada turno.
- Analisis de documentacion tecnica con imagenes y video: diagramas de arquitectura, capturas de pantalla o grabaciones de demo se procesan como entrada multimodal (hasta 4.096 tokens visuales por imagen) para generar explicaciones o parches.
- Servicio HTTP local para aplicaciones existentes: muse-inference expone un servidor local con tool calling y multi-sesion, de modo que herramientas ya integradas con APIs compatibles pueden apuntar a el sin reescritura.
- Despliegue en hardware sin aceleracion NVFP4: las variantes INT4 con activaciones INT8 permiten servir el modelo en Apple M5+, GPU NVIDIA pre-Blackwell, GPU AMD/Intel y CPU, con el drafter en W4A16.
- Evaluacion comparativa de decodificacion especulativa: el repositorio sirve como referencia reproducible para medir tasas de aceptacion de tokens y speedups frente a decodificacion estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica cifra de rendimiento declarada es la perdida media de precision de las cuantizaciones del modelo base: 1,3 % para NVFP4 y 2,0 % para INT4.

## Requisitos de hardware

- VRAM del drafter: 5,5 GB en BF16 (tamano del repositorio); las variantes W4A16 NVFP4 e INT4 reducen sustancialmente esa huella.
- VRAM del modelo base: no se proporciona cifra explicita; con ~29,6B parametros, la carga en BF16 requiere del orden de 60 GB, y las variantes NVFP4/INT4 aproximadamente la mitad, mas la KV cache (13 capas globales y 39 locales con ventana 2048).
- GPU recomendadas: NVIDIA Blackwell para NVFP4 nativo; GPU NVIDIA pre-Blackwell, AMD/Intel y Apple M5+ para INT4 con activaciones INT8; CPU como opcion de respaldo en W4A16.
- GPU de consumo: no se confirma que el modelo base completo quepa en una GPU de consumo; la model card afirma aceleracion en hardware de consumo compatible, sin detallar modelos.
- Motores de despliegue: muse-inference (PyTorch, ExecuTorch y Helion) como motor de referencia; el soporte nativo en motores upstream estaba pendiente en el momento de publicacion segun la guia de inicio.
- Latencia y throughput: no disponibles; dependen del motor, del hardware y de la tasa de aceptacion del drafter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-assistant (este repo) | ~2,77B (drafter) | 1M+ (modelo base) | Drafter DFlash-2 para decodificacion especulativa | Apache 2.0 | Hugging Face, safetensors BF16 |
| Muse-Glimmer-1.5-30B | ~29,6B | 1M+ | Modelo base multimodal con tool calling | Apache 2.0 | Hugging Face, BF16/NVFP4/INT4 |
| Muse-Glimmer-1.0 | No disponible | No disponible | Generacion anterior del modelo base | Apache 2.0 (segun la coleccion) | Hugging Face |
| Otros drafters de decodificacion especulativa | No disponible | No disponible | Propuesta de tokens candidatos | Variable | No disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento del drafter con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Este repositorio no es utilizable de forma autonoma: requiere el modelo base Muse-Glimmer-1.5-30B y un motor con soporte de decodificacion especulativa DFlash-2.
- El soporte nativo en motores upstream no estaba disponible en el momento de la publicacion; la guia de inicio temporal es la via documentada.
- El drafter BF16 de este repo no incorpora la cuantizacion W4A16 de las variantes optimizadas, por lo que su huella de memoria es mayor.
- La cuantizacion del modelo base introduce degradacion medible de precision (1,3 % en NVFP4 y 2,0 % en INT4 de media); conviene validar tareas sensibles con la version BF16.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones especificas en la informacion disponible; el modelo base se entreno con datos de productos de Meta, lo que puede introducir sesgos no caracterizados.
- Idiomas soportados no declarados: no se puede asumir cobertura multilingue sin evaluacion propia.
- La fecha de corte de conocimiento del modelo base es el 28 de febrero de 2026; hechos posteriores no estan cubiertos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas aqui.

## Enlaces

- Repositorio del drafter: https://huggingface.co/eyes-ml/Muse-Glimmer-1.5-30B-assistant
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guia de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Paper del encoder de percepcion: https://arxiv.org/abs/2504.13181
- Paper de cuantizacion de KV cache global: https://arxiv.org/abs/2609.19969
- Blog de DFlash-2: https://inco.ai/blog/dflash2/
- Documentacion de QAD de NVIDIA: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
