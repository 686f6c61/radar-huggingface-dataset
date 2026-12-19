# AI-KSK/ksk-video-66-comfyui-workflows

## Resumen

Este repositorio de Hugging Face, `AI-KSK/ksk-video-66-comfyui-workflows`, no contiene un modelo de inteligencia artificial entrenado, sino la documentacion escrita del episodio 66 de la serie AI-KSK, titulado "Fun-VACE plus PUSA: stopping video extension from playing backwards". El autor, AI-KSK, publica aqui las notas del episodio, enlaces y fotogramas fijos resultantes de una prueba end-to-end sobre un stack abierto de video e imagen basado en ComfyUI.

El repositorio no redistribuye pesos de ningun modelo ni incluye un grafo ejecutable de ComfyUI. Su proposito es servir de companero escrito del walkthrough en video, documentando que stack se uso, como se cableo el pipeline y donde fallo, en lugar de presentar una demo limpia. Los modelos y nodos personalizados empleados son desarrollos de terceros (Fun-VACE y PUSA, entre otros) sobre los que AI-KSK no reclama autoria.

Es relevante como ejemplo de documentacion tecnica reproducible de un flujo de extension de video en ComfyUI, y por su licencia Apache-2.0 para el contenido textual y los fotogramas. No debe confundirse con un checkpoint, un LoRA ni un modelo de difusion descargable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no es un modelo; repositorio de notas y fotogramas de un episodio sobre ComfyUI) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 (contenido del repositorio: notas y fotogramas) |
| Formato de pesos | No disponible (no se distribuyen pesos; solo `README.md` y `episode.json`) |

## Arquitectura y entrenamiento

No aplica: este repositorio no contiene ningun modelo entrenado. Segun la model card, el episodio trabaja sobre modelos abiertos de terceros y nodos personalizados de ComfyUI (Fun-VACE y PUSA, segun el titulo), y AI-KSK declara explicitamente que no los entreno, no redistribuye sus pesos y no reclama autoria sobre ellos.

Lo que el repositorio aporta es el registro del episodio: el brief ejecutado, el stack empleado, el cableado del pipeline y los puntos donde dejo de funcionar. No se incluye ningun grafo de ComfyUI; la construccion ejecutable se muestra en el walkthrough en video. Los ficheros del repositorio son `README.md` (registro del episodio y orden de lectura) y `episode.json` (anclas legibles por maquina: video, companero en DEV y serie).

## Capacidades

- Documentacion del brief ejecutado en el episodio 66 de AI-KSK.
- Registro del stack empleado (Fun-VACE y PUSA sobre ComfyUI) y de los puntos de fallo encontrados.
- Publicacion de notas, enlaces y fotogramas fijos redistribuibles.
- Anclas legibles por maquina en `episode.json` para video, articulo en DEV y serie.
- No incluye grafo ejecutable, pesos, checkpoints ni nodos personalizados.
- No es un modelo generativo: no genera texto, codigo, imagenes ni video por si mismo.

## Casos de uso

- Seguimiento del walkthrough en video: el lector puede usar el `README.md` como guia de lectura ordenada mientras ve el episodio en Bilibili o YouTube, identificando que pieza del pipeline corresponde a cada paso.
- Reconstruccion del pipeline en una instancia propia de ComfyUI: a partir de las notas y del video, un desarrollador puede reproducir el cableado de Fun-VACE y PUSA ajustando rutas de modelos y versiones de nodos.
- Diagnostico de fallos conocidos: la seccion de "Known issues" sirve como atajo para identificar problemas de extension de video que se reproducen hacia atras, evitando repetir el mismo camino de depuracion.
- Referencia de versiones y deriva: el repositorio advierte de que la deriva de versiones es la explicacion por defecto cuando una reconstruccion se comporta distinto, util para equipos que mantienen pipelines de ComfyUI a lo largo del tiempo.
- Documentacion de experimentos reproducibles: sirve como plantilla de como registrar un episodio tecnico (brief, stack, fallos, fotogramas) sin redistribuir pesos de terceros.
- Integracion en catalogos internos de recursos: `episode.json` permite indexar el episodio en bases de conocimiento o wikis de equipo con anclas a video y articulo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se publica ningun benchmark de tiempo de reloj con el repositorio, y que el rendimiento depende de GPU, resolucion, numero de pasos y ajustes de offload.

## Requisitos de hardware

- VRAM estimada: no disponible (el repositorio no contiene modelo ni grafo ejecutable).
- GPU recomendadas: no disponibles; el rendimiento del pipeline mostrado en el walkthrough depende de la GPU, la resolucion, el numero de pasos y el offload.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no aplica al repositorio; para reproducir el episodio se requiere una instalacion de ComfyUI con los nodos personalizados mostrados en el walkthrough.
- Latencia y throughput: no disponibles; la model card senala que un numero sin esos parametros careceria de sentido.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo, por lo que no hay alternativas comparables en terminos de parametros, contexto o rendimiento. Como referencia de categoria, otros repositorios de notas de episodios de la serie AI-KSK serian los unicos comparables, pero no se dispone de datos de ellos en la informacion proporcionada.

## Limitaciones y advertencias

- No se distribuye ningun grafo de ComfyUI: la pagina no se puede ejecutar ni comparar con un setup local.
- No se embeben nombres de ficheros de pesos ni checkpoints; el stack, los checkpoints y los node packs son los que aparecen en pantalla en el walkthrough.
- Todo lo mostrado en el walkthrough depende del hardware y de las versiones; la deriva de versiones es la explicacion por defecto ante comportamientos distintos.
- Las direcciones de video, drive y espejos se mantienen de forma dinamica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por otro episodio.
- La licencia Apache-2.0 cubre las notas y los fotogramas del repositorio; los modelos y herramientas discutidos son releases de terceros bajo sus propios terminos.
- El repositorio incluye un enlace de afiliado a la plataforma 88API con divulgacion de comision; no forma parte del contenido tecnico del episodio.
- No hay datos de descargas ni likes (0 y 0 en el momento de la consulta), lo que refleja su naturaleza de documentacion y no de modelo desplegable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-66-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV19VpBzqEBi/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=82Au5rNFelg
- Companero escrito en DEV.to: https://dev.to/ai-ksk/fun-vace-plus-pusa-stopping-video-extension-from-playing-backwards-43n1
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
