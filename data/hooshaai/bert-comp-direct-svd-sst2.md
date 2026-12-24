# Hooshaai/bert-comp-direct-svd-sst2

## Resumen

`Hooshaai/bert-comp-direct-svd-sst2` es un checkpoint de `google-bert/bert-base-uncased` (109.483.778 parametros, 12 capas, dimension oculta D=768) ajustado a GLUE SST-2 y comprimido fisicamente mediante el motor `direct_svd` (`DirectSVDCompressor`) de la libreria NeuralOps. La compresion aplica una factorizacion SVD truncada de bajo rango sobre las capas lineales, con un rango de muestra k=32 que reduce los parametros a 29.859.842 (-72,73 %, ratio de compresion fisica de 3,667x) y el artefacto de pesos a 57,1 MB. Sobre el modelo comprimido se aplico un proceso de "LoRA healing" (adaptadores LoRA de rango r=8, 50 pasos, lr=2e-4, presupuesto de 45 s).

El modelo es un ejemplo de investigacion en compresion de modelos, no un clasificador de sentimiento utilizable en produccion: la precision en la validacion de SST-2 (872 muestras) es del 50,92 %, frente al 91,63 % del modelo profesor original, es decir, una perdida de paridad de -40,71 puntos porcentuales. En una tarea binaria de dos clases, ese valor equivale practicamente a una prediccion aleatoria.

Su relevancia es metodologica: documenta de forma reproducible la evaluacion Pareto multi-rango (k=256, 128, 64 y 32) de la compresion SVD directa sobre BERT, con telemetria completa en `compression_summary.json`, y sirve como banco de pruebas para estudiar el colapso de precision tras compresion agresiva y la eficacia limitada del reentrenamiento LoRA de bajo presupuesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder bidireccional, 12 capas, D=768), comprimida mediante SVD truncado de bajo rango (`direct_svd`) |
| Parametros totales | 29.859.842 en el checkpoint comprimido (modelo base original: 109.483.778) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base BERT-Base admite 512 tokens) |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en precision completa en `pytorch_model.bin`; la model card menciona buffers de cuantizacion como posible contenido del state dict, sin detallar) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), con `config.json`, `compression_summary.json` y activos de tokenizador de `bert-base-uncased` (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es BERT-Base uncased: un transformer encoder de 12 capas con atencion bidireccional completa, dimension oculta de 768 y 109.483.778 parametros, preentrenado por Google y posteriormente ajustado en GLUE SST-2 (clasificacion binaria de sentimiento, 2 etiquetas). Sobre ese checkpoint se aplica el compresor `direct_svd` de NeuralOps, registrado como `direct_svd` en `COMPRESSOR_REGISTRY`, que sustituye capas lineales por su factorizacion SVD truncada de rango k. El compresor esta implementado en `neuralops/compression/svd/direct_svd.py` y se declara compatible con DistilBERT, RoBERTa, GPT-2 y Qwen3.5, con soporte de Conv1D, validacion de errores y limites de rango.

El pipeline de compresion evalua cuatro rangos (k=256, 128, 64 y 32) en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validacion de SST-2 (872 muestras). Cuando la compresion zero-shot degrada la precision mas de 2,0 puntos con una reduccion superior a 1,10x, NeuralOps activa un "LoRA healing" dirigido: adaptadores LoRA de rango r=8 entrenados durante 50 pasos con lr=2e-4 y un presupuesto de 45 segundos. El checkpoint publicado corresponde a k=32 con healing aplicado. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO (no aplicables a una tarea de clasificacion supervisada).

## Capacidades

- Clasificacion de texto binaria (sentimiento positivo/negativo) en ingles, con cabecera `BertForSequenceClassification` de 2 etiquetas.
- Inferencia zero-shot tras compresion SVD, con la posibilidad de aplicar LoRA healing posterior.
- Soporte de reconstruccion del grafo comprimido mediante la API `compress_model` de NeuralOps antes de cargar el state dict.
- Carga mediante el hub universal de NeuralOps (`neuralops.hub.load_surgeried_model`).
- No dispone de generacion de texto, razonamiento multi-paso, tool calling, capacidades de agente, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al ingles (tokenizador `bert-base-uncased`).

## Casos de uso

- Investigacion sobre compresion de modelos: el checkpoint permite reproducir el punto k=32 de la curva Pareto de `direct_svd` sobre BERT-Base y comparar la precision obtenida (50,92 %) con los rangos k=256, 128 y 64 documentados en `compression_summary.json`.
- Estudio del colapso de precision por compresion agresiva: sirve como caso negativo controlado para analizar por que una reduccion del 72,7 % de parametros con solo 50 pasos de LoRA healing no recupera la paridad con el profesor (delta de -40,71 puntos).
- Benchmarking de motores de compresion: util como referencia para comparar `direct_svd` frente a otras tecnicas (poda, cuantizacion, destilacion) sobre la misma tarea y el mismo split de 872 muestras.
- Validacion de pipelines de serializacion: el repositorio incluye `config.json` etiquetado con `compression_method: "direct_svd"` y `compression_rank: 32`, lo que permite probar flujos de carga con reconstruccion previa del grafo y `load_state_dict(strict=False)`.
- Pruebas de integracion de la libreria NeuralOps: el script de inicio rapido de la model card sirve para verificar la API `compress_model` y el hub universal en entornos de CI.
- Docencia y divulgacion: ejemplo ilustrativo de que la compresion fisica de pesos sin reentrenamiento suficiente degrada gravemente tareas discriminativas, util en materiales sobre eficiencia de modelos.
- No es adecuado para analisis de sentimiento real en produccion dado que su precision (50,92 %) es equivalente a la de un clasificador aleatorio en una tarea binaria.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card (no verificados, `verified: false`). Evaluacion sobre GLUE SST-2, split de validacion (872 muestras), en NVIDIA GeForce RTX 3090 (24 GB).

| Modelo / configuracion | Ratio fisico | Parametros comprimidos (reduccion) | Precision zero-shot | Precision con healing | Paridad vs profesor (91,63 %) |
|---|---:|---:|---:|---:|---:|
| Profesor `bert-base-uncased` SST-2 | 1,00x | 109.483.778 | no disponible | 91,63 % | referencia |
| `direct_svd` k=256 | 1,63x | 67.034.882 (-38,8 %) | 57,00 % | 50,92 % (LoRA) | -40,71 % |
| `direct_svd` k=128 | 2,39x | 45.792.002 (-58,2 %) | 53,67 % | 50,69 % (LoRA) | -40,94 % |
| `direct_svd` k=64 | 3,11x | 35.170.562 (-67,9 %) | 50,92 % | 50,92 % (LoRA) | -40,71 % |
| `direct_svd` k=32 (checkpoint publicado) | 3,67x | 29.859.842 (-72,7 %) | 52,06 % | 50,92 % (LoRA) | -40,71 % |

Observacion: el healing LoRA empeora la precision zero-shot en k=256 (57,00 % a 50,92 %) y k=128 (53,67 % a 50,69 %), y la mantiene o la iguala en k=64 y k=32. En todos los rangos la precision final queda en torno al 50-51 %, coherente con una prediccion aleatoria en clasificacion binaria.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 57,1 MB en `pytorch_model.bin`, por lo que la inferencia en precision completa requiere menos de 1 GB de VRAM, incluyendo activaciones para secuencias cortas.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); el autor evaluo en una NVIDIA GeForce RTX 3090 (24 GB), pero el modelo es muy inferior a esa capacidad.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: la carga documentada requiere PyTorch, `transformers` (`BertForSequenceClassification`) y la libreria NeuralOps para reconstruir el grafo comprimido antes de cargar el state dict. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. El autor solo reporta un presupuesto de 45 segundos para el entrenamiento LoRA healing de 50 pasos (r=8, lr=2e-4) en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision SST-2 (validacion) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `Hooshaai/bert-comp-direct-svd-sst2` (k=32) | 29.859.842 | no disponible | 50,92 % | MIT | Hugging Face (42 descargas) |
| `google-bert/bert-base-uncased` ajustado a SST-2 (profesor) | 109.483.778 | 512 tokens | 91,63 % (segun el autor) | Apache 2.0 | Hugging Face |
| Variantes comprimidas de BERT (poda, destilacion) | no disponible | no disponible | no disponible | no disponible | no disponible |

