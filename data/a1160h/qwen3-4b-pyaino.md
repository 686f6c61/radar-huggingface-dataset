# a1160h/Qwen3-4B-pyaino

## Resumen

Qwen3-4B-pyaino es una conversión de los pesos del modelo Qwen3-4B de la familia Qwen3 (desarrollada por el equipo Qwen de Alibaba) a un formato común compatible con dos implementaciones de inferencia propias del autor del repositorio, denominadas pyaino y ufiesia. No se trata de un modelo nuevo ni de un fine-tune: los parámetros son los originales de Qwen3-4B, almacenados en bfloat16 en un único fichero pickle (`Qwen3-4B_pyaino_bf16.pkl`) que ambas implementaciones pueden cargar.

El modelo base Qwen3-4B es un transformer denso de 4.000 millones de parámetros con soporte para modos de conversación con razonamiento (thinking) y sin razonamiento (non-thinking), y con capacidad de tool calling y razonamiento multi-paso. Su relevancia aquí es acotada: el repositorio sirve como distribución de pesos para quienes utilicen las librerías pyaino o ufiesia, no como una alternativa generalista de despliegue en ecosistemas estándar (vLLM, llama.cpp, TGI).

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, ocupa 8,0 GB y se publicó el 10 de diciembre de 2026. La licencia declarada es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B) |
| Parametros totales | 4.000 millones (según el modelo base Qwen3-4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en bfloat16 |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Pickle de Python con tensores en bfloat16 (`Qwen3-4B_pyaino_bf16.pkl`) |

## Arquitectura y entrenamiento

La arquitectura corresponde íntegramente a Qwen3-4B: un transformer denso de 4.000 millones de parámetros. El repositorio no documenta detalles de entrenamiento, composición del dataset, número de tokens ni procesos de alineación (RLHF/DPO); toda esa información pertenece al modelo original Qwen/Qwen3-4B y no se reproduce en la model card de esta conversión.

La única innovación técnica atribuible a este repositorio es el formato de empaquetado: los pesos se serializan en un fichero pickle en bfloat16 que comparten las implementaciones pyaino y ufiesia. La model card indica que los programas de conversación correspondientes soportan tanto el modo thinking como el modo non-thinking del modelo base, mediante etiquetas think en la plantilla de chat.

## Capacidades

- Generación de texto y conversación multi-turno heredadas del modelo base Qwen3-4B.
- Modo de razonamiento explícito (thinking) y modo directo (non-thinking), seleccionables en los programas de chat de pyaino y ufiesia.
- Razonamiento multi-paso y soporte de tool calling, según las capacidades del modelo base Qwen3-4B.
- Capacidades multilingües: no detalladas en la información disponible de este repositorio.
- No se documentan capacidades de visión, audio ni otras modalidades en la model card.

## Casos de uso

- Experimentación con implementaciones didácticas de inferencia: el fichero pickle permite cargar Qwen3-4B en pyaino o ufiesia sin depender de transformers, útil para estudiar el funcionamiento interno de un transformer de 4B en Python puro.
- Comparación de modos thinking frente a non-thinking: los programas de ejemplo permiten alternar ambos modos sobre las mismas preguntas y medir diferencias de calidad y latencia.
- Prototipado de asistentes conversacionales locales: con 4.000 millones de parámetros en bfloat16, el modelo cabe en GPU de consumo de gama alta y sirve para pruebas de concepto de chat multi-turno.
- Evaluación de tool calling en entornos controlados: al ejecutarse sobre implementaciones propias, se puede instrumentar fácilmente cada llamada a herramienta generada por el modelo.
- Docencia y formación: el código de pyaino, ufiesia y los programas de ejemplo en GitHub permiten ilustrar paso a paso la carga de pesos, la tokenización y la generación autoregresiva.
- Reproducibilidad de resultados del modelo base: al conservar los pesos originales en bfloat16 sin cuantizar, se pueden reproducir las salidas de Qwen3-4B en un entorno de ejecución alternativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de este repositorio no incluye métricas propias ni referencias a evaluaciones del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8 GB solo para pesos (4.000 millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; el repositorio ocupa 8,0 GB.
- GPU recomendadas: no especificadas por el autor. Por tamaño, el modelo en bfloat16 requiere GPU con al menos 12-16 GB de VRAM para funcionar con comodidad (RTX 4090, RTX 3090, A10, L4); en A100/H100 sobra capacidad.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más de VRAM en bfloat16; con cuantización a 8 bits o 4 bits cabría en tarjetas de 8 GB, aunque este repositorio no distribuye versiones cuantizadas.
- Opciones de despliegue: únicamente las implementaciones pyaino y ufiesia del autor, que cargan el fichero pickle. No se proporcionan pesos en safetensors, GGUF ni formatos compatibles con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato de pesos | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-pyaino (este repo) | 4.000 M | No disponible | Apache 2.0 | Pickle bfloat16 | Solo para pyaino/ufiesia |
| Qwen/Qwen3-4B (original) | 4.000 M | No disponible en esta ficha | Apache 2.0 | Safetensors | Ecosistema estándar (transformers, vLLM, llama.cpp) |
| Alternativas de ~4B (p. ej. Llama 3.2 3B, Gemma 2 2B) | 2.000-4.000 M | No disponible en esta ficha | Licencias propias | Safetensors, GGUF | Ecosistema estándar |

La comparación relevante es frente al Qwen3-4B original: mismos pesos y misma licencia, pero distinto formato de distribución y distinto conjunto de herramientas de despliegue. Frente a otros modelos de tamaño similar, la diferencia principal de este repositorio no está en el modelo sino en el ecosistema de ejecución restringido.

## Limitaciones y advertencias

- El formato pickle no es seguro para cargar desde fuentes no confiables: la deserialización de pickle puede ejecutar código arbitrario. Solo debe cargarse desde el repositorio oficial del autor.
- No es compatible con herramientas estándar de despliegue (vLLM, llama.cpp, Ollama, TGI): requiere los programas pyaino o ufiesia.
- Repositorio sin tracción: 0 descargas y 0 likes, sin evidencia de uso en producción ni de mantenimiento continuado.
- No se documentan idiomas soportados, longitud de contexto ni datos de entrenamiento en la model card; habría que consultar la del modelo base Qwen/Qwen3-4B.
- Riesgo de alucinación y sesgos: los inherentes al modelo base Qwen3-4B, no evaluados en este repositorio.
- Licencia Apache 2.0: permite uso comercial, pero se hereda del modelo original y conviene verificar los términos del repositorio Qwen/Qwen3-4B.
- El nombre del repositorio menciona "pyaino" pero el fichero de pesos es común a pyaino y ufiesia; no hay ficheros separados por implementación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/a1160h/Qwen3-4B-pyaino
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Implementación pyaino: https://github.com/a1160h/pyaino
- Implementación ufiesia: https://github.com/a1160h/ufiesia
- Programas de ejemplo: https://github.com/a1160h/sample
