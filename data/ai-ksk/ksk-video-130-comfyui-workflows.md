# AI-KSK/ksk-video-130-comfyui-workflows

## Resumen

Este repositorio no contiene un modelo de inteligencia artificial, sino la documentacion escrita del episodio 130 de la serie AI-KSK, titulado "SVI 2.0 for Wan 2.2: long video that does not decay". Se trata de un registro de notas, enlaces y fotogramas fijos que acompanan a un tutorial en video sobre un flujo de trabajo de generacion de video con ComfyUI.

El autor (AI-KSK) no entrena modelos ni redistribuye pesos: el repositorio documenta el uso de modelos abiertos de terceros y nodos personalizados de ComfyUI para probar un brief concreto de video largo. No se incluye ningun grafo ejecutable de ComfyUI; el montaje nodo a nodo se muestra en el video enlazado.

Su relevancia es documental: sirve como companero de lectura del tutorial para quienes quieran reproducir el flujo de trabajo, conocer los puntos de fallo y los ajustes utilizados, sin presentar un resultado limpio de demo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; es un repositorio de documentacion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (idiomas de la documentacion) |
| Licencia | Apache-2.0 (contenidos del repositorio: notas y fotogramas) |
| Formato de pesos | no disponible (no se redistribuyen pesos) |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene ningun modelo entrenado. Segun la model card, el episodio trabaja sobre modelos abiertos de terceros y nodos personalizados de ComfyUI, y AI-KSK declara explicitamente que no los entreno, no redistribuye sus pesos y no reclama autoria sobre ellos.

Los unicos activos del repositorio son `README.md` (registro del episodio y orden de lectura) y `episode.json` (anclas legibles por maquina: video, companero en DEV y serie). No se incrustan nombres de ficheros de pesos porque no se empaqueta ningun grafo.

## Capacidades

- Documentacion del brief ejecutado, del stack nombrado en el titulo y de los puntos donde el flujo dejo de funcionar.
- Registro de notas, enlaces y fotogramas fijos redistribuibles.
- Referencia a un tutorial en video (Bilibili en chino y YouTube) y a un companero escrito en DEV.to.
- No incluye grafo ejecutable de ComfyUI, entradas ni salidas declaradas, ni video de salida embebido.
- No ofrece generacion de texto, codigo, vision, tool calling ni capacidades de agente: no es un modelo.

## Casos de uso

- Seguimiento del tutorial de SVI 2.0 para Wan 2.2: el repositorio sirve como companero escrito para ver el video sin adivinar que pieza corresponde a cada paso del montaje en ComfyUI.
- Reconstruccion del flujo en una instancia propia de ComfyUI: el lector puede rehacer las partes que necesite ajustando rutas de modelos y versiones de nodos, tal como indica la model card.
- Diagnostico de fallos conocidos: la pagina recoge los puntos donde el pipeline dejo de funcionar, utiles como atajos antes de reproducir el episodio.
- Referencia de versiones y stack: permite consultar que checkpoints y paquetes de nodos se mostraron en pantalla, con la advertencia de que la deriva de versiones es la explicacion por defecto ante comportamientos distintos.
- Documentacion de un experimento reproducible: util para equipos que quieran registrar que brief se probo, con que stack y con que limites.
- Punto de entrada a recursos externos: enlaza el video en Bilibili, el video en YouTube y el articulo de DEV.to para ampliar contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se publica ningun benchmark de tiempo de reloj, porque el rendimiento depende de GPU, resolucion, numero de pasos y ajustes de offload.

## Requisitos de hardware

- No aplica al repositorio: no contiene modelo ni grafo ejecutable, por lo que no requiere VRAM ni GPU para consultarse.
- Para reproducir el flujo del tutorial, la model card remite al build de ComfyUI y a los nodos personalizados mostrados en el video; no se especifican GPU recomendadas.
- No se indica si el flujo cabe en GPU de consumo ni en cuales.
- Opciones de despliegue: no disponibles en la informacion proporcionada; el contexto es ComfyUI.
- Latencia y throughput: no disponibles; la model card senala que un numero sin GPU, resolucion, pasos y offload seria meaningless.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo, por lo que no hay alternativas comparables en parametros, contexto, rendimiento o licencia en el mismo sentido. Como referencias del mismo tipo (registros de episodios de la serie AI-KSK), no se proporcionan datos de otros episodios en la informacion disponible.

## Limitaciones y advertencias

- No se distribuye ningun grafo, por lo que la pagina no se puede ejecutar ni comparar con un montaje local.
- Todo lo mostrado en el video depende del hardware y de las versiones de nodos y modelos.
- Las direcciones de video, disco y espejos se mantienen de forma dinamica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por los de otro episodio.
- La licencia Apache-2.0 cubre solo los contenidos del repositorio (notas y fotogramas); los modelos y herramientas comentados son releases de terceros bajo sus propios terminos.
- El repositorio incluye un enlace de afiliado a la plataforma 88API con divulgacion de comision; conviene tenerlo en cuenta al evaluar su neutralidad.
- No hay pesos, arquitectura ni datos de entrenamiento que evaluar: cualquier expectativa de inferencia directa desde este repositorio es infundada.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-130-comfyui-workflows
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1Z2mbB8E1W/
- Tutorial en YouTube: https://www.youtube.com/watch?v=pHgd44fya0A
- Companero escrito en DEV.to: https://dev.to/ai-ksk/svi-20-for-wan-22-long-video-that-does-not-decay-36bk
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
