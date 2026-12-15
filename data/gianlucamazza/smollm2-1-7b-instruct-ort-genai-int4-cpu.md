# gianlucamazza/SmolLM2-1.7B-Instruct-ort-genai-int4-cpu

## Resumen

SmolLM2-1.7B-Instruct-ort-genai-int4-cpu es una exportación cuantizada a int4 en formato ONNX del modelo HuggingFaceTB/SmolLM2-1.7B-Instruct, preparada para ejecutarse con la librería ONNX Runtime GenAI sobre el execution provider de CPU. No es un modelo nuevo ni ha sido ajustado: todos los pesos y el entrenamiento pertenecen al equipo SmolLM de Hugging Face, y este repositorio contiene únicamente una copia convertida y cuantizada a enteros de 4 bits para reducir el tamaño del archivo y permitir inferencia en procesadores convencionales sin GPU.

El artefacto está pensado para desarrolladores que quieren probar un modelo instruct de 1.7B parámetros con ONNX Runtime GenAI en CPU sin ejecutar la conversión por sí mismos. Forma parte del catálogo del proyecto xllama (entrada `smollm2-1.7b-cpu-int4`, release `models-v1`), una aplicación MIT que ejecuta modelos pequeños en consolas Xbox Series X|S en modo desarrollador. El contexto configurado en `genai_config.json` es de 8192 tokens y el repositorio ocupa 1.5 GB, con un único `model.onnx` fusionado de 1 474 861 442 bytes.

