# jiangzhuo9357/Hy-MT3-1.8B-ONNX

## Resumen

Hy-MT3-1.8B-ONNX es una compilacion en formato ONNX del modelo de traduccion tencent/Hy-MT3-1.8B, publicada por el usuario jiangzhuo9357. Su proposito es permitir la traduccion automatica directamente en el navegador mediante Transformers.js y WebGPU, sin necesidad de infraestructura de servidor. El modelo base pertenece a la familia Hunyuan (arquitectura `hunyuan_v1_dense`) y cuenta con 1.800 millones de parametros, un tamano que lo situa en la gama de modelos pequenos optimizados para inferencia en cliente.

La relevancia de esta build radica en que reduce la barrera de despliegue: al estar cuantizada en int4 y empaquetada en ONNX Runtime GenAI, puede ejecutarse en GPUs de consumo a traves de WebGPU. Se ofrecen dos variantes, `q4` y `q4f16`, que comparten los mismos pesos int4 pero difieren en el tipo de las activaciones y de la cache KV (float32 frente a float16). El repositorio ocupa 2,3 GB e incluye los ficheros de tokenizer heredados de otra build previa (konstbet/Hy-MT3-1.8B-ONNX).

La licencia es Apache-2.0, heredada del modelo original de Tencent, lo que facilita su uso comercial. No obstante, la model card no detalla la lista de idiomas soportados ni los datos de entrenamiento, remitiendo a la ficha del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | hunyuan_v1_dense (transformer denso, familia Hunyuan) |
| Parametros totales | 1.800 millones (1.8B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (MatMulNBits); variantes q4 (activaciones float32) y q4f16 (activaciones y KV cache float16) |
| Idiomas soportados | no disponible (la model card remite al modelo original) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (model_q4.onnx + model_q4.onnx_data; model_q4f16.onnx + model_q4f16.onnx_data) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `hunyuan_v1_dense`, un transformer denso de la familia Hunyuan de Tencent. Esta build no reentrena el modelo: se limita a convertirlo a ONNX mediante el model builder de ONNX Runtime GenAI, que aplica cuantizacion de pesos en int4 con el operador `MatMulNBits`. La variante `q4f16` mantiene las activaciones y la cache KV en float16 para aprovechar la extension `shader-f16` de WebGPU, mientras que `q4` ensancha todos los tensores float16 a float32 para adaptadores WebGPU sin esa extension. Con decodificacion greedy ambas variantes producen salidas iguales o practicamente identicas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card de esta build no los detalla y remite al modelo original. Los ficheros `q4f16` y los del tokenizer provienen sin cambios de konstbet/Hy-MT3-1.8B-ONNX (revision `bbd5b9b`); el fichero `NOTICE` documenta los cambios realizados.

## Capacidades

- Traduccion automatica de texto entre idiomas, con prompts especificos segun el par de lenguas (la model card indica un prompt distinto cuando el origen o el destino es el chino).
- Generacion de texto condicionada por prompts de instruccion en formato de chat (`role: user`).
- Decodificacion greedy (`do_sample: false`) para salidas deterministas.
- Ejecucion en navegador mediante Transformers.js con backend WebGPU.
- Soporte de las dos variantes de cuantizacion segun las capacidades del adaptador WebGPU.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Traduccion en el navegador sin servidor: el modelo se carga con Transformers.js y WebGPU, de modo que la traduccion ocurre en el dispositivo del usuario y los textos no salen del cliente, lo que resulta adecuado para contenido sensible.
- Extensiones de navegador para traduccion de paginas: al pesar entre 1,07 y 1,25 GB, puede descargarse una sola vez y reutilizarse en sesiones posteriores para traducir parrafos seleccionados.
- Aplicaciones web de documentacion multilingue: integrado en un editor o visor, permite traducir fragmentos bajo demanda sin coste de API ni latencia de red.
- Herramientas de escritorio Electron o Tauri: el runtime ONNX y WebGPU pueden aprovecharse en aplicaciones de escritorio que necesiten traduccion local sin conexion.
- Prototipado rapido de pipelines de traduccion: sirve para validar prompts y pares de idiomas antes de migrar a una infraestructura de servidor con el modelo original.
- Procesamiento por lotes en cliente: para usuarios que traducen grandes volumenes de texto corto (correos, mensajes, notas) en una interfaz web, evitando enviar datos a terceros.
- Educacion y demostraciones: util para mostrar en un taller como se despliega un modelo de traduccion cuantizado en WebGPU sin backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el peso de descarga es de 1,25 GB para `q4` y 1,07 GB para `q4f16`, a lo que hay que sumar la memoria de activaciones y cache KV.
- GPU recomendadas: cualquier GPU con soporte WebGPU en el navegador; para `q4f16` se requiere que el adaptador exponga la extension `shader-f16`.
- Cabe en GPU de consumo: si, al tratarse de un modelo de 1.8B cuantizado en int4; el limite practico lo marca el soporte WebGPU del navegador y la memoria del adaptador grafico.
- Opciones de despliegue: Transformers.js con backend WebGPU (documentado); al ser ONNX, podria ejecutarse con ONNX Runtime en otros entornos, aunque la model card solo documenta el uso via Transformers.js.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-ONNX (esta build) | 1.8B | no disponible | ONNX int4 | Apache-2.0 | Traduccion en navegador (WebGPU) |
| tencent/Hy-MT3-1.8B (original) | 1.8B | no disponible | safetensors | Apache-2.0 | Traduccion, inferencia en servidor |
| konstbet/Hy-MT3-1.8B-ONNX | 1.8B | no disponible | ONNX int4 | Apache-2.0 | Traduccion en navegador (build previa) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no especifica la lista de idiomas soportados; hay que consultar la ficha del modelo original antes de asumir cobertura para un par de lenguas concreto.
- No se documentan sesgos conocidos ni evaluaciones de calidad de traduccion para esta build.
- Riesgo de alucinacion y de traducciones inexactas inherente a los modelos generativos; conviene validar en dominios especializados.
- La longitud de contexto no esta disponible, lo que limita la planificacion de cargas con textos largos.
- Dependencia de WebGPU y, para `q4f16`, de la extension `shader-f16`; en navegadores o adaptadores sin soporte habra que usar `q4` o renunciar a la ejecucion en cliente.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar `LICENSE.txt` y `NOTICE` para conocer los cambios y atribuciones de esta build.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jiangzhuo9357/Hy-MT3-1.8B-ONNX
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Build previa de referencia: https://huggingface.co/konstbet/Hy-MT3-1.8B-ONNX
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
