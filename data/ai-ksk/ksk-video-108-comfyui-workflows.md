# AI-KSK/ksk-video-108-comfyui-workflows

## Resumen

Este repositorio de Hugging Face, `AI-KSK/ksk-video-108-comfyui-workflows`, no contiene un modelo de inteligencia artificial entrenado, sino la documentación escrita del episodio 108 de la serie AI-KSK, titulado "Painter I2V: a numeric dial for motion amplitude via latent differential". Se trata de un registro de notas, enlaces y fotogramas fijos que documenta el uso de un stack abierto de vídeo e imagen (ComfyUI y modelos de terceros) para probar un brief concreto de generación de vídeo imagen-a-vídeo (I2V).

El autor, AI-KSK, no entrena ni redistribuye los pesos de los modelos utilizados, y no reclama autoría sobre ellos. Lo que aporta el repositorio es la trazabilidad del experimento: qué stack se usó, cómo se cableó el pipeline y dónde falló. No se distribuye ningún grafo de ComfyUI ejecutable; el build ejecutable se muestra únicamente en el walkthrough en vídeo.

Aunque el repositorio aparece etiquetado con términos propios de fichas de modelos (licencia Apache-2.0, idiomas inglés y chino, pipeline no disponible), no contiene pesos, arquitectura ni parámetros de un modelo. Esta ficha documenta el contenido real del repositorio con las salvedades correspondientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: el repositorio no contiene un modelo entrenado, solo documentación de un episodio |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) y chino (zh), según los metadatos del repositorio |
| Licencia | Apache-2.0 para el contenido del repositorio (notas y fotogramas); los modelos de terceros discutidos se rigen por sus propias licencias |
| Formato de pesos | No aplica: no se distribuyen pesos (no hay safetensors, GGUF ni similares) |

## Arquitectura y entrenamiento

No existe arquitectura ni proceso de entrenamiento asociado a este repositorio, ya que no es un modelo. El contenido documenta un flujo de trabajo construido sobre modelos abiertos de terceros y nodos personalizados de ComfyUI, orientado a la generación de vídeo imagen-a-vídeo (I2V) con un control numérico de la amplitud de movimiento mediante diferencial latente.

El repositorio incluye únicamente dos activos: un `README.md` con el registro del episodio y un `episode.json` con anclas legibles por máquina (vídeo, compañero en DEV.to y serie). No se incluyen grafos de ComfyUI, checkpoints ni nombres de ficheros de pesos. El autor advierte explícitamente de que la deriva de versiones es la explicación por defecto cuando una reconstrucción se comporta de forma distinta.

## Capacidades

- No aplica como modelo de IA: el repositorio no ofrece inferencia, generación de texto, código, visión ni ninguna capacidad de modelo.
- Documenta un flujo de generación de vídeo imagen-a-vídeo (I2V) con control numérico de la amplitud de movimiento mediante diferencial latente.
- Registra el brief ejecutado, el stack empleado y los puntos de fallo del experimento.
- Proporciona enlaces a walkthroughs en vídeo (Bilibili en chino y YouTube) y a un artículo complementario en DEV.to.
- Publica fotogramas fijos redistribuibles, pero no el vídeo de salida ni el grafo ejecutable.

## Casos de uso

- Reproducción de experimentos de I2V en ComfyUI: un desarrollador puede leer el registro del episodio para conocer qué stack, checkpoints y nodos se usaron antes de reconstruir el pipeline en su propia instancia de ComfyUI, ajustando rutas de modelos y versiones de nodos.
- Aprendizaje sobre control de movimiento en vídeo generativo: el episodio ilustra cómo usar un diferencial latente como "dial" numérico para modular la amplitud de movimiento en generación imagen-a-vídeo, lo que resulta útil para quien investiga técnicas de control en modelos de vídeo abiertos.
- Diagnóstico de fallos en pipelines de ComfyUI: la sección de "known issues" documenta puntos de rotura reales del experimento, sirviendo como atajo para depurar problemas similares en entornos propios.
- Referencia para documentación técnica de experimentos: el formato (brief, stack, puntos de fallo, fotogramas supervivientes) sirve como plantilla para registrar experimentos reproducibles con modelos de terceros sin redistribuir pesos.
- Seguimiento de la serie AI-KSK: investigadores y desarrolladores interesados en la serie pueden localizar el episodio 108, sus anclas en `episode.json` y los enlaces a los walkthroughs para seguir el hilo de episodios anteriores y posteriores.
- Evaluación de licencias y procedencia en experimentos con modelos abiertos: el repositorio separa explícitamente la licencia del contenido propio (Apache-2.0) de las licencias de los modelos y herramientas de terceros, lo que sirve como ejemplo de gestión de procedencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El propio autor indica que no publica ningún benchmark de tiempo de reloj con el repositorio, ya que el rendimiento depende de la GPU, la resolución, el número de pasos y la configuración de offload, y un número sin esos parámetros carecería de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al no haber modelo ni grafo, no hay requisitos de memoria definidos.
- GPU recomendadas: no disponible. El autor señala que todo lo mostrado en el walkthrough depende del hardware y de las versiones.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no aplica; el repositorio no es ejecutable. Para seguir el episodio hay que usar una instancia propia de ComfyUI con los nodos personalizados mostrados en el walkthrough.
- Latencia y throughput estimados: no disponible; el autor declina publicar cifras sin parámetros de configuración.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo de IA, por lo que no existe una categoría de modelos comparables. Podría compararse con otros registros de episodios de la serie AI-KSK o con repositorios de documentación de flujos de ComfyUI, pero no se dispone de datos de esos repositorios en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no distribuye ningún grafo de ComfyUI, por lo que no puede ejecutarse ni compararse por diferencias con una configuración local.
- Todo lo mostrado en el walkthrough depende del hardware y de las versiones de modelos y nodos; la deriva de versiones es la explicación por defecto ante comportamientos distintos.
- Las direcciones de vídeo, unidades y espejos se mantienen de forma dinámica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por otro episodio.
- El repositorio no redistribuye pesos de modelos de terceros ni reclama autoría sobre ellos; los términos de uso de los modelos y herramientas discutidos son los de sus respectivos autores.
- La licencia Apache-2.0 cubre únicamente el contenido del repositorio (notas y fotogramas fijos), no los modelos de terceros.
- El repositorio incluye una sección promocional con un enlace de afiliado a la plataforma 88API; el autor declara que puede recibir una comisión por compras elegibles.
- No hay datos de benchmarks, requisitos de hardware ni resultados medidos publicados en el repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-108-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1XWCBBREVO/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=KuNHJpT7pKA
- Artículo complementario en DEV.to: https://dev.to/ai-ksk/painter-i2v-a-numeric-dial-for-motion-amplitude-via-latent-differential-29j3
- Plataforma API 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
