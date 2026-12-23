# IteraCompute/Magistral-Small-2506-MXFP4

## Resumen

Magistral-Small-2506-MXFP4 es una cuantización en formato OCP MXFP4 de 4 bits del modelo de razonamiento mistralai/Magistral-Small-2506, publicada por IteraCompute. El modelo base es un transformer denso de 40 capas y aproximadamente 24.000 millones de parámetros, entrenado con aprendizaje por refuerzo en matemáticas, código y lógica multilingüe, con cadena de pensamiento nativa y tokenizador Tekken v7. Esta build reduce el checkpoint BF16 de 43,91 GiB a 13,50 GiB (un 69,2 % menos), lo que permite desplegarlo en una única GPU de 16 a 24 GB.

La propuesta técnica se apoya en tres decisiones: cuantizar las 280 proyecciones lineales elegibles con MXFP4 (`group_size=32`, escalas E8M0 seleccionadas por búsqueda MSE entre tres candidatas por bloque), mantener en BF16 nativo todos los módulos sensibles (embeddings y `lm_head` de 131K sin atar, y las 81 RMSNorms) y conservar intactos los ficheros del tokenizador Tekken. El resultado declarado es una SQNR media de 18,958 dB (mínima de 18,01 dB, RMSE aproximado del 11,27 %).

