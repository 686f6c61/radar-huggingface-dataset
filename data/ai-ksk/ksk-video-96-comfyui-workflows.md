# AI-KSK/ksk-video-96-comfyui-workflows

## Resumen

`AI-KSK/ksk-video-96-comfyui-workflows` no es un modelo de IA, sino un repositorio de documentacion publicado por AI-KSK que recoge las notas del episodio 96 de su serie de videos sobre generacion de video con ComfyUI, titulado "Next-Scene V2 plus AllInOne V10: storyboard first, then first-last-frame video". El repositorio contiene un `README.md` y un `episode.json` con anclas legibles por maquina (video, companion en DEV y serie), pero no incluye ningun grafo de ComfyUI ejecutable ni pesos de ningun modelo.

El episodio documenta un flujo de trabajo que combina generacion de storyboard y generacion de video a partir de primer y ultimo fotograma, empleando modelos abiertos de terceros y nodos personalizados de ComfyUI. AI-KSK no entrena ni redistribuye esos modelos y no reclama autoria sobre ellos; lo que anade el repositorio es el registro del stack utilizado, el cableado del pipeline y los puntos donde fallo.

Su relevancia es documental: sirve como referencia reproducible de configuraciones, fallos conocidos y fotogramas resultantes, no como artefacto de inferencia. Cualquier evaluacion tecnica del "modelo" debe entenderse como evaluacion de un cuaderno de notas, no de un sistema ejecutable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene ningun modelo; documenta un pipeline de ComfyUI sobre modelos de terceros) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 (solo para el contenido del repositorio: notas y fotogramas) |
| Formato de pesos | no disponible (no se redistribuyen pesos; el repositorio contiene `README.md` y `episode.json`) |

## Arquitectura y entrenamiento

No aplica en sentido estricto: el repositorio no define una arquitectura de red neuronal ni contiene un proceso de entrenamiento. Lo que describe es un pipeline de generacion de video articulado en dos fases sobre ComfyUI: primero una fase de storyboard y despues una fase de generacion de video condicionada por primer y ultimo fotograma, empleando el stack denominado Next-Scene V2 junto con AllInOne V10.

El propio autor indica que trabaja sobre modelos abiertos de terceros y nodos personalizados de ComfyUI, sin entrenarlos ni redistribuir sus pesos, y que no reclama autoria sobre ellos. No se proporcionan datos sobre tokens de entrenamiento, composicion de datasets, RLHF, DPO ni innovaciones tecnicas del stack subyacente; todo ello queda remitido al walkthrough en video. Tampoco se embeben nombres de ficheros de pesos porque no se incluye ningun grafo, y el autor advierte explicitamente de que la deriva de versiones es la explicacion por defecto cuando una reconstruccion se comporta de forma distinta.

## Capacidades

- Registro documental del brief ejecutado en el episodio 96, del stack nombrado en el titulo y de los puntos donde el pipeline fallo.
- Publicacion de notas, enlaces y fotogramas estaticos que pueden redistribuirse, dejando el grafo para el walkthrough en video.
- `episode.json` como fichero de anclas legibles por maquina (video, companion en DEV y serie).
- No incluye generacion de texto, codigo, matematicas, vision, audio, tool calling, function calling ni razonamiento multi-paso, porque no es un modelo.
- No hay modo thinking ni capacidades multilingues de inferencia; los idiomas `en` y `zh` se refieren al contenido de la documentacion y de los walkthroughs (Bilibili en chino, YouTube y DEV.to en ingles).
- No se distribuye ningun grafo de ComfyUI ejecutable con esta release; la build ejecutable se muestra en el walkthrough.

## Casos de uso

- Reconstruccion de un pipeline de storyboard a video: un desarrollador que quiera replicar el flujo "storyboard first, then first-last-frame video" puede partir de las notas del episodio para identificar el stack (Next-Scene V2 y AllInOne V10), los nodos personalizados y el orden de las etapas, y montarlo en su propia instancia de ComfyUI.
- Depuracion de fallos conocidos: las notas recogen los puntos donde el pipeline dejo de funcionar, de modo que un equipo puede consultarlas como atajos antes de invertir tiempo en reproducir el mismo error con su hardware y versiones.
- Referencia de compatibilidad de versiones: dado que el autor senala la deriva de versiones como causa por defecto de discrepancias, el registro sirve para fijar expectativas sobre que versiones de ComfyUI y de node packs se usaron en pantalla.
- Formacion y divulgacion tecnica: el repositorio actua como companion escrito de los videos de Bilibili y YouTube, util para lectores que prefieren seguir el flujo por texto antes de ver el walkthrough.
- Analisis de reproducibilidad en generacion de video: investigadores interesados en por que los resultados de pipelines de video abiertos varian entre ejecuciones pueden usar el episodio como caso de estudio documentado de dependencia de hardware, resolucion, pasos y offload.
- Catalogacion de recursos de la serie AI-KSK: `episode.json` permite indexar de forma automatica los anclas del episodio (video, companion, serie) en un catalogo o base de conocimiento interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no publica ningun benchmark de wall-clock con este repositorio y que el tiempo de ejecucion depende de la GPU, la resolucion, el numero de pasos y la configuracion de offload, por lo que un numero sin esos parametros careceria de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio no contiene ningun grafo ni pesos, por lo que no hay base para estimar consumo de memoria.
- GPU recomendadas: no disponible. El autor remite al walkthrough para conocer el hardware empleado, y advierte de que lo mostrado depende del hardware.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: no hay despliegue posible del repositorio en si; para seguir el episodio se usa una build de ComfyUI con los nodos personalizados mostrados en el walkthrough.
- Latencia y throughput estimados: no disponible; el autor declara que depende de GPU, resolucion, pasos y offload.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo y no se han proporcionado alternativas comparables en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, grafo ni pipeline ejecutable; solo documentacion y fotogramas estaticos.
- No se puede ejecutar ni comparar con diff frente a una configuracion local, porque no se distribuye ningun grafo.
- Todo lo mostrado en el walkthrough depende del hardware y de las versiones de ComfyUI y de los node packs; la deriva de versiones es la explicacion por defecto ante comportamientos distintos.
- Las direcciones de video, disco y espejos se mantienen de forma dinamica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por los de otro episodio.
- La licencia Apache-2.0 cubre unicamente las notas y fotogramas del repositorio; los modelos y herramientas discutidos son releases de terceros bajo sus propios terminos y no se redistribuyen.
- No hay datos de sesgos, alucinacion, limites de contexto ni rendimiento porque no existe un modelo subyacente propio que evaluar.
- El repositorio incluye un enlace de afiliado a la plataforma 88API con divulgacion explicita de comision; conviene tenerlo en cuenta al evaluar su neutralidad como recurso.
- Fechas de creacion y actualizacion registradas en 2026-12-14; con 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-96-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1iWsfzMEau/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=GEgBO0BNJjw
- Companion escrito en DEV.to: https://dev.to/ai-ksk/next-scene-v2-plus-allinone-v10-storyboard-first-then-first-last-frame-video-4gim
- Plataforma 88API (enlace de afiliado declarado): https://88api.ai/sign-up?aff=usx3
