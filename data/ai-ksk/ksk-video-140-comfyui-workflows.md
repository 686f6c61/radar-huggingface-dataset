# AI-KSK/ksk-video-140-comfyui-workflows

## Resumen

Este repositorio no contiene un modelo de IA, sino la documentación escrita del episodio 140 de la serie AI-KSK, dedicado a una demostración práctica de repintado local con Z-Image ControlNet 2.1, un refinador de segundo orden y sustitución de personajes mediante LoRA dentro de ComfyUI. Lo publica el autor AI-KSK bajo licencia Apache-2.0 y su contenido se limita a notas, enlaces y fotogramas estáticos; no se redistribuyen pesos ni grafos ejecutables de ComfyUI.

El interés del repositorio es de tipo documental y de trazabilidad: recoge el brief real que se ejecutó, la pila de herramientas empleada, los puntos de fallo encontrados y los fotogramas que sobrevivieron al proceso, en lugar de presentar una demo limpia. Es relevante ahora porque documenta el estado real de un flujo de trabajo de vídeo/imagen generativa local con modelos abiertos de terceros, incluyendo las dependencias de versión y hardware que suelen romper las reproducciones.

No hay información sobre arquitectura de red neuronal, tamaño de parámetros, contexto ni entrenamiento, porque el repositorio no aloja ningún modelo propio. Los modelos que se mencionan (Z-Image ControlNet 2.1, LoRA de personaje, refinador) son releases de terceros cuyos pesos no se incluyen aquí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de documentación, no de modelo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | No aplica (no se distribuyen pesos; solo README.md y episode.json) |

## Arquitectura y entrenamiento

No hay arquitectura de modelo que describir: el repositorio contiene únicamente documentación y fotogramas. La model card indica explícitamente que AI-KSK no entrenó los modelos empleados, no redistribuye sus pesos y no reclama autoría sobre ellos. La pila técnica que se documenta es Z-Image ControlNet 2.1 para repintado local, un refinador de segundo orden y un LoRA de sustitución de personajes, todo orquestado con nodos personalizados de ComfyUI.

Tampoco se publican datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO, porque el repositorio no entrena ni ajusta ningún modelo. Los únicos artefactos distribuidos son `README.md` (registro del episodio y orden de lectura) y `episode.json` (anclas legibles por máquina con vídeo, compañero en DEV y serie).

## Capacidades

- Documentación de un flujo de repintado local de imagen/vídeo con Z-Image ControlNet 2.1 en ComfyUI.
- Registro de la integración de un refinador de segundo orden dentro del pipeline.
- Documentación de sustitución de personajes mediante LoRA.
- Publicación de notas, enlaces y fotogramas estáticos del episodio.
- Metadatos legibles por máquina en `episode.json` (vídeo, companion en DEV, serie).
- No incluye grafos de ComfyUI ejecutables ni pesos de modelos.
- No es un modelo de lenguaje, visión ni multimodal: no ofrece generación de texto, código, tool calling ni razonamiento.

## Casos de uso

- Reproducir el flujo del episodio 140 en una instancia local de ComfyUI: el lector puede seguir el walkthrough y reconstruir las partes que necesite, ajustando rutas de modelos y versiones de nodos, ya que el repositorio actúa como guía escrita y no como grafo listo para ejecutar.
- Diagnóstico de fallos en pipelines de repintado local: la model card enumera los puntos donde el flujo se rompió, lo que sirve como lista de comprobación previa antes de invertir tiempo en montar el stack.
- Trazabilidad de versiones en proyectos de vídeo generativo: al documentar la pila concreta y advertir del "version drift" como explicación por defecto, ayuda a equipos que necesitan justificar por qué una reproducción difiere de la demo original.
- Formación y divulgación técnica en castellano o chino: los enlaces a Bilibili (chino) y YouTube, junto con el companion en DEV.to, sirven como material de estudio para quienes aprenden a encadenar ControlNet, refinadores y LoRA en ComfyUI.
- Referencia para auditoría de licencias y procedencia: el repositorio separa explícitamente el contenido propio (notas y fotogramas, Apache-2.0) de los modelos de terceros, lo que facilita comprobar qué se puede redistribuir y qué no.
- Punto de partida para experimentos de sustitución de personajes con LoRA: aunque no se incluyen pesos, las notas describen la configuración y los fallos observados, lo que orienta a quien quiera replicar el caso con sus propios checkpoints.
- Archivo histórico de la serie AI-KSK: `episode.json` permite indexar episodios y enlazar el vídeo, el companion y la serie de forma programática.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica expresamente que no se publica ningún benchmark de tiempo de ejecución con el repositorio, y que el rendimiento depende de GPU, resolución, número de pasos y ajustes de offload, por lo que un número sin esos parámetros sería engañoso.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende de los modelos de terceros que se usen (Z-Image ControlNet 2.1, refinador, LoRA) y de la resolución y pasos configurados.
- GPU recomendadas: no disponible en la información proporcionada. La model card solo advierte de que el resultado depende del hardware.
- Compatibilidad con GPU de consumo: no disponible; no se especifica.
- Opciones de despliegue: ComfyUI con nodos personalizados, según el walkthrough. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de repositorio documental.
- Latencia y throughput estimados: no disponible; la model card rechaza publicar números sin parámetros de resolución, pasos y offload.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo, sino un registro documental de un episodio, por lo que no existe una categoría de "modelos comparables" en el sentido habitual. Como referencia de formato, podría compararse con otros repositorios de notas de episodios de la misma serie AI-KSK, pero no se proporcionan datos de esos otros episodios en la información disponible.

## Limitaciones y advertencias

- No se distribuye ningún grafo de ComfyUI, por lo que la página no se puede ejecutar ni comparar por diff con una configuración local.
- Todo lo mostrado en el walkthrough depende del hardware y de las versiones de nodos y modelos; el "version drift" es la explicación por defecto cuando una reconstrucción se comporta distinto.
- Las direcciones de vídeo, disco y espejos se mantienen de forma dinámica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por los de otro episodio.
- Los modelos y herramientas discutidos son releases de terceros bajo sus propios términos; el repositorio no redistribuye pesos ni reclama autoría sobre ellos.
- La licencia Apache-2.0 cubre únicamente las notas y los fotogramas del repositorio, no los modelos de terceros referenciados.
- El repositorio incluye un enlace de afiliado a la plataforma 88API con divulgación explícita de comisión; conviene tenerlo en cuenta al evaluar su neutralidad.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones de idioma del modelo, porque no hay modelo propio; los idiomas declarados (en, zh) se refieren al contenido del repositorio y a los walkthroughs.
- No se han publicado resultados de benchmarks ni métricas de rendimiento medibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-140-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV11KQZBGEUH/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=8dxuOgnWePo
- Companion escrito en DEV.to: https://dev.to/ai-ksk/z-image-controlnet-21-local-repaint-with-a-second-order-refiner-plus-lora-character-replacement-1gb1
- Plataforma 88API (enlace de afiliado declarado): https://88api.ai/sign-up?aff=usx3
