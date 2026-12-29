# Bobby-Joe/MarePussy_MOSS

## Resumen

MarePussy_MOSS (version 0.69, epoca 44) es un adaptador LoRA publicado por el usuario Bobby-Joe sobre el modelo base OpenMOSS-Team/MOSS-Image-Base, un modelo de generacion de imagenes de la familia MOSS. El adaptador esta entrenado para generar imagenes de genitales equinos femeninos, tanto realistas como estilizados, segun la model card del autor.

El repositorio tiene un tamano de 1,3 GB y contiene un unico archivo de pesos en formato safetensors (marepussy_moss-0.69e44.safetensors), acompanado de dos flujos de trabajo de ComfyUI (nodo de configuracion y workflow de generacion de imagenes) que requieren las extensiones comfyui-impact-pack y comfyui-easy-use.

La relevancia de esta ficha es limitada desde el punto de vista tecnico general: se trata de un fine-tuning especializado de nicho, con 0 descargas y 3 likes en el momento de la consulta, etiquetado como not-for-all-audiences y sin licencia declarada. No hay informacion publica sobre arquitectura interna, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre OpenMOSS-Team/MOSS-Image-Base, modelo de generacion de imagenes) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de generacion de imagenes; las prompts de la model card estan en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (archivo marepussy_moss-0.69e44.safetensors) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (base_model_relation: adapter) sobre OpenMOSS-Team/MOSS-Image-Base. La model card no describe la arquitectura del modelo base ni la del adaptador: no se indican numero de parametros, rango del LoRA, capas objetivo ni hiperparametros de entrenamiento.

El autor menciona que la version 0.69 corresponde a la epoca 44 del entrenamiento y que, respecto a versiones anteriores, presenta un "style-bleed" de fotorrealismo minimo, lo que permite generar imagenes mas estilizadas. El conjunto de datos de entrenamiento incluye imagenes con distintos colores de pelaje (bay, white, pinto, grey, black, chestnut, brown, reddish-brown, palomino y buckskin) y distintas configuraciones de orientacion, color y estado de las partes anatomicas representadas, segun la nomenclatura de etiquetas documentada en la model card. No se detalla el numero de imagenes, la composicion del dataset ni si hubo tecnicas adicionales como RLHF o DPO.

## Capacidades

- Generacion de imagenes de genitales equinos femeninos, en estilo realista o estilizado, mediante prompts en ingles.
- Control fino mediante etiquetas ordenadas: orientacion de la vulva (vulva facing down / vulva facing up), color de genitales (dark, pale, two-tone), color de ano y labios por separado, estado de los labios (pursed / open), color del clitoris (pale, dark, two-tone), estado del clitoris (peeking, emerging, emerged) y estado de la piel (dry / wet).
- Seleccion de color de pelaje entre diez opciones (bay, white, pinto, grey, black, chestnut, brown, reddish-brown, palomino, buckskin).
- Generacion de primeros planos mediante la etiqueta close-up, con distintas relaciones de aspecto (1:1, 2:3, 9:16 en los ejemplos).
- Integracion con ComfyUI mediante flujos de trabajo JSON proporcionados por el autor.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Ilustracion de ficcion y arte digital: el LoRA permite generar imagenes coherentes con la anatomia descrita en prompts detallados, con control de orientacion, color y estado, util en proyectos de arte digital con tematica equina.
- Creacion de material para juegos o narrativa interactiva: las etiquetas estructuradas permiten generar variaciones consistentes de un mismo personaje o escena en distintos estados y angulos.
- Estudios de estilizacion: la reduccion del style-bleed fotorrealista respecto a versiones anteriores facilita generar imagenes mas estilizadas, segun indica el autor.
- Prototipado rapido en ComfyUI: los workflows incluidos (nodo de configuracion y workflow de generacion) permiten montar un pipeline de generacion en pocos pasos.
- Investigacion sobre control de atributos en LoRA: la sintaxis de etiquetas ordenadas y jerarquicas (orientacion, color, estado) es un ejemplo de diseno de prompts estructurado para adaptadores de difusion.
- Generacion de imagenes de referencia con control de pelaje y estado de piel: las diez opciones de pelaje y las dos de piel (dry / wet) permiten explorar variaciones controladas de un mismo sujeto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El repositorio ocupa 1,3 GB, lo que da una cota inferior del peso del adaptador en disco, pero no se especifica el requisito del modelo base MOSS-Image-Base.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (con las extensiones comfyui-impact-pack y comfyui-easy-use), segun los workflows incluidos. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables (otros LoRA para MOSS-Image-Base u otros adaptadores de generacion de imagenes de tematica similar) en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MarePussy_MOSS | no disponible | no disponible | no disponible | no disponible | Hugging Face (0 descargas, 3 likes) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Contenido para adultos: el modelo esta etiquetado como not-for-all-audiences y genera contenido sexual explicito; no es apto para entornos de produccion generalistas ni para usuarios menores de edad.
- Licencia no declarada: la model card no especifica licencia, lo que impide determinar si el uso comercial esta permitido. Ademas, la licencia del adaptador no puede ser mas permisiva que la del modelo base OpenMOSS-Team/MOSS-Image-Base, cuya licencia no se detalla en la informacion disponible.
- Limitacion conocida del clitoris: segun el autor, el clitoris solo muestra la orientacion correcta cuando la vulva mira hacia abajo (postura de pie).
- Interferencia de etiquetas: el autor advierte de que la etiqueta de color puede interferir con la forma cuando se usa "vulva facing up"; sugiere omitirla o reformularla (por ejemplo, "dark genital skin").
- Cobertura del dataset: no hay imagenes de "two-tone clitoris" en los estados peeking y emerging; el autor recomienda usar "dark clitoris" en esos casos.
- Etiqueta de disparo: la etiqueta marepussy "probablemente no es necesaria", segun el autor, lo que indica que el adaptador puede activarse sin ella y complica el control fino.
- Cambios de sintaxis entre versiones: la nomenclatura de etiquetas cambio respecto a versiones anteriores (se eliminaron las etiquetas unicas y la sintaxis es mas verbosa), lo que puede romper prompts existentes.
- Riesgo de alucinacion anatomica: no hay evaluacion publicada de la fidelidad anatomica; la model card solo documenta una limitacion concreta.
- Idiomas: los ejemplos y etiquetas estan en ingles; no hay informacion sobre el comportamiento con prompts en castellano.
- Adopcion muy baja: 0 descargas y 3 likes, sin pipeline declarado, lo que limita la validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Bobby-Joe/MarePussy_MOSS
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Workflow de nodo de configuracion (ruta interna del repo): workflows/0.69_config-node.json
- Workflow de generacion de imagenes (ruta interna del repo): workflows/0.69_workflow.json
- Pesos del adaptador (ruta interna del repo): marepussy_moss-0.69e44.safetensors
