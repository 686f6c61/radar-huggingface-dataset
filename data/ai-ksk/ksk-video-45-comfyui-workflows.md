# AI-KSK/ksk-video-45-comfyui-workflows

## Resumen

El repositorio AI-KSK/ksk-video-45-comfyui-workflows no contiene un modelo de IA entrenado, sino el material documental del episodio 45 de la serie AI-KSK, titulado "Wan 2.2 MoE sampler: accelerate low noise, keep dynamics, and use native control". Se trata de un registro escrito de un flujo de trabajo de generacion de video e imagen con ComfyUI sobre modelos abiertos de terceros, que incluye notas, enlaces y fotogramas fijos del experimento, pero no pesos ni grafos ejecutables.

El repositorio esta pensado como acompanamiento escrito de un video tutorial en Bilibili y de un articulo en DEV.to. Su valor practico es documentar que stack se uso, como se cableo el pipeline y donde fallo, en lugar de presentar una demo depurada. AI-KSK no entrena ni redistribuye los modelos subyacentes y no reclama autoria sobre ellos.

Por su naturaleza, no es un modelo evaluable en terminos de parametros, contexto o benchmarks: es documentacion de un episodio. La ficha se adapta a esa realidad y marca como "no disponible" todos los datos que no aplican o no se han publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de documentacion, no de pesos) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (idiomas de la documentacion y del walkthrough) |
| Licencia | Apache-2.0 (contenido del repositorio: notas y fotogramas) |
| Formato de pesos | no disponible (no se distribuyen pesos) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal que describir: el repositorio contiene un `README.md` y un `episode.json` con anclas legibles por maquina (video, companero en DEV, serie). No se ha entrenado ningun modelo dentro de este proyecto.

El episodio documentado trabaja sobre modelos abiertos de terceros y nodos personalizados de ComfyUI, en concreto el sampler MoE de Wan 2.2 como pieza central del flujo. La model card indica explicitamente que AI-KSK no entreno esos modelos, no redistribuye sus pesos y no reclama autoria sobre ellos. Tampoco se publica el grafo de ComfyUI: el montaje ejecutable solo se muestra en el walkthrough en video.

## Capacidades

- Documentacion de un flujo de generacion de video e imagen con ComfyUI sobre Wan 2.2 y nodos personalizados.
- Registro del brief original, del stack empleado y de los puntos donde el pipeline fallo.
- Publicacion de notas, enlaces y fotogramas fijos que pueden redistribuirse.
- Anclas legibles por maquina en `episode.json` para localizar el video y el articulo companero.
- No incluye generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues propias: esas funciones dependen de los modelos de terceros que se muestran en el video.

## Casos de uso

- Reproducir el episodio 45 en local: seguir el walkthrough de Bilibili y reconstruir en una instancia propia de ComfyUI el grafo mostrado, ajustando rutas de modelos y versiones de nodos.
- Diagnosticar fallos de un pipeline de video con Wan 2.2: la lista de "known issues" del repositorio sirve como atajo para identificar problemas de version drift, hardware o enlaces caidos.
- Documentar experimentos de generacion de video: usar `episode.json` como plantilla de anclas para enlazar video, articulo y serie en un registro reproducible.
- Comparar configuraciones de sampler MoE: las notas del episodio describen el ajuste de "low noise" y la preservacion de dinamica, util como referencia al tunear un flujo similar.
- Formacion y divulgacion tecnica: el material sirve para explicar a desarrolladores como se estructura un pipeline de ComfyUI con nodos personalizados y que puntos suelen romperse.
- Archivado de resultados: los fotogramas fijos publicados permiten revisar la salida del run sin depender de que los enlaces de video sigan activos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que no se publica ningun benchmark de wall-clock porque el tiempo de ejecucion depende de GPU, resolucion, numero de pasos y ajustes de offload, y que un numero sin esos parametros carece de sentido.

## Requisitos de hardware

- VRAM estimada: no disponible. Depende de los modelos de terceros que se carguen en ComfyUI (Wan 2.2 y nodos asociados), no del repositorio.
- GPU recomendadas: no disponible en la informacion proporcionada; la model card advierte que lo mostrado en el walkthrough depende del hardware y de las versiones.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI con los nodos personalizados que aparecen en el walkthrough. No hay grafo ejecutable ni instrucciones de instalacion en el repositorio.
- Latencia y throughput: no disponibles; no se publica ningun dato de rendimiento.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo, sino documentacion de un episodio, por lo que no existe una categoria de modelos comparables en la que encajarlo. Como referencia del stack subyacente, el episodio trabaja sobre Wan 2.2 (modelo de generacion de video de terceros) y ComfyUI como orquestador, pero no se proporcionan datos comparativos de parametros, contexto, rendimiento ni licencia de esos componentes en la informacion disponible.

## Limitaciones y advertencias

- No se distribuye ningun grafo de ComfyUI: la pagina no se puede ejecutar ni comparar con un setup local.
- Todo lo mostrado en el walkthrough depende del hardware y de las versiones de nodos y modelos; el version drift es la explicacion por defecto ante comportamientos distintos al reconstruir.
- Las direcciones de video, drive y mirrors se mantienen de forma dinamica y pueden cambiar; los enlaces caidos se marcan en lugar de sustituirse por otro episodio.
- La licencia Apache-2.0 cubre solo las notas y fotogramas del repositorio; los modelos y herramientas discutidos son lanzamientos de terceros con sus propios terminos.
- El repositorio incluye un enlace de afiliado a la plataforma 88API con divulgacion explicita de comision; conviene tenerlo en cuenta al evaluar su neutralidad.
- No hay datos de sesgos, alucinacion ni limitaciones de contexto o idioma porque no hay modelo propio que evaluar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-45-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1Whbrz5EYn/
- Articulo companero en DEV.to: https://dev.to/ai-ksk/wan-22-moe-sampler-accelerate-low-noise-keep-dynamics-and-use-native-control-4ie5
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