Es relevante ahora porque habilita inferencia de un modelo de razonamiento de 24B en hardware de consumo o de gama media, y porque el formato MXFP4 es portable entre NVIDIA Blackwell, kernels Marlin sobre Hopper/Ampere y AMD ROCm, a diferencia de NVFP4, que queda restringido a Blackwell. La licencia Apache-2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (MistralForCausalLM, 40 capas) |
| Parametros totales | Aproximadamente 24.000 millones (modelo base; el recuento del repo no esta verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | OCP MXFP4 (4 bits, `group_size=32`, escalas E8M0) en 280 proyecciones lineales; embeddings, `lm_head` y RMSNorms en BF16 nativo |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (formato `compressed-tensors`), 4 shards, 643 tensores, 13,50 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 40 capas con tokenizador Tekken v7 (`tekken.json`) y cadena de pensamiento nativa mediante etiquetas think. Según la model card, fue entrenado con aprendizaje por refuerzo sobre matemáticas, código y lógica multilingüe. No se dispone de datos sobre el número de tokens de preentrenamiento, la composición del dataset ni si se aplicaron fases de SFT o DPO más allá de la mención al RL.

La innovación de esta build es la cuantización: se cuantizan 280 proyecciones lineales (11,00 GiB) con MXFP4 y escalas E8M0 de potencia de dos, elegidas por búsqueda MSE entre tres candidatas por bloque. Los 2,50 GiB restantes corresponden a módulos preservados en BF16/FP32: los embeddings y `lm_head` de 131K sin atar, las 81 RMSNorms y los ficheros del tokenizador. El proceso se declara reproducible desde el commit `ad2fce5b4113139e1877dcadfd826c9262ad8e8c` del modelo base, con validación estructural (`scripts/validate_artifact.py`), `SHA256SUMS` y `quantization-run.json`.

## Capacidades

- Generación de texto con modo de razonamiento explícito (etiquetas think) y cadena de pensamiento multi-paso.
- Razonamiento matemático y resolución de problemas, reforzado mediante RL en el modelo base.
- Generación y comprensión de código.
- Capacidades multilingües, con soporte declarado de inglés, chino y otros idiomas.
- Inferencia optimizada para vLLM con kernels Marlin (Hopper/Ampere), soporte Blackwell y ROCm.
- No se declara soporte de tool calling, function calling, visión, audio ni agentes en la información disponible.

## Casos de uso

- Razonamiento matemático en producción: el modelo puede resolver problemas de varios pasos activando el modo de pensamiento, útil en herramientas educativas o de verificación de cálculos donde se necesita la traza de razonamiento.
- Asistencia de programación en local: con 13,50 GiB de pesos cabe en una GPU de 16 a 24 GB, por lo que puede servir como modelo de autocompletado y revisión de código en estaciones de trabajo sin depender de la nube.
- Despliegue en una sola GPU para equipos pequeños: la reducción del 69,2 % frente a BF16 permite servir el modelo en una RTX 4090, RTX 5090 o L4, reduciendo coste de infraestructura frente a un A100 o L40S.
- Procesamiento multilingüe inglés-chino: los embeddings y `lm_head` se mantienen en BF16 para preservar la calibración multilingüe, lo que lo hace adecuado para traducción, resumen y atención al cliente en esos idiomas.
- Evaluación de cuantizaciones: sirve como referencia para medir la pérdida de calidad de MXFP4 frente a BF16 y NVFP4 en tareas de razonamiento, gracias a la SQNR publicada y a los scripts de validación.
- Portabilidad entre proveedores de GPU: al usar MXFP4 con kernels Marlin y ROCm, un mismo checkpoint puede desplegarse en clústeres NVIDIA Hopper/Ampere, Blackwell y AMD, simplificando la gestión de artefactos en entornos heterogéneos.
- Investigación sobre razonamiento con RL: el modelo base está entrenado con RL en matemáticas y código, y esta build facilita ejecutarlo en hardware asequible para experimentos reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de calidad son métricas de cuantización:

| Metrica | Valor |
|---|---|
| SQNR media (lineal) | 18,958 dB |
| SQNR minima | 18,01 dB |
| RMSE aproximado | 11,27 % |
| Tamano del checkpoint | 13,50 GiB (frente a 43,91 GiB en BF16) |
| Reduccion de VRAM | 69,2 % |

## Requisitos de hardware

- VRAM para pesos: 13,50 GiB en MXFP4; con overhead de KV cache y activaciones, el despliegue práctico se sitúa en el rango de 16 a 24 GB.
- GPU recomendadas: RTX 4090, RTX 5090, L4 o tarjetas de 16 a 24 GB; en Blackwell se usan kernels nativos MXFP4, en Hopper/Ampere kernels Marlin y en AMD ROCm.
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 5090 (24 GB) y en tarjetas de 16 GB con margen ajustado.
- Opciones de despliegue: vLLM (librería declarada), con soporte de `compressed-tensors`; no se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Calidad de cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|---|
| mistralai/Magistral-Small-2506 (BF16) | ~24B | No disponible | 43,91 GiB | Referencia | Apache-2.0 | 1x 48 GB L40S / 80 GB A100 |
| IteraCompute/Magistral-Small-2506-NVFP4 | ~24B | No disponible | 14,15 GiB (-67,8 %) | 20,453 dB SQNR | Apache-2.0 | 1x 16-24 GB Blackwell (RTX 5090/4090/L4) |
| IteraCompute/Magistral-Small-2506-MXFP4 | ~24B | No disponible | 13,50 GiB (-69,2 %) | 18,958 dB SQNR | Apache-2.0 | 1x 16-24 GB Blackwell, Marlin, ROCm |

La build NVFP4 ofrece mayor fidelidad (20,453 dB frente a 18,958 dB) gracias a `group_size=16` y escalas FP8-E4M3, pero queda limitada a NVIDIA Blackwell. La build MXFP4 es ligeramente más pequeña y portable entre proveedores, a costa de unos 1,5 dB de SQNR.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce pérdida de precisión (RMSE aproximado del 11,27 % en proyecciones lineales); no se han publicado evaluaciones de tareas que cuantifiquen el impacto real en razonamiento o código.
- Riesgo de alucinación inherente a los modelos de razonamiento, no evaluado en esta build.
- La longitud de contexto no está documentada en la información disponible; conviene consultar la model card del modelo base antes de desplegar cargas con contexto largo.
- Los idiomas declarados son inglés, chino y multilingüe; el rendimiento en castellano no está verificado.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base y conviene revisar sus términos completos.
- El recuento de parámetros del repo no está verificado y no debe usarse para inferir el tamaño de los pesos.
- El modelo está pensado para vLLM con `compressed-tensors`; otros runtimes pueden no soportar MXFP4 o requerir conversión.
- El número de descargas (90) y likes (0) indica una adopción muy temprana; no hay evidencia comunitaria de estabilidad en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/Magistral-Small-2506-MXFP4
- Modelo base: https://huggingface.co/mistralai/Magistral-Small-2506
- Build NVFP4 hermana: https://huggingface.co/IteraCompute/Magistral-Small-2506-NVFP4
- Colección de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Página de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
