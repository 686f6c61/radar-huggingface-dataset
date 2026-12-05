# litert-community/Inkling-2-Mini

## Resumen

Inkling-2-Mini es un modelo multimodal de tipo vision-language desarrollado por Thinking Machines, distribuido originalmente en el repositorio `thinkingmachines/Inkling-2-Mini`. La versión aquí descrita es una conversión realizada por la comunidad `litert-community` al formato LiteRT-LM, el runtime de Google para ejecutar modelos de lenguaje en dispositivo (on-device). El modelo acepta entradas de texto e imagen y emplea una arquitectura de mezcla de expertos (MoE), según las etiquetas del repositorio.

Esta conversión resuelve el problema de desplegar un modelo multimodal en hardware local sin depender de infraestructura en la nube, ofreciendo dos artefactos: uno optimizado para GPU (cuantización mixta int4) de 20,17 GB y otro para CPU (int8) de 27,74 GB. Ambos se ejecutan mediante LiteRT-LM, lo que permite inferencia local en equipos de escritorio con suficiente memoria.

La relevancia actual radica en su enfoque on-device con soporte de visión y modo de razonamiento (thinking), aunque con limitaciones notables: una ventana de contexto de solo 4.096 tokens y requisitos de memoria que lo sitúan fuera del alcance de teléfonos móviles convencionales. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), multimodal vision-language (según etiquetas del repositorio; detalles de capas y configuración no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens (una imagen consume 256 tokens) |
| Tipos de cuantizacion | int4 mixta (GPU), int8 (CPU) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`) |
| Tamano del repositorio | 47,9 GB |
| Entrada multimodal | Texto e imagen (resolución interna 640 × 640) |

## Arquitectura y entrenamiento

El modelo base es `thinkingmachines/Inkling-2-Mini`, descrito en las etiquetas como una arquitectura MoE (mezcla de expertos) con pipeline `image-text-to-text`, lo que indica un transformer multimodal con codificador de visión integrado. No se dispone de información sobre el número de parámetros totales o activos, la composición del dataset de entrenamiento, el número de tokens procesados ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones como decodificación especulativa o atención lineal.

La contribución técnica de esta versión concreta es la conversión a LiteRT-LM con dos perfiles de cuantización: int4 mixta para GPU (WebGPU) e int8 para CPU (XNNPACK). El runtime procesa las imágenes redimensionándolas a 640 × 640 píxeles sin preservar la relación de aspecto, y el modelo expone un modo de razonamiento cuyas trazas se delimitan con etiquetas think entre corchetes. La conversión preserva la fidelidad respecto al modelo original según las pruebas incluidas en la model card.

## Capacidades

- Generación de texto con modo de razonamiento explícito (etiquetas think).
- Comprensión de imágenes: descripción de escenas, lectura de texto en imágenes (OCR básico verificado con un recibo de 16 líneas) y respuesta a preguntas sobre contenido visual.
- Conversaciones multi-turno (verificado hasta 3 turnos en las pruebas del autor).
- Respuesta a preguntas de conocimiento general y tareas de texto corto.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado más allá del modo de pensamiento.

## Casos de uso

- Asistente local de descripción de imágenes: el modelo puede analizar fotografías y generar descripciones detalladas en el dispositivo, útil en aplicaciones de accesibilidad o catalogación de imágenes sin enviar datos a la nube.
- Extracción de información de documentos escaneados: la capacidad de lectura de texto en imágenes (15 de 16 líneas correctas en un recibo de prueba) permite digitalizar tickets, facturas o formularios en flujos locales.
- Procesamiento de imágenes con privacidad estricta: al ejecutarse on-device mediante LiteRT-LM, es adecuado para entornos sanitarios, legales o industriales donde las imágenes no pueden salir del equipo.
- Preguntas y respuestas sobre capturas de pantalla: con 4.096 tokens de contexto y 256 tokens por imagen, puede responder sobre el contenido de una o varias capturas en aplicaciones de soporte técnico.
- Prototipado de aplicaciones multimodales de escritorio: desarrolladores que necesiten integrar visión y texto en una app local pueden usar los archivos int8 (CPU) o int4 (GPU) con el runtime de Google sin gestionar servidores.
- Análisis de imágenes en estaciones de trabajo con GPU de consumo alta: el archivo GPU de 20,17 GB cabe en tarjetas con 24 GB o más, permitiendo inferencia visual local a 8,64 tok/s de decodificación.
- Moderación o anotación asistida de contenido visual: para clasificar y describir lotes pequeños de imágenes en pipelines locales con requisitos de latencia moderados.

## Benchmarks y rendimiento

Rendimiento medido en un Apple M4 Max (128 GB, macOS 27.0) con LiteRT-LM 0.19.2, prompt de texto de 1.024 tokens y 256 tokens generados, mediana de 3 procesos:

| Archivo | Backend | Prefill (tok/s) | Decodificación (tok/s) | Tiempo hasta primer token | Creación del motor |
|---|---|---:|---:|---:|---:|
| GPU (int4 mixta) | GPU (WebGPU) | 84,89 | 8,64 | 12,18 s | 10,528–11,937 s |
| int8 | GPU (WebGPU) | 84,82 | 7,23 | 12,21 s | 2,442–3,214 s |
| int8 | CPU (XNNPACK, hilos por defecto) | 40,46 | 3,36 | 25,61 s | 0,445–0,935 s |

Precisión relativa al modelo original del autor:

| Prueba | GPU/int4 en GPU | int8 en GPU | int8 en CPU |
|---|---|---|---|
| 12 preguntas cortas de texto: respuesta correcta | 12/12 | 12/12 | 12/12 |
| Mismos 12: todos los tokens a menos de 1,0 logit del token principal del original | 11/12 | 12/12 | 12/12 |
| 3 imágenes: todos los tokens a menos de 1,0 logit del original | 3/3 | 3/3 | 3/3 |
| Recibo con 16 líneas de texto: líneas encontradas en la respuesta | 15/16 | 14/16 | 15/16 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada en inferencia: 16,53–16,54 GB de pico con prompt de texto de 1.024 tokens (archivo GPU en GPU); unos 11 GB con int8 en GPU; 9,15 GB con int8 en CPU. Con una imagen y pregunta corta: 22,60–22,63 GB (GPU/int4 en GPU), 16,54–16,60 GB (int8 en GPU) y 4,76–4,86 GB (int8 en CPU).
- Espacio en disco: el archivo GPU más sus cachés ocupa 34,46 GB; el int8 más cachés de CPU, 54,77 GB.
- GPU recomendadas: el archivo GPU de 20,17 GB requiere al menos 24 GB de memoria gráfica para el caso de imagen (pico de 22,6 GB); tarjetas como RTX 4090 (24 GB), RTX 5090, A100 o H100 son adecuadas. El archivo int8 puede ejecutarse en GPU con unos 17 GB de memoria.
- ¿Cabe en GPU de consumo? Sí, en tarjetas de 24 GB o más para el archivo GPU; el int8 en CPU requiere unos 10 GB de RAM, viable en equipos de escritorio modernos.
- No cabe en teléfonos: ambos archivos superan los 12 GB de memoria de un Snapdragon Galaxy S26, según el autor.
- Opciones de despliegue: LiteRT-LM 0.19.2 (probado) y 0.20.0 (mismo resultado en GPU); backends GPU (WebGPU) y CPU (XNNPACK). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; decodificación de 8,64 tok/s en GPU (int4) y 3,36 tok/s en CPU (int8) sobre M4 Max. La velocidad sigue en ajuste según el autor.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría (vision-language on-device con MoE) ni sus especificaciones, por lo que no es posible establecer una comparación rigurosa sin inventar cifras.

## Limitaciones y advertencias

- Contexto muy limitado: 4.096 tokens en total, de los cuales una imagen consume 256. Los prompts más largos fallan con `RuntimeError: INVALID_ARGUMENT` y, además, el proceso termina con código 0, por lo que el fallo solo se detecta en la salida.
- Redimensionado forzado de imágenes a 640 × 640 sin preservar proporciones: las imágenes no cuadradas se deforman; es necesario rellenarlas a un cuadrado antes de la inferencia.
- El archivo GPU no se ha probado en CPU y su velocidad en CPU no está medida; para CPU debe usarse el archivo int8.
- No probado en teléfonos ni en otros equipos distintos del Apple M4 Max de referencia.
- Riesgo de alucinación: no cuantificado en la información disponible; el modo de razonamiento puede producir trazas internas que conviene filtrar.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y la conversión deben citarse según los términos de la licencia; verificar las condiciones del modelo original de Thinking Machines.
- Fidelidad de cuantización: el archivo GPU/int4 mostró 11/12 coincidencias estrictas con el original en preguntas de texto, frente a 12/12 del int8; para tareas sensibles a la precisión, preferir int8.
- Latencia alta en CPU (3,36 tok/s) y tiempo hasta el primer token de 25,61 s, poco adecuados para aplicaciones interactivas en tiempo real.

## Enlaces

- Repositorio Hugging Face de la conversión: https://huggingface.co/litert-community/Inkling-2-Mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Archivo GPU (int4 mixta): https://huggingface.co/litert-community/Inkling-2-Mini/blob/main/Inkling-2-Mini_mixed_int4_gpu.litertlm
- Archivo CPU (int8): https://huggingface.co/litert-community/Inkling-2-Mini/blob/main/Inkling-2-Mini_int8.litertlm
- Imagen de ejemplo usada en las pruebas: https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/pipeline-cat-chonk.jpeg
