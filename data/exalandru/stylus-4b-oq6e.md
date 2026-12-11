# exalandru/Stylus-4B-oQ6e

## Resumen

Stylus 4B oQ6e es una cuantizacion de 6 bits del modelo Stylus 4B, desarrollado por exalandru. Se trata de un modelo especializado en reescritura de prompts: recibe una idea en lenguaje natural (en cualquier idioma) junto con el nombre de un modelo generativo objetivo, y devuelve exclusivamente el prompt formateado que ese modelo espera. No es un modelo de proposito general, sino una herramienta de un solo paso orientada a pipelines de generacion de imagen, video, audio y musica.

El modelo base es de tipo Gemma 4 (segun los tags del repositorio) y esta empaquetado en formato MLX para Apple Silicon. Aunque la model card lo describe como "4B parametros", el recuento real de parametros en los safetensors es de 7.463.013.418, lo que sugiere una discrepancia entre el nombre comercial y el tamano efectivo del modelo base. El repositorio ocupa 6,3 GB y esta cuantizado a 6,701 bits por peso con la tecnica oQ (optimized quantization) del ecosistema oMLX.

Su relevancia practica radica en que resuelve un problema concreto: traducir intenciones humanas a los formatos estrictos que exigen 34 modelos objetivo distintos (Krea, LTX, Anima, entre otros), cada uno con sus propias reglas de formato (parrafo descriptivo, lista de tags, caption estructurado o JSON). Se distribuye bajo licencia Apache 2.0 y esta integrado en las aplicaciones Quantum Image Studio y Quantum Music Composer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Gemma 4, segun tags) |
| Parametros totales | 7.463.013.418 (segun safetensors); la model card indica "4B" |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ6e (6,701 bits por peso); existen variantes oQ3.5e, oQ4e y oQ5e |
| Idiomas soportados | no disponible (la model card afirma "cualquier idioma de entrada") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Los tags del repositorio apuntan a Gemma 4 como familia de origen, y la model card describe el modelo como un reescritor de prompts entrenado para una tarea unica: dado un mensaje de sistema fijo y un mensaje de usuario con el formato `Target: <modelo>` seguido de una idea, generar solo el prompt final. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable es la cuantizacion oQ6e, una variante de cuantizacion optimizada del ecosistema oMLX que comprime los pesos a 6,701 bits por peso manteniendo el formato safetensors y la compatibilidad con mlx-lm. La model card recomienda desactivar el modo de razonamiento (thinking off) y usar temperaturas bajas (0,2; o 0 para salidas deterministas), lo que indica que el modelo esta ajustado para generar texto de formato fijo mas que para conversacion abierta.

## Capacidades

- Reescritura de prompts para 34 modelos objetivo de imagen, video, cancion y musica, cada uno con sus reglas de formato propias.
- Acepta ideas de entrada en cualquier idioma y produce el prompt en el formato que espera el modelo objetivo.
- Generacion de parrafos descriptivos, listas de tags, captions estructurados y JSON, segun el target.
- Salida limpia: solo el prompt, sin preambulo, explicacion ni advertencias.
- Responde preguntas sobre si mismo y sobre la Quantum Suite cuando no se incluye linea `Target:`.
- Compatible con API OpenAI a traves de oMLX y con mlx-lm directamente.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Generacion de imagenes con modelos como Krea: el usuario escribe una idea breve y Stylus devuelve el parrafo descriptivo completo con composicion, iluminacion, paleta y profundidad de campo, listo para pegar en el modelo de imagen.
- Generacion de video con LTX: dada una idea y la duracion deseada, Stylus produce el prompt en el formato que LTX espera, con un presupuesto de 1.100 tokens recomendado.
- Composicion musical: para targets de musica y cancion, Stylus genera prompts con estructura y terminologia adecuadas al modelo, con un presupuesto de 1.400 tokens.
- Targets que requieren JSON: para modelos que consumen prompts estructurados, Stylus genera el JSON completo con un presupuesto de 1.800 tokens.
- Traduccion de intencion multilingue: un usuario que escribe en frances, castellano o cualquier otro idioma obtiene el prompt en el formato del target sin necesidad de conocer sus convenciones.
- Integracion en aplicaciones de escritorio: Quantum Image Studio y Quantum Music Composer lo usan como reescritor de prompts integrado, descargandolo desde la hoja de Models.
- Automatizacion por lotes: al exponerlo via API compatible con OpenAI, se puede encadenar en pipelines que generen prompts para multiples targets de forma programatica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 6,3 GB en cuantizacion oQ6e; se necesita al menos esa cantidad de memoria unificada para cargar los pesos, mas el espacio para el contexto y la cache KV.
- Hardware objetivo: Apple Silicon (MLX). No se documenta soporte para GPU NVIDIA ni CUDA.
- Cabe en portatiles Apple Silicon con memoria unificada suficiente (la model card afirma que "runs on a laptop").
- Opciones de despliegue: mlx-lm, oMLX (servidor con API compatible con OpenAI).
- Latencia y throughput: no disponibles.
- Presupuesto de tokens recomendado por tipo de target: 700 para prosa de imagen y tags, 1.800 para JSON, 1.100 para video, 1.400 para musica y canciones.
- Para el target `anima`, anadir penalizacion de repeticion de 1,1 sobre los ultimos 64 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stylus 4B oQ6e | 7.463.013.418 (real) | no disponible | MLX safetensors | Apache 2.0 | Hugging Face |
| Stylus 4B oQ5e | mismo base | no disponible | MLX safetensors | Apache 2.0 | Hugging Face |
| Stylus 4B oQ4e | mismo base | no disponible | MLX safetensors | Apache 2.0 | Hugging Face |
| Stylus 4B oQ3.5e | mismo base | no disponible | MLX safetensors | Apache 2.0 | Hugging Face |

No se dispone de informacion sobre modelos comparables de otros autores especializados en reescritura de prompts.

## Limitaciones y advertencias

- El nombre comercial "4B" no coincide con el recuento real de parametros en safetensors (7.463.013.418); conviene verificar el consumo de memoria antes de desplegar.
- El modelo esta disenado para una unica tarea (reescritura de prompts); no es adecuado para generacion de texto general, codigo, matematicas ni razonamiento abierto.
- Requiere un mensaje de sistema literal y un formato de usuario estricto (`Target: <modelo>`); desviarse de ese formato puede degradar la salida.
- Recomienda temperatura 0,2 o 0; con la temperatura por defecto de chat (1) el modelo "inventa detalles".
- No se documentan sesgos conocidos ni evaluaciones de alucinacion; al generar descripciones ricas, puede anadir elementos no solicitados si la temperatura es alta.
- Los parametros de generacion (aspect ratio, duracion, seed) deben pasarse al modelo objetivo, no a Stylus.
- No se documenta soporte fuera de Apple Silicon (MLX); el despliegue en GPU NVIDIA no esta cubierto.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales sobre los datos de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exalandru/Stylus-4B-oQ6e
- Modelo base: https://huggingface.co/exalandru/Stylus-4B
- Variante oQ3.5e: https://huggingface.co/exalandru/Stylus-4B-oQ3.5e
- Variante oQ4e: https://huggingface.co/exalandru/Stylus-4B-oQ4e
- Variante oQ5e: https://huggingface.co/exalandru/Stylus-4B-oQ5e
