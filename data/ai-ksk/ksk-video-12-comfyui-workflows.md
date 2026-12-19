# AI-KSK/ksk-video-12-comfyui-workflows

## Resumen

Este repositorio de Hugging Face, `AI-KSK/ksk-video-12-comfyui-workflows`, no contiene un modelo de inteligencia artificial entrenado, sino la documentacion escrita del episodio 12 de la serie AI-KSK, dedicado a flujos de trabajo de generacion de video con ComfyUI. El episodio aborda la combinacion de FusioniX Phantom con VACE para generacion de video condicionada por primer y ultimo fotograma, junto con el uso de NAG (negative prompts) para el control de la generacion negativa.

El repositorio actua como cuaderno de notas del episodio: recoge el brief original, el stack de terceros utilizado, los puntos de fallo encontrados y los fotogramas fijos que sobrevivieron al proceso. No se redistribuye ningun grafo de ComfyUI ni pesos de modelos; el autor declara explicitamente que no ha entrenado los modelos subyacentes ni reclama autoria sobre ellos. La licencia Apache-2.0 se aplica unicamente a los contenidos del repositorio (notas e imagenes fijas).

Su relevancia es documental: sirve como referencia reproducible para desarrolladores que quieran reconstruir el pipeline mostrado en el walkthrough, con la advertencia de que las versiones de nodos y checkpoints pueden haber cambiado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo; documenta un pipeline de ComfyUI sobre modelos de terceros) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 (solo para notas e imagenes del repositorio; los modelos de terceros tienen sus propias licencias) |
| Formato de pesos | no disponible (no se distribuyen pesos; el repositorio contiene `README.md` y `episode.json`) |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: este repositorio no contiene un modelo entrenado ni pesos. Documenta un flujo de trabajo de generacion de video construido sobre ComfyUI y nodos personalizados de terceros, en el que se combinan FusioniX Phantom con VACE para condicionar la generacion por primer y ultimo fotograma, y se emplean NAG (negative prompts) para el control de la generacion negativa.

El autor no aporta datos de entrenamiento, dataset, tokens ni tecnicas de alineacion, porque no entrena ningun modelo. Lo que aporta es el registro del episodio: el brief ejecutado, el stack empleado, el cableado del pipeline y los puntos donde dejo de funcionar. No se incluye ningun grafo ejecutable; el montaje nodo a nodo se muestra en el walkthrough en video.

## Capacidades

- Documentacion del brief ejecutado en el episodio 12 de la serie AI-KSK.
- Registro del stack de terceros utilizado (FusioniX Phantom, VACE, NAG, ComfyUI y nodos personalizados).
- Publicacion de notas, enlaces y fotogramas fijos que pueden redistribuirse.
- Identificacion de puntos de fallo y problemas conocidos del pipeline.
- Anclas legibles por maquina en `episode.json` (video, companion en DEV.to, serie).
- Soporte linguistico de la documentacion en ingles y chino.
- No incluye grafo ejecutable, pesos, ni entradas o salidas declaradas.

## Casos de uso

- Reconstruccion del pipeline en una instancia propia de ComfyUI: el lector puede seguir el walkthrough y rehacer el montaje nodo a nodo, ajustando rutas de modelos y versiones de nodos, gracias a que el episodio documenta el cableado y los puntos de fallo.
- Estudio de generacion de video condicionada por primer y ultimo fotograma: el registro muestra como se combinan FusioniX Phantom y VACE para interpolar entre dos imagenes fijas, util para quien quiera evaluar esa tecnica antes de invertir tiempo en montarla.
- Analisis de NAG (negative prompts) en video: el episodio documenta el uso de prompts negativos para controlar la generacion, lo que sirve como referencia practica para ajustar ese parametro.
- Diagnostico de problemas de reproducibilidad: los "known issues" del repositorio (deriva de versiones, dependencia de hardware, enlaces dinamicos) sirven como lista de comprobacion cuando un rebuild se comporta distinto.
- Material de formacion o documentacion interna: el repositorio puede citarse como ejemplo de registro honesto de un experimento, con brief, fallos y fotogramas, en lugar de una demo limpia.
- Punto de partida para integraciones propias: quien quiera incorporar VACE o NAG a su propio pipeline de ComfyUI puede usar las notas y el companion en DEV.to como guia de referencia, asumiendo que debera reconstruir el grafo.
- Seguimiento de la serie AI-KSK: el archivo `episode.json` facilita enlazar el episodio con su video y su companion escrito para quien siga la serie.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio declara explicitamente que no publica ningun benchmark de tiempo de reloj, porque el rendimiento depende de GPU, resolucion, numero de pasos y ajustes de offload, y una cifra sin esos parametros careceria de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo de terceros y de la configuracion del grafo, que no se distribuye).
- GPU recomendadas: no disponible; el autor indica que todo lo mostrado en el walkthrough depende del hardware y de las versiones.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI con los nodos personalizados mostrados en el walkthrough; no hay grafo ejecutable en el repositorio.
- Latencia y throughput: no disponibles; el autor rechaza publicar cifras sin parametros de GPU, resolucion, pasos y offload.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo, sino un registro documental de un episodio sobre un pipeline de ComfyUI, por lo que no hay modelos comparables en la misma categoria.

## Limitaciones y advertencias

- No se distribuye ningun grafo de ComfyUI, por lo que la pagina no se puede ejecutar ni comparar con una configuracion local.
- Todo lo mostrado en el walkthrough depende del hardware y de las versiones de nodos y checkpoints; la deriva de versiones es la explicacion por defecto cuando un rebuild se comporta distinto.
- Las direcciones de video, drive y espejos se mantienen de forma dinamica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por los de otro episodio.
- La licencia Apache-2.0 cubre solo las notas y los fotogramas fijos del repositorio; los modelos y herramientas de terceros se rigen por sus propios terminos y el autor no redistribuye pesos ni reclama autoria sobre ellos.
- El repositorio incluye un enlace de afiliado a una plataforma de API (88API) con divulgacion de comision; debe considerarse contenido promocional.
- No hay datos de sesgos, alucinacion ni limitaciones de contexto porque no hay modelo; esas advertencias aplicarian a los modelos de terceros que se usen en el pipeline.
- No se publican benchmarks ni cifras de rendimiento; cualquier expectativa de latencia o throughput debe medirse en el entorno propio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-12-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV12xMizSEdG/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=1WCFn4XHE8o
- Companion escrito en DEV.to: https://dev.to/ai-ksk/fusionix-phantom-plus-vace-first-last-frame-and-nag-negative-prompts-50di
- Plataforma de API 88API (enlace de afiliado, con divulgacion de comision): https://88api.ai/sign-up?aff=usx3
