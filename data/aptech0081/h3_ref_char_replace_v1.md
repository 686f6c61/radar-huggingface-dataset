# aptech0081/h3_ref_char_replace_v1

## Resumen

H3 Character Swap LoRA v1.5 es un adaptador LoRA para el modelo de generación de vídeo MiniMax H3 (variante ref2va), desarrollado por el usuario aptech0081 y publicado en Hugging Face. Su función es sustituir a una o varias personas presentes en un vídeo corto por el personaje que aparezca en una o varias imágenes de referencia, manteniendo intactos la escena, el movimiento de cámara, la acción y la pista de sonido original. El LoRA se integra en ComfyUI mediante un workflow específico y un nodo de prompt personalizado.

El adaptador se distribuye como un archivo safetensors de 298 MB y se apoya en el modelo base MiniMaxAI/MiniMax-H3, que no se incluye en el repositorio. La versión 1.5 refina respecto a la 1.3 la colocación de las personas en la escena y la fidelidad a la ropa descrita en el prompt; la 1.3, a su vez, había mejorado el reemplazo de dos personajes simultáneos, la sincronización labial y el parecido facial con las imágenes de referencia.

Es relevante para flujos de posproducción y creación de contenido audiovisual, donde permite reemplazar actores o insertar personajes ficticios sin regrabar, pero exige hardware de gama alta para ejecutar el modelo base de vídeo y está sujeto a una licencia comunitaria específica de MiniMax.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de vídeo MiniMax H3 (ref2va) |
| Parametros totales | no disponible (el LoRA pesa 298 MB en safetensors; el modelo base no se distribuye en el repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los clips de entrenamiento van de 1,6 a 10 segundos, entre 39 y 243 fotogramas) |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors; el modelo base admite las cuantizaciones que soporte MiniMax H3) |
| Idiomas soportados | inglés (en) |
| Licencia | minimax-h3-community-license-agreement |
| Formato de pesos | safetensors (h3_ref_char_replace_v1.5.safetensors) |

## Arquitectura y entrenamiento

Se trata de un LoRA de bajo rango entrenado sobre el modelo de difusión de vídeo MiniMax H3, en su variante ref2va (referencia a vídeo con audio). El adaptador no modifica la arquitectura del modelo base: inyecta matrices de bajo rango en las capas del transformer de vídeo para condicionar la generación hacia la identidad del personaje de referencia. El workflow asociado conserva la pista de sonido estéreo del vídeo fuente y añade el LoRA CodecOPSD para el vídeo de origen.

El entrenamiento se realizó sobre pares de sustitución que incluyen acciones que el modelo H3 base no contempla de forma nativa, con un token de activación denominado "ero_swap" que el nodo de prompt inserta automáticamente. Los clips de entrenamiento se generaron a 736x416 píxeles y 24 fps, con duraciones de 1,6 a 10 segundos (39, 56, 73, 124 y 243 fotogramas) y entre 1 y 9 imágenes de referencia por clip. No se detallan en la información disponible el número de pasos de entrenamiento, el volumen del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Sustitución de una persona en un vídeo por un personaje definido mediante imágenes de referencia, preservando escena, cámara y movimiento.
- Sustitución simultánea de dos personas en el mismo vídeo, con posiciones diferenciadas (izquierda/derecha, primer plano/fondo).
- Conservación de la pista de audio original del vídeo fuente, incluida la sincronización labial con el nuevo personaje.
- Control de la identidad mediante 1 a 9 imágenes de referencia por personaje, asignando cada imagen a un atributo (cara, pelo, cuerpo, vestuario).
- Adherencia al vestuario descrito en el prompt (mejora introducida en la v1.5).
- Refinamiento de la posición de las personas en la escena (mejora de la v1.5).
- Generación de vídeo a partir de texto y referencias visuales (pipeline text-to-video del modelo base).
- Procesamiento de vídeos largos mediante ventanas de contexto con un workflow específico.
- Integración en ComfyUI mediante nodos personalizados y workflow listo para usar.

## Casos de uso

