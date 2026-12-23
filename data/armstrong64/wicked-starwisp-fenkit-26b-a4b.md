# armstrong64/Wicked-Starwisp-Fenkit-26B-A4B

## Resumen

Wicked-Starwisp-Fenkit-26B-A4B es un modelo de lenguaje multimodal obtenido mediante la fusión de cinco modelos derivados de Gemma 4 26B-A4B, publicado por el usuario armstrong64. El autor lo describe como un merge de cinco vías con arquitectura de mezcla de expertos (MoE, segun la nomenclatura A4B de los modelos base) y torre de vision, pensado para generacion creativa y conversacion. El modelo resuelve el problema de combinar voces creativas distintas con un ancla de razonamiento, manteniendo ademas una cabeza de salida no atada (untied output head) mediante injerto residual alineado.

La relevancia practica del modelo reside en su metodo de fusion: los pesos del cuerpo se combinaron en precision FP32 con la media de Karcher sobre la hiperesfera unitaria (pesos iguales del 20% para cada progenitor) y despues se convirtieron a bfloat16. Para la cabeza de salida se aplico un injerto del 85% del delta residual de Irrlicht sobre los embeddings fusionados, una decision respaldada por una evaluacion de perplejidad en ficcion creativa de 4K tokens. El repositorio ocupa 53,1 GB y no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE) y torre de vision, derivada de Gemma 4 26B-A4B |
| Parametros totales | 26B (segun la nomenclatura de los modelos base; el recuento del Hub no esta verificado) |
| Parametros activos | 4B (segun la nomenclatura A4B de los modelos base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 en el repositorio; el autor recomienda fijar `output.weight` en Q8_0 o Q6_K al generar GGUF |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (1.014 tensores); conversion a GGUF compatible con `convert_hf_to_gguf.py` (659 tensores) |

## Arquitectura y entrenamiento

El modelo es el resultado de un merge de cinco vias de modelos preentrenados de la familia Gemma 4 26B-A4B: ReadyArt/Wicked-Stuff-26B-A4B-Final, TheDrummer/Orion-26B-A4B-v1.1, Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B, Vortex5/Fenrir-X-26B-A4B y SubMaroon/Kitchoon-V5.1-Clean-26B-A4B-EXP. Todas las capas del cuerpo (atencion, routers, MLPs densos compartidos, expertos MoE, normas, torre de vision y embeddings de entrada) se fusionaron en FP32 con la media de Karcher sobre la hiperesfera unitaria, con pesos iguales del 20%, y se convirtieron a bfloat16. No se indica el numero de tokens de entrenamiento ni la composicion del dataset de los modelos base.

La innovacion tecnica destacable es la preservacion de la cabeza de salida no atada. Solo Irrlicht tiene un `lm_head.weight` entrenado por separado; los otros cuatro progenitores usan embeddings atados. La inspeccion de pesos mostro que Wicked, Irrlicht, Orion y Fenrir-X comparten embeddings de entrada identicos bit a bit (diferencia L2 de 0,0), mientras que Kitchoon desplazo su tabla de embeddings (diferencia L2 de 9,0048), lo que movio el marco de embeddings fusionado en L2 = 1,8385 respecto a Irrlicht. Para evitar diluir la cabeza no atada hasta el 20% e introducir un desajuste de marco de coordenadas, el autor extrajo el delta residual puro de Irrlicht (`lm_head_irrlicht - embed_tokens_irrlicht`) y lo injerto sobre el `embed_tokens.weight` fusionado con una fuerza de retencion del 85%: `lm_head.weight = embed_tokens.weight + 0.85 * (lm_head_irrlicht - embed_tokens_irrlicht)`. La seleccion se baso en perplejidad sobre ficcion creativa de 4K tokens apartada.

## Capacidades

- Generacion de texto y conversacion multi-turno, con enfasis declarado en escritura creativa.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), gracias a la torre de vision heredada de Gemma 4.
- Razonamiento y logica, reforzados por el ancla Fenrir-X segun la descripcion del autor.
- Capacidad de generacion de codigo y matematicas: no disponible de forma explicita en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo de pensamiento (etiquetas think): no disponible.
- Cabeza de salida no atada (`tie_word_embeddings: false`) en `config.json` y `text_config`, con `lm_head.weight` como tensor distinto.

## Casos de uso

