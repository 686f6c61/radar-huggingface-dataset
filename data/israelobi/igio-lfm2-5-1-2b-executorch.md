# israelobi/igio-lfm2.5-1.2b-executorch

## Resumen

Igio LFM2.5 1.2B ExecuTorch es una conversión al formato ExecuTorch del modelo LFM2.5-1.2B-Instruct de Liquid AI, empaquetada por el desarrollador israelobi para su uso en la aplicación Igio mediante la librería react-native-executorch en iOS y Android. No se trata de un modelo nuevo ni de un fine-tuning: el autor declara explícitamente que no ha reentrenado ni ajustado los pesos, sino que ha convertido y cuantizado el modelo original para ejecución en dispositivo (on-device).

El interés de esta ficha reside en el formato de despliegue: el modelo se distribuye como un único fichero `model.pte` de aproximadamente 798 MB, exportado con ExecuTorch 1.6.0 mediante `export_llm` y el backend XNNPACK sobre CPU, con cuantización de pesos a 4 bits y activaciones dinámicas de 8 bits. La configuración está optimizada para memoria: lee hasta 128 tokens por paso con un contexto máximo de 4.096 tokens, lo que reduce el consumo en carga a unos 1,45 GB de memoria total de aplicación en un Galaxy Z Fold4, frente a 3,24 GB de una exportación con contexto de 16.384 tokens.

