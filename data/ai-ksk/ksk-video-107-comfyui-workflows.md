# AI-KSK/ksk-video-107-comfyui-workflows

## Resumen

Este repositorio de Hugging Face, identificado como `AI-KSK/ksk-video-107-comfyui-workflows`, no contiene un modelo de inteligencia artificial entrenado, sino la documentación escrita del episodio 107 de la serie AI-KSK. El episodio explora un flujo de trabajo de generación y edición de imagen y vídeo con ComfyUI que combina Qwen-Image y Qwen3-VL para realizar un "reverse-prompted wash and upscale" con grupos de cuatro caras. El repositorio recoge las notas del episodio, los ajustes utilizados, los puntos de fallo y los fotogramas fijos que sobrevivieron al proceso.

El valor del repositorio es de carácter documental: registra qué pila de herramientas se empleó, cómo se cableó el pipeline y dónde dejó de funcionar, sin redistribuir grafos de ComfyUI ni pesos de modelos de terceros. Está etiquetado con los términos `comfyui`, `ai-video` y `episode-notes`, y se publica bajo licencia Apache-2.0 para el contenido propio (notas y fotogramas), mientras que los modelos y nodos mencionados pertenecen a terceros y se rigen por sus propias condiciones.

La relevancia actual del recurso es limitada para desarrolladores que busquen un modelo ejecutable: no hay pesos, no hay grafo y no hay benchmark. Su utilidad se circunscribe a quienes sigan la serie AI-KSK o quieran reproducir el flujo mostrado en el vídeo tutorial, asumiendo que las versiones de modelos y nodos pueden haber cambiado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo; documenta un flujo con Qwen-Image y Qwen3-VL) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (idiomas de la documentación del repositorio) |
| Licencia | Apache-2.0 (contenido del repositorio); los modelos de terceros se rigen por sus propias licencias |
| Formato de pesos | no disponible (no se redistribuyen pesos) |

## Arquitectura y entrenamiento

No aplica en sentido estricto: el repositorio no contiene un modelo entrenado ni pesos. La arquitectura descrita en la model card corresponde a la pila de terceros empleada en el episodio, que combina Qwen-Image (modelo de generación y edición de imagen) con Qwen3-VL (modelo de visión-lenguaje) dentro de ComfyUI, mediante nodos personalizados. El flujo realiza un "reverse-prompted wash and upscale" con grupos de cuatro caras, es decir, un proceso de lavado y reescalado guiado por prompts inversos sobre imágenes con cuatro rostros.

No se proporcionan datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO, porque el autor no entrenó los modelos. Tampoco se documentan innovaciones técnicas propias del repositorio: su aportación es el registro del brief ejecutado, la pila utilizada y los puntos de fallo, con la advertencia explícita de que la deriva de versiones es la explicación por defecto cuando una reconstrucción se comporta de forma distinta.

## Capacidades

- El repositorio no ofrece capacidades de inferencia propias; no es un modelo ejecutable.
- Documenta un flujo de generación y edición de imagen con Qwen-Image y Qwen3-VL en ComfyUI.
- El flujo mostrado incluye "reverse-prompted wash and upscale" y agrupación de cuatro caras.
- No se declara soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se declara capacidad multilingüe del modelo; los idiomas `en` y `zh` se refieren a la documentación del repositorio.
- No se declaran capacidades especiales como modo de pensamiento, visión o audio más allá del uso de Qwen3-VL en el flujo descrito.

## Casos de uso

- Reproducción del episodio 107: seguir el vídeo tutorial y el acompañamiento escrito en DEV.to para reconstruir el flujo de Qwen-Image y Qwen3-VL en una instancia propia de ComfyUI, ajustando rutas de modelos y versiones de nodos.
- Estudio de puntos de fallo: consultar la sección de problemas conocidos para anticipar dónde puede romperse un pipeline similar de lavado y reescalado con grupos de caras.
- Referencia para documentación de experimentos: usar la estructura del repositorio (notas, `episode.json` con anclas legibles por máquina y fotogramas) como plantilla para registrar otros experimentos con ComfyUI.
- Formación y divulgación: emplear los fotogramas fijos y las notas como material didáctico sobre flujos de imagen con modelos abiertos.
- Seguimiento de la serie AI-KSK: localizar los enlaces a los vídeos en Bilibili y YouTube y al artículo de DEV.to para ver la ejecución completa.
- Evaluación de la pila Qwen-Image más Qwen3-VL: usar el registro como punto de partida para decidir si merece la pena montar un flujo equivalente, sabiendo que no hay grafo redistribuido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se publica ningún benchmark de tiempo de reloj porque el rendimiento depende de la GPU, la resolución, el número de pasos y los ajustes de offload, y que un número sin esos parámetros carecería de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio no incluye grafo ni pesos, y el autor no publica cifras.
- GPU recomendadas: no disponible; la model card advierte que lo mostrado en el vídeo depende del hardware y de las versiones.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI con los nodos personalizados mostrados en el vídeo; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo sino una nota de episodio, por lo que no hay alternativas directamente comparables en la misma categoría. Como referencia de la pila mencionada, el flujo emplea Qwen-Image y Qwen3-VL, pero el repositorio no aporta datos de parámetros, contexto, rendimiento ni licencia de esos modelos de terceros.

## Limitaciones y advertencias

- No se distribuye ningún grafo de ComfyUI, por lo que la página no se puede ejecutar ni comparar con una instalación local.
- Lo mostrado en el vídeo depende del hardware y de las versiones de modelos y nodos; la deriva de versiones es la explicación por defecto ante comportamientos distintos.
- Las direcciones de vídeo, disco y espejos se mantienen de forma dinámica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por los de otro episodio.
- El repositorio no redistribuye pesos ni reclama autoría sobre los modelos de terceros; cada modelo y nodo se rige por sus propias condiciones.
- La licencia Apache-2.0 cubre solo las notas y los fotogramas del repositorio, no los modelos discutidos.
- No hay datos de sesgos, riesgo de alucinación ni limitaciones de contexto o idioma porque no hay modelo propio.
- El repositorio incluye un enlace de afiliado a la plataforma 88API; el autor declara que puede recibir comisión por compras elegibles.
- No se publican benchmarks ni cifras de rendimiento medido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-107-comfyui-workflows
- Vídeo tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1vfk1BZEQC/
- Vídeo tutorial en YouTube: https://www.youtube.com/watch?v=VmuMBGNWc1I
- Acompañamiento escrito en DEV.to: https://dev.to/ai-ksk/qwen-image-plus-qwen3-vl-reverse-prompted-wash-and-upscale-with-four-face-groups-1409
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
