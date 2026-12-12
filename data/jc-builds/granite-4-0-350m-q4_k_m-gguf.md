# jc-builds/Granite-4.0-350M-Q4_K_M-GGUF

## Resumen

Granite-4.0-350M-Q4_K_M-GGUF es una distribucion cuantizada del modelo base ibm-granite/granite-4.0-350m de IBM, publicada por el usuario jc-builds. No se trata de un modelo nuevo ni reentrenado: los pesos son copias byte a byte de la distribucion GGUF oficial de IBM, empaquetadas en formato Q4_K_M junto con una configuracion movil (archivo haplo.json), pruebas de compatibilidad y documentacion orientada a su ejecucion en iPhone mediante la aplicacion Haplo con el motor Kuzco 1.3.0 o superior.

El modelo base es un transformer denso de 352.379.904 parametros (aproximadamente 350M), disenado por IBM para generacion de texto y tareas de extraccion sencillas. Esta variante concreta apunta a un caso de uso muy especifico: notas cortas, etiquetado y extraccion de datos simples en dispositivos con almacenamiento y memoria limitados. El paquete completo ocupa unos 237 MB y el autor recomienda un dispositivo con al menos 4 GB de memoria.

La relevancia de esta ficha es acotada: se trata de un artefacto de distribucion, no de un modelo con benchmarks propios. El autor es explicito sobre sus limitaciones: el seguimiento de instrucciones y la aritmetica son debiles, y en sus pruebas el preset movil acerto 14 de 36 comprobaciones estrictas de respuesta corta sobre tres semillas en un Apple M2. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Granite 4.0 350M de IBM) |
| Parametros totales | 352.379.904 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | contexto de entrenamiento del modelo base no disponible; el preset movil limita la ventana a 2.048 tokens |
| Tipos de cuantizacion | Q4_K_M (unico archivo incluido); el autor menciona que la variante Q5_K_M produjo puntuaciones invalidas en su prueba con Metal |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Granite 4.0 350M de IBM, un transformer denso de 352 millones de parametros. Esta publicacion no aporta informacion sobre la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card original de IBM y no se incluyen en la informacion disponible. Los pesos no han sido reentrenados ni modificados: la cuantizacion Q4_K_M se aplica sobre los archivos GGUF oficiales de IBM, fijados a una revision concreta del repositorio.

La innovacion de este paquete no es arquitectonica sino de despliegue. Incluye un preset movil documentado en haplo.json que define parametros de muestreo (temperatura 0.1, top-k 20, top-p 0.9, min-p 0 y penalizacion de repeticion 1.02), un limite de contexto de 2.048 tokens y lotes de hasta 64 tokens. La aplicacion puede reducir contexto y tamano de lote en funcion del margen de memoria, las condiciones termicas y la configuracion de energia del dispositivo. El autor probo el paquete con Kuzco sobre un Apple M2 y en un simulador de iPhone.

## Capacidades

- Generacion de texto conversacional basica, con plantilla de chat embebida en el GGUF.
- Extraccion de informacion simple a partir de notas cortas (por ejemplo, identificar una ciudad de entrega en un texto breve).
- Etiquetado y clasificacion de fragmentos textuales cortos.
- Ejecucion en dispositivo (on-device) en iPhone mediante Haplo y Kuzco, o en cualquier runtime compatible con GGUF.
- Compatibilidad con endpoints (tag endpoints_compatible en el repositorio).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, vision ni audio en la informacion disponible.
- El soporte multilingue no esta documentado; los idiomas no figuran en los metadatos.

## Casos de uso

