# ahrazzle/silinemotron35-30b-v2

## Resumen

SiliNemotron-3.5 30B-A3B v2 es una copia cuantizada y recomprimida del modelo NVIDIA Nemotron-3.5-Lightning-30B-A3B-BF16, publicada por el usuario ahrazzle en Hugging Face. El objetivo declarado es ejecutar un modelo híbrido de clase 30B dentro de un presupuesto de 8 GiB de VRAM y 31 GiB de RAM de host, mediante un unico archivo binario de 8,2218 GiB en formato propietario `.slqw v5`.

El modelo conserva la arquitectura híbrida del original: 23 capas Mamba-2 de espacio de estados, 23 capas de mezcla de expertos (MoE) con 128 expertos y top-6 activos por token, y 6 capas de atencion con grouped-query attention (GQA), con 52 capas totales, dimension oculta de 2688 y vocabulario de 131072 tokens. La compresion emplea codecs de reticulado E8 y D4 con cuantizacion de bloques de 1,5625 a 4,125 bits por peso, mas 214 tensores pequenos o sensibles mantenidos en FP32.

Es relevante porque propone una via para llevar modelos MoE hibridos de gran tamano a GPUs de gama consumer con 8 GiB de memoria, aunque el propio autor advierte de que la calidad tras descompresion (SQNR minimo de 9,9361 dB), la perplejidad, la velocidad y el comportamiento real en 8 GiB de VRAM no estan verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 23 capas Mamba-2 (SSM) + 23 capas MoE (ReLU^2) + 6 capas GQA, 52 capas totales |
| Parametros totales | 30B (clase 30B-A3B segun el modelo base; recuento exacto no disponible) |
| Parametros activos | 3B (clase A3B; no disponible el desglose exacto) |
| Longitud de contexto | 65536 tokens (no verificado) |
| Tipos de cuantizacion | Codecs de reticulado `D4_SHIFT256_H64` (2,125 bpw), `E8_H64` (4,125 bpw), `D4_4D4STAR_H64` (1,5625 bpw), `MXFP8_G32` (8,25 bpw) y `FP32_RAW` para 214 tensores sensibles |
| Idiomas soportados | No disponible |
| Licencia | `openmdw-1.1` (etiqueta `other` en Hugging Face) |
| Formato de pesos | Archivo binario propietario `.slqw v5` (8.828.064.384 bytes, 8,2218 GiB); requiere runtime CUDA personalizado |

## Arquitectura y entrenamiento

El modelo base es una pila hibrida que alterna tres tipos de capa: Mamba-2, un modelo de espacio de estados que procesa la secuencia en una pasada con coste lineal en lugar de atencion cuadratica, lo que resulta mas barato en entradas largas; capas MoE con 128 expertos y 6 activos por token, cada uno una red feed-forward pequena con activaciones ReLU^2; y 6 capas de atencion con grouped-query attention, donde varios cabezales de consulta comparten cabezales de clave y valor para reducir memoria. La geometria del archivo declara 52 capas, dimension oculta 2688 y vocabulario 131072.

La cuantizacion empaqueta 6243 tensores y descarta 270 tensores del cabezal de prediccion multi-token (mtp) del modelo original. Los codecs `E8_H64` y `D4_SHIFT256_H64` redondean grupos de numeros a los reticulados E8 y D4, almacenando el punto de reticulado elegido mas un byte de escala; las capas de atencion y los tensores sensibles conservan mas precision (4,125 bpw) que los pesos MLP y de expertos (2,125 bpw). El embedding y el LM head usan `E8_H64`. Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no se detallan en la informacion disponible. El autor indica que el empaquetado se ejecuto en una GPU en la nube y las comprobaciones de SQNR zero-shot en CPU, quedando pendiente la evaluacion en runtime de Stage-3.

## Capacidades