Su relevancia radica en que demuestra un flujo de despliegue de LLM en CPU con cuantización int4 y ONNX Runtime GenAI, con métricas publicadas de throughput en hardware de consola, lo que resulta útil como referencia para entornos sin acelerador gráfico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de SmolLM2-1.7B-Instruct); exportada a ONNX |
| Parametros totales | 1.7B (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (según `genai_config.json`) |
| Tipos de cuantizacion | int4 (pesos en enteros de 4 bits) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (archivo único `model.onnx`, sin `.onnx.data` externo) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM2-1.7B-Instruct, un transformer decoder-only de 1.7B parámetros entrenado por el equipo SmolLM de Hugging Face. Este repositorio no aporta entrenamiento adicional: es una conversión de los pesos del modelo base a ONNX y su cuantización a int4 mediante el builder de ONNX Runtime GenAI con el patrón CPU int4 (`python3 -m onnxruntime_genai.models.builder -m HuggingFaceTB/SmolLM2-1.7B-Instruct -o <OUT> -p int4 -e cpu`), seguida de la fusión de datos externos en un único `model.onnx` con `scripts/merge_onnx_external_data.py`.

La receta exacta de conversión es inferida del repositorio y no está registrada; tampoco se registra la revisión upstream de Hugging Face utilizada como entrada. La versión de ONNX Runtime GenAI fijada en el build de xllama es 0.14.1 (`a30f479af016cb098688726831a9acbb8d19f0b2`), mientras que las versiones del builder CLI, torch, transformers y onnx empleadas no están documentadas. No se publica evaluación de calidad de esta cuantización concreta.

## Capacidades

- Generación de texto en inglés con instrucciones (modelo instruct).
- Razonamiento y respuesta a preguntas de propósito general heredados de SmolLM2-1.7B-Instruct.
- Generación de código y tareas matemáticas básicas propias del modelo base.
- Ejecución en CPU mediante ONNX Runtime GenAI, sin requerir GPU.
- Inferencia con contexto de hasta 8192 tokens.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Prototipado de pipelines de generación de texto en CPU: permite validar integraciones con ONNX Runtime GenAI en equipos sin GPU antes de escalar a modelos mayores o a aceleradores.
- Despliegue en dispositivos de bajo consumo: el formato int4 y el execution provider CPU facilitan ejecutar un modelo instruct de 1.7B en portátiles, mini-PC o consolas en modo desarrollador, como demuestra el uso en xllama sobre Xbox Series S.
- Asistentes locales de texto en inglés: para resúmenes, reescritura o respuesta a preguntas en aplicaciones de escritorio donde no se quiere depender de la nube.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la pérdida de calidad de int4 frente a fp16/bf16 en tareas concretas antes de adoptar una cuantización en producción.
- Generación de texto por lotes en servidores sin GPU: con 8192 tokens de contexto y un peso de ~1.4 GB, encaja en entornos con RAM limitada donde el throughput de 21 tok/s en decode puede ser suficiente para tareas offline.
- Educación y experimentación: útil para estudiar el flujo completo de exportación ONNX, cuantización int4 y ejecución con ONNX Runtime GenAI sin necesidad de infraestructura GPU.
- Integración en aplicaciones de consola o embebidas: el proyecto xllama lo emplea como entrada de catálogo para ejecutar modelos pequeños en Xbox Series X|S en modo desarrollador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor indica explícitamente que no hay evaluación de calidad publicada para esta cuantización.

Sí se publican métricas de throughput medidas en Xbox Series S (campaña `2026-11-15-remeasure-1533`, fila de resumen de SmolLM2-1.7B int4 ORT-GenAI CPU en `docs/benchmarks.md`):

| Metrica | Valor |
|---|---|
| Prefill (tok/s) | 61.1 |
| Decode (tok/s) | 21.0 |
| Decode min–max (n=3) | 20.8–21.7 |
| RAM pico (MiB) | 2324 |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en modo CPU; el modelo ocupa ~1.4 GB en disco (`model.onnx`) y el pico de RAM medido en Xbox Series S es de 2324 MiB.
- GPU recomendadas: no se documentan; el artefacto está orientado al execution provider de CPU de ONNX Runtime GenAI.
- Cabe en consumer GPU: no se proporcionan datos de ejecución en GPU para este artefacto concreto.
- Opciones de despliegue: ONNX Runtime GenAI (versión fijada 0.14.1 en el build de xllama). No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI para este repositorio.
- Latencia y throughput estimados: 61.1 tok/s en prefill y 21.0 tok/s en decode sobre Xbox Series S (CPU), con pico de 2324 MiB de RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-1.7B-Instruct-ort-genai-int4-cpu (este) | 1.7B | 8192 | ONNX int4, CPU | Apache 2.0 | Hugging Face Hub, release `models-v1` de xllama |
| HuggingFaceTB/SmolLM2-1.7B-Instruct (base) | 1.7B | no disponible en esta ficha | safetensors fp16/bf16 | Apache 2.0 | Hugging Face Hub |
| Otras exportaciones ONNX de SmolLM2-1.7B | 1.7B | variable | ONNX (fp16/int8/int4) | Apache 2.0 | Hugging Face Hub (no verificadas en esta búsqueda) |

La comparación directa con alternativas de la misma categoría (exportaciones ONNX int4 para CPU de modelos de ~1.7B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Experimental: no se ha publicado evaluación de calidad de esta cuantización int4; es esperable cierta pérdida de calidad frente al modelo original en fp16/bf16. Conviene validar las salidas en la tarea concreta antes de usarlo en producción.
- El modelo base está entrenado principalmente en inglés; las salidas en otros idiomas pueden ser inexactas o sesgadas.
- Riesgo de alucinación y sesgos heredados del modelo base, según su model card.
- La revisión upstream de Hugging Face usada como entrada de conversión no está registrada, lo que dificulta la trazabilidad exacta del artefacto.
- La receta de conversión es inferida y no está documentada; las versiones de builder CLI, torch, transformers y onnx no se registran.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el autor recomienda precaución por la falta de evaluación de calidad de la cuantización.
- El uso en consola está limitado a Xbox Series X|S en modo desarrollador y no es un sustituto directo de títulos de Store o juegos; el proyecto xllama no está afiliado ni respaldado por Microsoft ni por Hugging Face.
- Solo se ha medido en Xbox Series S; no hay datos de rendimiento en otras plataformas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gianlucamazza/SmolLM2-1.7B-Instruct-ort-genai-int4-cpu
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- ONNX Runtime GenAI: https://github.com/microsoft/onnxruntime-genai
- Proyecto xllama: https://github.com/gianlucamazza/xllama
