# AI-KSK/sensenova-realita-digital-human-343

## Resumen

AI-KSK/sensenova-realita-digital-human-343 es un repositorio de la serie de producción AI-KSK, un proyecto chino de documentación de pipelines de vídeo con modelos abiertos. Este espacio no contiene pesos del modelo: es el registro escrito del episodio 343, dedicado a **SenseNova Realita**, el modelo de digital human (audio-vídeo en streaming) de código abierto de SenseTime, envuelto en un nodo de ComfyUI por el proyecto T8. El repositorio incluye la transcripción del episodio, dos pósters promocionales y una portada, pero no redistribuye grafos de ComfyUI ni pesos.

El episodio documenta tres flujos de trabajo sobre el modelo: generación de vídeo con audio a partir de una sola imagen y texto (sin subir audio), lip sync guiado por audio de conducción, y clonación de timbre a partir de una referencia de voz corta. Según el material, el modelo está construido sobre la línea H3 (formato de prompt cercano a MiniMax H3) y soporta destilación en cuatro pasos, control de acciones en tiempo real e inferencia cuantizada a Q4 en una sola tarjeta gráfica. La relevancia actual reside en que SenseNova Realita se presenta como un modelo de inferencia abierta para digital humans en streaming, con licencia Apache 2.0 y soporte en inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se indica que está construido sobre la línea H3; no se detalla si es transformer, MoE o híbrida) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4 (inferencia en una sola tarjeta); no se detallan otros formatos |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio no redistribuye pesos) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de SenseNova Realita. El episodio la describe como un modelo de digital human de audio-vídeo en streaming, de inferencia abierta, desarrollado por SenseTime, y señala que su formato de prompt es cercano al de MiniMax H3 porque está construido sobre la línea H3. No se proporcionan datos sobre número de parámetros, tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

Sí se mencionan innovaciones de inferencia: destilación en cuatro pasos, control de acciones en tiempo real e inferencia cuantizada a Q4 en una sola GPU. El flujo de trabajo se estructura mediante un prompt global de cuatro partes (definición del sujeto, resumen general, análisis de preservación y entorno sonoro global) y una línea de tiempo de acciones con ventanas de prompt por segmento y duración propia. El episodio indica que una instrucción de acción puede cambiarse aproximadamente cada 17 fotogramas (unos 0,71 s a 24 fps) y que se construyó un clip de 15 s con segmentos de 120 fotogramas (5 s a 24 fps).

## Capacidades

- Generación de vídeo con audio a partir de una sola imagen y texto, sin subir audio (flujo text-to-audible video).
- Lip sync guiado por audio de conducción (image + driving audio), señalado como el flujo más estable y controlable.
- Clonación de timbre a partir de una referencia de voz corta, con nuevas líneas en la línea de tiempo de acciones.
- Control de acciones y expresiones en tiempo real mediante línea de tiempo por segmentos.
- Etiquetado de diálogo mediante etiquetas de diálogo (la convención oficial envuelve las líneas habladas en etiquetas de diálogo).
- Soporte multilingüe limitado a inglés y chino.
- Destilación en cuatro pasos e inferencia Q4 en una sola tarjeta.

## Casos de uso

- Presentadores virtuales en vídeo corto: a partir de una imagen fija y un prompt de texto se genera un clip con voz y labios sincronizados, útil para contenido de formato breve sin grabar audio.
- Doblaje y localización de vídeo: el flujo de audio de conducción permite sustituir la pista de voz manteniendo sincronía labial, con la condición de que la duración solicitada no supere la del audio cargado.
- Clonación de voz para avatares de marca: el flujo multi-referencia usa una grabación corta como referencia de timbre para que el personaje pronuncie líneas nuevas con esa voz.
- Producción de vídeo en ComfyUI: los tres flujos se integran como nodos del proyecto T8, lo que permite encadenar generación de voz (por ejemplo, con IndexTTS 2.5) y generación de vídeo en un mismo grafo.
- Prototipado de asistentes con cara y voz: la inferencia en streaming y el control de acciones en tiempo real permiten experimentar con avatares interactivos en una sola GPU cuantizada a Q4.
- Formación y documentación técnica: el registro del episodio documenta estructura de prompt, controles de línea de tiempo y modos de fallo, sirviendo como guía reproducible para equipos que montan pipelines de digital human.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El material indica que el modelo puede ejecutarse con cuantización Q4 en una sola tarjeta gráfica, pero no especifica la VRAM concreta.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: se afirma inferencia en una sola tarjeta con Q4, sin detallar modelos concretos.
- Opciones de despliegue: nodo de ComfyUI del proyecto T8; el episodio menciona imágenes de despliegue publicadas en Compshare (优云智算). No se citan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Se menciona inferencia en streaming y destilación en cuatro pasos, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova Realita (SenseTime) | no disponible | no disponible | no disponible | Apache 2.0 | inferencia abierta; pesos no redistribuidos en este repositorio |
| MiniMax H3 (referencia citada en el episodio) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Vidu S3 digital human (episodio anterior de AI-KSK) | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible no permite una comparativa cuantitativa; los modelos citados aparecen solo como referencias del episodio.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni grafos de ComfyUI: solo documentación, pósters y portada. No es un paquete listo para ejecutar.
- En el flujo de texto a vídeo con audio, la sincronía labial es correcta pero se producen palabras tragadas (吞字) cuando las líneas son largas.
- En el flujo de referencia de timbre, la coincidencia de voz es fiable pero el texto puede desviarse en detalles pequeños.
- En el flujo de audio de conducción, la duración solicitada debe ser menor o igual a la del audio cargado; en caso contrario, la ejecución falla.
- El modelo solo soporta inglés y chino según los metadatos.
- La licencia Apache 2.0 se aplica a este repositorio de documentación; no se aclara en el material la licencia de los pesos de SenseNova Realita ni del nodo T8.
- El episodio advierte de que la deriva de versiones es la explicación por defecto cuando una reconstrucción se comporta de forma distinta.
- No se han publicado benchmarks ni datos de sesgos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/sensenova-realita-digital-human-343
- Índice de la serie AI-KSK: https://AIKSK.cc
- Canal original en Bilibili: no disponible (enlace no incluido en la información proporcionada)
- Imágenes de despliegue en Compshare (优云智算): no disponible (enlace no incluido en la información proporcionada)
- Proyecto T8 (nodo de ComfyUI): no disponible (enlace no incluido en la información proporcionada)
- SenseNova Realita (SenseTime): no disponible (enlace no incluido en la información proporcionada)
