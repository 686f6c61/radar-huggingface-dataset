# AI-KSK/ksk-video-107-comfyui-workflows

## Resumen

Este repositorio de Hugging Face, `AI-KSK/ksk-video-107-comfyui-workflows`, no contiene un modelo de inteligencia artificial entrenado, sino la documentación escrita del episodio 107 de la serie AI-KSK, titulado "Qwen-Image plus Qwen3-VL: reverse-prompted wash and upscale, with four-face groups". El autor, AI-KSK, publica las notas del episodio, los enlaces al walkthrough en vídeo y algunos fotogramas estáticos que sobrevivieron al proceso de prueba.

El objetivo del episodio es documentar un flujo de trabajo reproducible sobre modelos de terceros (Qwen-Image y Qwen3-VL) dentro de ComfyUI, incluyendo los ajustes utilizados, los puntos de fallo y las limitaciones encontradas, en lugar de presentar una demo idealizada. El repositorio no redistribuye pesos de modelos ni grafos ejecutables de ComfyUI; solo contiene documentación y material estático redistribuible.

Es relevante ahora como registro de trazabilidad para desarrolladores que experimentan con pipelines de imagen y vídeo en ComfyUI, ya que documenta explícitamente los puntos de ruptura y la deriva de versiones que suelen omitirse en las demos públicas. No obstante, al no incluir código ejecutable ni pesos, su utilidad práctica es limitada y depende enteramente de los enlaces externos al walkthrough.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio documental, no es un modelo entrenado) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, zh (según los metadatos del repositorio) |
| Licencia | Apache-2.0 (contenido del repositorio: notas y fotogramas) |
| Formato de pesos | No disponible (no se redistribuyen pesos) |

## Arquitectura y entrenamiento

No se trata de un modelo con arquitectura propia ni de un proceso de entrenamiento. El repositorio es un registro documental de un episodio de vídeo en el que se prueba un flujo de trabajo con modelos de terceros: Qwen-Image (modelo de generación de imagen) y Qwen3-VL (modelo de visión-lenguaje), ambos ejecutados sobre ComfyUI con nodos personalizados. El autor declara explícitamente que no ha entrenado estos modelos, no redistribuye sus pesos y no reclama autoría sobre ellos.

La contribución del repositorio se limita a documentar qué stack se utilizó, cómo se cableó el pipeline y dónde dejó de funcionar. No se incluye ningún grafo de ComfyUI ejecutable, ni archivos de pesos, ni configuración de entrenamiento. Los archivos presentes son `README.md` (registro del episodio y orden de lectura) y `episode.json` (anclas legibles por máquina con vídeo, compañero en DEV y serie).

## Capacidades

- Documentación de un flujo de trabajo de imagen y vídeo con ComfyUI basado en Qwen-Image y Qwen3-VL.
- Registro de ajustes, puntos de fallo y fotogramas estáticos del episodio.
- Enlaces a walkthrough en vídeo (Bilibili y YouTube) y a un artículo complementario en DEV.to.
- Metadatos legibles por máquina en `episode.json` (vídeo, DEV companion, serie).
- No incluye capacidades de inferencia propias: no hay modelo ejecutable ni grafo redistribuido.
- No soporta tool calling, agentes ni razonamiento multi-paso por sí mismo (depende de los modelos de terceros referenciados).
- Soporte multilingüe limitado a la documentación en inglés y chino.

## Casos de uso

- Seguimiento de tutoriales de ComfyUI: el repositorio sirve como compañero escrito del walkthrough para localizar los pasos del episodio 107 sin tener que revisar el vídeo completo. Es adecuado porque enumera los activos del repositorio y su rol en el flujo.
- Reproducción de pipelines de imagen con Qwen-Image: un desarrollador puede consultar qué stack se usó y reconstruir las partes necesarias en su propia instancia de ComfyUI, ajustando rutas de modelos y versiones de nodos. Es útil porque el autor documenta explícitamente los puntos de fallo.
- Diagnóstico de deriva de versiones: el repositorio advierte de que cualquier comportamiento distinto al del vídeo debe tratarse por defecto como deriva de versiones, lo que sirve como guía de depuración para quien reproduce el flujo.
- Referencia para experimentos con Qwen3-VL en tareas de visión-lenguaje dentro de ComfyUI: el episodio cubre "reverse-prompted wash and upscale" con grupos de cuatro caras, un caso concreto de uso de modelos de visión en pipelines de imagen.
- Documentación de series de vídeo técnicas: el formato de `episode.json` con anclas legibles por máquina puede reutilizarse como plantilla para indexar episodios de una serie técnica con enlaces a vídeo y artículo complementario.
- Evaluación rápida de la idoneidad de un stack antes de invertir tiempo: al publicar los fallos y limitaciones en lugar de una demo limpia, el repositorio permite descartar o priorizar el stack Qwen-Image + Qwen3-VL en ComfyUI sin necesidad de reproducir el episodio completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El propio repositorio indica que no publica ningún benchmark de tiempo de reloj y que el rendimiento depende de la GPU, la resolución, el número de pasos y la configuración de offload, por lo que un número sin esos parámetros sería carente de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se redistribuyen pesos ni grafo ejecutable).
- GPU recomendadas: no disponible. El repositorio advierte de que cualquier resultado mostrado en el walkthrough depende del hardware y de las versiones.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI con nodos personalizados, según el walkthrough; no se distribuye grafo ni configuración de despliegue.
- Latencia y throughput estimados: no disponible. El autor declara explícitamente que no publica benchmark de tiempo de reloj.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo entrenado, sino documentación de un episodio sobre modelos de terceros (Qwen-Image y Qwen3-VL), por lo que no existe una comparativa directa con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No se distribuye ningún grafo de ComfyUI, por lo que el repositorio no puede ejecutarse ni compararse mediante diff con una configuración local.
- Todo lo mostrado en el walkthrough depende del hardware y de las versiones de modelos y nodos; la deriva de versiones debe tratarse como explicación por defecto ante comportamientos distintos.
- Las direcciones de vídeo, disco y espejo se mantienen de forma dinámica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por otro episodio.
- El repositorio no redistribuye pesos de modelos ni reclama autoría sobre Qwen-Image, Qwen3-VL ni los nodos personalizados de ComfyUI, que se rigen por sus propios términos.
- La licencia Apache-2.0 aplica únicamente al contenido del repositorio (notas y fotogramas estáticos), no a los modelos de terceros referenciados.
- No hay datos de benchmarks, requisitos de hardware ni latencias publicados, lo que impide evaluar el rendimiento del stack a partir de este repositorio.
- El contenido está orientado a un caso muy concreto ("reverse-prompted wash and upscale, with four-face groups") y no constituye una guía general de uso de Qwen-Image o Qwen3-VL.
- El repositorio incluye un enlace de afiliado a una plataforma de API (88API) con divulgación de comisión, lo que conviene tener en cuenta al evaluar su neutralidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-107-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1VFK1BZEQC/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=VmuMBGNWc1I
- Compañero escrito en DEV.to: https://dev.to/ai-ksk/qwen-image-plus-qwen3-vl-reverse-prompted-wash-and-upscale-with-four-face-groups-1409
- Plataforma de API 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
