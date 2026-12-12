# jc-builds/Granite-4.2-3B-Q4_K_M-GGUF

## Resumen

Granite-4.2-3B-Q4_K_M-GGUF es una distribucion cuantizada en formato GGUF del modelo base ibm-granite/granite-4.2-3b de IBM, empaquetada por el usuario jc-builds para su uso en dispositivos moviles, concretamente en iPhone. El paquete incluye los pesos en cuantizacion Q4_K_M (2.244 MB), un fichero de configuracion especifico para la app Haplo (haplo.json) y documentacion sobre los ajustes recomendados de inferencia. No se ha reentrenado ni modificado el modelo: los ficheros GGUF son copias byte a byte de la distribucion oficial de IBM.

El modelo resuelve el problema de ejecutar un LLM de proposito general en local sobre hardware con memoria limitada, sin depender de la nube. Esta orientado a conversacion general, resumenes y extraccion estructurada, con razonamiento opcional. El preset movil limita el contexto a 8.192 tokens y lotes de hasta 256 tokens, y recomienda un dispositivo con al menos 8 GB de memoria.

Es relevante ahora porque demuestra el flujo completo de despliegue on-device de un modelo de 3.660 millones de parametros en un telefono, con pruebas de compatibilidad documentadas (30 de 36 comprobaciones estrictas de respuesta corta superadas en un Apple M2). La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Granite 4.2 de IBM; detalles de atencion no disponibles en la informacion proporcionada) |
| Parametros totales | 3.659.737.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens en el preset movil; contexto entrenado del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (unico fichero incluido) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Granite 4.2 3B de IBM: no se especifica si emplea atencion completa, atencion lineal u otra variante, ni el numero de capas, cabezas o dimension del estado oculto. Lo que si se confirma es que se trata de un transformer de 3.660 millones de parametros, con plantilla de chat embebida en el GGUF y soporte de razonamiento opcional mediante etiquetas think.

Respecto al entrenamiento, esta ficha no aporta datos sobre el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO; esa informacion corresponderia a la model card del modelo base de IBM, que no se incluye aqui. La innovacion tecnica de este paquete concreto no esta en los pesos, sino en el empaquetado: configuracion movil con contexto y tamano de lote adaptativos segun memoria disponible, condiciones termicas y ajustes de energia, y pruebas de compatibilidad reproducibles sobre Apple M2 e iPhone simulator. Los pesos no han sido reentrenados ni modificados.

## Capacidades

- Generacion de texto conversacional de proposito general.
- Resumen de documentos y textos.
- Extraccion estructurada con salida JSON (el ejemplo de la model card pide devolver solo JSON con claves city y count).
- Razonamiento opcional activable; la model card recomienda usarlo solo en preguntas dificiles para ahorrar bateria.
- Plantilla de chat embebida en el fichero GGUF.
- Compatibilidad con runtimes llama.cpp y con la app Haplo (Kuzco 1.3.0 o superior).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling automatico: desactivado en el preset porque la seleccion manual resulto mas fiable segun el autor.
- Vision y audio: no disponibles.

## Casos de uso

- Asistente conversacional en el iPhone: el modelo gestiona dialogos multi-turno con un contexto de hasta 8.192 tokens, suficiente para conversaciones largas sin salir del dispositivo y sin enviar datos a la nube.
- Extraccion de datos estructurados: convertir texto libre en JSON con un esquema fijo (por ejemplo, extraer ciudad y numero de paquetes de una frase), util para rellenar formularios o alimentar pipelines internos desde el movil.
- Resumen de documentos en local: resumir correos, notas o articulos directamente en el telefono, aprovechando que los pesos Q4_K_M ocupan 2,2 GB y caben en dispositivos con 8 GB de memoria.
- Prototipado de apps iOS con IA on-device: desarrolladores que quieran validar una experiencia de chat o extraccion en el simulador de iPhone antes de invertir en infraestructura de servidor.
- Procesamiento con requisitos de privacidad: al ejecutarse integramente en el dispositivo, es adecuado para datos sensibles que no deben salir del terminal (sanitario, legal, financiero).
- Modo razonamiento para consultas complejas: activar el razonamiento solo en preguntas dificiles permite equilibrar calidad y consumo de bateria en uso movil.
- Evaluacion comparativa de runtimes GGUF: el paquete incluye un fichero haplo.json con el preset exacto, lo que facilita reproducir las condiciones de prueba en otros motores de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de rendimiento es la prueba de compatibilidad del autor: el preset movil acerto 30 de 36 comprobaciones estrictas de respuesta corta, en tres semillas, sobre un Apple M2. El autor advierte que estas pruebas miden compatibilidad bajo las condiciones indicadas y que velocidad, memoria disponible y autonomia varian en telefonos fisicos.