- Extraccion de campos en notas de voz o texto en el movil: el modelo puede localizar entidades sencillas (ciudad, nombre, cantidad) en notas breves, que es exactamente el ejemplo que documenta el autor.
- Etiquetado rapido de fragmentos en aplicaciones iOS: clasificar textos cortos en categorias predefinidas sin salir del dispositivo, aprovechando el tamano de 237 MB del paquete.
- Asistentes de captura rapida: convertir una nota telegrafica en un registro estructurado minimo dentro de una app de productividad, con el preset de temperatura baja para reducir variabilidad.
- Filtrado previo en pipelines locales: descartar o marcar entradas irrelevantes antes de enviarlas a un modelo mayor en el servidor, reduciendo coste de inferencia remota.
- Pruebas de integracion de runtimes GGUF en movil: sirve como modelo de referencia ligero para validar Haplo, Kuzco o llama.cpp en simuladores y dispositivos Apple antes de desplegar modelos mayores.
- Demos y prototipos offline: aplicaciones que deben funcionar sin conectividad y donde la tarea es acotada y de bajo riesgo, aceptando la precision limitada del modelo.
- No es adecuado para conversacion general, calculo aritmetico ni tareas que requieran seguimiento de instrucciones complejo, segun advierte el propio autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de evaluacion es la prueba de compatibilidad del autor: el preset movil acerto 14 de 36 comprobaciones estrictas de respuesta corta sobre tres semillas en un Apple M2. El autor indica que estas pruebas miden compatibilidad bajo las condiciones descritas, no calidad general del modelo. No se aportan cifras de latencia ni throughput; el autor senala que velocidad, memoria disponible y bateria varian en telefonos fisicos.

## Requisitos de hardware

- Almacenamiento: 237 MB para el archivo GGUF (236.985.760 bytes).
- Memoria del dispositivo: el autor recomienda un minimo de 4 GB de memoria en el dispositivo; la memoria disponible para una app varia segun la actividad del resto del sistema.
- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del archivo, la carga en memoria rondaria los 0,24 GB para los pesos en Q4_K_M mas el overhead del runtime y la cache KV.
- GPU recomendadas: el autor solo documenta pruebas en Apple M2 y en simulador de iPhone; no se especifican GPU de escritorio.
- Cabe en GPU de consumo: si, con margen amplio en cualquier GPU con al menos 1 GB de memoria libre, aunque no se aportan mediciones.
- Opciones de despliegue: Haplo con Kuzco 1.3.0 o superior (preset incluido); cualquier runtime GGUF como llama.cpp u otros compatibles aplicando manualmente los parametros del preset.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Granite-4.0-350M-Q4_K_M-GGUF (esta ficha) | 352M | preset movil de 2.048 tokens | GGUF Q4_K_M | Apache 2.0 | Paquete orientado a iPhone con preset y pruebas de compatibilidad |
| ibm-granite/granite-4.0-350m | 352M | no disponible en esta informacion | safetensors | Apache 2.0 | Modelo base oficial de IBM, sin cuantizar |
| ibm-granite/granite-4.0-350m-GGUF | 352M | no disponible en esta informacion | GGUF | Apache 2.0 | Distribucion GGUF oficial de IBM de la que proceden los pesos |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada; las tres comparten pesos y solo difieren en formato y empaquetado.

## Limitaciones y advertencias

- Seguimiento de instrucciones y aritmetica debiles, segun el propio autor; no recomendado para conversacion general.
- Precision limitada: 14 de 36 comprobaciones estrictas superadas en la prueba del autor sobre Apple M2, un resultado que mide compatibilidad, no calidad.
- La variante Q5_K_M produjo puntuaciones invalidas en la prueba con Metal del autor; el paquete usa Q4_K_M por ese motivo.
- Contexto efectivo reducido a 2.048 tokens en el preset movil; el contexto de entrenamiento del modelo base no se documenta en esta informacion.
- Idiomas soportados no documentados; no se puede garantizar un comportamiento correcto fuera del ingles sin verificacion.
- Riesgo de alucinacion inherente a un modelo de 350M; verificar de forma independiente cualquier resultado importante.
- No se documentan sesgos especificos, pero al ser una cuantizada del modelo de IBM, hereda los del modelo base, no descritos aqui.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar la atribucion indicada en el archivo NOTICE del repositorio.
- Es un artefacto de distribucion de un tercero (jc-builds), no una publicacion oficial de IBM; la trazabilidad depende de la revision fijada del repositorio oficial.
- Rendimiento en telefonos fisicos (velocidad, memoria, bateria) no medido y variable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jc-builds/Granite-4.0-350M-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-350m/tree/bd8a1497065c0d6ba1ef19af6b0d2b14bacf71c2
- Distribucion GGUF oficial: https://huggingface.co/ibm-granite/granite-4.0-350m-GGUF/tree/e9eb7109c8415b16669bb0a2207c151babc4d18a