- Escritura creativa y ficcion: el modelo se diseno explicitamente con un ancla de voz creativa (Kitchoon) y se evaluo en perplejidad sobre ficcion de 4K tokens, por lo que es adecuado para generar relatos, dialogos y continuaciones narrativas con un estilo distintivo.
- Asistentes conversacionales con entrada de imagen: al soportar `image-text-to-text`, puede describir imagenes, responder preguntas sobre capturas o documentos escaneados y mantener conversaciones multi-turno.
- Generacion de guiones y dialogos para videojuegos: la combinacion de voz creativa y razonamiento permite producir dialogos coherentes con personajes y tramas.
- Prototipado de aplicaciones multimodales: el pipeline de transformers y la compatibilidad con GGUF permiten integrarlo en demos de chat con imagen en entornos de desarrollo.
- Experimentacion en fusion de modelos: el repositorio documenta la configuracion de merge y el injerto de cabeza, lo que lo convierte en referencia para investigadores que estudian tecnicas de model merging.
- Despliegue local con cuantizacion: la conversion a GGUF esta soportada de serie y el autor recomienda fijar `output.weight` en Q8_0 o Q6_K, lo que facilita ejecutarlo en estaciones de trabajo con llama.cpp.
- Generacion de texto en lote para contenido editorial: su enfasis en escritura creativa lo hace util para producir borradores de articulos, descripciones de producto o textos de marketing.

## Benchmarks y rendimiento

El unico dato de evaluacion publicado en la informacion disponible es la perplejidad sobre ficcion creativa de 4K tokens apartada, usada para seleccionar la variante de cabeza de salida:

| Variante de cabeza de salida | Perplejidad en ficcion 4K apartada |
|---|---:|
| Karcher de 5 vias simple (cabeza de Irrlicht al 20%) | 19,0748 ± 0,7854 |
| Injerto de cabeza no atada de Irrlicht al 75% | 19,1489 ± 0,7890 |
| Injerto de cabeza no atada de Irrlicht al 85% (seleccionada) | 19,1766 ± 0,7904 |
| Injerto de cabeza no atada de Irrlicht al 100% | 19,2253 ± 0,7929 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio en bfloat16 ocupa 53,1 GB, lo que orienta a un minimo de 60-70 GB de VRAM para cargar los pesos completos sin cuantizar.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano de pesos en bfloat16, encajan GPU de clase A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- Cabeza en GPU de consumo: no disponible; con cuantizacion GGUF (recomendada Q8_0 o Q6_K para `output.weight`) podria reducirse el requisito, pero no se aportan cifras.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp mediante `convert_hf_to_gguf.py` (el autor confirma que preserva `output.weight` sin ediciones manuales, 659 tensores GGUF) y mergekit para reproducir la fusion. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wicked-Starwisp-Fenkit-26B-A4B | 26B totales / 4B activos (segun nomenclatura) | no disponible | Perplejidad 19,1766 en ficcion 4K | no disponible | Hugging Face, 0 descargas |
| Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B | 26B / 4B | no disponible | no disponible | no disponible | Hugging Face |
| ReadyArt/Wicked-Stuff-26B-A4B-Final | 26B / 4B | no disponible | no disponible | no disponible | Hugging Face |
| TheDrummer/Orion-26B-A4B-v1.1 | 26B / 4B | no disponible | no disponible | no disponible | Hugging Face |

Los tres modelos comparados son progenitores directos del merge y comparten la misma arquitectura base Gemma 4 26B-A4B; no se dispone de datos de rendimiento ni de licencia para ninguno de ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un merge de modelos derivados de Gemma 4, hereda los sesgos de sus progenitores, que no se documentan.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no se especifican.
- Restricciones de licencia: la licencia no esta disponible, por lo que no puede confirmarse el uso comercial; debe verificarse en los modelos base antes de cualquier despliegue en produccion.
- El recuento de parametros del Hub no esta verificado y el autor advierte de no inferir tamano de pesos ni VRAM a partir de el.
- La seleccion de la cabeza de salida se baso en una unica metrica de perplejidad sobre ficcion de 4K tokens; no hay evaluaciones de calidad en otros dominios.
- El modelo no registra descargas ni valoraciones, lo que reduce la evidencia externa sobre su comportamiento en produccion.
- Para cuantizacion GGUF, el autor recomienda fijar `output.weight` en Q8_0 o Q6_K; otras configuraciones pueden degradar la fidelidad de la cabeza no atada.

## Enlaces

- Hugging Face: https://huggingface.co/armstrong64/Wicked-Starwisp-Fenkit-26B-A4B
- Modelo base ReadyArt/Wicked-Stuff-26B-A4B-Final: https://huggingface.co/ReadyArt/Wicked-Stuff-26B-A4B-Final
- Modelo base Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B: https://huggingface.co/Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B
- Modelo base TheDrummer/Orion-26B-A4B-v1.1: https://huggingface.co/TheDrummer/Orion-26B-A4B-v1.1
- Modelo base Vortex5/Fenrir-X-26B-A4B: https://huggingface.co/Vortex5/Fenrir-X-26B-A4B
- Modelo base SubMaroon/Kitchoon-V5.1-Clean-26B-A4B-EXP: https://huggingface.co/SubMaroon/Kitchoon-V5.1-Clean-26B-A4B-EXP
- Paper de la media de Karcher: https://arxiv.org/abs/2603.04972
- Repositorio de mergekit: https://github.com/arcee-ai/mergekit
