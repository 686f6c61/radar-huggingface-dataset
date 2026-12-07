# jikadafu/Inkling-2-Mini-NSFW-uncensored-safetensors

## Resumen

Inkling-2-Mini-NSFW-uncensored-safetensors es una variante modificada del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por el usuario jikadafu. El modelo base es un transformer multimodal de tipo image-text-to-text con aproximadamente 26.400 millones de parametros totales y una arquitectura de mezcla de expertos (MoE), segun se deduce de la presencia de tensores `mlp.experts.w2_*` en los pesos. Esta version concreta aplica una tecnica de "abliteration" (reescritura de pesos para eliminar el comportamiento de rechazo) centrada en contenido NSFW, manteniendo la estructura de pesos identica a la del modelo oficial.

La modificacion afecta unicamente a las capas 6 a 23, concretamente a la proyeccion de salida de la atencion (`attn.wo_ud`, en BF16) y a la proyeccion down de los expertos (`mlp.experts.w2_*`), que se re-cuantizan a NVFP4 o MXFP8 tras la reescritura. Las capas 0 a 5, los embeddings, la cabeza de salida, las proyecciones gate/up, los componentes de vision y el modulo MTP permanecen byte a byte identicos al modelo oficial. El autor declara que entre el 88% y el 97% de la magnitud de la reescritura se conserva tras la re-cuantizacion.

Este repositorio contiene los pesos en formato safetensors con la misma forma y nombres de tensor que el modelo oficial, lo que lo convierte en el punto de partida para generar cuantizaciones propias (GGUF, Strata SQ). El autor advierte explicitamente de que estos pesos no han sido validados directamente en transformers ni en vLLM, y que las evaluaciones se realizaron sobre GGUF y SQ-20 derivados de ellos. La licencia es Apache-2.0, heredada del modelo base, con la politica de uso aceptable de Thinking Machines aplicandose tambien a esta variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE (image-text-to-text); detalles completos de capas y atencion no disponibles |
| Parametros totales | 26.388.646.440 (26,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos, capas 20-23 en MXFP8), BF16 (atencion y otras capas); pesos base en safetensors; GGUF y Strata SQ-20/SQ-15/SQ-10 disponibles en el repo hermano |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | Apache-2.0 (con politica de uso aceptable del modelo base) |
| Formato de pesos | safetensors (model-00001-of-00001.safetensors, 19,5 GB; mtp.safetensors; index json; config y tokenizer oficiales) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura transformer con mezcla de expertos, tal como evidencian las proyecciones `mlp.experts.w2_*` presentes en los pesos. La atencion y otras capas se almacenan en BF16, mientras que los expertos se cuantizan en NVFP4 (con las capas 20 a 23 en MXFP8). El repositorio incluye un modulo MTP (multi-token prediction) sin modificar, lo que sugiere decodificacion especulativa o entrenamiento con prediccion multi-token. El autor menciona ademas un componente QSA (indexer de atencion dispersa) anadido para mitigar la degradacion de velocidad en contextos largos, con un indexer especifico publicado por el usuario tamanekokoro.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La modificacion de esta variante consiste en una reescritura dirigida de pesos (abliteration) en las capas 6 a 23, afectando a la proyeccion de salida de atencion y a la proyeccion down de los expertos, seguida de una re-cuantizacion al formato original (NVFP4/MXFP8) con reajuste de escalas. El archivo `edit-params.json` documenta que capas se modificaron y con que intensidad.

## Capacidades

- Generacion de texto conversacional en japones e ingles.
- Procesamiento de entrada de imagen y texto (pipeline image-text-to-text), lo que permite tareas de descripcion, respuesta a preguntas visuales y dialogos con imagenes.
- Generacion de texto sin censura en el ambito NSFW, incluyendo contenido explicito, gracias a la eliminacion del comportamiento de rechazo.
- Razonamiento multi-turno y conversacional.
- Soporte de decodificacion especulativa mediante el modulo MTP incluido.
- Capacidad de manejar contextos largos con el componente QSA (indexer de atencion dispersa) anadido por el autor.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.

## Casos de uso

