# AI-KSK/ksk-video-112-comfyui-workflows

## Resumen

El repositorio `AI-KSK/ksk-video-112-comfyui-workflows` no contiene un modelo de inteligencia artificial, sino la documentacion escrita del episodio 112 de la serie AI-KSK, titulado "MagicWan 2.0: photoreal skin on Wan 2.2, and a tiled 4K upscale". El autor, AI-KSK, publica aqui las notas del episodio, los enlaces al walkthrough en video y las capturas que sobrevivieron al proceso, sin redistribuir pesos ni grafos ejecutables de ComfyUI.

El episodio en si trabaja sobre modelos abiertos de terceros (Wan 2.2 y nodos personalizados de ComfyUI) que AI-KSK no entrena ni redistribuye. El valor del repositorio es documental: registra el stack utilizado, como se cableo el pipeline y donde fallo, en lugar de presentar una demo limpia. Es relevante para desarrolladores que quieran reproducir el flujo de trabajo de video generativo con piel fotorrealista y upscale 4K por tiles, aunque deberan reconstruir el grafo a partir del video.

No hay parametros, contexto, arquitectura ni benchmarks asociados a este repositorio porque no es un modelo entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; repositorio de notas de episodio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (idiomas de la documentacion) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (no se redistribuyen pesos) |

## Arquitectura y entrenamiento

No aplica: este repositorio no contiene un modelo entrenado. Segun la model card, el episodio trabaja sobre modelos abiertos de terceros y nodos personalizados de ComfyUI; AI-KSK declara explicitamente que no los entrena, no redistribuye sus pesos y no reclama autoria sobre ellos. Lo que el repositorio anade es el registro del stack empleado, el cableado del pipeline y los puntos donde dejo de funcionar.

No se proporciona informacion sobre datos de entrenamiento, numero de tokens, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas del modelo subyacente, porque el repositorio no documenta el entrenamiento de Wan 2.2 ni de MagicWan 2.0, solo su uso en un flujo concreto.

## Capacidades

- Documentacion del brief ejecutado en el episodio 112 y del stack nombrado en el titulo (MagicWan 2.0 sobre Wan 2.2, con upscale 4K por tiles).
- Registro de los puntos de fallo encontrados durante la ejecucion, sin reescribir el resultado como una historia de exito.
- Publicacion de notas, enlaces y capturas que pueden redistribuirse; el grafo de ComfyUI queda reservado al walkthrough en video.
- Metadatos legibles por maquina en `episode.json` con anclas del video, el companion en DEV y la serie.
- No incluye generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues propias: no es un modelo.

## Casos de uso

- Reproduccion del pipeline de video generativo: un desarrollador puede seguir el walkthrough en video y reconstruir en su propia instancia de ComfyUI el flujo de MagicWan 2.0 sobre Wan 2.2, usando las notas como guia de lectura y los puntos de fallo como atajos.
- Estudio de fotorrealismo en piel: el episodio documenta el ajuste de MagicWan 2.0 para obtener piel fotorrealista sobre Wan 2.2, util como referencia para quien calibre prompts y parametros similares.
- Implementacion de upscale 4K por tiles: las notas describen el esquema de tiles empleado, que sirve de punto de partida para quien necesite escalar video sin exceder la VRAM de una GPU concreta.
- Diagnostico de deriva de versiones: la model card advierte de que la deriva de versiones es la explicacion por defecto cuando una reconstruccion se comporta distinto, lo que convierte el repositorio en una referencia para depurar diferencias entre entornos.
- Formacion y documentacion interna: equipos que evaluan stacks de video generativo pueden usar el episodio como caso practico con fallos reales documentados, en lugar de una demo idealizada.
- Referencia de licencias y procedencia: el repositorio separa explicitamente la licencia Apache-2.0 de sus contenidos (notas y capturas) de los terminos de los modelos de terceros, lo que ayuda a equipos legal y de compliance a entender que se puede redistribuir y que no.
- Punto de entrada a la serie AI-KSK: `episode.json` expone anclas del video y del companion en DEV, util para indexar o enlazar episodios desde un blog o un catalogo interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que no se publica ningun benchmark de tiempo de reloj porque el rendimiento depende de GPU, resolucion, numero de pasos y ajustes de offload, y un numero sin esos parametros carece de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende de la GPU, la resolucion, el numero de pasos y los ajustes de offload, segun la model card.
- GPU recomendadas: no disponible. El episodio menciona un upscale 4K por tiles, lo que sugiere que el flujo se diseno para no requerir VRAM proporcional a la resolucion final, pero no se especifican modelos de GPU.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: ComfyUI con los nodos personalizados mostrados en el walkthrough. No hay grafo ejecutable en el repositorio, por lo que no se puede desplegar directamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo, sino un registro documental de un episodio, por lo que no hay una categoria de modelos comparables en la que encajarlo. Como referencia del stack subyacente, el episodio trabaja sobre Wan 2.2 (modelo de video de terceros) y MagicWan 2.0, pero la informacion proporcionada no incluye especificaciones de esos modelos para comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No se distribuye ningun grafo de ComfyUI, por lo que la pagina no se puede ejecutar ni comparar con un entorno local mediante diff.
- Todo lo mostrado en el walkthrough depende del hardware y de las versiones concretas; la deriva de versiones es la explicacion por defecto ante comportamientos distintos.
- Las direcciones de video, drives y mirrors se mantienen de forma dinamica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por los de otro episodio.
- La licencia Apache-2.0 cubre solo los contenidos del repositorio (notas y capturas). Los modelos y herramientas discutidos son lanzamientos de terceros bajo sus propios terminos, y el repositorio no redistribuye pesos ni reclama autoria sobre ellos.
- No hay datos de sesgos, alucinacion, limitaciones de contexto o idioma propias, porque no es un modelo.
- El repositorio incluye un enlace de afiliado a la plataforma 88API con divulgacion de comision; conviene tenerlo en cuenta al evaluar su neutralidad.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-112-comfyui-workflows
- Walkthrough en YouTube: https://www.youtube.com/watch?v=yKEaJa6aLZM
- Companion escrito en DEV.to: https://dev.to/ai-ksk/magicwan-20-photoreal-skin-on-wan-22-and-a-tiled-4k-upscale-331d
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
