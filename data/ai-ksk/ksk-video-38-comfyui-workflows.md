# AI-KSK/ksk-video-38-comfyui-workflows

## Resumen

Este repositorio de Hugging Face, publicado por AI-KSK, no contiene un modelo de inteligencia artificial entrenado, sino la documentación escrita del episodio 38 de la serie AI-KSK, titulado "Wan 2.2 as an image model: T2I, I2I and four-tile upscaling". El repositorio recoge las notas del episodio, los enlaces al walkthrough en vídeo y los fotogramas fijos que sobrevivieron al proceso, sin redistribuir pesos ni grafos ejecutables de ComfyUI.

El material describe un flujo de trabajo en ComfyUI que utiliza modelos abiertos de terceros (Wan 2.2) para generación texto-a-imagen (T2I), imagen-a-imagen (I2I) y escalado mediante cuatro mosaicos (four-tile upscaling). El autor no entrena ni redistribuye los modelos implicados, y declara explícitamente que no reclama autoría sobre ellos. La relevancia del repositorio es documental: sirve como registro reproducible de una configuración concreta, incluyendo sus puntos de fallo y dependencias de versión.

No se trata, por tanto, de un modelo con parámetros, arquitectura o benchmarks propios. Cualquier evaluación técnica debe dirigirse a los modelos de terceros referenciados en el walkthrough, no a este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo; documenta un flujo de ComfyUI sobre Wan 2.2 de terceros) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (idiomas de la documentación del episodio) |
| Licencia | apache-2.0 (contenidos del repositorio: notas y fotogramas) |
| Formato de pesos | no disponible (no se redistribuyen pesos) |

## Arquitectura y entrenamiento

El repositorio no describe ni contiene un modelo entrenado. Según la model card, el episodio trabaja sobre modelos abiertos de terceros y nodos personalizados de ComfyUI, sin que AI-KSK los haya entrenado ni redistribuya sus pesos. No se proporcionan datos sobre arquitectura del modelo subyacente, número de tokens de entrenamiento, composición del dataset ni técnicas de ajuste como RLHF o DPO.

La única información estructural disponible es la del propio repositorio: contiene un `README.md` con el registro del episodio y un `episode.json` con anclas legibles por máquina (vídeo, compañero en DEV y serie). No se distribuye ningún grafo de ComfyUI; la construcción ejecutable se muestra únicamente en el walkthrough en vídeo.

## Capacidades

- Documentación de un flujo T2I (texto a imagen) sobre Wan 2.2 en ComfyUI.
- Documentación de un flujo I2I (imagen a imagen) sobre el mismo stack.
- Documentación de escalado mediante cuatro mosaicos (four-tile upscaling).
- Registro de los puntos de fallo y de las dependencias de versión del pipeline.
- Publicación de fotogramas fijos resultantes del episodio.
- No incluye capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multimodalidad propias; el repositorio no es un modelo.

## Casos de uso

- Reproducción de un pipeline T2I en ComfyUI: un desarrollador puede seguir el walkthrough para reconstruir la generación texto-a-imagen con Wan 2.2, ajustando rutas de modelos y versiones de nodos según su entorno.
- Reproducción de un pipeline I2I: útil para experimentar con transformaciones imagen-a-imagen documentadas paso a paso, con la advertencia de que las versiones pueden haber derivado.
- Escalado de imágenes por mosaicos: el episodio documenta una técnica de four-tile upscaling que puede servir como referencia para implementar un escalador propio en ComfyUI.
- Diagnóstico de fallos en stacks de vídeo/imagen abiertos: la model card conserva explícitamente los puntos donde el pipeline dejó de funcionar, lo que ayuda a otros a evitar los mismos errores.
- Referencia educativa para la serie AI-KSK: el `episode.json` y el README permiten enlazar el episodio con su vídeo en Bilibili y su compañero escrito en DEV.to.
- Base para comparar configuraciones: al documentar el stack, los checkpoints y los node packs mostrados en pantalla, permite contrastar reconstrucciones propias frente al registro original.
- Punto de partida para integración de modelos Wan 2.2 en ComfyUI: aunque no se distribuye el grafo, el walkthrough indica qué piezas pertenecen a cada paso del pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se publica ningún benchmark de tiempo de reloj con este repositorio, y que el rendimiento depende de GPU, resolución, número de pasos y ajustes de offload, de modo que una cifra sin esos parámetros carecería de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no disponible; la model card señala que el runtime depende de GPU, resolución, número de pasos y offload.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el stack documentado se ejecuta en ComfyUI con nodos personalizados; no se indican otros motores (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput estimados: no disponible; la model card descarta publicar cifras sin parámetros de ejecución.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo, sino un registro documental de un episodio sobre modelos de terceros (Wan 2.2). No se proporcionan datos de parámetros, contexto, rendimiento ni disponibilidad de alternativas comparables en la información disponible.

## Limitaciones y advertencias

- El repositorio no contiene un grafo ejecutable ni pesos; no puede ejecutarse ni compararse por diferencias contra una instalación local.
- Todo lo mostrado en el walkthrough depende del hardware y de las versiones de nodos y modelos; la deriva de versiones es la explicación por defecto ante comportamientos distintos al reconstruir.
- Las direcciones de vídeo, disco y espejo se mantienen de forma dinámica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por otro episodio.
- El autor declara no haber entrenado los modelos ni reclamar autoría sobre ellos; los modelos y herramientas discutidos son lanzamientos de terceros bajo sus propios términos.
- La licencia Apache-2.0 del repositorio cubre únicamente las notas y los fotogramas, no los pesos de los modelos de terceros.
- La model card incluye un enlace de afiliado a una plataforma de API (88API) con divulgación de comisión; debe considerarse contenido promocional y no una recomendación técnica.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones de idioma del modelo subyacente, porque el repositorio no documenta un modelo propio.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-38-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1XS81zrEHd/
- Compañero escrito en DEV.to: https://dev.to/ai-ksk/wan-22-as-an-image-model-t2i-i2i-and-four-tile-upscaling-3f39
- Plataforma de API 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
