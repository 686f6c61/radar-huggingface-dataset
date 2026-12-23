# kfanderson99/ThinkingCap-Qwen4-35B-A3B-oQ3.5h-fp16-mtp

## Resumen

ThinkingCap-Qwen4-35B-A3B-oQ3.5h-fp16-mtp es una release cuantizada del modelo ThinkingCap-Qwen4-35B-A3B (a su vez un fine-tune de Qwen/Qwen4-35B-A3B), publicada por el usuario kfanderson99. El objetivo es ofrecer una version de un modelo de 35.000 millones de parametros con arquitectura Mixture of Experts (MoE, con 3.000 millones de parametros activos segun la nomenclatura A3B) que pueda ejecutarse en Macs con Apple Silicon de gama M1 y M2 mediante MLX, reduciendo el peso total a 31,95 GB.

La innovacion principal es el uso de la codificacion oQ3.5h, una familia de cuantizacion hibrida de aproximadamente 3,5 bits que busca mantener la calidad por encima de las cuantizaciones de 3 bits convencionales, junto con la conservacion de las cabezas de prediccion multi-token (MTP) en FP16 para no degradar la decodificacion especulativa. La licencia es Apache 2.0, heredada del modelo base y del fine-tune.

Es relevante porque demuestra el esfuerzo por llevar modelos MoE de gran tamano a hardware de consumo con memoria unificada, un nicho en crecimiento para desarrolladores que trabajan en local sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), inferida de la nomenclatura A3B |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ3.5h (~3,5 bits) en pesos; cabezas MTP en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (release cuantizada lista para MLX) |
| Tamano total | 31,95 GB |
| Libreria | mlx |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Fine-tune intermedio | bottlecapai/ThinkingCap-Qwen4-35B-A3B |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con Mixture of Experts, segun se deduce de la nomenclatura Qwen4-35B-A3B (35B totales, 3B activos). El modelo original es Qwen/Qwen4-35B-A3B, sobre el que bottlecapai publico el fine-tune ThinkingCap-Qwen4-35B-A3B; kfanderson99 ha producido esta version cuantizada con la codificacion oQ3.5h y cabezas MTP en FP16.

La innovacion tecnica destacable es la codificacion oQ3.5h, una familia de cuantizacion hibrida a ~3,5 bits que segun la model card mantiene la calidad por delante de cuantizaciones de 3 bits anteriores. Ademas, las cabezas de prediccion multi-token (MTP) se conservan en FP16 para preservar la calidad de la decodificacion draft/verify (decodificacion especulativa). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en ingles y probablemente multilingue (idiomas no confirmados en la informacion disponible).
- Razonamiento y generacion de codigo, heredados del modelo base Qwen4-35B-A3B (no se detallan capacidades especificas en la model card).
- Decodificacion especulativa mediante cabezas MTP en FP16, que acelera la inferencia.
- Inferencia local en Apple Silicon mediante MLX, con servidor compatible con API de OpenAI (`mlx_lm.server`).
- No se mencionan capacidades de vision, audio, tool calling ni modo thinking en la informacion disponible.

## Casos de uso

- Inferencia local en Mac M1/M2 con 16 GB o mas de memoria unificada: el modelo cabe en 31,95 GB y esta optimizado para MLX, lo que permite ejecutar un MoE de 35B en hardware de consumo sin GPU dedicada.
- Desarrollo y prototipado offline: usar `mlx_lm.generate` para experimentar con generacion de texto sin depender de servicios en la nube.
- Servidor local compatible con OpenAI: `mlx_lm.server` expone un endpoint que permite integrar el modelo en aplicaciones existentes que ya hablan la API de OpenAI.
- Evaluacion de cuantizaciones: comparar la calidad de oQ3.5h frente a oQ4h (35,3 GB) para decidir el equilibrio entre precision y huella de memoria en un proyecto concreto.
- Investigacion sobre decodificacion especulativa: las cabezas MTP en FP16 permiten estudiar el impacto de mantener precision completa en las cabezas de draft frente a cuantizarlas.
- Pruebas de razonamiento y generacion de codigo en entornos aislados (sin conexion), aprovechando la licencia Apache 2.0 para uso comercial y modificaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 31,95 GB de pesos; se recomienda al menos 32 GB de memoria unificada para cargar el modelo, aunque la model card menciona explicitamente Macs de 16 GB como objetivo, lo que sugiere que la carga puede requerir swap o tecnicas de carga parcial (no confirmado).
- GPU recomendadas: Apple Silicon M1 y M2 (unified memory), segun la model card.
- Cabe en GPU de consumo: si, en Macs con Apple Silicon y memoria unificada suficiente; no se menciona soporte para GPUs NVIDIA.
- Opciones de despliegue: MLX (`mlx_lm.generate`, `mlx_lm.server`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Tamano |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-oQ3.5h-fp16-mtp (este) | 35B (3B activos) | no disponible | oQ3.5h + MTP FP16 | Apache 2.0 | 31,95 GB |
| ThinkingCap-Qwen4-35B-A3B-oQ4h-fp16-mtp | 35B (3B activos) | no disponible | oQ4h + MTP FP16 | Apache 2.0 | 35,3 GB |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B (fine-tune sin cuantizar) | 35B (3B activos) | no disponible | no disponible | Apache 2.0 | no disponible |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | no disponible | Apache 2.0 | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni riesgos de alucinacion especificos; al ser un fine-tune de Qwen4-35B-A3B, hereda los del modelo base, no detallados aqui.
- No se especifican los idiomas soportados ni la longitud de contexto, lo que dificulta evaluar su idoneidad para tareas multilingues o de contexto largo.
- La cuantizacion a ~3,5 bits implica una perdida de precision frente al modelo original; la model card afirma que oQ3.5h mantiene calidad superior a cuantizaciones de 3 bits, pero no aporta metricas.
- El modelo esta orientado exclusivamente a MLX y Apple Silicon; no hay formatos GGUF ni safetensors estandar mencionados, lo que limita su uso en otros ecosistemas.
- Aunque la model card menciona Macs de 16 GB, el tamano de 31,95 GB excede esa memoria; el uso en 16 GB requerira swap o carga parcial, con la consiguiente penalizacion de rendimiento.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del fine-tune intermedio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del rendimiento real.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kfanderson99/ThinkingCap-Qwen4-35B-A3B-oQ3.5h-fp16-mtp
- Fine-tune intermedio: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version oQ4h: https://huggingface.co/kfanderson99/ThinkingCap-Qwen4-35B-A3B-oQ4h-fp16-mtp
- Repositorio MLX: https://github.com/ml-explore/mlx
- Archivos del repositorio: https://huggingface.co/kfanderson99/ThinkingCap-Qwen4-35B-A3B-oQ3.5h-fp16-mtp/tree/main
