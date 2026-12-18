# captaro/madlad400-3b-mt-ct2-int8

## Resumen
`captaro/madlad400-3b-mt-ct2-int8` es un espejo (mirror) sin modificaciones del modelo `Nextcloud-AI/madlad400-3b-mt-ct2-int8`, una conversion a CTranslate2 en cuantizacion int8 del modelo de traduccion automatica MADLAD-400 3B MT de Google. El repositorio lo mantiene el usuario Captaro para garantizar que su aplicacion de escritorio pueda descargar siempre los pesos que utiliza, y los ficheros son identicos byte a byte a los del repositorio original (se incluyen hashes SHA-256 y blob ids de git en la model card).

Se trata, por tanto, de un modelo especializado en traduccion automatica multilingue (texto a texto), no de un modelo conversacional generalista. Su relevancia practica radica en que ofrece traduccion neuronal de calidad en un paquete compacto (aproximadamente 3 GB en int8) y con licencia Apache 2.0, lo que facilita su integracion en aplicaciones de escritorio, servidores modestos o entornos con requisitos de privacidad donde no se quiere depender de APIs externas.

La ficha describe el modelo tal como se distribuye en este repositorio espejo; los datos tecnicos del modelo original (MADLAD-400 3B MT) que no aparecen en la informacion proporcionada se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para traduccion (MADLAD-400 3B MT), convertido a CTranslate2 |
| Parametros totales | 3B (segun el nombre del modelo original) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (CTranslate2) |
| Idiomas soportados | no disponible en la informacion del repositorio (MADLAD-400 es multilingue por diseno, pero no se detalla la lista) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (`model.bin`, 2.950.208.329 bytes) + `shared_vocabulary.json` + `tokenizer.json` + `config.json` |

## Arquitectura y entrenamiento
El modelo subyacente es MADLAD-400 3B MT de Google, un modelo de traduccion automatica basado en arquitectura Transformer encoder-decoder. Este repositorio no contiene el modelo original en formato de entrenamiento, sino una conversion a CTranslate2 con cuantizacion int8 realizada por Nextcloud, pensada para inferencia eficiente en CPU y GPU con el runtime de CTranslate2.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion como RLHF o DPO, ni innovaciones tecnicas especificas del entrenamiento. La model card del espejo solo documenta la procedencia (revision `aa32bbdeba78` del repositorio de Nextcloud-AI) y los hashes de los ficheros, confirmando que la copia es byte-identica al original.

## Capacidades
- Traduccion automatica de texto entre idiomas (tarea principal del modelo MADLAD-400 MT).
- Inferencia optimizada mediante CTranslate2 con pesos cuantizados a int8.
- Ejecucion local sin dependencia de APIs externas, adecuada para aplicaciones de escritorio.
- Capacidades multilingues: el modelo original MADLAD-400 esta disenado para traduccion multilingue, aunque la lista concreta de idiomas no se detalla en la informacion disponible.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso
- Traduccion integrada en aplicaciones de escritorio: el modelo puede empaquetarse junto a una app (como hace Captaro) para traducir texto localmente sin conexion, aprovechando el formato CTranslate2 int8 de ~3 GB.
- Traduccion de documentacion tecnica en pipelines internos: al ejecutarse en local con CTranslate2, permite traducir ficheros o contenidos de forma automatizada sin enviar datos a servicios externos.
- Traduccion en entornos con requisitos de privacidad: sectores como sanidad, legal o administracion publica pueden desplegar el modelo on-premise para traducir contenido sensible sin salida de datos.
- Servicio de traduccion de bajo coste en servidores modestos: la cuantizacion int8 reduce el consumo de memoria y permite servir traducciones en CPU o en GPU de gama media.
- Traduccion de contenido generado por usuarios en plataformas comunitarias: foros, wikis o herramientas colaborativas pueden incorporar el modelo para traducir publicaciones entre idiomas.
- Traduccion por lotes de catalogos o bases de conocimiento: al ser un modelo de traduccion dedicado, es adecuado para procesar grandes volumenes de texto en tareas batch sin el coste de un LLM generalista.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el fichero `model.bin` ocupa aproximadamente 2,95 GB en int8, por lo que se necesita del orden de 3-4 GB de memoria para cargar los pesos, mas overhead del runtime.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabe en GPUs consumer con 6-8 GB de VRAM o superiores (por ejemplo, RTX 3060, RTX 4060, RTX 4090) y en GPUs de datacenter como A100 o H100.
- Ejecucion en CPU: CTranslate2 soporta inferencia en CPU, lo que permite desplegar el modelo sin GPU, con mayor latencia.
- Opciones de despliegue: CTranslate2 (runtime nativo), con soporte habitual en herramientas como Argos Translate o integraciones personalizadas; no se documentan en la informacion disponible otras opciones como vLLM, llama.cpp o TGI (no aplicables directamente al formato CTranslate2).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No se dispone en la informacion proporcionada de datos de benchmarks ni de especificaciones detalladas de modelos comparables (por ejemplo, NLLB-200 o M2M-100) que permitan una comparacion rigurosa. La comparativa se limita a lo siguiente:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| madlad400-3b-mt-ct2-int8 (este repo) | 3B | no disponible | CTranslate2 int8 | Apache 2.0 | Hugging Face (espejo de Nextcloud-AI) |
| Modelos comparables (NLLB-200, M2M-100) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Es un espejo no oficial mantenido por un tercero (Captaro); la fuente autoritativa es `Nextcloud-AI/madlad400-3b-mt-ct2-int8`. Conviene verificar los hashes si se requiere integridad.
- El modelo esta especializado en traduccion; no debe usarse como LLM conversacional ni para tareas de generacion abierta.
- No se documentan en la informacion disponible los sesgos conocidos ni las tasas de alucinacion del modelo original.
- La lista de idiomas soportados no se detalla en el repositorio; habria que consultar la documentacion original de MADLAD-400 para confirmarla.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia y condiciones del modelo original MADLAD-400 de Google.
- El formato CTranslate2 limita las opciones de despliegue frente a formatos como GGUF o safetensors; es necesario usar el runtime CTranslate2 o herramientas compatibles.

## Enlaces
- Repositorio espejo: https://huggingface.co/captaro/madlad400-3b-mt-ct2-int8
- Repositorio original: https://huggingface.co/Nextcloud-AI/madlad400-3b-mt-ct2-int8
- Revision original referenciada: https://huggingface.co/Nextcloud-AI/madlad400-3b-mt-ct2-int8/tree/aa32bbdeba7880eff2096ec044cb155a340a9400