El checkpoint comprimido reduce el tamano un 72,7 % respecto al profesor, pero pierde 40,71 puntos de precision en SST-2, por lo que no es un sustituto funcional del modelo original. No se dispone de datos comparativos con otras tecnicas de compresion en la informacion proporcionada.

## Limitaciones y advertencias

- Precision de 50,92 % en SST-2, practicamente equivalente a una clasificacion aleatoria binaria; el modelo no es utilizable para analisis de sentimiento real.
- El healing LoRA aplicado no recupera la paridad con el profesor y en dos rangos (k=256 y k=128) reduce la precision respecto a la inferencia zero-shot.
- Sesgos conocidos: hereda los sesgos de `bert-base-uncased` y de GLUE SST-2 (dominio de resenas de cine en ingles); no se documenta ningun analisis de sesgo del checkpoint comprimido.
- Riesgo de alucinacion: no aplica directamente al ser un clasificador, pero la degradacion por compresion produce etiquetas sin relacion con el contenido de entrada.
- Limitacion de idioma: solo ingles.
- Limitacion de contexto: no se documenta la longitud de contexto del checkpoint comprimido; el modelo base admite 512 tokens.
- Restricciones de licencia: MIT, uso comercial permitido segun la licencia; el enlace de licencia apunta al repositorio de NeuralOps (`tahamajs/NeuralOps/blob/main/LICENSE`).
- Caveat de produccion: la carga requiere reconstruir el grafo comprimido con `compress_model` y cargar el state dict con `strict=False`, lo que puede ocultar claves no cargadas; no hay integracion documentada con servidores de inferencia estandar.
- La model card de referencia apunta a `tahamajs/bert-comp-direct-svd-sst2`, mientras que el repositorio publicado es `Hooshaai/bert-comp-direct-svd-sst2`; conviene verificar que los artefactos son los esperados.
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`).
- Advertencia de origen de datos: la busqueda web asociada no devolvio informacion relevante sobre el modelo (solo un foro sobre cocinas IKEA).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-direct-svd-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Libreria NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del compresor `direct_svd`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/direct_svd.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE (SST-2): https://huggingface.co/datasets/nyu-mll/glue
- Paper de BERT: no disponible en la informacion proporcionada
- Demo o blog del autor: no disponible en la informacion proporcionada