## Requisitos de hardware

- Memoria recomendada: 8 GB de memoria del dispositivo como punto de partida, segun la model card.
- Tamano de los pesos: 2.244.011.552 bytes (2,2 GB) en Q4_K_M; hay que sumar espacio para el contexto.
- Contexto y lote en el preset movil: maximo 8.192 tokens de contexto y lotes de hasta 256 tokens, con reduccion automatica segun memoria libre, temperatura y energia.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM en Q4_K_M; en telefonos, en dispositivos con al menos 8 GB de memoria.
- GPU recomendadas: no se especifican en la informacion proporcionada; el autor probo en Apple M2 y en simulador de iPhone.
- Opciones de despliegue: llama.cpp, app Haplo con Kuzco 1.3.0 o superior, y cualquier runtime GGUF compatible. vLLM, TGI y Ollama no se mencionan en la informacion disponible.
- Parametros de muestreo recomendados: temperatura 0,6, top-k 0, top-p 0,95, min-p 0 y penalizacion de repeticion 1.
- Latencia y throughput: no disponibles; el autor indica que varian en telefonos fisicos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, este paquete se diferencia de una distribucion GGUF generica por incluir configuracion movil, pruebas de compatibilidad y documentacion de integridad (SHA-256 del fichero).

| Aspecto | Este paquete | GGUF generico del mismo modelo base | Modelo base sin cuantizar |
|---|---|---|---|
| Parametros | 3.659.737.600 | 3.659.737.600 | 3.659.737.600 |
| Contexto en preset | 8.192 tokens | depende del runtime | no disponible |
| Cuantizacion | Q4_K_M | variable | no aplica |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Enfoque | movil (iPhone, Haplo) | escritorio/servidor | servidor |

## Limitaciones y advertencias

- El modelo base puede alucinar; el autor recomienda verificar de forma independiente los resultados importantes.
- La seleccion automatica de herramientas esta desactivada en el preset porque la eleccion manual resulto mas fiable; no conviene confiar en tool calling automatico en produccion sin validacion.
- Los limites de contexto y lote (8.192 y 256 tokens) describen la configuracion del telefono, no el contexto entrenado del modelo.
- La memoria disponible para una app varia con la actividad del dispositivo; hay que cerrar otros modelos grandes antes de cargar este.
- El rendimiento medido (30 de 36) corresponde a comprobaciones cortas y estrictas en un M2 y en simulador, no a un telefono fisico; velocidad, memoria y bateria varian.
- El modelo necesita espacio para el contexto ademas de los pesos; en dispositivos con menos de 8 GB de memoria puede no ser viable.
- Idiomas soportados no documentados en esta ficha; verificar el comportamiento en castellano antes de usarlo en produccion.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de atribucion indicado en el fichero NOTICE.
- El repositorio no registra descargas ni likes en el momento de la consulta; es un empaquetado reciente y sin validacion comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jc-builds/Granite-4.2-3B-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Revision fijada del modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b/tree/4e9c275e232f10211ec88644d106a1f6a1b60e06
- Distribucion GGUF oficial de IBM: https://huggingface.co/ibm-granite/granite-4.2-3b-GGUF
- Revision fijada de la distribucion GGUF: https://huggingface.co/ibm-granite/granite-4.2-3b-GGUF/tree/c40945d71cd90f249a56985e8155551a9188dc30
- Configuracion movil incluida: haplo.json (dentro del repositorio)
- Licencia: LICENSE (dentro del repositorio)
- Atribucion: NOTICE (dentro del repositorio)
