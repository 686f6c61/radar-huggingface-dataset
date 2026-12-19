# AI-KSK/ksk-video-127-comfyui-workflows

## Resumen

Este repositorio no contiene un modelo de IA, sino la documentacion escrita del episodio 127 de la serie AI-KSK, titulado "Z-Image high/low-noise split: structure first, detail second". Se trata de un registro de acompanamiento para un tutorial en video sobre un flujo de trabajo de generacion de imagen y video con ComfyUI, en el que se prueba un brief fijo de principio a fin y se publican las notas, los ajustes, los puntos de fallo y los fotogramas resultantes.

El repositorio lo mantiene AI-KSK y se distribuye bajo licencia Apache-2.0. No incluye pesos de modelo, grafos de ComfyUI ejecutables ni resultados de benchmarks; su contenido se limita a documentacion y fotogramas estaticos. La relevancia es exclusivamente documental: sirve como material de lectura para quienes siguen la serie de videos y quieren reproducir el flujo descrito.

Al no tratarse de un modelo entrenado por el autor, no existe arquitectura, numero de parametros, longitud de contexto ni datos de entrenamiento propios que reportar. Los modelos de terceros mencionados en el episodio (Z-Image y nodos personalizados de ComfyUI) no se redistribuyen aqui y se rigen por sus propias licencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de documentacion, no de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (idiomas de la documentacion) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (no se distribuyen pesos) |

## Arquitectura y entrenamiento

No aplica. El repositorio no contiene un modelo entrenado ni pesos. Segun la model card, el episodio trabaja sobre modelos abiertos de terceros y nodos personalizados de ComfyUI, y AI-KSK declara explicitamente que no los entreno, no redistribuye sus pesos y no reclama autoria sobre ellos. Lo que anade el repositorio es el registro del proceso: el stack utilizado, como se cableo el pipeline y donde dejo de funcionar.

El contenido distribuido se limita a dos activos: `README.md` (registro del episodio y orden de lectura) y `episode.json` (anclas legibles por maquina con enlaces al video, al articulo complementario en DEV y a la serie). No se publica ningun grafo de ComfyUI ni archivo de configuracion ejecutable.

## Capacidades

- Registro documental de un brief concreto ejecutado de extremo a extremo sobre un stack abierto de imagen y video.
- Documentacion de ajustes, puntos de fallo y fotogramas supervivientes del episodio.
- Enlaces a un recorrido en video (Bilibili en chino y YouTube) y a un articulo complementario en DEV.to.
- Anclas legibles por maquina en `episode.json` para localizar el video, el articulo complementario y la serie.
- No incluye generacion de texto, codigo, razonamiento, vision, tool calling, agentes ni capacidades multilingues propias: es documentacion, no un modelo.

## Casos de uso

- Seguimiento del tutorial: un lector que vea el episodio 127 en Bilibili o YouTube puede usar este repositorio como guia escrita para identificar que paso corresponde a cada nodo del recorrido.
- Reproduccion del flujo en ComfyUI: el lector puede reconstruir las partes que necesite en su propia instancia de ComfyUI, ajustando rutas de modelos y versiones de nodos, ya que el grafo no se distribuye.
- Diagnostico de fallos conocidos: la seccion de problemas conocidos sirve como atajo para entender por que una reconstruccion local puede comportarse de forma distinta a la del video (deriva de versiones, dependencia de hardware).
- Referencia sobre el patron "high/low-noise split": el episodio documenta un enfoque de division de ruido alto/bajo para generacion de imagen, util como punto de partida conceptual para experimentar con ese patron.
- Consulta de procedencia y licencias: el repositorio aclara que los modelos y herramientas discutidos son lanzamientos de terceros bajo sus propios terminos, lo que ayuda a separar el contenido propio (notas y fotogramas, Apache-2.0) del de terceros.
- Localizacion de recursos de la serie: las anclas de `episode.json` permiten enlazar programaticamente el episodio con su video y su articulo complementario en DEV.to.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que no se publica ningun benchmark de tiempo de reloj con este repositorio, porque el rendimiento depende de GPU, resolucion, numero de pasos y ajustes de offload, y una cifra sin esos parametros careceria de sentido.

## Requisitos de hardware

- No aplica al repositorio en si: no hay grafo ejecutable ni pesos, por lo que no requiere VRAM ni GPU para consultarse.
- Para reproducir el flujo del episodio en ComfyUI, los requisitos dependen del modelo de terceros, la resolucion, el numero de pasos y los ajustes de offload empleados, datos que la model card no cuantifica.
- La model card advierte de que cualquier resultado mostrado en el recorrido en video depende del hardware y de las versiones concretas utilizadas.
- Opciones de despliegue: no disponibles para este repositorio; el recorrido utiliza una build de ComfyUI y nodos personalizados mostrados en pantalla.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo y no existe una categoria de modelos comparable; su equivalente seria otro repositorio de notas de episodio de la misma serie o de series similares, para los que no se proporcionan datos.

## Limitaciones y advertencias

- No se distribuye ningun grafo, por lo que la pagina no se puede ejecutar ni comparar (diff) contra una configuracion local.
- Todo lo mostrado en el recorrido en video depende del hardware y de las versiones de ComfyUI y de los nodos personalizados; la deriva de versiones es la explicacion por defecto cuando una reconstruccion se comporta de forma distinta.
- No se incrustan nombres de archivo de pesos, ya que no se empaqueta ningun grafo; el stack, los checkpoints y los paquetes de nodos son los que aparecen en pantalla en el video.
- Las direcciones de video, disco y espejos se mantienen de forma dinamica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por los de otro episodio.
- Los modelos y herramientas discutidos son lanzamientos de terceros bajo sus propios terminos; el repositorio no redistribuye pesos ni reclama autoria sobre ellos.
- El contenido del repositorio (notas y fotogramas) es de AI-KSK bajo Apache-2.0; el uso comercial de los modelos de terceros mencionados queda sujeto a sus licencias respectivas, no a la de este repositorio.
- La model card incluye un enlace de afiliado a una plataforma de API (88API) con divulgacion de comision; debe tratarse como contenido promocional, no como recomendacion tecnica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-127-comfyui-workflows
- Recorrido en Bilibili (chino): https://www.bilibili.com/video/BV1dAmPBXEaR/
- Recorrido en YouTube: https://www.youtube.com/watch?v=7YPt2JP5qXs
- Articulo complementario en DEV.to: https://dev.to/ai-ksk/high-noise-locks-structure-low-noise-explodes-style-the-split-that-brings-back-the-fun-2kl5
- Plataforma de API 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
