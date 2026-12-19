# AI-KSK/ksk-video-330-comfyui-workflows

## Resumen

`AI-KSK/ksk-video-330-comfyui-workflows` no es un modelo de IA, sino un repositorio de documentación publicado por AI-KSK que recoge las notas del episodio 330 de su serie sobre flujos de trabajo de vídeo con ComfyUI, titulado "H3 Viggle Remake: Character Swap Without Masks, Original Camera Intact". El repositorio contiene únicamente el README, un fichero `episode.json` con anclas legibles por máquina y fotogramas fijos del episodio; no incluye pesos, grafos ejecutables ni código de inferencia.

El episodio documenta un experimento de sustitución de personaje en vídeo sin máscaras y manteniendo la cámara original, construido sobre modelos abiertos de terceros y nodos personalizados de ComfyUI que el autor no entrena ni redistribuye. Su relevancia es limitada para desarrolladores e investigadores: sirve como registro reproducible de decisiones, fallos y ajustes de un pipeline concreto, pero no como artefacto desplegable.

Al tratarse de un repositorio de notas y no de un modelo, la mayoría de los campos técnicos habituales (arquitectura, parámetros, contexto, cuantización) no son aplicables y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica; repositorio de documentación, no un modelo |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) y chino (zh) en la documentación |
| Licencia | Apache-2.0 (contenidos del repositorio: notas y fotogramas) |
| Formato de pesos | No aplica; el repositorio no incluye pesos |

## Arquitectura y entrenamiento

No hay arquitectura de modelo que describir. El repositorio documenta un pipeline de vídeo generativo montado en ComfyUI con modelos abiertos de terceros y nodos personalizados, en el que el autor aplica sustitución de personaje sin máscaras y conserva el movimiento de cámara original. El autor declara explícitamente que no ha entrenado esos modelos, que no redistribuye sus pesos y que no reclama autoría sobre ellos.

No se publican datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO, porque el repositorio no entrena ningún modelo. La documentación sí registra el stack utilizado, el cableado del pipeline y los puntos donde el flujo dejó de funcionar, lo que constituye el valor diferencial del episodio frente a una demo limpia.

## Capacidades

- Registro escrito de un experimento de sustitución de personaje en vídeo sin máscaras, con la cámara original intacta.
- Documentación de los ajustes, los puntos de fallo y los fotogramas fijos que sobrevivieron al proceso.
- Fichero `episode.json` con anclas legibles por máquina (vídeo, companion en DEV.to y serie).
- Enlaces a un tutorial en vídeo en Bilibili (en chino) y a un artículo complementario en DEV.to.
- No incluye grafo de ComfyUI ejecutable, pesos, checkpoints ni nodos personalizados.
- No ofrece generación de texto, código, razonamiento, tool calling ni capacidades de agente.

## Casos de uso

- Reproducción guiada de un pipeline de ComfyUI: un desarrollador puede seguir el tutorial en vídeo y el artículo complementario para reconstruir el flujo de sustitución de personaje en su propia instancia de ComfyUI, ajustando rutas de modelos y versiones de nodos.
- Diagnóstico de fallos en flujos de vídeo generativo: la sección de problemas conocidos actúa como atajo para identificar por qué un rebuild se comporta distinto al episodio original.
- Referencia de versiones y stack: el repositorio nombra los checkpoints y paquetes de nodos mostrados en pantalla, útil para fijar versiones antes de reproducir un experimento.
- Documentación de experimentos internos: el formato (brief, notas, fotogramas, fallos) sirve como plantilla para registrar pruebas propias de vídeo generativo con modelos abiertos.
- Evaluación de la viabilidad de sustitución de personaje sin máscaras: las notas y fotogramas permiten valorar cualitativamente el resultado antes de invertir tiempo en montar el pipeline.
- Aprendizaje sobre ComfyUI: el recorrido nodo a nodo del tutorial sirve como material formativo para quienes se inician en flujos de vídeo con nodos personalizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio declara explícitamente que no publica mediciones de tiempo de ejecución, ya que el rendimiento depende de GPU, resolución, número de pasos y ajustes de offload, y un número sin esos parámetros sería engañoso.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio no incluye grafo ni pesos, y remite al tutorial en vídeo para ver el stack.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no aplica; no hay artefacto ejecutable. El flujo se reconstruye en una instancia propia de ComfyUI con los nodos personalizados mostrados en el tutorial.
- Latencia y throughput: no disponibles; el autor indica que dependen de GPU, resolución, pasos y offload.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo y no se han identificado alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- No se distribuye ningún grafo de ComfyUI, por lo que la página no se puede ejecutar ni comparar con una configuración local.
- Todo lo mostrado en el tutorial depende del hardware y de las versiones concretas de ComfyUI, checkpoints y nodos personalizados; la deriva de versiones es la explicación por defecto cuando un rebuild se comporta distinto.
- Los modelos y herramientas discutidos son lanzamientos de terceros bajo sus propios términos; el repositorio no redistribuye pesos ni reclama autoría sobre ellos.
- Las direcciones de vídeo, disco y espejos se mantienen de forma dinámica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por otro episodio.
- La licencia Apache-2.0 cubre únicamente los contenidos del repositorio (notas y fotogramas), no los modelos de terceros utilizados en el flujo.
- El repositorio incluye un enlace de afiliado a una plataforma de API (88API) con divulgación de comisión; debe tenerse en cuenta al evaluar su neutralidad.
- No hay resultados de rendimiento ni benchmarks verificables publicados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-330-comfyui-workflows
- Tutorial en vídeo (Bilibili, en chino): https://www.bilibili.com/video/BV1eBW36JEiA/
- Artículo complementario en DEV.to: https://dev.to/ai-ksk/h3-viggle-remake-character-swap-without-masks-original-camera-intact-35bc
- Plataforma de API mencionada (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
