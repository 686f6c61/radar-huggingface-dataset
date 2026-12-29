# JasonYANG170/Qwen3.5-4B-Intel-NPU

## Resumen

Qwen3.5-4B-Intel-NPU es un paquete de empaquetado para inferencia híbrida en Intel NPU y CPU, derivado del modelo multimodal Qwen/Qwen3.5-4B. Lo publica el usuario JasonYANG170 en Hugging Face y combina pesos convertidos a FP16 (298 capas de proyección), pesos de host, grafos OpenVINO IR y un script de inferencia en Python, sin necesidad de descargar el modelo base por separado.

El problema que resuelve es permitir ejecutar un modelo multimodal de tipo image-text-to-text sobre hardware Intel con unidad NPU, delegando las multiplicaciones matriciales principales de las redes visual y de lenguaje a la NPU mientras la CPU se encarga del preprocesado, embeddings, estados de atención, normalización y salida de vocabulario. Es relevante para desarrolladores que quieren evaluar despliegues locales de modelos de 4B parámetros en portátiles o equipos con NPU integrada sin depender de GPUs dedicadas.

La ficha se basa únicamente en la información pública disponible del repositorio; el autor indica que no se han realizado pruebas de inferencia extremo a extremo en su máquina, por lo que las cifras de rendimiento y requisitos deben tratarse como orientativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal image-text-to-text derivada de Qwen3.5-4B (no se detalla la arquitectura interna en la ficha) |
| Parametros totales | No disponible (el nombre indica 4B, dato no verificado en la ficha) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (298 capas de proyección convertidas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, OpenVINO IR, ficheros de host (repo de 9,1 GB) |

## Arquitectura y entrenamiento

El paquete se construye a partir de Qwen/Qwen3.5-4B y no documenta un entrenamiento propio: es una conversión de pesos y grafo de inferencia para Intel NPU. Los grafos OpenVINO IR del directorio `ir` contienen las multiplicaciones matriciales en FP16 y se reutilizan según las dimensiones de entrada y salida; un fichero `npu.json` mapea los pesos a las matrices de proyección de los shards. Las operaciones principales de proyección y feed-forward de las redes visual y de lenguaje se delegan a la NPU, mientras que la CPU ejecuta preprocesado, embeddings, estados de atención, normalización y proyección final de vocabulario.

El procesamiento se realiza en bloques de 64 posiciones o en posiciones individuales durante la generación. La ejecución debe lanzarse a través de `run.py`, ya que una carga estándar con Transformers no activa la NPU automáticamente. El script fuerza el dispositivo NPU y falla si no puede compilar el grafo, sin recurrir silenciosamente a CPU para las proyecciones. No hay información sobre datos de entrenamiento, RLHF/DPO, decodificación especulativa ni otras innovaciones del modelo base en la información proporcionada.

## Capacidades

- Generación de texto a partir de imagen y texto (pipeline image-text-to-text).
- Descripción de imágenes y conversación multimodal guiada por prompt de texto.
- Ejecución híbrida NPU + CPU mediante OpenVINO IR.
- Aceleración de multiplicaciones matriciales principales de redes visual y de lenguaje en NPU Intel.
- Modo conversacional (tag `conversational`).
- Soporte de tool calling, agentes, razonamiento multi-paso o thinking mode: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Descripción local de imágenes en portátiles con NPU Intel: usar `run.py input.png --prompt "..."` permite obtener descripciones en equipo sin GPU dedicada, aprovechando la NPU para las proyecciones pesadas.
- Prototipado multimodal en entornos de desarrollo con CPU y NPU híbridas: útil para validar pipelines image-text-to-text antes de pasar a producción, sin depender de descargas del modelo base.
- Asistentes de accesibilidad en cliente: integración en aplicaciones de escritorio que describen capturas o fotos para usuarios con discapacidad visual, ejecutándose localmente con privacidad de datos.
- Clasificación y anotación asistida de imágenes en flujos internos: generar etiquetas o resúmenes textuales de lotes de imágenes en equipos de oficina con NPU.
- Evaluación de hardware Intel para despliegues de IA: medir en NPU y CPU el rendimiento de un modelo de tamaño 4B como referencia para decidir arquitecturas de despliegue.
- Demostraciones y formación técnica: paquete autocontenido con Requirements y script de ejecución, adecuado para talleres sobre inferencia local con OpenVINO sin configurar GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Repo de 9,1 GB; el autor indica que la carga del modelo y los datos intermedios ocupan memoria de host, por lo que se debe reservar suficiente RAM (cantidad exacta no disponible).
- Requiere hardware Intel con NPU y los drivers correspondientes.
- Requiere Python 64 bits entre 3.11 y 3.13.
- No se indica VRAM ni si es compatible con GPU consumer (el paquete está orientado a NPU + CPU, no a GPU dedicada).
- Despliegue mediante OpenVINO IR y el script `run.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles (el autor indica que no hizo pruebas de inferencia extremo a extremo en su máquina).
- La primera carga compila y cachea el OpenVINO IR para la NPU local, lo que añade tiempo de arranque inicial.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Intel-NPU | 4B (según nombre, no verificado) | No disponible | Sin benchmarks | Apache 2.0 | Hugging Face (repo de 9,1 GB) |
| Qwen/Qwen3.5-4B (base) | 4B (según nombre, no verificado) | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Alternativas Intel NPU OpenVINO de 4B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas; la base Qwen/Qwen3.5-4B es el único modelo de referencia conocido.

## Limitaciones y advertencias

- El autor indica explícitamente que no ha realizado pruebas de inferencia extremo a extremo en su máquina; el funcionamiento no está verificado por el publicador.
- La ejecución falla si el grafo no puede compilarse en NPU, sin degradar automáticamente a CPU para las proyecciones; esto puede bloquear equipos con drivers o hardware incompatibles.
- No se activa la NPU si se carga con Transformers estándar: es obligatorio usar `run.py`.
- El modelo base procede de Qwen y no se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas en esta ficha; deben consultarse en la ficha del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de la licencia y los derechos de terceros del modelo base.
- El tamaño del repo (9,1 GB) y el consumo de memoria de host no están cuantificados; planificar despliegues con margen.
- No se especifican cuantizaciones alternativas a FP16 ni formatos GGUF, lo que limita el uso en hardware sin NPU Intel.
- El nombre "4B" no está verificado con el contador de parámetros del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JasonYANG170/Qwen3.5-4B-Intel-NPU
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
