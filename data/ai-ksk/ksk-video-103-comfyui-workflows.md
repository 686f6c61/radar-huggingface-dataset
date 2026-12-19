# AI-KSK/ksk-video-103-comfyui-workflows

## Resumen

Este repositorio de Hugging Face, `AI-KSK/ksk-video-103-comfyui-workflows`, no contiene un modelo de IA entrenado, sino la documentación escrita del episodio 103 de la serie AI-KSK, titulado "AllInOne Wan V11: seven workflows, multi-image first-last frame, and a VL prompt writer". El repositorio actúa como registro del brief ejecutado, las notas del episodio y los fotogramas estáticos que sobrevivieron a la prueba, sin redistribuir ningún grafo de ComfyUI ni pesos de modelos.

El material se centra en un stack de vídeo e imagen open source de terceros, con siete flujos de trabajo y un generador de prompts basado en un modelo de visión-lenguaje (VL). El autor declara explícitamente que no ha entrenado los modelos subyacentes ni reclama autoría sobre ellos; su aportación es el registro del proceso, los puntos de fallo y los enlaces al walkthrough en vídeo.

Es relevante para desarrolladores que quieran reproducir el pipeline mostrado en el episodio o consultar los problemas conocidos antes de montar su propio entorno de ComfyUI, pero no debe confundirse con un checkpoint, un LoRA ni un paquete de nodos ejecutable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica; repositorio de documentación (notas, enlaces y fotogramas estáticos), no un modelo |
| Parametros totales | No disponible (no es un modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) y chino (zh) en la documentación |
| Licencia | Apache-2.0 (contenidos del repositorio: notas y fotogramas) |
| Formato de pesos | No disponible; el repositorio no incluye pesos ni grafos |

## Arquitectura y entrenamiento

No existe una arquitectura de modelo que describir: el repositorio no contiene checkpoints, LoRA ni pesos en ningún formato. El contenido se limita a `README.md` y `episode.json`, este último con anclas legibles por máquina (vídeo, compañero en DEV.to y serie). El material documenta el uso de modelos open source de terceros y nodos personalizados de ComfyUI, pero el autor no entrena ni redistribuye esos componentes.

El episodio cubre siete flujos de trabajo sobre el stack "AllInOne Wan V11", incluyendo generación multi-imagen con primer y último fotograma y un escritor de prompts basado en un modelo VL. No se publican datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO, porque el repositorio no entrena ningún modelo.

## Capacidades

- Documentación del brief ejecutado en el episodio 103 y de los puntos donde el pipeline falló.
- Registro de los siete flujos de trabajo mostrados en el walkthrough, sin grafo ejecutable adjunto.
- Enlaces a vídeos (Bilibili y YouTube) y a un artículo complementario en DEV.to.
- Fotogramas estáticos redistribuibles como evidencia visual del resultado.
- Anclas legibles por máquina en `episode.json` para enlazar vídeo, artículo y serie.
- No incluye capacidad de generación de texto, código, visión, tool calling ni agentes: no es un modelo.

## Casos de uso

- Reproducción manual del pipeline: un desarrollador puede seguir el walkthrough y reconstruir los siete flujos en su propia instancia de ComfyUI, ajustando rutas de modelos y versiones de nodos, usando este repositorio como guía de referencia.
- Consulta de problemas conocidos antes de invertir tiempo en el montaje: la sección "Known issues" advierte de la deriva de versiones y de la dependencia de hardware, lo que permite anticipar fallos.
- Referencia para documentar experimentos propios: el formato de `episode.json` con anclas legibles por máquina sirve como plantilla para registrar episodios o pruebas con enlaces a vídeo y artículo.
- Comparación de stacks de vídeo open source: las notas permiten contrastar el stack "AllInOne Wan V11" con alternativas antes de decidir qué modelo y nodos desplegar.
- Formación y divulgación: el material sirve como acompañamiento escrito de un tutorial en vídeo para audiencias de habla inglesa y china.
- Auditoría de procedencia: la sección de licencia y procedencia aclara qué partes son del autor (notas y fotogramas, Apache-2.0) y qué partes son de terceros, útil en revisiones de cumplimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El propio repositorio indica que no publica ninguna medición de tiempo de reloj porque el rendimiento depende de la GPU, la resolución, el número de pasos y los ajustes de offload.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio no incluye pesos ni grafo ejecutable.
- GPU recomendadas: no disponible; el autor señala que el rendimiento depende del hardware y de las versiones.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el walkthrough utiliza ComfyUI con nodos personalizados; no se especifican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo, por lo que no hay parámetros, contexto ni rendimiento que comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- No se distribuye ningún grafo de ComfyUI, por lo que la página no se puede ejecutar ni comparar directamente con un entorno local.
- Todo lo mostrado en el walkthrough depende del hardware y de las versiones de nodos y modelos; la deriva de versiones es la explicación por defecto ante comportamientos distintos.
- Las direcciones de vídeo, disco y espejo se mantienen de forma dinámica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por otro episodio.
- Los modelos y herramientas comentados son releases de terceros bajo sus propios términos; el repositorio no redistribuye pesos ni reclama autoría sobre ellos.
- La licencia Apache-2.0 cubre únicamente las notas y los fotogramas del repositorio, no los modelos de terceros referenciados.
- El repositorio incluye un enlace de afiliado a la plataforma 88API con divulgación de comisión; conviene tenerlo en cuenta al evaluar su neutralidad.
- No hay datos de benchmarks, latencia ni requisitos de hardware verificables en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-103-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1Nv1EB3EWf/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=angbT9cjPrw
- Artículo complementario en DEV.to: https://dev.to/ai-ksk/allinone-wan-v11-seven-workflows-multi-image-first-last-frame-and-a-vl-prompt-writer-2hf0
- Plataforma 88API (enlace de afiliado del autor): https://88api.ai/sign-up?aff=usx3
