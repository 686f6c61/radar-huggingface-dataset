# Jinseungjoon/MasterOfTranslate

## Resumen

MasterOfTranslate (MOT) es un modelo de traduccion chino-ingles bidireccional derivado de Qwen3.5-4B mediante fine-tuning con LoRA. Lo desarrolla Jensen Tan (usuario Jinseungjoon de Hugging Face) y se publica en diciembre de 2026 bajo licencia Apache 2.0. Su objetivo es ofrecer traduccion local de calidad entre chino e ingles sin depender de APIs externas.

El modelo parte de una base ya cuantizada a Q4_K_M en formato GGUF, sobre la que se aplica un LoRA de rango 8 y alpha 16, entrenado con PyTorch, Unsloth y PEFT en una NVIDIA GeForce RTX 4060 Laptop GPU de 8 GB. Tras el entrenamiento se fusionan los pesos y se exportan de nuevo a GGUF con llama.cpp b11960. Se distribuyen dos variantes de pesos: Q8_0 (4,48 GB) y BF16 (8,42 GB), ademas de un proyector visual opcional (mmproj-F16.gguf, 0,67 GB).

La relevancia de MOT radica en su enfoque de despliegue local: funciona con llama.cpp, Ollama y un lanzador Python incluido, con una interfaz de traduccion basada en el formato de llaves `{texto}` y modo razonamiento desactivado por defecto. Es un caso de estudio de fine-tuning de bajo coste sobre hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B), fine-tuning LoRA |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (valor usado en los comandos de ejemplo de la model card) |
| Tipos de cuantizacion | Q4_K_M (base de entrenamiento), Q8_0, BF16 (exportacion) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0 y BF16); proyector visual mmproj-F16.gguf |

## Arquitectura y entrenamiento

MOT es un fine-tuning de Qwen3.5-4B, un transformer de 4B de parametros. El proceso parte de una base GGUF ya cuantizada a Q4_K_M, sobre la que se aplica un LoRA con rango 8, alpha 16 y dropout 0, entrenado con PyTorch, Unsloth y PEFT en una RTX 4060 Laptop de 8 GB. Posteriormente se fusionan los pesos y se exportan a GGUF mediante llama.cpp b11960, con conversion de compatibilidad sin MTP donde fue necesario.