Es relevante para desarrolladores que necesitan un asistente conversacional que funcione sin conexión en dispositivos móviles de gama media, incluidos iPhone con 6 GB de RAM. La contrapartida es que el modelo hereda la licencia LFM Open License v1.0 del original, con restricciones de uso comercial según el umbral de ingresos anuales de la organización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de LFM2.5-1.2B-Instruct; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 1.200 millones (por el nombre del modelo base; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens (`max_context_length 4096`) |
| Tipos de cuantizacion | Pesos a 4 bits con grupo de tamano 32, activaciones dinamicas de 8 bits (esquema `8da4w`), embeddings a 8 bits (`embedding_quantize 8,0`), activaciones fp32 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (etiquetada como `other`; uso comercial solo para organizaciones por debajo del umbral de ingresos anuales de la licencia) |
| Formato de pesos | `.pte` (ExecuTorch), backend XNNPACK; tokenizer en `tokenizer.json` y `tokenizer_config.json` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base LFM2.5-1.2B-Instruct; esta ficha solo puede confirmar que se trata de un modelo de generacion de texto de 1.200 millones de parametros segun su denominacion, y que la conversion mantiene la arquitectura original sin cambios. El proceso de exportacion usa ExecuTorch 1.6.0 con la herramienta `export_llm`, partiendo de la configuracion `lfm2_xnnpack_q8da4w`, e incorpora cache KV, atencion SDPA con cache KV y activaciones en fp32. Los metadatos incluyen BOS id 1, EOS id 7 y un metodo `get_model_schema` que declara una entrada de tokens de 1 a 127, leida por react-native-executorch.

No se ha realizado ningun reentrenamiento ni fine-tuning: el autor lo declara explicitamente. Por tanto, no hay informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion como RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable es la propia configuracion de exportacion: reducir la lectura por paso de 2.048 a 128 tokens y el contexto de 16.384 a 4.096 permite bajar el consumo de memoria en carga de 3,24 GB a 1,45 GB, habilitando su ejecucion en telefonos de 6 GB de RAM.

## Capacidades

- Generacion de texto conversacional en dispositivo, orientada a un asistente integrado en aplicacion movil.
- Ejecucion completamente local sin conexion de red, al estar empaquetado para react-native-executorch.
- Inferencia en CPU mediante el backend XNNPACK, sin necesidad de GPU ni aceleradores especializados.
- Compatibilidad con iOS y Android a traves de react-native-executorch.
- Soporte de cache KV para generacion autoregresiva con contexto de hasta 4.096 tokens.
- Capacidades especificas del modelo base (razonamiento, codigo, matematicas, tool calling, modo thinking, vision o audio): no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional offline en aplicaciones moviles: el modelo se integra mediante react-native-executorch y responde sin conexion, con un consumo de memoria total de aplicacion de aproximadamente 1,45 GB en un Galaxy Z Fold4, lo que lo hace viable en telefonos de gama media-alta.
- Funcionalidad de chat dentro de una app React Native: el fichero `model.pte` y el tokenizer se cargan directamente en el runtime de ExecuTorch, sin servidor intermedio, lo que simplifica la arquitectura y elimina costes de inferencia en la nube.
- Procesamiento de texto con privacidad por diseno: al ejecutarse en el dispositivo, los datos del usuario no salen del telefono, adecuado para aplicaciones con requisitos de privacidad o en sectores regulados.
- Resumenes y reescritura de textos cortos: con 4.096 tokens de contexto, cubre correos, notas y mensajes largos, un rango suficiente para tareas de productividad personal en movilidad.
- Prototipado rapido de asistentes on-device: el formato ExecuTorch y la configuracion de exportacion documentada permiten a otros desarrolladores reproducir el pipeline con `export_llm` y adaptar el tamano de contexto y la lectura por paso a su presupuesto de memoria.
- Aplicaciones en entornos sin conectividad: uso en campo, transporte o zonas con red intermitente donde un asistente basado en API no es fiable.
- Clasificacion y extraccion de informacion ligera en local: tareas de etiquetado o extraccion de entidades sobre textos de entrada acotados, aprovechando la latencia de ejecucion en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta una medida de consumo de memoria: aproximadamente 1,45 GB para la aplicacion completa en un Galaxy Z Fold4, frente a 3,24 GB de una exportacion con contexto de 16.384 tokens y lectura de 2.048 tokens por paso.

## Requisitos de hardware

- Memoria: el autor reporta unos 1,45 GB de memoria total de aplicacion en un Galaxy Z Fold4 con esta exportacion, lo que permite ejecucion en iPhone con 6 GB de RAM.
- GPU: no se requiere GPU; el backend es XNNPACK sobre CPU. No hay datos de rendimiento en GPU en la informacion proporcionada.
- Cabe en dispositivos moviles de gama media-alta; no se especifican modelos concretos de iPhone o Android mas alla del Galaxy Z Fold4 citado.
- Despliegue: ExecuTorch 1.6.0 con react-native-executorch en iOS y Android. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Igio LFM2.5 1.2B ExecuTorch | 1.200 M (segun nombre) | 4.096 | `.pte` (ExecuTorch, XNNPACK) | LFM Open License v1.0 | Hugging Face, 0 descargas |
| LiquidAI LFM2.5-1.2B-Instruct | 1.200 M (segun nombre) | no disponible | safetensors (original) | LFM Open License v1.0 | Hugging Face (modelo base) |
| Exportacion ExecuTorch de Software Mansion del mismo modelo | 1.200 M (segun nombre) | 16.384 | `.pte` (ExecuTorch) | LFM Open License v1.0 | Hugging Face (referenciada en la model card) |

La comparacion con alternativas de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: la LFM Open License v1.0 solo permite uso comercial a organizaciones por debajo del umbral de ingresos anuales definido en la licencia; es obligatorio leerla antes de usar el modelo en produccion.
- Modelo modificado: es una conversion y cuantizacion del original, no un fine-tuning; los derechos del modelo original siguen siendo de Liquid AI.
- Contexto reducido a 4.096 tokens frente a los 16.384 de otras exportaciones, lo que limita tareas que requieran ventanas largas.
- Cuantizacion agresiva (pesos a 4 bits) que puede degradar la calidad respecto al modelo original en tareas sensibles.
- Idiomas soportados no declarados; no se puede garantizar un rendimiento adecuado en castellano sin evaluacion previa.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano; no se documentan mitigaciones.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el mismo dia; sin evidencia de uso en produccion ni de validacion por terceros.
- El rendimiento depende del backend XNNPACK en CPU del dispositivo; no hay datos de latencia publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/israelobi/igio-lfm2.5-1.2b-executorch
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- react-native-executorch: https://github.com/software-mansion/react-native-executorch
- Licencia LFM Open License v1.0: fichero LICENSE del repositorio
