# AI-KSK/ksk-video-40-comfyui-workflows

## Resumen

Este repositorio de Hugging Face, `AI-KSK/ksk-video-40-comfyui-workflows`, no contiene un modelo de inteligencia artificial, sino la documentación escrita del episodio 40 de la serie AI-KSK, titulado "Wan 2.2 native first-last frame: two I2V models, 121 frames and eight steps". El autor, AI-KSK, publica las notas, los enlaces y los fotogramas fijos que sobrevivieron a una prueba end-to-end de un flujo de generación de vídeo con los modelos Wan 2.2 y nodos personalizados de ComfyUI.

El repositorio no redistribuye pesos, grafos de ComfyUI ni el vídeo de salida; se limita a documentar qué stack se usó, cómo se cableó el pipeline y en qué puntos falló. La relevancia es, por tanto, documental: sirve como registro reproducible de un experimento de generación de vídeo image-to-video (I2V) con dos modelos, 121 fotogramas y ocho pasos de muestreo, pero no es un modelo evaluable ni desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo; documenta el uso de Wan 2.2, un modelo de generación de vídeo de terceros) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (idiomas de la documentación del repositorio) |
| Licencia | apache-2.0 (contenido del repositorio: notas y fotogramas; los modelos de terceros se rigen por sus propias licencias) |
| Formato de pesos | no disponible (no se distribuyen pesos) |

## Arquitectura y entrenamiento

No aplica: este repositorio no contiene un modelo entrenado. Según la model card, el episodio trabaja sobre modelos abiertos de terceros y nodos personalizados de ComfyUI, y AI-KSK declara explícitamente que no los entrenó, no redistribuye sus pesos y no reclama autoría sobre ellos. El stack concreto, los checkpoints y los paquetes de nodos son los que aparecen en pantalla en el walkthrough en vídeo.

El repositorio solo incluye dos activos: `README.md` (registro del episodio y orden de lectura) y `episode.json` (anclas legibles por máquina: vídeo, companion en DEV y serie). No hay grafo ejecutable, ni entradas o salidas declaradas, ni datos de entrenamiento, ni innovaciones técnicas propias.

## Capacidades

- No es un modelo: no genera texto, código, matemáticas ni visión.
- Documenta un flujo de generación de vídeo image-to-video (I2V) con dos modelos Wan 2.2, 121 fotogramas y ocho pasos de muestreo.
- Registra el brief ejecutado, el stack nombrado en el título y los puntos donde el pipeline falló.
- Publica notas, enlaces y fotogramas fijos redistribuibles; el grafo queda en el walkthrough.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso, porque no es un modelo.
- Capacidades multilingües: la documentación está en inglés y chino (tags `en`, `zh`).

## Casos de uso

- Reproducción de un experimento de vídeo I2V: un desarrollador puede seguir el walkthrough y reconstruir en su propia instancia de ComfyUI el pipeline de Wan 2.2 con dos modelos, 121 fotogramas y ocho pasos, ajustando rutas de modelos y versiones de nodos.
- Diagnóstico de fallos en pipelines de ComfyUI: la sección de problemas conocidos sirve como atajo para identificar por qué un rebuild se comporta distinto, con la deriva de versiones como explicación por defecto.
- Referencia de configuración de nodos personalizados: el vídeo muestra el cableado nodo a nodo, útil para quien necesite replicar la estructura sin partir de un grafo distribuido.
- Documentación de serie: el `episode.json` permite enlazar de forma programática el vídeo, el companion en DEV y la serie, útil para agregadores o índices de contenido.
- Evaluación de expectativas de rendimiento: la model card advierte de que el runtime depende de GPU, resolución, número de pasos y ajustes de offload, lo que ayuda a calibrar expectativas antes de invertir en hardware.
- Formación y divulgación: el registro conserva el encuadre original del episodio en lugar de una historia de éxito reescrita, lo que lo hace útil como material didáctico sobre fallos reales en stacks de vídeo open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se publica ningún benchmark de wall-clock con este repositorio, porque el runtime depende de GPU, resolución, número de pasos y ajustes de offload, y un número sin esos parámetros sería carente de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio no distribuye pesos ni grafo; el consumo depende del stack Wan 2.2 mostrado en el walkthrough).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el autor advierte de que todo lo mostrado en el walkthrough depende del hardware y de las versiones.
- Opciones de despliegue: ComfyUI con los nodos personalizados que aparecen en el walkthrough; no se documentan vLLM, llama.cpp, Ollama ni TGI, porque no hay modelo que servir.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo, sino documentación de un episodio sobre modelos de terceros (Wan 2.2), por lo que no procede compararlo con alternativas de la misma categoría.

## Limitaciones y advertencias

- No se distribuye ningún grafo, por lo que la página no se puede ejecutar ni comparar por diff con una instalación local.
- Todo lo mostrado en el walkthrough depende del hardware y de las versiones; la deriva de versiones es la explicación por defecto ante comportamientos distintos.
- Las direcciones de vídeo, disco y espejo se mantienen de forma dinámica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por los de otro episodio.
- El repositorio no redistribuye pesos ni reclama autoría sobre los modelos y herramientas de terceros, que se rigen por sus propias condiciones.
- La licencia Apache-2.0 cubre únicamente las notas y los fotogramas fijos; no cubre los modelos Wan 2.2 ni los nodos de ComfyUI.
- La model card incluye un enlace de afiliado a una plataforma de API (88API) con divulgación de comisión; conviene tenerlo en cuenta al evaluar la neutralidad del contenido.
- No hay datos de sesgos, alucinación ni limitaciones de contexto o idioma porque no hay modelo; esas advertencias aplican a Wan 2.2 y deben consultarse en su documentación original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-40-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1Z9tEzKE4x/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=CgdaluSwWbg
- Companion escrito en DEV.to: https://dev.to/ai-ksk/wan-22-native-first-last-frame-two-i2v-models-121-frames-and-eight-steps-493i
- Plataforma de API 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