- Generacion de texto autoregresiva a partir de un prompt; el modelo es solo de texto (los tensores mtp se eliminaron).
- Razonamiento y generacion de codigo: el modelo base pertenece a la familia Nemotron-3.5 Lightning, orientada a generacion de texto general, aunque las capacidades concretas del modelo base no se detallan en la informacion disponible.
- Procesamiento de contextos largos: ventana objetivo de 65536 tokens (no verificada), favorecida por las capas Mamba-2 de coste lineal.
- Eficiencia por esparsidad: solo 6 de 128 expertos se activan por token, de modo que la mayor parte de los pesos comprimidos permanece inactiva.
- Capacidades multilingues: no disponibles.
- Tool calling, function calling, modo agente o vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de 8 GiB: el caso de uso principal declarado por el autor es ejecutar un modelo de clase 30B (3B activos) en GPUs consumer con 8 GiB de VRAM y 31 GiB de RAM de host, algo inviable con los pesos BF16 originales.
- Experimentacion e investigacion en cuantizacion: el archivo sirve como banco de pruebas para evaluar codecs de reticulado E8/D4 y medir la perdida de calidad (SQNR) frente a los pesos safetensors originales.
- Procesamiento de documentos largos: con una ventana objetivo de 65536 tokens y capas Mamba-2 de coste lineal, el modelo es adecuado para resumir o extraer informacion de documentos extensos en entornos con memoria limitada.
- Prototipado de asistentes conversacionales en estaciones de trabajo modestas: permite validar pipelines de generacion de texto multi-turno antes de migrar a hardware mayor.
- Generacion de codigo en local: la clase 3B activos reduce el coste por token, lo que facilita completado de codigo y explicaciones tecnicas en portatiles con GPU de 8 GiB.
- Evaluacion de despliegue con runtimes personalizados: util para equipos que desarrollan runtimes CUDA que soportan simultaneamente capas SSM, MoE y GQA con formatos `.slqw`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de calidad reportado es la relacion senal-ruido de cuantizacion (SQNR) tras descompresion zero-shot: minimo de 9,9361 dB y media de 15,2314 dB solo para tensores cuantizados. El autor indica explicitamente que la perplejidad del modelo completo, la precision, la velocidad y el comportamiento real en GPU de 8 GiB quedan sin verificar. Tampoco se registraron datos de consumo energetico ni de tokens por julio.

## Requisitos de hardware

- VRAM objetivo: 8 GiB (objetivo de diseno del archivo, no verificado en runtime).
- RAM de host: 31 GiB.
- GPU recomendadas: el autor menciona hardware Ampere de 8 GiB para la evaluacion pendiente; no se especifican modelos concretos como RTX 4090, A100 o H100.
- Compatibilidad consumer: si cabe en GPUs de 8 GiB segun el diseno, pero el ajuste real en memoria no esta verificado.
- Opciones de despliegue: requiere un runtime CUDA personalizado que entienda el formato `.slqw v5` y los tres tipos de capa (Mamba-2, MoE y GQA). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles ("Not recorded").
- Modo de KV-cache objetivo: `nvfp4` con contexto de 65536 tokens (no verificado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| SiliNemotron-3.5 30B-A3B v2 | 30B totales / 3B activos (clase) | 65536 (no verificado) | `.slqw v5`, 8,22 GiB | openmdw-1.1 | Publicado; calidad y velocidad sin verificar |
| NVIDIA Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B totales / 3B activos | No disponible | Safetensors BF16 | openmdw-1.1 | Modelo base oficial |
| Alternativas de clase 30B MoE en 8 GiB | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con otros modelos cuantizados de la misma categoria no esta disponible en la informacion proporcionada; el unico punto de referencia directo es su propio modelo base en BF16, del que este archivo deriva por cuantizacion.

## Limitaciones y advertencias

- Perdida de precision por compresion: SQNR minimo de 9,9361 dB tras descompresion zero-shot, lo que anticipa degradacion de calidad no cuantificada en perplejidad ni en tareas reales.
- Calidad no verificada: perplejidad, precision end-to-end, velocidad de decodificacion, comportamiento de la KV-cache y ajuste real en 8 GiB de VRAM quedan pendientes de evaluacion.
- Solo texto: los 270 tensores mtp se eliminaron, por lo que no hay soporte de imagen, video ni audio.
- Dependencia de runtime propietario: el formato `.slqw v5` exige un runtime CUDA personalizado; no hay integracion conocida con ecosistemas estandar como llama.cpp, vLLM u Ollama.
- Sesgos conocidos: no disponibles; al derivar del modelo base de NVIDIA, hereda los sesgos de este, no documentados aqui.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas soportados: no disponibles, por lo que no se puede garantizar cobertura multilingue.
- Licencia: `openmdw-1.1` (etiqueta `other`); el archivo incluye el texto completo en `LICENSE` y `NOTICE_UPSTREAM_LICENSE.txt`, y cualquier uso comercial debe revisarse contra esos terminos y la licencia del modelo base.
- Telemetria energetica ausente: no hay datos de potencia, energia por token ni tokens por julio; el estado declarado es `UNCONTROLLED_LAPTOP_NOT_CLAIMED`.
- Madurez: 99 descargas y 0 likes en el momento de la consulta; proyecto de autor individual sin evaluacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/silinemotron35-30b-v2
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Licencia del modelo base (openmdw-1.1): https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16/blob/a9904d24bcc1d289a1950fa9d2b978c47cf903b9/LICENSE
- Commit fijado del modelo base: a9904d24bcc1d289a1950fa9d2b978c47cf903b9