- Posproducción audiovisual: sustituir a un actor por un doble digital o un personaje ficticio en un plano rodado, manteniendo la interpretación, el movimiento y el sonido originales, sin necesidad de regrabar.
- Prototipado de casting: generar variantes de una misma escena con distintos personajes descritos por imágenes de referencia para evaluar opciones antes del rodaje.
- Creación de contenido para redes sociales: reemplazar al creador por un avatar consistente en clips cortos de 5 a 10 segundos, aprovechando el workflow por defecto a 736x416 y 8 pasos.
- Publicidad y marketing: insertar un personaje de marca en metraje existente y adaptar el vestuario mediante el prompt, con la ventaja de conservar el audio de la pieza original.
- Doblaje y localización: sustituir al intérprete de un vídeo por otro con sincronización labial sobre la pista de audio original, útil en versiones para distintos mercados.
- Videojuego y animación: generar secuencias de referencia con personajes del estudio a partir de capturas de movimiento o clips base, usando varias imágenes para fijar la identidad.
- Investigación en generación de vídeo: estudiar la transferencia de identidad y la consistencia temporal en modelos de difusión de vídeo con audio, empleando el LoRA como caso de adaptación de bajo rango.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El LoRA en sí ocupa 298 MB, pero requiere cargar el modelo base MiniMax H3 completo, cuyo tamaño y requisitos de VRAM no se detallan en la información disponible.
- Se recomienda GPU de centro de datos (A100, H100) para ejecutar el modelo base de vídeo a 736x416 y 24 fps; no hay datos confirmados sobre su funcionamiento en GPU de consumo.
- El workflow por defecto genera clips de 5 segundos a 736x416 con 8 pasos de muestreo, lo que sugiere un coste de inferencia moderado para un modelo de vídeo, pero no se publican latencias ni throughput.
- Despliegue mediante ComfyUI con los tres paquetes de nodos personalizados indicados en la model card, incluido el nodo de prompt de H3 Character Swap Prompt.
- Para vídeos largos existe un workflow alternativo basado en ventanas de contexto.
- No se dispone de estimaciones de VRAM por cuantización ni de compatibilidad verificada con llama.cpp, Ollama, vLLM o TGI (el modelo es de difusión de vídeo, no un LLM).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| H3 Character Swap LoRA v1.5 (este) | LoRA sobre MiniMax H3 | no disponible (LoRA de 298 MB) | clips de 1,6 a 10 s en entrenamiento | minimax-h3-community-license-agreement | Hugging Face, requiere modelo base |
| MiniMax H3 (base) | Modelo de vídeo con audio | no disponible | no disponible | minimax-h3-community-license-agreement | Hugging Face (MiniMaxAI) |
| Alternativas de sustitución de personaje en vídeo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros LoRA o modelos comparables de sustitución de personajes en vídeo en la documentación proporcionada.

## Limitaciones y advertencias

- Solo admite prompts en inglés; no se documenta soporte multilingüe.
- El vídeo fuente debe tener pista de sonido estéreo; el workflow no funciona correctamente sin ella.
- El LoRA está entrenado para clips de 1,6 a 10 segundos; los vídeos más largos requieren el workflow de ventanas de contexto, con posibles inconsistencias entre ventanas.
- El reemplazo de dos personas exige asignar posiciones explícitas y separar las imágenes por personaje, lo que añade complejidad y margen de error.
- Riesgo de artefactos en la identidad, el vestuario o la sincronización labial cuando las imágenes de referencia son escasas o de baja calidad, o cuando la acción del vídeo se aleja de la distribución de entrenamiento.
- No se publican métricas objetivas de fidelidad de identidad, consistencia temporal ni calidad de audio, por lo que la evaluación es cualitativa.
- La licencia minimax-h3-community-license-agreement puede imponer restricciones al uso comercial; debe revisarse antes de desplegar en producción.
- El repositorio no incluye el modelo base, de modo que el usuario debe obtenerlo por separado y aceptar su licencia.
- No hay información sobre sesgos demográficos del modelo base ni sobre el tratamiento de personas reales en las imágenes de referencia; conviene valorar implicaciones de consentimiento y derechos de imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aptech0081/h3_ref_char_replace_v1
- Modelo base MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Workflow simple (v1.5): https://huggingface.co/aptech0081/h3_ref_char_replace_v1/resolve/main/H3%20Character%20Swap%20LoRA%20v1.5%20-%20Simple.json?download=true
- Workflow para vídeos largos: https://huggingface.co/aptech0081/h3_ref_char_replace_v1/resolve/main/H3%20Character%20Swap%20LoRA%20v1.5%20-%20Long%20Video%20%28Context%20Windows%29.json?download=true
- Pesos del LoRA: https://huggingface.co/aptech0081/h3_ref_char_replace_v1/resolve/main/h3_ref_char_replace_v1.5.safetensors?download=true
- Nodo de prompt en GitHub: https://github.com/Jalen-Brunson/ComfyUI-H3-Character-Swap-Prompt
- H3 Character Sheet Creator: https://huggingface.co/aptech0081/H3-Character-Sheet-Creator
- Archivo de versiones anteriores: https://huggingface.co/aptech0081/h3_ref_char_replace_v1/tree/main/archive
