# AI-KSK/ksk-video-94-comfyui-workflows

## Resumen

`AI-KSK/ksk-video-94-comfyui-workflows` no es un modelo de inteligencia artificial, sino un repositorio de documentacion que recoge el episodio 94 de la serie AI-KSK: "Qwen3-VL as a video reverse-prompt engine, washed through Wan 2.2". El autor, AI-KSK, publica las notas del episodio, los enlaces al walkthrough en video y algunos fotogramas fijos, pero no distribuye ni pesos ni grafos ejecutables de ComfyUI.

El material describe una prueba de extremo a extremo en la que se usa Qwen3-VL como motor de reverse-prompting sobre video y el resultado se procesa con Wan 2.2, todo dentro de un stack de ComfyUI con nodos personalizados de terceros. El repositorio se limita a documentar el brief, el stack empleado, los puntos de fallo y las limitaciones encontradas, con el objetivo de que otros usuarios puedan reproducir el flujo por su cuenta asumiendo las diferencias de versiones y hardware.

Su relevancia es puramente documental: sirve como referencia practica para quien quiera montar un pipeline de analisis de video con Qwen3-VL y generacion con Wan 2.2 en ComfyUI. No aporta arquitectura, pesos, benchmarks ni capacidades propias de un modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de documentacion, no es un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (idiomas de la documentacion) |
| Licencia | apache-2.0 (contenidos del repositorio: notas y fotogramas) |
| Formato de pesos | no disponible (no se redistribuyen pesos) |

## Arquitectura y entrenamiento

El repositorio no contiene ningun modelo ni proceso de entrenamiento. Segun la model card, AI-KSK no entreno los modelos empleados, no redistribuye sus pesos y no reclama autoria sobre ellos. El stack tecnico mencionado en el titulo y en el texto combina Qwen3-VL (empleado como motor de reverse-prompting de video) y Wan 2.2 (empleado en la fase de generacion), orquestados mediante ComfyUI y nodos personalizados de terceros.

Los unicos artefactos distribuidos son `README.md` (registro del episodio y orden de lectura) y `episode.json` (anclas legibles por maquina con enlaces al video, al companion en DEV.to y a la serie). No se incluye ningun grafo de ComfyUI, ni checkpoints, ni nombres de ficheros de pesos; el autor indica que las versiones concretas son las que aparecen en pantalla en el walkthrough y que la deriva de versiones es la explicacion por defecto cuando una reconstruccion se comporta de forma distinta.

## Capacidades

- Documentacion de un pipeline de reverse-prompting de video con Qwen3-VL y generacion posterior con Wan 2.2.
- Registro de ajustes, puntos de fallo y fotogramas fijos del episodio 94.
- Anclas legibles por maquina en `episode.json` para enlazar video, companion y serie.
- No incluye grafo ejecutable de ComfyUI ni nodos personalizados.
- No incluye pesos, checkpoints ni nombres de ficheros de modelos.
- No soporta tool calling, agentes, vision ni ninguna capacidad de inferencia propia, porque no es un modelo.
- Idiomas de la documentacion: ingles y chino.

## Casos de uso

- Reproduccion de un pipeline de reverse-prompting de video: un desarrollador puede seguir el walkthrough para montar en su propia instancia de ComfyUI el flujo Qwen3-VL + Wan 2.2 descrito, usando las notas como guia de ajustes y puntos de fallo.
- Referencia de depuracion en ComfyUI: los "known issues" documentados (dependencia de hardware y versiones, direcciones de video y espejos que cambian) sirven como lista de comprobacion cuando una reconstruccion local no produce el resultado esperado.
- Estudio de deriva de versiones en stacks de terceros: el repositorio documenta explicitamente que los nodos personalizados y checkpoints mostrados en pantalla pueden haber cambiado, lo que resulta util para planificar fijado de versiones en proyectos de video generativo.
- Material de formacion para equipos de video generativo: las notas y fotogramas fijos permiten explicar el flujo sin necesidad de ejecutar el pipeline, por ejemplo en sesiones internas o talleres.
- Punto de partida para experimentos propios con Qwen3-VL como analizador de video: el brief y el stack documentados sirven de base para disenar pruebas con otros modelos de generacion distintos de Wan 2.2.
- Enlace a recursos externos del episodio: los enlaces a Bilibili, YouTube y DEV.to permiten localizar el walkthrough completo en video y el companion escrito cuando se necesita el detalle paso a paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que no se publica ningun benchmark de tiempo de reloj porque el rendimiento depende de GPU, resolucion, numero de pasos y ajustes de offload, y que un numero sin esos parametros carece de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio no ejecuta ningun modelo; el consumo dependera de los modelos Qwen3-VL y Wan 2.2 que se monten en ComfyUI.
- GPU recomendadas: no disponible. La model card solo senala que el runtime depende de GPU, resolucion, numero de pasos y ajustes de offload.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI con nodos personalizados de terceros, segun el walkthrough. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo y no publica comparativas con otras propuestas; los unicos modelos mencionados son Qwen3-VL y Wan 2.2, que son componentes de terceros usados en el episodio y cuyas caracteristicas no se detallan en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, arquitectura, tokenizer ni grafo ejecutable; no puede ejecutarse ni compararse contra un setup local.
- No se distribuye grafo de ComfyUI, por lo que el repositorio no se puede ejecutar ni diferenciar frente a una instalacion propia.
- Todo lo mostrado en el walkthrough depende del hardware y de las versiones de nodos y checkpoints; la deriva de versiones es la explicacion por defecto ante comportamientos distintos.
- Las direcciones de video, drive y espejos se mantienen de forma dinamica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por otro episodio.
- La licencia Apache-2.0 cubre solo los contenidos del repositorio (notas y fotogramas); los modelos y herramientas discutidos son lanzamientos de terceros bajo sus propios terminos y este repositorio no redistribuye sus pesos.
- El contenido incluye un enlace de afiliado a una plataforma de API (88API) con divulgacion de comision; conviene tenerlo en cuenta al evaluar la neutralidad del material.
- No se publican benchmarks de rendimiento ni resultados medidos de tiempo de reloj.
- No se declaran entradas ni salidas del pipeline, ya que no hay grafo ejecutable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-94-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1PNSVZ9E3V/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=hh-OTMv9nFE
- Companion escrito en DEV.to: https://dev.to/ai-ksk/qwen3-vl-as-a-video-reverse-prompt-engine-washed-through-wan-22-3jgi
- Plataforma de API 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
