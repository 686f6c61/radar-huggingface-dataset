# AI-KSK/ksk-video-146-comfyui-workflows

## Resumen

AI-KSK/ksk-video-146-comfyui-workflows no es un modelo de inteligencia artificial, sino un repositorio de documentación que recoge las notas, enlaces y fotogramas fijos del episodio 146 de la serie AI-KSK, titulado "Wan 2.2 Stand-In: face consistency, video face swap, and a global-reference edit chain". El repositorio documenta un flujo de trabajo de generación y edición de vídeo construido sobre ComfyUI y modelos abiertos de terceros (Wan 2.2 y nodos personalizados), pero no distribuye ni los pesos ni el grafo ejecutable.

El autor (AI-KSK) declara explícitamente que no ha entrenado ninguno de los modelos implicados, que no redistribuye sus pesos y que no reclama autoría sobre ellos. Lo único que aporta el repositorio es el registro del proceso: qué stack se usó, cómo se cableó el pipeline y dónde dejó de funcionar. El contenido se publica bajo licencia Apache-2.0 y está etiquetado en inglés y chino.

Es relevante ahora porque documenta un caso real de uso de Wan 2.2 para consistencia facial y face swap en vídeo, con los puntos de fallo incluidos en lugar de una demo idealizada, lo que resulta útil para quienes intentan reproducir pipelines similares en ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de documentación, no es un modelo entrenado |
| Parametros totales | No disponible (no redistribuye pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés y chino (etiquetas `en`, `zh`) |
| Licencia | Apache-2.0 (solo notas y fotogramas del repositorio) |
| Formato de pesos | No aplica: no contiene pesos; solo `README.md` y `episode.json` |

## Arquitectura y entrenamiento

No hay arquitectura de modelo que describir. El repositorio contiene únicamente dos activos: `README.md` (registro del episodio y orden de lectura) y `episode.json` (anclas legibles por máquina con la referencia al vídeo, al companion en DEV.to y a la serie). El autor indica que no se ha entrenado ningún modelo para este episodio y que el stack, los checkpoints y los node packs utilizados son los que aparecen en pantalla en el walkthrough.

El pipeline documentado se apoya en ComfyUI y en modelos abiertos de terceros, en concreto Wan 2.2 para la parte de vídeo, junto con nodos personalizados. El repositorio no incluye el grafo ejecutable ni los nombres de fichero de los pesos, y advierte de que la deriva de versiones es la explicación por defecto cuando una reconstrucción se comporta de forma distinta.

## Capacidades

- No aplica como modelo: el repositorio no ejecuta inferencia ni ofrece capacidades propias de generación.
- Documenta un flujo de trabajo de vídeo con Wan 2.2 centrado en consistencia facial entre tomas.
- Documenta un flujo de face swap en vídeo.
- Documenta una cadena de edición con referencia global (global-reference edit chain).
- Registra los puntos de fallo del pipeline y los ajustes utilizados.
- Publica fotogramas fijos del resultado del episodio.
- Enlaza a un walkthrough en vídeo (Bilibili y YouTube) y a un companion escrito en DEV.to.
- No incluye tool calling, agentes, visión, audio ni modo de razonamiento, porque no es un modelo.

## Casos de uso

- Reproducción de un pipeline de vídeo en ComfyUI: un desarrollador puede seguir el walkthrough y reconstruir en su propia instancia de ComfyUI las partes que necesite, ajustando rutas de modelos y versiones de nodos, usando el repositorio como guía escrita del orden de pasos.
- Depuración de problemas de consistencia facial en vídeo: las notas de "known issues" sirven como atajos para identificar por qué una reconstrucción local se comporta de forma distinta, especialmente ante deriva de versiones de checkpoints o node packs.
- Evaluación previa de Wan 2.2 para face swap: el episodio documenta un caso real con sus límites, lo que permite valorar si el stack encaja en un proyecto antes de invertir tiempo en montarlo.
- Referencia para cadenas de edición con referencia global: el registro de cómo se cableó la cadena de edición con referencia global puede servir de punto de partida para diseñar flujos similares en edición de vídeo.
- Formación y documentación interna: el repositorio sirve como material de lectura para equipos que quieran entender qué implica montar un pipeline de vídeo con modelos abiertos en ComfyUI, incluyendo los fallos típicos.
- Seguimiento de la serie AI-KSK: el `episode.json` expone anclas legibles por máquina (vídeo, companion, serie) que permiten indexar o enlazar el episodio desde otras herramientas o catálogos.
- Comparación de enfoques de consistencia facial: al conservar el brief original y los fotogramas que sobrevivieron, permite contrastar el resultado real frente a demos más pulidas de otros flujos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio indica expresamente que no publica ningún benchmark de wall-clock y que el tiempo de ejecución depende de GPU, resolución, número de pasos y ajustes de offload, de modo que un número sin esos parámetros carecería de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo de terceros (Wan 2.2) y de la resolución, los pasos y el offload configurados.
- GPU recomendadas: no disponible; el repositorio no especifica hardware concreto.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI con los node packs mostrados en el walkthrough; no se distribuye grafo ejecutable.
- Latencia y throughput estimados: no disponible; el autor descarta publicar cifras sin parámetros de ejecución.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo y no publica comparativas frente a alternativas. Como referencia contextual, el stack documentado se apoya en Wan 2.2 (modelo de vídeo de terceros) y en ComfyUI como entorno de ejecución, pero no se aportan datos comparativos de rendimiento, parámetros ni contexto frente a otros modelos.

## Limitaciones y advertencias

- No es un modelo: no se puede ejecutar ni diferenciar contra una instalación local, porque no se distribuye grafo.
- No redistribuye pesos: los modelos y herramientas discutidos son releases de terceros bajo sus propios términos y el autor no reclama autoría sobre ellos.
- Todo lo mostrado en el walkthrough depende del hardware y de las versiones concretas; la deriva de versiones es la causa por defecto de comportamientos distintos al reconstruir.
- Las direcciones de vídeo, drive y espejo se mantienen de forma dinámica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por otro episodio.
- La licencia Apache-2.0 cubre únicamente las notas y los fotogramas del repositorio, no los modelos de terceros implicados.
- El repositorio incluye un enlace de afiliado a una plataforma de API (88API) con divulgación de comisión; conviene tenerlo en cuenta al evaluar su neutralidad.
- No hay información sobre sesgos, alucinación ni limitaciones de idioma del modelo subyacente, porque el repositorio no los documenta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-146-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1UIVIBME4G/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=8EezhXCxP8g
- Companion escrito en DEV.to: https://dev.to/ai-ksk/wan-22-stand-in-face-consistency-video-face-swap-and-a-global-reference-edit-chain-294p
- Plataforma de API opcional (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
