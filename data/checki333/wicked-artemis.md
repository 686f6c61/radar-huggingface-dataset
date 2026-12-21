# checki333/Wicked-Artemis

## Resumen

Wicked-Artemis es un modelo de lenguaje de 31.273.088.876 parametros (aproximadamente 31B) obtenido mediante mergekit a partir de dos modelos: TheDrummer/Artemis-31B-v1.2 y ReadyArt/Wicked-Stuff-31B-Final. Lo publica el usuario checki333 en Hugging Face y esta orientado a roleplay y conversacion en ingles, con licencia Apache 2.0. Su pipeline declarado es image-text-to-text y la arquitectura base es Gemma 4 segun los tags del Hub.

El objetivo declarado del merge es combinar la inteligencia emocional (EQ) y coherencia de Artemis con un estilo de prosa menos florido, manteniendo ademas la longitud de respuesta de Artemis. Las capas 0 a 29 son 100% Artemis, lo que segun el autor elimina la abliteracion presente en la base de Wicked-Stuff (Scotoma-2). El modelo no ha recibido entrenamiento adicional: es un merge de pesos.

Es relevante porque ilustra una practica habitual en la comunidad de roleplay: construir variantes especializadas mediante fusion de pesos en lugar de fine-tuning, con el objetivo de ajustar estilo y comportamiento sin reentrenar. El repositorio ocupa 62,6 GB y acumula 51 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (segun tags del Hub); transformer, no disponible el detalle exacto |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF no publicadas por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un merge de pesos generado con mergekit a partir de TheDrummer/Artemis-31B-v1.2 y ReadyArt/Wicked-Stuff-31B-Final. Segun la model card, las capas 0 a 29 provienen al 100% de Artemis, lo que elimina la abliteracion de la base de Wicked-Stuff (Scotoma-2). No se detalla la estrategia exacta de fusion (por ejemplo, si es un merge por capas con pesos ponderados o un modelo de tipo SLERP/TIES) ni los hiperparametros usados.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO, ya que no se trata de un modelo entrenado desde cero sino de una fusion de dos checkpoints existentes. La arquitectura subyacente corresponde a la familia Gemma 4, con 31.273.088.876 parametros totales. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles orientada a conversacion y roleplay.
- Pipeline image-text-to-text declarado en el Hub, lo que sugiere soporte de entrada multimodal (imagen y texto), aunque la model card no detalla las capacidades de vision.
- Roleplay y conversacion multi-turno con gestion de personajes (NPC), segun el uso previsto por el autor.
- Coherencia y "inteligencia emocional" (EQ) heredadas de Artemis, con respuestas de longitud media-larga.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta modo de razonamiento explicito ni etiquetas think.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Roleplay conversacional con personajes: el modelo esta disenado para mantener personajes (NPC) en conversaciones multi-turno, con un estilo de prosa menos florido que Artemis y respuestas mas largas que Wicked-Stuff. Es adecuado porque el merge prioriza coherencia y EQ sobre brevedad.
- Prototipado de chatbots de entretenimiento: puede usarse como backend de una aplicacion de chat con personajes en ingles, aprovechando la licencia Apache 2.0 para uso comercial.
- Generacion creativa de ficcion interactiva: la combinacion de coherencia de Artemis y un estilo menos recargado lo hace util para narrativa colaborativa en ingles.
- Evaluacion de tecnicas de merge: sirve como caso de estudio para investigadores que comparan estrategias de fusion de pesos (capas 0-29 de un modelo, resto del otro) y su efecto en estilo y coherencia.
- Experimentos de alineacion y abliteracion: al eliminar la abliteracion de la base de Wicked-Stuff, el modelo permite estudiar como afecta la abliteracion a la coherencia en tareas de roleplay.
- Base para fine-tuning posterior: al ser un merge con licencia Apache 2.0 y pesos safetensors, puede servir como punto de partida para ajustes especificos en dominios de conversacion en ingles.
- Inferencia multimodal experimental: el pipeline image-text-to-text permitiria probar entradas con imagen, aunque no hay documentacion que confirme el rendimiento en esa modalidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 62,6 GB de pesos, por lo que se necesitan al menos 64-80 GB de VRAM (por ejemplo, A100 80GB o H100 80GB) para cargar el modelo completo sin cuantizar.
- En cuantizacion de 8 bits: alrededor de 31-35 GB de VRAM, viable en una A100 40GB o en dos RTX 4090 de 24 GB.
- En cuantizacion de 4 bits: alrededor de 16-20 GB de VRAM, lo que permite ejecutarlo en una RTX 4090 de 24 GB o en una RTX 3090 de 24 GB.
- No cabe en GPUs consumer de 8-16 GB salvo con cuantizaciones agresivas y offloading a CPU.
- Opciones de despliegue: transformers (libreria declarada), vLLM, llama.cpp u Ollama si se generan conversiones GGUF (no publicadas por el autor), y TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wicked-Artemis | 31,27B | no disponible | Roleplay, merge de Artemis y Wicked-Stuff | Apache 2.0 | Hugging Face (checki333/Wicked-Artemis) |
| TheDrummer/Artemis-31B-v1.2 | no disponible | no disponible | Roleplay, EQ y coherencia | no disponible | Hugging Face |
| ReadyArt/Wicked-Stuff-31B-Final | no disponible | no disponible | Roleplay, respuestas concisas, base abliterada | no disponible | Hugging Face |

Los datos de contexto, licencia y rendimiento de los modelos base no estan disponibles en la informacion proporcionada. No se dispone de benchmarks comparativos.

## Limitaciones y advertencias

- El autor advierte de problemas leves de coherencia: el modelo a veces confunde "you" y "me". Recomienda mitigarlos con top-n-sigma de 1,3-1,5 y Min-P de 0,05.
- El modelo solo soporta ingles; no hay capacidades multilingues documentadas.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 31B, agravado por el enfoque creativo de roleplay.
- La abliteracion de la base de Wicked-Stuff se elimina en las capas 0-29, pero no hay garantia de que el modelo rechace contenido inapropiado de forma consistente; el autor senala que la abliteracion en Gemma es "inutil" para su caso de uso.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las licencias de los modelos base (Gemma 4 tiene su propia licencia de uso que puede imponer restricciones adicionales).
- No hay informacion sobre longitud de contexto, cuantizaciones oficiales ni benchmarks, lo que dificulta evaluar su idoneidad en produccion.
- El pipeline image-text-to-text esta declarado en el Hub, pero la model card no documenta capacidades de vision ni su calidad.
- Repositorio con muy poca traccion (51 descargas, 1 like) y sin validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/checki333/Wicked-Artemis
- Modelo base 1: TheDrummer/Artemis-31B-v1.2 (referenciado en el Hub, sin URL directa en la informacion proporcionada)
- Modelo base 2: ReadyArt/Wicked-Stuff-31B-Final (referenciado en el Hub, sin URL directa en la informacion proporcionada)
- Imagen de portada: https://cdn-uploads.huggingface.co/production/uploads/67baedc1fba514bef74273e0/QDmjHUNuwSB-yyEDCDsdJ.jpeg
