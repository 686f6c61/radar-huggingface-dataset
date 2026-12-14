# AI-KSK/ksk-video-59-comfyui-workflows

## Resumen

Este repositorio no contiene un modelo de IA propiamente dicho, sino la documentación escrita del episodio 59 de la serie AI-KSK, titulado "AllInOne-Wan V10 meets VACE: seven flows, and where quality drops". Se trata de un registro de notas, enlaces y fotogramas estáticos que documentan una prueba de extremo a extremo de un stack abierto de generación de vídeo e imagen sobre ComfyUI, empleando modelos de terceros como AllInOne-Wan V10 y VACE. El autor, AI-KSK, no entrena ni redistribuye pesos: solo publica el relato de qué pila se usó, cómo se cableó el pipeline y en qué puntos dejó de funcionar.

El interés del recurso es metodológico más que técnico: frente a las demos depuradas habituales, aquí se conservan los ajustes reales, los puntos de fallo y los fotogramas supervivientes. No se distribuye ningún grafo de ComfyUI ejecutable; la construcción nodo a nodo se muestra únicamente en el walkthrough en vídeo (Bilibili y YouTube). Por tanto, no hay arquitectura, parámetros ni contexto que evaluar en el sentido habitual de una ficha de modelo.

La relevancia actual es acotada: sirve como companion de lectura para quien siga la serie o quiera reproducir el episodio en su propia instancia de ComfyUI, asumiendo que las versiones de checkpoints y packs de nodos habrán derivado. La licencia Apache-2.0 cubre solo las notas y los fotogramas, no los modelos de terceros discutidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; es documentacion de un episodio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 (contenidos del repositorio: notas y fotogramas) |
| Formato de pesos | no disponible (no se redistribuyen pesos) |

## Arquitectura y entrenamiento

No aplica. El repositorio no contiene un modelo entrenado ni pesos. Según la model card, el episodio trabaja sobre modelos abiertos de terceros y nodos personalizados de ComfyUI (AllInOne-Wan V10 y VACE, según el título), pero AI-KSK declara explícitamente que no los ha entrenado, no redistribuye sus pesos y no reclama autoría sobre ellos. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF/DPO), porque el objeto documentado no es un modelo propio.

La única estructura descrita es la del propio repositorio: un `README.md` como registro del episodio y orden de lectura, y un `episode.json` con anclas legibles por máquina (vídeo, companion en DEV, serie). No se incluye grafo, ni ficheros de pesos, ni nombres de checkpoints embebidos.

## Capacidades

- No es un modelo generativo: no genera texto, código, imágenes ni vídeo por sí mismo.
- Documenta un flujo de trabajo de vídeo/imagen sobre ComfyUI con modelos de terceros (AllInOne-Wan V10 y VACE).
- Registra los ajustes empleados, los puntos de fallo y los fotogramas que sobrevivieron a la prueba.
- Proporciona anclas legibles por máquina (`episode.json`) para enlazar vídeo, companion escrito y serie.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no aplica).
- Idiomas de la documentación: inglés y chino.
- No incluye modo thinking, visión ni audio como capacidades propias.

## Casos de uso

- Seguimiento del episodio: leer el brief y las notas mientras se visiona el walkthrough en Bilibili o YouTube, usando el repositorio como índice de lectura para no perder el hilo nodo a nodo.
- Reproducción en instancia propia de ComfyUI: reconstruir las partes necesarias del grafo mostrado en el vídeo, ajustando rutas de modelos y versiones de nodos, y usando los known issues como atajos para evitar los fallos ya documentados.
- Diagnóstico de deriva de versiones: cuando un rebuild se comporta distinto, consultar las notas para tratar la deriva de versiones como explicación por defecto, tal como indica la model card.
- Documentación de fallos en pipelines de vídeo: emplear el registro de puntos de rotura como referencia para comparar con el propio stack y anticipar dónde puede degradarse la calidad.
- Referencia para evaluación de stacks abiertos de vídeo: usar la estructura del episodio (brief fijo, stack nombrado, fotogramas supervivientes) como plantilla para documentar pruebas propias de forma reproducible.
- Material de lectura para la comunidad hispanohablante o china: el companion en DEV y el walkthrough en Bilibili permiten seguir el episodio en inglés o chino según preferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se publica ningún benchmark de wall-clock con este repositorio, y que el tiempo de ejecución depende de GPU, resolución, número de pasos y ajustes de offload, por lo que un número sin esos parámetros carecería de sentido.

## Requisitos de hardware

- No aplica al repositorio en sí: no hay nada que instalar ni ejecutar; solo contiene documentación y fotogramas.
- Para reproducir el episodio se necesita una instancia de ComfyUI con el build y los nodos personalizados mostrados en el walkthrough.
- VRAM estimada: no disponible (depende de los modelos de terceros usados en el episodio, no especificados en el repositorio).
- GPU recomendadas: no disponible.
- Opciones de despliegue: ComfyUI (según el walkthrough); no se documentan vLLM, llama.cpp, Ollama ni TGI porque no hay modelo que servir.
- Latencia y throughput: no disponibles; la model card remite a la dependencia de hardware, resolución, pasos y offload.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo y no tiene alternativas comparables en términos de parámetros, contexto o rendimiento. Como mucho, podría compararse con otros registros de episodios de la misma serie AI-KSK, pero no se proporcionan datos de esos otros episodios en la información disponible.

## Limitaciones y advertencias

- No se distribuye ningún grafo, por lo que la página no se puede ejecutar ni comparar (diff) contra una configuración local.
- Todo lo mostrado en el walkthrough depende del hardware y de las versiones concretas; la deriva de versiones es la explicación por defecto ante comportamientos distintos.
- Las direcciones de vídeo, drive y mirror se mantienen de forma dinámica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por los de otro episodio.
- La licencia Apache-2.0 cubre solo las notas y los fotogramas de AI-KSK; los modelos y herramientas discutidos son releases de terceros bajo sus propios términos.
- El repositorio incluye un enlace de afiliado a la plataforma 88API con divulgación de comisión; conviene tenerlo en cuenta al evaluar el contenido.
- No hay información sobre sesgos, alucinación o restricciones de idioma del modelo porque no hay modelo propio; esas advertencias corresponderían a los modelos de terceros usados en el episodio, cuyos términos no se detallan aquí.
- Para producción, el repositorio no ofrece garantías de reproducibilidad: es un registro, no un artefacto desplegable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-59-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1UUYTZKECF/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=X5AaTIbYb-8
- Companion escrito en DEV.to: https://dev.to/ai-ksk/allinone-wan-v10-meets-vace-seven-flows-and-where-quality-drops-33a1
- Plataforma 88API (enlace de afiliado, divulgado): https://88api.ai/sign-up?aff=usx3