- Generacion de narrativa y ficcion para adultos: el modelo permite producir relatos explicitos sin rechazos, adecuado para plataformas de contenido para adultos que requieren coherencia narrativa multi-turno en japones o ingles.
- Roleplay conversacional sin restricciones: util en aplicaciones de compania virtual o juegos de rol donde el filtrado de contenido rompe la inmersion; el modelo mantiene coherencia en dialogos largos gracias al componente QSA.
- Creacion de contenido visual asistido: al aceptar entrada de imagen y texto, puede generar descripciones detalladas o dialogos a partir de imagenes, util en herramientas de catalogacion de contenido adulto.
- Investigacion sobre alineacion y seguridad: sirve como caso de estudio de abliteration para analizar como la reescritura de pesos afecta al comportamiento de rechazo y a la calidad general del modelo.
- Generacion de datos sinteticos para entrenamiento: puede producir datasets de dialogo explicito en japones e ingles para fine-tuning de otros modelos, aunque con riesgo de sesgos.
- Base para cuantizaciones propias: al conservar la forma oficial de los pesos, permite generar GGUF o Strata SQ adaptados a hardware con poca VRAM para despliegue local.
- Prototipado de asistentes multimodales sin censura en entornos controlados de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las evaluaciones se realizaron sobre GGUF y SQ-20 derivados de estos pesos, pero no se incluyen cifras numericas en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 53 GB para los 26,4 mil millones de parametros, inviable en GPU de consumo.
- VRAM estimada con cuantizacion NVFP4/MXFP8 (formato del repo): en torno a 14-16 GB, lo que permite ejecucion en GPU de consumo de gama alta.
- GPU recomendadas: A100 80 GB o H100 para BF16; RTX 4090 (24 GB) o RTX 3090 (24 GB) para el formato cuantizado NVFP4.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con la cuantizacion incluida; en tarjetas de 16 GB (RTX 4080, 4070 Ti Super) es ajustado y depende del contexto.
- Opciones de despliegue: el autor advierte que no ha validado los pesos directamente en transformers ni vLLM; recomienda usar GGUF (llama.cpp, Ollama) o formato `.strata` con el motor Strata 0.1.70 o superior. El motor 0.1.69 presenta un fallo al abrir carpetas safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Mini-NSFW-uncensored-safetensors | 26,4 mil millones | no disponible | Apache-2.0 | Variante abliterated del modelo base, multimodal, solo ja/en |
| thinkingmachines/Inkling-2-Mini (base) | 26,4 mil millones | no disponible | Apache-2.0 | Modelo oficial con filtros de rechazo intactos |
| jikadafu/Inkling-2-Mini-NSFW-uncensored | no disponible | no disponible | Apache-2.0 | Version cuantizada lista para ejecutar (GGUF, SQ-20/15/10) del mismo autor |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo marcado como `not-for-all-audiences`: el contenido generado puede ser explicito y no apto para todos los publicos.
- La eliminacion de rechazos puede degradar la coherencia general y aumentar la probabilidad de respuestas daninas o fuera de dominio; el autor no aporta evaluaciones de calidad tras la reescritura.
- Riesgo elevado de alucinacion, especialmente en contenido factual, al haberse modificado las proyecciones de atencion y de los expertos.
- Idiomas limitados a japones e ingles; el rendimiento en castellano no esta garantizado.
- Los pesos no han sido validados en transformers ni vLLM; el propio autor reporta fallos de salida con el motor Strata 0.1.69 al cargar safetensors.
- La licencia Apache-2.0 se mantiene, pero se aplica la politica de uso aceptable de Thinking Machines, que puede restringir ciertos usos comerciales o de difusion.
- La responsabilidad sobre el uso y sobre permitir que terceros usen el modelo recae en el usuario, segun la model card.
- El componente QSA es un anadido no oficial ("pon-uke" en palabras del autor) que puede introducir comportamientos no documentados en contextos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jikadafu/Inkling-2-Mini-NSFW-uncensored-safetensors
- Version cuantizada del mismo autor: https://huggingface.co/jikadafu/Inkling-2-Mini-NSFW-uncensored
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Indexer QSA para Inkling: https://huggingface.co/tamanekokoro/Inkling-2-Mini-QSA-Indexer
- Perfil del autor del QSA: https://huggingface.co/higa2515
- Perfil del autor del indexer: https://huggingface.co/tamanekokoro/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
