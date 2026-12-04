# HanzoHuang/Qwen3-VL-8B-Instruct-RKLLM

## Resumen

Qwen3-VL-8B-Instruct-RKLLM es una conversión del modelo multimodal Qwen3-VL-8B-Instruct de Alibaba Qwen al formato RKLLM, pensada para ejecutarse sobre la NPU del SoC Rockchip RK3588. El autor de la conversión es HanzoHuang, que utiliza el RKLLM Toolkit 1.3.1 para generar los artefactos de pesos y el encoder de visión en formato propietario de Rockchip (.rkllm y .rknn). El modelo base resuelve tareas de image-text-to-text, es decir, razonamiento conjunto sobre imágenes y texto.

La relevancia de esta ficha es acotada pero concreta: permite desplegar un modelo de visión-lenguaje de 8B parámetros en hardware de borde (edge) basado en RK3588, sin GPU dedicada, con cuantización W8A8 repartida en tres núcleos NPU. El contexto máximo queda limitado a 8192 tokens, muy por debajo del modelo original, y el paquete incluye tanto el modelo de lenguaje como el encoder visual de 448×448.

Se trata de un artefacto de despliegue, no de un modelo entrenado desde cero: hereda pesos, tokenizador y comportamiento del Qwen3-VL-8B-Instruct original bajo licencia Apache 2.0, y añade las restricciones propias del runtime RKLLM y del hardware RK3588.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje) del modelo base Qwen3-VL-8B-Instruct, convertido a formato RKLLM para NPU Rockchip |
| Parametros totales | 8B (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 8192 tokens (runtime context 8192) |
| Tipos de cuantizacion | W8A8 (activaciones y pesos a 8 bits), distribuido en tres núcleos NPU |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .rkllm (modelo de lenguaje, 8.26 GiB) y .rknn (encoder de visión, 1.11 GiB) |
| Toolkit de conversion | RKLLM Toolkit 1.3.1 |
| Runtime requerido | RKLLM Runtime 1.3.1 |
| Hardware objetivo | Rockchip RK3588 (tres núcleos NPU) |
| Encoder de vision | 448×448, salidas de embeddings proyectados y tres salidas DeepStack |
| Tamano del repo | 10.1 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-VL-8B-Instruct, un transformer multimodal que procesa imágenes y texto de forma conjunta. La conversión a RKLLM no altera la arquitectura lógica del modelo, sino que transforma los pesos y el grafo para que puedan ejecutarse en la NPU del RK3588. El paquete separa dos componentes: el modelo de lenguaje en formato .rkllm (8.26 GiB) y el encoder de visión en formato .rknn (1.11 GiB), que expone los embeddings proyectados de la imagen y tres salidas DeepStack.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, ya que la model card de esta conversión no los detalla y solo referencia el modelo base. La innovación técnica destacable de esta ficha es el propio proceso de conversión y cuantización: W8A8 sobre tres núcleos NPU, con `embed_flash=1` y contexto de 8192 tokens validado en placa. El autor indica que una compilación anterior con cinco salidas del encoder fallaba en la petición de imagen y fue sustituida por el encoder de 448×448 incluido en este bundle.

## Capacidades

- Generación de texto y razonamiento sobre prompts textuales, validado en placa con contexto de 8192 tokens.
- Comprensión de imágenes y respuesta a preguntas sobre ellas (image-text-to-text), mediante el encoder visual de 448×448.
- Razonamiento multimodal combinado: el encoder expone embeddings proyectados y tres salidas DeepStack para integrarse en el flujo del modelo de lenguaje.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para esta conversión.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking u otras capacidades especiales: no disponible en la información proporcionada para esta conversión.

## Casos de uso

- Visión artificial en dispositivos de borde: el modelo puede ejecutarse íntegramente en la NPU del RK3588 para responder preguntas sobre imágenes capturadas por cámaras locales, sin enviar datos a la nube, gracias al encoder visual de 448×448 y a la cuantización W8A8.
- Inspección visual en entornos industriales: integrado en un equipo con RK3588, permite describir o clasificar imágenes de producto o de línea de montaje en tiempo real, con contexto de 8192 tokens para incluir instrucciones y resultados previos.
- Asistentes de accesibilidad embebidos: un dispositivo portátil con RK3588 puede describir escenas o leer texto de imágenes para usuarios con discapacidad visual, ejecutando el modelo de forma local.
- Automatización documental en el borde: extracción de información de capturas o fotos de documentos (formularios, etiquetas, recibos) sin conexión, aprovechando la capacidad image-text-to-text y el contexto de 8192 tokens para procesar varias páginas o instrucciones en una misma sesión.
- Kioscos y terminales interactivas: atención al usuario con entrada de imagen y texto en un terminal con RK3588, donde el modelo responde a consultas sobre productos mostrados o documentos presentados.
- Prototipado e investigación en IA de borde: banco de pruebas para evaluar el rendimiento de un VLM de 8B en NPU de bajo consumo, comparando latencia y calidad frente a despliegues en GPU, con el bundle .rkllm/.rknn y el runtime 1.3.1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta comprobaciones funcionales en placa (prompts de texto y pregunta sobre imagen superadas con contexto 8192 y `embed_flash=1`), sin métricas de calidad ni de latencia.

## Requisitos de hardware

- Hardware objetivo: SoC Rockchip RK3588 con NPU de tres núcleos; el modelo se distribuye en tres núcleos NPU con cuantización W8A8.
- VRAM: no aplica; el modelo se ejecuta en la NPU y en la memoria del sistema del RK3588, no en VRAM de GPU.
- GPU recomendadas: no aplica para este artefacto; requiere RK3588. Para el modelo base Qwen3-VL-8B-Instruct en GPU se necesitarían tarjetas con suficiente memoria, pero esa información no se detalla en la model card de esta conversión.
- Cabe en GPU de consumo: no aplica en formato RKLLM; el artefacto está pensado para NPU Rockchip.
- Opciones de despliegue: RKLLM Runtime 1.3.1 sobre RK3588, con guía de runtime en Docker publicada por el autor (rkllm-docker). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Almacenamiento: el bundle ocupa aproximadamente 9.37 GiB (8.26 GiB del modelo de lenguaje más 1.11 GiB del encoder de visión); el repositorio completo son 10.1 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-8B-Instruct-RKLLM (esta ficha) | 8B | 8192 | .rkllm + .rknn / NPU RK3588 | Apache 2.0 | Hugging Face (HanzoHuang) |
| Qwen3-VL-8B-Instruct (modelo base) | 8B | no disponible en la información proporcionada | safetensors / GPU | Apache 2.0 | Hugging Face (Qwen) |
| Otras conversiones RKLLM de VLMs | no disponible | no disponible | .rkllm / RK3588 | no disponible | no disponible |

No se dispone de datos de rendimiento comparado entre estas opciones en la información proporcionada; la comparativa se limita a parámetros, contexto, formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Contexto limitado a 8192 tokens, inferior al del modelo base; prompts o imágenes con instrucciones extensas pueden truncarse.
- La cuantización W8A8 puede degradar la calidad respecto a los pesos originales en precisión completa; no se han publicado evaluaciones de esa pérdida.
- El artefacto depende de RKLLM Runtime 1.3.1 y del hardware RK3588; no es portable a GPU ni a otros runtimes sin reconversión.
- El encoder de visión está fijado a 448×448; imágenes de mayor resolución pueden requerir preprocesado y perder detalle.
- Una compilación anterior del encoder (cinco salidas) fallaba en peticiones de imagen; debe usarse el bundle actual con el encoder de tres salidas DeepStack.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento multilingüe específico de esta conversión; se heredan los del modelo base, no documentados aquí.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue está condicionado por las licencias y términos del runtime y toolkit de Rockchip.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; se trata de un artefacto reciente y poco validado por la comunidad.
- Verificar la integridad de los ficheros con la lista SHA-256 incluida antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HanzoHuang/Qwen3-VL-8B-Instruct-RKLLM
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Guía de runtime RKLLM en Docker del autor: https://github.com/Hanzo-Huang/rkllm-docker
- Lista SHA-256 del bundle: v1.3.1-8k/SHA256SUMS (dentro del repositorio)
- Pesos del modelo de lenguaje: v1.3.1-8k/RK3588/Qwen3-VL-8B-Instruct_RK3588_w8a8.rkllm
- Encoder de visión: v1.3.1-8k/RK3588/Qwen3-VL-8B-Instruct_vision_RK3588.rknn
