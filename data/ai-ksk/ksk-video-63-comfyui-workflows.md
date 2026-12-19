# AI-KSK/ksk-video-63-comfyui-workflows

## Resumen

AI-KSK/ksk-video-63-comfyui-workflows no es un modelo de inteligencia artificial, sino un repositorio de documentación asociado al episodio 63 de la serie AI-KSK, titulado "Wan 2.2 Fun-VACE goes official, and seven Wan 2.1 applications get ported". El repositorio recoge las notas escritas, los enlaces y los fotogramas supervivientes de un flujo de trabajo de vídeo e imagen generativa construido sobre ComfyUI y modelos de terceros (Wan 2.1 y Wan 2.2 Fun-VACE), sin redistribuir pesos ni grafos ejecutables.

El problema que aborda es la trazabilidad de experimentos: documenta qué stack se usó, cómo se cableó el pipeline y en qué puntos falló, en lugar de presentar una demo limpia. Es relevante para desarrolladores e investigadores que siguen el ecosistema de generación de vídeo open source y necesitan reproducir configuraciones concretas de ComfyUI, aunque el propio autor advierte de que el repositorio no contiene ningún grafo ejecutable.

No hay arquitectura, tamaño ni contexto de modelo que reportar: el autor declara explícitamente que no ha entrenado los modelos, no redistribuye sus pesos y no reclama autoría sobre ellos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de documentación, no es un modelo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 (contenido del repositorio: notas y fotogramas) |
| Formato de pesos | No disponible (no se redistribuyen pesos) |

## Arquitectura y entrenamiento

No existe arquitectura de modelo ni proceso de entrenamiento asociado a este repositorio. El contenido se limita a documentación del episodio: un `README.md` con el registro narrativo y un `episode.json` con anclas legibles por máquina (vídeo, compañero en DEV.to y serie). El autor indica que el stack, los checkpoints y los paquetes de nodos son los que aparecen en pantalla en el walkthrough, y que no se incrusta ningún nombre de fichero de pesos porque no se empaqueta ningún grafo.

La única "innovación" documentada es metodológica: el repositorio conserva el encuadre original del episodio, incluyendo los puntos de fallo, en lugar de reescribirlo como un caso de éxito. El propio autor señala que la deriva de versiones es la explicación por defecto cuando una reconstrucción se comporta de forma distinta.

## Capacidades

- Registro escrito del episodio 63 de AI-KSK, con el brief ejecutado y el stack nombrado en el título (Wan 2.2 Fun-VACE oficial y siete aplicaciones de Wan 2.1 portadas).
- Documentación de los puntos de fallo del pipeline, no solo del resultado final.
- Publicación de notas, enlaces y fotogramas redistribuibles; el grafo queda reservado al walkthrough en vídeo.
- Anclas legibles por máquina en `episode.json` para enlazar vídeo, artículo companion y serie.
- No incluye generación de texto, razonamiento, código, tool calling, agentes ni capacidades multimodales propias: esas capacidades pertenecen a los modelos de terceros discutidos (Wan 2.1 y Wan 2.2), no a este repositorio.
- No hay modo thinking, visión ni audio implementados en el repositorio.

## Casos de uso

- Reproducción de un pipeline de vídeo generativo en ComfyUI: el lector sigue el walkthrough nodo a nodo y reconstruye en su propia instancia las partes que necesite, ajustando rutas de modelos y versiones de nodos. Es adecuado porque el repositorio documenta exactamente qué stack se cableó y dónde falló.
- Depuración de deriva de versiones: cuando una reconstrucción se comporta distinto, las notas del episodio sirven como referencia de las versiones y checkpoints mostrados en pantalla, que el autor identifica como causa por defecto de las discrepancias.
- Estudio comparativo de Wan 2.1 frente a Wan 2.2 Fun-VACE: el episodio cubre el paso a oficial de Fun-VACE y el port de siete aplicaciones de Wan 2.1, lo que permite al investigador contrastar ambos stacks con un mismo brief.
- Documentación de fallos en pipelines de IA generativa: el repositorio conserva los puntos de ruptura en lugar de ocultarlos, útil para equipos que quieren anticipar problemas antes de invertir en un montaje propio.
- Referencia para creadores de contenido técnico: el formato README + `episode.json` + walkthrough en Bilibili y YouTube sirve como plantilla para publicar episodios reproducibles sin redistribuir grafos ni pesos de terceros.
- Onboarding en el ecosistema ComfyUI: un desarrollador nuevo puede leer el brief, ver el walkthrough y usar las notas como guía de lectura ordenada antes de montar su propio entorno.
- Cumplimiento de licencias en publicaciones técnicas: el repositorio separa explícitamente el contenido propio (notas y fotogramas, Apache-2.0) de los modelos y herramientas de terceros, lo que sirve de ejemplo de cómo publicar material derivado sin redistribuir pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que no publica ningún benchmark de wall-clock porque el tiempo de ejecución depende de GPU, resolución, número de pasos y ajustes de offload, y que un número sin esos parámetros carecería de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio no contiene grafo ejecutable ni pesos, por lo que no hay requisitos de inferencia propios.
- GPU recomendadas: no disponible. El autor remite al walkthrough, donde se muestra el hardware utilizado, sin especificarlo en el repositorio.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no aplica al repositorio en sí. Para seguir el episodio se usa una build de ComfyUI con los nodos personalizados mostrados en el walkthrough.
- Latencia y throughput estimados: no disponibles. El autor declara que cualquier cifra sin GPU, resolución, pasos y offload sería engañosa.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo, sino documentación de un episodio, por lo que no existe una categoría de "modelos comparables" en el mismo sentido. Como referencia del ecosistema que documenta, el episodio trata sobre Wan 2.1 y Wan 2.2 Fun-VACE, ambos modelos de generación de vídeo de terceros cuyas especificaciones no se detallan en la información proporcionada.

## Limitaciones y advertencias

- No se distribuye ningún grafo, por lo que la página no se puede ejecutar ni comparar (diff) contra una configuración local.
- Todo lo mostrado en el walkthrough depende del hardware y de las versiones de nodos y checkpoints; la deriva de versiones es la explicación por defecto ante comportamientos distintos.
- Las direcciones de vídeo, drive y espejos se mantienen de forma dinámica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por los de otro episodio.
- El repositorio no redistribuye pesos de terceros ni reclama autoría sobre los modelos discutidos; los modelos y herramientas son releases de terceros bajo sus propios términos.
- La licencia Apache-2.0 cubre únicamente las notas y los fotogramas del repositorio, no los modelos de terceros referenciados.
- El repositorio incluye un enlace de afiliado a la plataforma 88API con divulgación de comisión; conviene tenerlo en cuenta al evaluar el contenido.
- No hay resultados de rendimiento medidos ni benchmarks publicados, por lo que no se puede evaluar el pipeline a partir de este repositorio.
- El contenido está en inglés y chino; no hay versión en castellano.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-63-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV19HpJzJEHQ/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=2DXkGk3Nqmc
- Artículo companion en DEV.to: https://dev.to/ai-ksk/wan-22-fun-vace-goes-official-and-seven-wan-21-applications-get-ported-n20
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
