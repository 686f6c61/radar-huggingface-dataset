# AI-KSK/ksk-video-274-comfyui-workflows

## Resumen

Este repositorio de Hugging Face no contiene un modelo de IA en el sentido estricto, sino una colección de cinco grafos de ComfyUI exportados como JSON que forman parte del ecosistema de Krea 2. El autor, AI-KSK, publica los flujos de trabajo del episodio 274 de su serie de vídeos, centrados en transferencia de estilo, edición con referencias múltiples y realce de detalle hasta 4K. El valor del repositorio es operativo: permite reproducir los grafos exactos que se muestran en el tutorial, no ejecutar un modelo de lenguaje o de difusión propio.

Los cinco grafos cubren tareas de generación y edición de imagen: transferencia de estilo con una referencia (25 nodos), con dos referencias (18 nodos), edición con múltiples imágenes de referencia (37 nodos), un pase de storyboard en rejilla generado desde JSON (12 nodos) y un motor de acabado de detalle PID x Krea 2 para 4K (33 nodos). Los grafos dependen de nodos de la comunidad para Krea 2 y de un conjunto de decodificador y condicionamiento PID, que deben instalarse antes de abrirlos.

El repositorio no incluye pesos, arquitectura ni datos de entrenamiento: el tamaño del repo es de 0,0 GB y no hay pipeline declarado. Por tanto, esta ficha describe el contenido del repositorio y sus requisitos, indicando "no disponible" en todos los parámetros que corresponden al modelo subyacente (Krea 2), que no se documenta aquí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene flujos de ComfyUI, no pesos de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (según metadatos del repo) |
| Licencia | other |
| Formato de pesos | JSON de grafos de ComfyUI (carpeta `workflows/`); imágenes PNG de portada en `covers/`; sin safetensors ni GGUF |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de un paquete de flujos de trabajo. Los cinco archivos JSON son exportaciones reales de ComfyUI, con recuentos de nodos verificados por el autor a partir del JSON enviado: 25 nodos para transferencia de estilo de referencia única, 18 para doble referencia, 37 para edición con referencias múltiples, 12 para el storyboard en rejilla JSON y 33 para el motor de detalle PID x Krea 2. No hay información sobre tokens de entrenamiento, composición del dataset ni técnicas de alineación, porque el repositorio no entrena ningún modelo.

La innovación técnica que aporta el repositorio es la composición de grafos: encadena nodos de la comunidad de Krea 2 con un decodificador y acondicionamiento PID para el acabado de detalle en 4K, y usa un pase de storyboard basado en JSON para organizar varias tomas en una rejilla. El autor advierte que los ajustes de sampler incluidos en los JSON son los valores del episodio y no una recomendación para copiarlos sin criterio.

## Capacidades

- Transferencia de estilo con una sola imagen de referencia (grafo de 25 nodos).
- Transferencia de estilo con dos imágenes de referencia, pensada para cuando el layout se desvía con una sola referencia (18 nodos).
- Edición de imagen con múltiples referencias, orientada a conservar el sujeto (37 nodos).
- Generación de storyboard en rejilla múltiple a partir de un JSON (12 nodos).
- Realce de detalle y acabado hasta 4K combinando PID y Krea 2 (33 nodos).
- Secuencia de trabajo documentada: texto a imagen para explorar, restyle con una referencia, doble referencia si hay deriva de layout, storyboard, edición multirreferencia y acabado 4K.
- No incluye tool calling, agentes, razonamiento multietapa ni capacidades de audio; son grafos de imagen.

## Casos de uso

