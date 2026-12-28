# BombyxNetwork/Qwen3.5-4B-bombyx

## Resumen

Qwen3.5-4B-bombyx es una configuracion certificada de Bombyx PoUW (Proof of Useful Work) para el modelo Qwen/Qwen3.5-4B de Alibaba, publicada por BombyxNetwork. No es un modelo nuevo: es un manifiesto de gateway y una configuracion de kernel que fija la revision upstream `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` de Qwen3.5-4B y la ejecuta con un esquema de cuantizacion `int7` bit-exacto denominado `w8a8-int7-pouw-all` (NoisyGEMM) sobre GPU NVIDIA CUDA sm61+ y Apple Silicon Metal.

El objetivo es doble: por un lado, ofrecer un tier de proveedor de "alta especificacion" orientado a extraccion estructurada, razonamiento e inferencia por lotes con mayor precision; por otro, integrar la inferencia en la red de proveedores de Bombyx con precios de gateway definidos en su token BOMX (0,025 BOMX por 1k tokens de entrada y 0,10 BOMX por 1k tokens de salida).

Su relevancia ahora es acotada pero especifica: interesa a operadores de proveedores que quieran unirse a la red Bombyx y a desarrolladores que necesiten ejecutar Qwen3.5-4B con el perfil de kernel `pouw-int7-all-profile4` de forma reproducible y verificable. Con 0 descargas y 0 likes en el momento de la consulta y un tamano de repositorio de 0,0 GB, el repositorio contiene esencialmente el manifiesto, no los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-4B; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 4B (segun el identificador del modelo base) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 8.192 tokens de entrada; maximo 512 tokens de salida; 64 lineas por lote |
| Tipos de cuantizacion | int7 bit-exacto (`w8a8-int7-pouw-all`, kernel `pouw-int7-all-profile4`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | No se distribuyen pesos en este repositorio; se usan los pesos upstream de `Qwen/Qwen3.5-4B` en la revision fijada y el manifiesto `manifest.json` |
| Libreria | bombyx |
| Modelo base | Qwen/Qwen3.5-4B (relacion: quantized) |
| Revision upstream fijada | 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a |
| SHA-256 del tokenizer | 5f9e4d4901a92b997e463c1f46055088b6cca5ca61a6522d1b9f64c4bb81cb42 |
| Hardware objetivo | NVIDIA CUDA sm61+ y Apple Silicon Metal |
| Precio de gateway | 0,025 BOMX / 1k tokens de entrada; 0,10 BOMX / 1k tokens de salida |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/Qwen3.5-4B, un modelo de 4.000 millones de parametros para generacion de texto y conversacion. La informacion proporcionada no detalla el numero de capas, la dimension de atencion, el tipo de atencion ni la composicion del dataset de entrenamiento del modelo base, por lo que esos datos deben consultarse en la model card de Qwen.

Lo que anade esta ficha es la capa de ejecucion de Bombyx: el kernel `pouw-int7-all-profile4`, que ejecuta un NoisyGEMM con cuantizacion `int7` bit-exacta en modalidad `w8a8-int7-pouw-all`. Esto implica activaciones y pesos en 8 bits con un formato interno de 7 bits para la prueba de trabajo util, de modo que el resultado numerico es reproducible entre proveedores. La revision upstream esta fijada por hash y el tokenizer por SHA-256, lo que permite verificar que todos los nodos ejecutan exactamente los mismos artefactos. No se menciona RLHF, DPO ni decodificacion especulativa en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y extraccion estructurada de mayor precision, segun la propia descripcion del tier "High-Spec".
- Inferencia por lotes, con un limite declarado de 64 lineas por lote y 512 tokens de salida por peticion.
- Ejecucion verificable mediante Proof of Useful Work con cuantizacion `int7` bit-exacta.
- Compatibilidad con proveedores en NVIDIA CUDA sm61+ y Apple Silicon Metal.
- Tool calling, function calling, capacidades de agente, vision, audio o modo de razonamiento explicito: no disponibles en la informacion proporcionada.

## Casos de uso

- Extraccion estructurada de datos en produccion: el modelo esta orientado explicitamente a "structured extraction" con mayor precision; se usaria para convertir documentos en JSON o registros tabulares con un limite de 512 tokens de salida por lote, suficiente para una fila o un objeto por peticion.
- Procesamiento por lotes de lineas: el limite de 64 lineas por lote encaja con tareas de enriquecimiento de registros (clasificacion, normalizacion, etiquetado) donde cada linea se procesa de forma independiente y reproducible.
- Unirse como proveedor en la red Bombyx: un operador con GPU NVIDIA o Apple Silicon puede desplegar el worker oficial (`ghcr.io/bombyxnetwork/bombyx-worker:cuda`), usar `manifest.json` con la revision fijada de Qwen3.5-4B y servir peticiones cobrando en BOMX.
- Verificacion de inferencia reproducible: al estar fijados el hash de revision, el SHA-256 del tokenizer y un kernel `int7` bit-exacto, es un banco de pruebas para auditar que dos maquinas producen la misma salida numerica.
- Razonamiento de contexto medio en entornos con GPU de gama media: 8.192 tokens de entrada son suficientes para resumen de informes, analisis de contratos breves o soporte tecnico con historial moderado, con un coste de VRAM bajo gracias a la cuantizacion de 8/7 bits.
- Prototipado de gateways con precios definidos: los precios explicitos por 1k tokens permiten calcular costes de integracion antes de desplegar, algo util para equipos que evaluan alternativas de proveedor.
- Evaluacion comparativa de cuantizacion: util para medir la perdida de calidad de `int7` frente a pesos en bfloat16 del mismo Qwen3.5-4B en tareas de extraccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia general para un modelo de 4B cuantizado a 8 bits, el peso ocuparia en torno a 4-5 GB, pero la informacion proporcionada no confirma esta cifra.
- GPU compatibles declaradas: NVIDIA CUDA con capacidad de computo sm61 o superior y Apple Silicon con Metal.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas NVIDIA de 8 GB o mas con el kernel CUDA indicado; el dato exacto no esta disponible.
- Opciones de despliegue: worker oficial de Bombyx, `docker pull ghcr.io/bombyxnetwork/bombyx-worker:cuda` junto con `manifest.json` y los pesos de `Qwen/Qwen3.5-4B` en la revision fijada. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-bombyx | 4B | 8.192 entrada / 512 salida | int7 bit-exacto (`w8a8-int7-pouw-all`) | Apache-2.0 | Manifiesto y configuracion en Hugging Face; pesos desde el modelo base |
| Qwen/Qwen3.5-4B | 4B | no disponible | no disponible (pesos originales) | Apache-2.0 | Hugging Face |
| Alternativas de ~4B para extraccion estructurada | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion cuantitativa de rendimiento con Qwen3.5-4B sin cuantizar o con otros modelos de 4B no puede realizarse con la informacion disponible: no hay benchmarks publicados en esta ficha.

## Limitaciones y advertencias

- El repositorio contiene un manifiesto de configuracion y gateway, no los pesos: con 0,0 GB de tamano, el usuario debe descargar `Qwen/Qwen3.5-4B` en la revision exacta `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`, y un fallo en esta pin hace que la ejecucion no sea valida para la red.
- La ventana de salida esta limitada a 512 tokens y la de entrada a 8.192, muy por debajo de lo habitual en modelos de su generacion; esto restringe resumenes largos y razonamiento extendido.
- Limite de 64 lineas por lote: un procesamiento mayor requiere particionar, con la perdida de contexto agregado que ello implica.
- Riesgo de alucinacion no evaluado: no hay benchmarks ni evaluaciones de fidelidad publicadas, algo critico en extraccion estructurada donde un campo inventado puede propagarse aguas abajo.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue de Qwen3.5-4B sin consultar la model card upstream.
- Licencia Apache-2.0 en el modelo base y en esta configuracion: permite uso comercial, pero el acceso a la red y el pago en BOMX introducen una dependencia de un token cripto y de un proveedor externo cuyas condiciones de servicio en docs.bombyx.network deben revisarse por separado.
- Ausencia de traccion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de despliegues en produccion.
- La cuantizacion int7 introduce una perdida de precision frente a los pesos originales cuyo impacto no esta cuantificado en la informacion disponible.

## Enlaces

- Hub de Hugging Face: https://huggingface.co/BombyxNetwork/Qwen3.5-4B-bombyx
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Documentacion de proveedores de Bombyx: https://docs.bombyx.network
- Imagen de worker CUDA: ghcr.io/bombyxnetwork/bombyx-worker:cuda
