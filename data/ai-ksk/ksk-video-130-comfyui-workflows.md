# AI-KSK/ksk-video-130-comfyui-workflows

## Resumen

Este repositorio de Hugging Face, identificado como AI-KSK/ksk-video-130-comfyui-workflows, no contiene un modelo de inteligencia artificial entrenado, sino la documentacion escrita del episodio 130 de la serie AI-KSK, titulado "SVI 2.0 for Wan 2.2: long video that does not decay". El autor, AI-KSK, publica aqui las notas del episodio, enlaces y fotogramas de muestra, sin redistribuir pesos ni grafos ejecutables de ComfyUI.

El proposito del repositorio es servir como registro reproducible de un flujo de trabajo de generacion de video con modelos abiertos de terceros (Wan 2.2 y nodos personalizados de ComfyUI), documentando la configuracion empleada, los puntos de fallo y los resultados obtenidos. Es relevante como material de referencia para desarrolladores que quieran reconstruir el pipeline por su cuenta, aunque no ofrece un modelo descargable ni una implementacion ejecutable.

Al no tratarse de un modelo, las secciones tecnicas habituales de esta ficha (arquitectura, parametros, benchmarks, requisitos de hardware) no son aplicables y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de documentacion, no es un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (idiomas de la documentacion) |
| Licencia | Apache-2.0 (contenidos del repositorio: notas y fotogramas) |
| Formato de pesos | no disponible (no se redistribuyen pesos) |

## Arquitectura y entrenamiento

No aplica. El repositorio no contiene un modelo entrenado ni pesos. Segun la model card, el episodio trabaja sobre modelos abiertos de terceros y nodos personalizados de ComfyUI que AI-KSK no entreno ni redistribuye, y sobre los que no reclama autoria.

El contenido del repositorio se limita a documentacion (README.md y episode.json) y fotogramas de muestra. No se incluye ningun grafo de ComfyUI ejecutable; la construccion del pipeline se muestra en el walkthrough en video enlazado en la model card.

## Capacidades

- No es un modelo de IA, por lo que no tiene capacidades de generacion, razonamiento, codigo ni vision propias.
- Documenta un flujo de trabajo de generacion de video basado en Wan 2.2 y SVI 2.0 sobre ComfyUI.
- Registra la configuracion empleada, los puntos de fallo y los fotogramas resultantes del episodio.
- Incluye anclas legibles por maquina en episode.json (video, companion en DEV, serie).
- No distribuye grafo ejecutable ni pesos; el lector debe reconstruir el pipeline en su propia instancia de ComfyUI.
- Contenido disponible en ingles y chino.

## Casos de uso

- Referencia para reconstruir un pipeline de generacion de video largo con Wan 2.2 en ComfyUI: el lector puede seguir el walkthrough y ajustar rutas de modelos y versiones de nodos en su propia instalacion.
- Aprendizaje sobre puntos de fallo en flujos de video con modelos abiertos: el repositorio documenta explicitamente donde dejo de funcionar el pipeline, lo que ahorra tiempo de depuracion.
- Comparacion de configuraciones entre episodios de la serie AI-KSK: episode.json y el README permiten enlazar con otros episodios y contrastar ajustes.
- Material didactico para talleres o formacion en ComfyUI: las notas y fotogramas sirven como guion de una sesion practica sobre video generativo.
- Base para articulos tecnicos o comparativas de stacks de video abierto: el registro documenta que checkpoints y node packs se usaron en pantalla.
- Punto de partida para experimentos propios de video largo sin degradacion: el lector puede replicar el brief del episodio y contrastar sus resultados con los fotogramas publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se publica ningun benchmark de tiempo de reloj, ya que el rendimiento depende de GPU, resolucion, numero de pasos y ajustes de offload.

## Requisitos de hardware

- No aplica a un modelo, ya que el repositorio no contiene pesos ni grafo ejecutable.
- Para seguir el walkthrough se necesita una instalacion de ComfyUI con los nodos personalizados y checkpoints mostrados en el video.
- La model card advierte de que lo mostrado en el walkthrough depende del hardware y de las versiones de software.
- VRAM, GPU recomendadas, opciones de despliegue y latencia estimada: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo, por lo que no hay comparativa de parametros, contexto, rendimiento ni licencia frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- No se distribuye ningun grafo ejecutable, por lo que la pagina no se puede ejecutar ni comparar con una instalacion local.
- Lo mostrado en el walkthrough depende del hardware y de las versiones de software; la deriva de versiones es la explicacion por defecto si una reconstruccion se comporta de forma distinta.
- Las direcciones de video, disco y espejos se mantienen de forma dinamica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse.
- El repositorio no redistribuye pesos de terceros ni reclama autoria sobre los modelos y herramientas tratados.
- La licencia Apache-2.0 cubre unicamente los contenidos del repositorio (notas y fotogramas); los modelos y herramientas discutidos se rigen por sus propios terminos.
- La model card incluye un enlace de afiliado a una plataforma de API (88API) con divulgacion de comision; no forma parte del contenido tecnico del episodio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-130-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1Z2MBB8E1W/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=pHgd44fya0A
- Companion escrito en DEV.to: https://dev.to/ai-ksk/svi-20-for-wan-22-long-video-that-does-not-decay-36bk
- Plataforma de API 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