- Reproducción de tutoriales: cargar los JSON en ComfyUI para seguir el episodio 274 paso a paso, con los mismos nodos y ajustes de sampler que en el vídeo.
- Transferencia de estilo en producción gráfica: usar el grafo de referencia única para aplicar un estilo visual coherente a un lote de imágenes, y pasar al de doble referencia cuando la composición se desplace.
- Edición con preservación de sujeto: el grafo de 37 nodos permite introducir varias imágenes de referencia y mantener la identidad del sujeto en la edición, útil en campañas con un mismo personaje o producto.
- Previsualización de storyboards: el grafo JSON de 12 nodos organiza varias tomas en una rejilla, adecuado para presentar secuencias antes de producir cada plano.
- Acabado de alta resolución: el motor PID x Krea 2 de 33 nodos sirve como paso final para llevar imágenes a 4K con detalle reforzado.
- Evaluación de nodos de la comunidad: los grafos documentan combinaciones concretas de nodos de Krea 2 y PID, útiles como referencia para integrar esos nodos en flujos propios.
- Material didáctico: los pares grafo-portada y la secuencia recomendada permiten construir una guía de iniciación al ecosistema Krea 2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (depende del modelo Krea 2 y del decodificador PID que se carguen en los nodos, no documentados en el repositorio).
- GPU recomendadas: no disponible por la misma razón; el repositorio no especifica requisitos.
- Compatibilidad con GPU de consumo: no disponible; no se indica si los grafos caben en tarjetas consumer.
- Despliegue: ComfyUI, con los nodos personalizados de Krea 2 y el conjunto de decodificador y condicionamiento PID instalados antes de abrir los JSON.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio ocupa 0,0 GB; el espacio real lo determinarán los pesos y nodos externos que se instalen.

## Comparativa con modelos similares

| Repositorio | Contenido | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| AI-KSK/ksk-video-274-comfyui-workflows | 5 grafos de ComfyUI del ecosistema Krea 2 | no aplica | no aplica | other | JSON + PNG |
| Repositorios de pesos de Krea 2 | pesos del modelo de difusión | no disponible en esta ficha | no disponible | no disponible | no disponible |
| Repositorios de flujos ComfyUI de terceros | grafos sueltos, sin curaduría | no aplica | no aplica | variable | JSON |

La comparación con modelos de pesos no es pertinente: este repositorio es material de flujos de trabajo, no un modelo. Frente a otros repositorios de grafos, su rasgo diferencial es la curaduría de cinco flujos verificados con recuento de nodos y portadas emparejadas.

## Limitaciones y advertencias

- No contiene pesos ni modelo ejecutable: sin los nodos de Krea 2 y el conjunto PID instalados, los JSON no funcionan.
- Dependencia de nodos de la comunidad: la compatibilidad puede romperse si esos nodos cambian de versión.
- Los ajustes de sampler son los del episodio, no una recomendación; conviene revisarlos antes de usarlos en producción.
- Las portadas son arte promocional original en chino, no capturas de ComfyUI ni localizaciones al inglés; el material en inglés del episodio existe aparte y no está en el repo.
- El repositorio incluye enlaces de afiliado (RunningHub y 88API) de los que el autor puede obtener comisión; hay que valorarlos como tales.
- La licencia "other" no detalla condiciones de uso comercial; debe consultarse con el autor antes de explotar los grafos en producción.
- Idioma declarado: inglés, aunque el contenido visual y parte de los nombres de archivo están en chino.
- Sin datos de rendimiento, VRAM ni latencia, no es posible dimensionar el despliegue a partir de este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-274-comfyui-workflows
- Tutorial en YouTube: https://youtu.be/r-5DdHyyFZM
- Tutorial en Bilibili: https://www.bilibili.com/video/BV1U1TS6gEVe/
- Style (single) en RunningHub: https://www.runninghub.ai/post/2073792708866560001?inviteCode=rh-v1111
- Style (dual) en RunningHub: https://www.runninghub.ai/post/2073792854534746114?inviteCode=rh-v1111
- PID 4K en RunningHub: https://www.runninghub.ai/post/2073792866551422978?inviteCode=rh-v1111
- JSON grid en RunningHub: https://www.runninghub.ai/post/2073792884876333058?inviteCode=rh-v1111
- Multi-image edit en RunningHub: https://www.runninghub.ai/post/2073792874776457218?inviteCode=rh-v1111
- Mirror en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-274-comfyui-workflows
- Civitai, transferencia de estilo con doble referencia: https://civitai.com/models/3051755
- Civitai, motor de detalle PID x Krea 2: https://civitai.com/models/3051759
- Materiales del creador: https://pan.quark.cn/s/07bdc81784ce?pwd=FpDf
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
