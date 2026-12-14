# AI-KSK/ksk-video-98-comfyui-workflows

## Resumen

Este repositorio de Hugging Face, `AI-KSK/ksk-video-98-comfyui-workflows`, no contiene un modelo de IA entrenado, sino la documentación escrita del episodio 98 de la serie AI-KSK. El episodio se titula "MeiTu: a Qwen-Image-Edit fine-tune tested against 2509 on consistency and aesthetics" y documenta una prueba end-to-end de un fine-tune de Qwen-Image-Edit frente a la versión 2509, evaluando consistencia y estética en un flujo de trabajo con ComfyUI.

El repositorio actúa como cuaderno de notas del episodio: registra el brief ejecutado, el stack utilizado, los puntos de fallo y los fotogramas supervivientes. No redistribuye pesos, grafos de ComfyUI ni vídeos de salida. Su relevancia es documental: sirve como acompañamiento escrito de un walkthrough en vídeo para desarrolladores que quieran reproducir el experimento en su propia instancia de ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no contiene un modelo; documenta un fine-tune de terceros de Qwen-Image-Edit) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) y chino (`zh`) |
| Licencia | Apache-2.0 (solo para el contenido del repositorio: notas y fotogramas) |
| Formato de pesos | No disponible (no se redistribuyen pesos) |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura del modelo subyacente. Según la model card, el episodio trabaja sobre modelos abiertos de terceros y nodos personalizados de ComfyUI que AI-KSK no entrenó ni redistribuye. El objeto de la prueba es un fine-tune de Qwen-Image-Edit denominado MeiTu, comparado contra la versión 2509 en términos de consistencia y estética.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. Tampoco se documentan innovaciones técnicas del fine-tune. El repositorio se limita a registrar qué stack se usó, cómo se cableó el pipeline y dónde dejó de funcionar.

## Capacidades

- El repositorio no implementa capacidades de inferencia propias; es documentación de un episodio.
- Documenta un flujo de trabajo de generación y edición de vídeo/imagen mediante ComfyUI.
- Registra el brief ejecutado, el stack nombrado en el título y los puntos de fallo del pipeline.
- Publica notas, enlaces y fotogramas estáticos redistribuibles.
- No incluye grafo ejecutable, entradas ni salidas declaradas.
- No soporta tool calling, agentes ni razonamiento multi-paso por sí mismo.

## Casos de uso

- Reproducción de experimentos de edición de imagen: un desarrollador puede leer el brief y el walkthrough para reconstruir en su propia instancia de ComfyUI el pipeline de MeiTu frente a Qwen-Image-Edit 2509, ajustando rutas de modelos y versiones de nodos.
- Estudio de fallos en pipelines de vídeo con IA: las notas de "known issues" sirven como atajos para identificar dónde se rompe un flujo similar antes de invertir tiempo en montarlo.
- Referencia para evaluación de consistencia y estética: el episodio documenta una comparativa concreta entre un fine-tune y su versión base, útil como plantilla metodológica para pruebas propias.
- Acompañamiento de vídeo tutorial: el repositorio actúa como guía escrita del walkthrough en Bilibili y YouTube, permitiendo seguir el episodio sin adivinar qué pieza corresponde a cada paso.
- Documentación de deriva de versiones: advierte de que cualquier resultado mostrado depende del hardware y de las versiones de nodos, lo que ayuda a diagnosticar diferencias al reconstruir.
- Base para articulos tecnicos: el companion en DEV.to y el `episode.json` con anclas machine-readable facilitan enlazar el episodio desde publicaciones o catálogos internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se publica ningún benchmark de wall-clock y que el tiempo de ejecución depende de GPU, resolución, número de pasos y ajustes de offload.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el episodio utiliza ComfyUI con nodos personalizados; no se especifican versiones concretas.
- Latencia y throughput: no disponibles; la model card señala que dependen de GPU, resolución, pasos y offload.

## Comparativa con modelos similares

No disponible. El repositorio no contiene un modelo propio que pueda compararse con alternativas; documenta una prueba de un fine-tune de terceros (MeiTu sobre Qwen-Image-Edit) frente a la versión 2509, sin publicar métricas cuantitativas de esa comparación.

## Limitaciones y advertencias

- El repositorio no es ejecutable: no incluye grafo de ComfyUI, pesos ni vídeo de salida.
- Cualquier resultado mostrado en el walkthrough depende del hardware y de las versiones de nodos y modelos; la deriva de versiones es la explicación por defecto ante comportamientos distintos.
- Las direcciones de vídeo, drive y espejos se mantienen de forma dinámica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse.
- La licencia Apache-2.0 cubre solo las notas y fotogramas del repositorio; los modelos y herramientas de terceros discutidos tienen sus propios términos y no se redistribuyen.
- AI-KSK no reclama autoría sobre los modelos subyacentes ni sobre los nodos personalizados.
- El repositorio incluye un enlace de afiliado a una plataforma de API (88API) con divulgación de comisión; no afecta al contenido técnico pero conviene tenerlo en cuenta.
- No hay información sobre sesgos, alucinación o limitaciones de idioma del modelo subyacente, ya que no se documentan.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-98-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1KSY6BEEPD/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=z1Sm-7f8cr8
- Companion escrito en DEV.to: https://dev.to/ai-ksk/meitu-a-qwen-image-edit-fine-tune-tested-against-2509-on-consistency-and-aesthetics-3hea
