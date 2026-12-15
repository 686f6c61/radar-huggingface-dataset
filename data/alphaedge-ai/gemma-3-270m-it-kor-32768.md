# alphaedge-ai/gemma-3-270m-it-kor-32768

## Resumen

`alphaedge-ai/gemma-3-270m-it-kor-32768` es una version recortada (trimmed) del modelo `google/gemma-3-270m-it` de Google, optimizada para coreano mediante la reduccion del vocabulario de 262.144 a 32.768 tokens. El autor del derivado es la organizacion `alphaedge-ai`, que aplica la tecnica de trimming documentada por Hugging Face para eliminar los tokens poco frecuentes en el idioma objetivo y reconstruir las matrices de embeddings y de salida.

El resultado es un modelo de 121.297.536 parametros frente a los 268.098.176 del original, lo que supone una reduccion del 54,76 % en tamano y del 87,50 % en vocabulario. El modelo conserva la arquitectura `gemma3_text` del original (transformer decoder-only con atencion por ventanas deslizantes y atencion global intercaladas) y la licencia Gemma. Es relevante porque demuestra que se puede reducir drasticamente la huella de memoria de un modelo pequeno sin reentrenar desde cero, a costa de perder cobertura multilingue.

El modelo esta pensado para despliegues en coreano con recursos muy limitados, ya que el repositorio ocupa 0,2 GB y puede ejecutarse en CPU o en GPUs de gama baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 text (transformer decoder-only, `gemma3_text`) |
| Parametros totales | 121.297.536 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el nombre del modelo sugiere 32.768 tokens, pero no se confirma en la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el modelo base admite cuantizacion estandar de transformers) |
| Idiomas soportados | Coreano (`ko`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un derivado por trimming de `google/gemma-3-270m-it`. No se ha entrenado desde cero: se parte de los pesos del modelo base de Google (arquitectura `gemma3_text`, transformer decoder-only con atencion local por ventanas deslizantes y capas de atencion global, segun el informe tecnico de Gemma 3, arXiv:2503.19786) y se reduce el vocabulario de 262.144 a 32.768 tokens. Las matrices de embeddings de entrada y de proyeccion de salida se recortan a las filas correspondientes a los tokens conservados.

La seleccion de tokens se realiza mediante mineria sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, que determina que tokens del vocabulario original son relevantes para el coreano y elimina el resto. No se indica en la model card si hubo ajuste fino posterior al recorte, ni el numero de tokens de entrenamiento adicionales, ni el uso de RLHF o DPO. El modelo base `gemma-3-270m-it` es una version instruction-tuned de la familia Gemma 3, por lo que hereda el formato de chat y el comportamiento conversacional del original.

## Capacidades

- Generacion de texto conversacional en coreano mediante plantilla de chat (`apply_chat_template`).
- Razonamiento basico y respuesta a instrucciones heredados del modelo base instruction-tuned.
- Generacion de codigo y matematicas basicas (capacidad heredada del modelo base, no verificada en la model card).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al coreano; el autor advierte explicitamente de que el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens poco frecuentes en el idioma seleccionado.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Clasificacion y etiquetado de texto en coreano en entornos con poca memoria: el modelo ocupa 0,2 GB en disco y 121 millones de parametros, por lo que puede cargarse en CPU o en GPUs integradas para tareas de inferencia por lotes.
- Chatbot de atencion al cliente en coreano: el formato de chat heredado del modelo instruction-tuned permite gestionar conversaciones multi-turno con `apply_chat_template`; la ventana de contexto no esta confirmada, pero el nombre del modelo sugiere 32.768 tokens.
- Filtrado y moderacion de contenido en coreano: al ser un modelo pequeno y rapido, puede usarse como clasificador de primera linea para descartar texto antes de enviarlo a un modelo mayor.
- Generacion de resumenes y respuestas cortas en coreano: adecuado para tareas de longitud limitada donde la latencia y el coste importan mas que la calidad maxima.
- Prototipado e investigacion sobre trimming de vocabularios: sirve como referencia reproducible para estudiar el impacto del recorte de vocabulario en el rendimiento por idioma.
- Despliegue en dispositivos edge o entornos sin GPU: el tamano reducido permite ejecutar el modelo en portatiles, Raspberry Pi o contenedores con poca RAM.
- Extraccion de informacion estructurada en coreano: tareas de parsing de entidades o campos en textos coreanos con requisitos de privacidad que impiden usar APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de tamano (vocabulario y parametros) y afirma que el modelo "deberia rendir de forma similar al original" en coreano, sin cifras que lo respalden.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp16 (121 millones de parametros x 2 bytes) mas el coste de la cache KV; en cuantizacion de 8 bits o 4 bits baja de 0,25 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; no requiere A100 ni H100.
- Cabe en GPU de consumo: si, en cualquier GPU consumer (RTX 3060, RTX 4090, GTX 1650, incluso iGPUs con memoria compartida).
- Opciones de despliegue: `transformers` (libreria indicada en la model card), `text-generation-inference` (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub), y en principio `llama.cpp`, `Ollama` o `vLLM` si se convierte a GGUF o se sirve con transformers; no se confirma en la model card.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Idiomas | Licencia |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-270m-it-kor-32768` | 121.297.536 | 32.768 | No disponible | Coreano | Gemma |
| `google/gemma-3-270m-it` | 268.098.176 | 262.144 | No disponible | Multilingue | Gemma |
| Otros derivados trimmed de Gemma 3 270M | No disponible | No disponible | No disponible | Segun derivado | Gemma |

El modelo comparado mas directo es su base `google/gemma-3-270m-it`: mismo linaje, misma licencia, pero con la mitad de parametros y un octavo del vocabulario, a cambio de perder cobertura multilingue. No se dispone de datos de benchmarks para comparar el rendimiento real frente al original.

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del coreano: el autor advierte de que los tokens poco frecuentes en coreano se eliminaron del vocabulario, por lo que el modelo puede fallar al tokenizar o generar texto en otros idiomas.
- Sesgos conocidos: hereda los sesgos del modelo base `google/gemma-3-270m-it`; no se documentan analisis de sesgo especificos para este derivado.
- Riesgo de alucinacion: al ser un modelo de 121 millones de parametros, la probabilidad de generar contenido incorrecto o inventado es alta en tareas de conocimiento factual.
- Restricciones de licencia: el uso esta sujeto a los Gemma Terms of Use; es necesario revisar las condiciones de uso comercial y las clausulas de redistribucion antes de desplegarlo en produccion. El modelo no esta afiliado ni respaldado por Google.
- Caveat de produccion: no se documentan evaluaciones de calidad, seguridad ni robustez para este derivado concreto; la afirmacion de que rinde "de forma similar al original" no esta respaldada con datos.
- Contexto: la longitud de contexto no se confirma en la model card, aunque el nombre del modelo sugiere 32.768 tokens.
- Datos de entrenamiento: no se indica si hubo ajuste fino tras el trimming, lo que dificulta estimar el impacto real del recorte en la calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-kor-32768
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Blog de introduccion a trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