Un detalle tecnico importante: la model card advierte explicitamente de que la base de entrenamiento ya estaba cuantizada a Q4_K_M, por lo que la exportacion a BF16 no recupera la precision perdida en esa cuantizacion. El formato BF16 describe unicamente el almacenamiento de los pesos exportados, no la precision original de entrenamiento. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Traduccion bidireccional chino-ingles, con formato de entrada basado en llaves: `{texto}`.
- Generacion de texto conversacional (pipeline `translation`, tag `conversational`).
- Modo razonamiento desactivable mediante el flag `--reasoning off` de llama.cpp.
- Soporte opcional de vision mediante el proyector `mmproj-F16.gguf`, aunque la calidad de traduccion de imagenes no ha sido evaluada.
- Compatibilidad con llama.cpp, llama-server, llama-cli y Ollama.
- Interfaz de API local en loopback (puerto 8080 por defecto) y lanzador `start.py`.
- No se documentan capacidades de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Traduccion local de frases y parrafos chino-ingles: el modelo acepta texto entre llaves y devuelve la traduccion en una sola turno (`-st`), con temperatura 0 para resultados deterministas. Adecuado para entornos sin conexion o con requisitos de privacidad.
- Servicio de traduccion en red local: mediante `llama-server` se expone una API en `127.0.0.1:8080` que puede consumirse desde scripts Python (se incluye `llama_cpp_example.py`), util para integrar traduccion en aplicaciones internas.
- Traduccion por lotes en pipelines de datos: al ejecutarse sobre llama.cpp con contexto de 4096 tokens y temperatura 0, puede procesar documentos o cadenas de texto de forma reproducible en una GPU de consumo.
- Despliegue con Ollama: se incluyen Modelfiles (`Modelfile.Q8`, etc.) para importar el modelo en Ollama 0.40.24 o superior, facilitando su uso en flujos de desarrollo local con `ollama create`.
- Traduccion experimental de imagenes: cargando `mmproj-F16.gguf` junto con Q8_0 se habilita la interfaz web local de llama-server para entrada multimodal, aunque la calidad no esta evaluada y debe tratarse como prototipo.
- Evaluacion comparativa de cuantizaciones: el repo incluye las variantes Q8_0 y BF16 junto con checksums SHA-256 y un directorio `evaluation/`, lo que permite comparar el impacto de la cuantizacion en la calidad de traduccion.
- Fine-tuning de referencia: el modelo sirve como ejemplo reproducible de LoRA sobre una base GGUF cuantizada en hardware de 8 GB, documentado en `TRAINING.md`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye un archivo `benchmark.json` con el estado de evaluacion y un directorio `evaluation/README.md` con experimentos comparativos, pero no se proporcionan cifras concretas (BLEU, COMET, MMLU, etc.) en la informacion disponible. Los unicos resultados observados son respuestas cualitativas de ejemplo en Q8_0 con llama.cpp b11960: `{你好}` devuelve `{Hello}` y `{Good morning.}` devuelve `{早上好。}`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5 GB para Q8_0 y 8,4 GB para BF16, mas memoria adicional en tiempo de ejecucion (la model card indica que los tamanos excluyen la memoria de runtime).
- GPU recomendadas: no se especifican modelos concretos; el entrenamiento se realizo en una NVIDIA GeForce RTX 4060 Laptop GPU de 8 GB.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM para Q8_0; BF16 requiere mas margen.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (probado con 0.40.24), lanzador `start.py` con interfaz web local en `http://127.0.0.1:8080/`.
- Latencia y throughput: no disponibles. La model card solo indica que se limita la generacion a 128 tokens en el ejemplo de linea de comandos y usa `-np 1` (un solo slot) en el servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| MasterOfTranslate | No disponible (base Qwen3.5-4B) | 4096 | zh, en | Apache 2.0 | GGUF |
| Qwen3.5-4B (base) | 4B | No disponible | No disponible | No disponible | No disponible |
| Alternativas de traduccion zh-en | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar MOT con modelos de traduccion especializados (por ejemplo, modelos NLLB o Helsinki-NLP) en parametros, contexto o rendimiento. La unica comparacion directa posible es frente a su modelo base Qwen3.5-4B, del que no se detallan especificaciones en la informacion disponible.

## Limitaciones y advertencias

- La base de entrenamiento estaba cuantizada a Q4_K_M; la variante BF16 no recupera la precision perdida, por lo que su calidad no equivale a un modelo entrenado en BF16.
- La calidad de traduccion de imagenes mediante el proyector visual no ha sido evaluada.
- El formato de entrada requiere envolver el texto en llaves `{...}`, y el modelo puede conservar las llaves en la respuesta.
- El ambito linguistico se limita a chino e ingles; no hay datos sobre otros idiomas.
- El contexto de los ejemplos es de 4096 tokens; no se documenta soporte para ventanas mayores.
- No se documentan capacidades de tool calling ni de agentes, lo que limita su uso en flujos automatizados complejos.
- La model card advierte de que Ollama puede duplicar los pesos en disco al importar, y que el lanzador `start.py` solo ha sido probado en Windows PowerShell (Linux y macOS no estan verificados).
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano del modelo a partir de el.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible, pero al ser un fine-tuning de un modelo general de 4B y con un dataset de entrenamiento no detallado, deben evaluarse antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Jinseungjoon/MasterOfTranslate
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Changelog: https://huggingface.co/Jinseungjoon/MasterOfTranslate/blob/main/CHANGELOG.md
- Evaluacion: https://huggingface.co/Jinseungjoon/MasterOfTranslate/blob/main/evaluation/README.md
- Estado de benchmarks: https://huggingface.co/Jinseungjoon/MasterOfTranslate/blob/main/benchmark.json
- Checksums SHA-256: https://huggingface.co/Jinseungjoon/MasterOfTranslate/blob/main/SHA256SUMS
- Entrenamiento: https://huggingface.co/Jinseungjoon/MasterOfTranslate/blob/main/TRAINING.md
- Lanzador local: https://huggingface.co/Jinseungjoon/MasterOfTranslate/blob/main/start.py
- Ejemplos Python: https://huggingface.co/Jinseungjoon/MasterOfTranslate/blob/main/examples/README.md
- Modelfile Q8 para Ollama: https://huggingface.co/Jinseungjoon/MasterOfTranslate/blob/main/ModelFile/Modelfile.Q8
