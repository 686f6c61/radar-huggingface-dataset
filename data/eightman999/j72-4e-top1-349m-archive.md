# eightman999/j72-4e-top1-349m-archive

## Resumen

j72-4e-top1-349m-archive es un checkpoint experimental de investigación de un modelo de lenguaje en japonés con arquitectura Mixture of Experts (MoE) top-1 de 4 expertos, desarrollado por el usuario eightman999. Se trata de un archivo de experimento publicado con fines de investigación, no de un modelo listo para producción: su card lo describe explícitamente como "MoE 実験アーカイブ" (archivo de experimento MoE).

El modelo emplea el tokenizador J72 v2 (`j-llm/j72-tokenizer-v2`) y cuenta con 349.103.616 parámetros totales, de los cuales 150.038.016 están activos por token. La arquitectura consta de 12 capas, dimensión de modelo d=768, FFN de 3600, 4 expertos con enrutamiento top-1, positional encoding sinusoidal y una longitud de contexto de 4096 tokens.

Su relevancia es limitada pero concreta: documenta un experimento reproducible de entrenamiento MoE de bajo coste (unas 5,95 horas en una RTX 3060 en fp16), con curvas de aprendizaje, hashes y métricas de evaluación publicadas. Es útil para investigadores interesados en entrenamiento MoE eficiente en hardware consumer y en modelos japoneses pequeños, aunque su bajo número de tokens de entrenamiento (171,8 millones) implica capacidades generativas muy limitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE, 12 capas, d=768, FFN 3600, 4 expertos top-1, positional encoding sinusoidal |
| Parametros totales | 349.103.616 |
| Parametros activos | 150.038.016 |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | no disponible (checkpoint en fp16; no se documentan versiones cuantizadas) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`checkpoint.pt`, 4,19 GB); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformer con mezcla de expertos de tipo top-1 sobre 4 expertos, 12 capas, dimensión 768 y FFN de 3600, con positional encoding sinusoidal y escalado `sqrt_d_model`. Usa el tokenizador J72 v2 (`j-llm/j72-tokenizer-v2`, sha256 `6e55616b…465c3`). El contexto máximo es de 4096 tokens.

El entrenamiento alcanzó 444.510.235 caracteres fuente, 171.883.702 tokens y 117.160 pasos, ejecutado en una RTX 3060 en fp16 con batch size 1 y learning rate 3e-4 durante aproximadamente 5,95 horas. En el punto de evaluación de 400 millones de caracteres, el modelo registra token NLL de 6,9236 y bits-per-byte de 1,5625. No se documenta en la información disponible el uso de RLHF, DPO u otras técnicas de alineación. El archivo incluye `config.json`, `hardware.json`, `learning_curves.json`, `progress.json`, hashes SHA-256, código y logs, pero no incluye el texto de los datos de entrenamiento.

## Capacidades

- Generación de texto en japonés, en fase experimental y con calidad limitada por el volumen de entrenamiento.
- Modelado de lenguaje autoregresivo con contexto de 4096 tokens.
- Enrutamiento MoE top-1 con 4 expertos, con 150M parámetros activos por token.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio ni modo thinking.
- Multilingüismo: solo japonés según la metadata (`language: ja`).

## Casos de uso

- Investigación sobre entrenamiento MoE eficiente: el checkpoint y sus curvas de aprendizaje (`learning_curves.json`) permiten reproducir y analizar el comportamiento de un MoE top-1 de 4 expertos entrenado en una RTX 3060 en menos de 6 horas.
- Estudio de tokenizadores japoneses: sirve como banco de pruebas para evaluar el tokenizador J72 v2 sobre corpus japonés, comparando NLL y bits-per-byte con otros tokenizadores.
- Experimentos académicos de modelos pequeños en japonés: adecuado para comparar arquitecturas MoE frente a densas de tamaño similar en un presupuesto de cómputo reducido.
- Evaluación de técnicas de cuantización y despliegue: al ser un checkpoint PyTorch de 4,19 GB con 150M parámetros activos, es un caso de prueba realista para medir el impacto de la cuantización en calidad y memoria en hardware consumer.
- Reproducibilidad de experimentos: los hashes SHA-256, logs y código incluidos permiten verificar la reproducibilidad de un entrenamiento de bajo coste.
- No se recomienda su uso en aplicaciones de producción, atención al cliente, generación de código o tareas que requieran fiabilidad, dado el bajo volumen de entrenamiento y la ausencia de evaluación de capacidades downstream.

## Benchmarks y rendimiento

Los únicos datos de evaluación disponibles son métricas de modelado de lenguaje sobre un punto de evaluación de 400 millones de caracteres:

| Metrica | Valor |
|---|---|
| Token NLL (400M chars) | 6,9236 |
| Bits-per-byte (400M chars) | 1,5625 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, JLPT, JGLUE u otros) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia en fp16: aproximadamente 4,2 GB solo para pesos (`checkpoint.pt` de 4,19 GB), más overhead de activaciones y contexto.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16; una RTX 3060 (el hardware usado en entrenamiento) es suficiente.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090, etc.).
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un checkpoint PyTorch (`checkpoint.pt`) con código incluido en el repositorio, el despliegue requeriría cargarlo con el código proporcionado o convertirlo a safetensors/GGUF.
- Latencia y throughput: no disponibles; con 150M parámetros activos y batch 1 en RTX 3060 fp16 el entrenamiento fue de 117.160 pasos en 5,95 horas, dato no extrapolable directamente a inferencia.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la información proporcionada. Como referencias de categoría (modelos japoneses pequeños / MoE pequeños) podrían considerarse alternativas como modelos MoE de investigación de tamaño similar, pero no hay datos de evaluación comunes en la información disponible que permitan una comparación rigurosa. Indíquese como "no disponible".

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento comparable |
|---|---|---|---|---|---|
| j72-4e-top1-349m-archive | 349M totales / 150M activos | 4096 | Apache 2.0 | Hugging Face | NLL 6,9236 / bpB 1,5625 (evaluación propia) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo experimental de investigación: la propia card lo califica como archivo de experimento MoE, no como modelo listo para uso.
- Entrenado con solo 171,8 millones de tokens, lo que implica una calidad generativa muy baja y un alto riesgo de alucinación y texto incoherente.
- Solo japonés; no hay soporte multilingüe documentado.
- Contexto máximo de 4096 tokens.
- No se incluyen los datos de entrenamiento ("生データ本文は非同梱"), por lo que no es posible auditar sesgos del corpus.
- No hay evaluación de sesgos ni de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental del checkpoint desaconseja su uso en producción.
- Los pesos se distribuyen solo en formato `checkpoint.pt` (PyTorch); no hay versiones safetensors ni GGUF publicadas en la información disponible.
- Descargas y likes en Hugging Face: 0, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/eightman999/j72-4e-top1-349m-archive
- Informe del autor: https://eightman999.com/jtok-v5-report-20261226/models.html
- Tokenizador J72 v2: `j-llm/j72-tokenizer-v2` (referenciado en la card; no se proporciona URL directa en la información disponible)
