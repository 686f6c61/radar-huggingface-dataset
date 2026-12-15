# meepen/Gilt-30B-v2-MLX-6bit

## Resumen

Gilt-30B-v2-MLX-6bit es una cuantizacion de 6 bits en formato MLX del modelo meepen/Gilt-30B-v2, un modelo multimodal de tipo image-text-to-text orientado a generacion creativa, roleplay y escritura de prosa. Lo publica el usuario meepen en Hugging Face y esta pensado para ejecutarse en Apple Silicon mediante la libreria MLX, lo que permite inferencia local en equipos Mac con memoria unificada.

La cuantizacion emplea cuantizacion afin de 6 bits con `group_size=64` y fue convertida con `mlx-vlm` version 0.8.5. El modelo base pertenece a la familia Muse-Glimmer (etiquetada tambien como "gleam" y "muse-glimmer") y ha sido sometido a un proceso de "abliteration" que elimina las capas de rechazo, de modo que se distribuye como modelo sin censura. Soporta seis idiomas (ingles, frances, italiano, japones, coreano y ruso) y se publica bajo licencia Apache 2.0.

Su relevancia radica en que ofrece una alternativa cuantizada y ejecutable localmente en Mac para tareas de escritura creativa y conversacion multimodal, con un peso de repositorio de 26,5 GB que cabe en configuraciones de memoria unificada de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetada como muse_glimmer / muse-glimmer; el pipeline es image-text-to-text) |
| Parametros totales | no disponible (el identificador indica "30B", pero el recuento no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 6-bit, `group_size=64` |
| Idiomas soportados | en, fr, it, ja, ko, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de las etiquetas de la model card, que lo asocian a la familia Muse-Glimmer y lo clasifican como modelo multimodal image-text-to-text. El identificador "30B" sugiere un tamano del orden de 30.000 millones de parametros, pero el recuento de parametros figura como no verificado y no debe inferirse de los pesos.

La model card indica que el modelo fue entrenado con razonamiento activado ("thinking"), por lo que recomienda mantener activadas las etiquetas think nativas de Muse-Glimmer durante la inferencia. Tambien menciona que el modelo ha sido "abliterated", es decir, modificado para eliminar los comportamientos de rechazo, y que esta orientado a roleplay, escritura creativa y prosa. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La version aqui descrita es exclusivamente una cuantizacion: no se ha reentrenado el modelo, sino que se han convertido los pesos del base a 6 bits con `mlx-vlm`. El autor verifico la carga de pesos y configuracion con `mlx[cpu]` sobre Linux x86_64, pero no ha medido la velocidad de inferencia en GPU Metal de Apple Silicon.

## Capacidades

- Generacion de texto conversacional y multimodal (entrada de imagen y texto, salida de texto).
- Escritura creativa y de prosa: escenas, narrativa y ficcion, con ajustes de muestreo recomendados por el autor.
- Roleplay en conversaciones multi-turno, con recomendacion de `repetition_penalty` entre 1,05 y 1,08 para sesiones muy largas.
- Razonamiento con modo thinking nativo de Muse-Glimmer, que el autor recomienda mantener activado.
- Soporte de tool calling y function calling, segun la seccion de muestreo recomendado de la model card (que incluye "General Chat / Code / Tool Calling").
- Capacidades multilingues en ingles, frances, italiano, japones, coreano y ruso.
- Modelo sin censura ("uncensored") gracias al proceso de abliteration, pensado para contenido creativo sin filtros de rechazo.

## Casos de uso

- Escritura creativa y narrativa: el modelo esta afinado para prosa y ficcion, por lo que resulta adecuado para generar relatos, dialogos y escenas con `temperature=0.8` y `top_p=0.95`, ajustes que el autor recomienda para este tipo de tareas.
- Roleplay conversacional: su entrenamiento orientado a roleplay y su modo thinking permiten mantener personajes coherentes en conversaciones multi-turno; para sesiones largas se recomienda subir ligeramente `repetition_penalty` (1,05-1,08).
- Asistente conversacional multimodal en local: al aceptar entrada de imagen y texto, puede usarse para describir imagenes, responder preguntas sobre capturas o documentos escaneados en un flujo de chat.
- Generacion de codigo y uso de herramientas: la model card incluye codigo y tool calling entre los escenarios recomendados, de modo que puede integrarse en agentes que invocan funciones externas.
- Despliegue local en Apple Silicon: al estar cuantizado en MLX 6 bits, es adecuado para ejecutar inferencia en Mac con memoria unificada sin depender de la nube, usando `mlx_vlm.generate`.
- Prototipado de agentes multi-paso: con el modo thinking activado y soporte de tool calling, sirve para experimentar con flujos de razonamiento encadenado en entornos de desarrollo.
- Atencion multilingue: al cubrir seis idiomas, puede emplearse en tareas de traduccion creativa o generacion de contenido en frances, italiano, japones, coreano y ruso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha del modelo base (meepen/Gilt-30B-v2) para benchmarks, metodologia y evaluacion completos, pero esos datos no se incluyen en la informacion proporcionada. El autor tampoco ha medido la velocidad de inferencia en GPU Metal de Apple Silicon.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 26,5 GB en pesos safetensors de 6 bits; se necesita al menos esa cantidad de memoria unificada o VRAM, mas margen para el contexto y el KV cache.
- GPU recomendadas: no hay datos especificos del autor; por el formato MLX, el objetivo principal son Apple Silicon (M-series) con memoria unificada suficiente. No se indica compatibilidad con A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: en el ecosistema Apple, requiere equipos con memoria unificada de gama alta (del orden de 32 GB o mas); no se especifica para GPU NVIDIA de consumo.
- Opciones de despliegue: `mlx-vlm` (libreria principal, con el comando `mlx_vlm.generate`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles; el autor solo verifico la carga de pesos y configuracion con `mlx[cpu]` en Linux x86_64, sin benchmark de velocidad en Metal.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa, este modelo se posiciona como una cuantizacion MLX 6 bits de un modelo multimodal de ~30B orientado a escritura creativa y roleplay sin censura, bajo licencia Apache 2.0 y con soporte para seis idiomas. Cualquier comparacion con alternativas de la misma categoria requeriria datos de rendimiento que no estan disponibles.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado; el identificador "30B" no debe tomarse como dato confirmado ni usarse para inferir VRAM.
- Modelo "abliterated" y "uncensored": elimina los mecanismos de rechazo, lo que implica riesgo de generar contenido inapropiado o danino sin filtros; requiere salvaguardas externas en produccion.
- Riesgo de alucinacion no evaluado en la informacion disponible; no hay benchmarks que cuantifiquen su fiabilidad factual.
- Longitud de contexto no disponible, lo que impide planificar conversaciones largas con garantias.
- La verificacion del autor se limito a la carga en CPU (Linux x86_64); el rendimiento real en GPU Metal de Apple Silicon no esta medido.
- La licencia Apache 2.0 permite uso comercial, pero el caracter sin censura y el posible contenido generado deben evaluarse frente a las politicas del producto.
- La cuantizacion a 6 bits puede introducir degradacion en la calidad respecto al modelo base; no se aportan metricas de esa perdida.
- No hay evidencia de soporte de tool calling verificado mas alla de la recomendacion de muestreo de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/meepen/Gilt-30B-v2-MLX-6bit
- Modelo base: https://huggingface.co/meepen/Gilt-30B-v2
- Libreria de inferencia: `mlx-vlm` (instalable con `pip install -U mlx-vlm`); no se proporciona URL en la informacion disponible.
