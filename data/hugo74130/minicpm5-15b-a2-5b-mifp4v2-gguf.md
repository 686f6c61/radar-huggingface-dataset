# hugo74130/MiniCPM5-15B-A2.5B-miFP4v2-GGUF

## Resumen

MiniCPM5-15B-A2.5B-miFP4v2-GGUF es una cuantización GGUF de 4 bits del modelo openbmb/MiniCPM5-15B-A2.5B, publicada por el usuario hugo74130 en Hugging Face. Se trata de una arquitectura de mezcla de expertos (MoE) con 15.002.556.640 parámetros totales y 2.500 millones de parámetros activos (según el nombre del modelo base), diseñada para generación de texto conversacional.

La cuantización aplica el formato propietario miFP4 v2 a los expertos enrutados y mantiene en alta precisión (Q8_0, con router y normas en F32) la atención, el experto compartido, los embeddings y la salida. Sobre los expertos se aplica además una corrección de error GPTQ que reduce la divergencia KL respecto al modelo original. El resultado es un único archivo de 8,75 GB con 4,25 bits por peso en los expertos y 4,66 bits por peso en total.

Es relevante porque permite ejecutar un modelo MoE de 15.000 millones de parámetros en GPU de consumo (por ejemplo, una RTX 5070 de 12 GB) con una pérdida de calidad mínima medida: KLD media de 0,0141 y un 95,6 % de coincidencia en el token top-1 respecto a los pesos BF16. Requiere, eso sí, un llama.cpp parcheado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parámetros totales | 15.002.556.640 |
| Parámetros activos | 2.500 millones (según denominación del modelo base) |
| Longitud de contexto | 16.384 tokens (recomendado en el comando de ejemplo; contexto máximo del modelo base no disponible) |
| Tipos de cuantización | miFP4 v2 en expertos enrutados (4,25 bits/peso), Q8_0 en atención, experto compartido, embeddings y salida, F32 en router y normas; media total 4,66 bits/peso |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo único `IQ4_XS-00001-of-00001.gguf`, 8,75 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 15.000 millones de parámetros totales y 2.500 millones activos por token, según nomenclatura de OpenBMB. La cuantización se realizó directamente desde los pesos oficiales BF16, sin redondeo intermedio a 8 bits. El proceso en tres pasos consistió en: (1) cálculo de una matriz de importancia sobre el modelo BF16 con aproximadamente 1 millón de tokens de datos de chat, código y llamadas a herramientas; (2) cuantización miFP4 v2 de los expertos enrutados y Q8_0 del resto; (3) corrección de error GPTQ de los expertos, compensando el error de redondeo de cada columna con las siguientes mediante las correlaciones de entrada reales.

miFP4 es un tipo de 4 bits propio diseñado para el producto punto int8 de la AMD MI50 (gfx906), también compatible con GPU NVIDIA. Agrupa 32 valores en la rejilla no lineal IQ4_NL con una escala de 8 bits compartida (signo + log2 en pasos de 1/4), empaquetados en bloques de 256 valores. No se eliminó ningún experto. El nombre de archivo termina en `IQ4_XS` por requisito de llama-quantize, pero los expertos son realmente miFP4 v2.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Procesamiento de datos de chat, código y llamadas a herramientas: el modelo base fue entrenado y evaluado en esos dominios (matriz de importancia calculada sobre ellos).
- Soporte de contexto de hasta 16.384 tokens en la configuración de ejemplo.
- Capacidad multilingüe: no disponible (el modelo no declara idiomas).
- Modo thinking, visión o audio: no disponible en la información.
- Razonamiento multi-paso y agentes: no confirmado explícitamente para este modelo base.

## Casos de uso

- Asistente conversacional local en GPU de consumo: el modelo cabe entero en 12 GB (RTX 5070) gracias a sus 4,66 bits/peso, lo que permite despliegues privados sin nube con 220 t/s de generación.
- Generación de código asistida en entorno de desarrollo integrado: los expertos fueron cuantizados con una matriz de importancia que incluye datos de código, manteniendo el 95,6 % de coincidencia en top-1 frente al BF16.
- Pipelines de llamadas a herramientas (tool calling): la matriz de importancia se calculó con datos de tool calls, por lo que el modelo conserva calidad en ese formato y puede integrarse en agentes que invocan APIs.
- Evaluación rápida de un modelo MoE grande en investigación: el archivo único de 8,75 GB y la baja KLD (0,0141) permiten estudiar el comportamiento del modelo base en hardware modesto sin reentrenar ni descargar los BF16 completos.
- Despliegue en servidores con AMD MI50 (gfx906): miFP4 está diseñado específicamente para el producto punto int8 de esa microarquitectura, lo que ofrece una alternativa económica para inferencia en producción.
- Procesamiento de documentos largos con contexto extendido: con `-fa on -ctk q8_0 -ctv q8_0` el KV cache se reduce casi a la mitad, facilitando ventanas de hasta 16.384 tokens en VRAM limitada.
- Inferencia híbrida GPU/CPU: llama.cpp asigna automáticamente expertos a RAM si falta VRAM, permitiendo ejecutar el modelo en equipos con menos de 12 GB.
- Benchmarking y validación de cuantizaciones: el repositorio incluye la metodología (KLD con `llama-perplexity --kl-divergence`, 10 textos retenidos de 2.048 tokens) y checksums, útil como referencia reproducible.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización respecto al modelo BF16 (10 textos retenidos de 2.048 tokens, nunca usados para la matriz de importancia):

| Métrica | miFP4 v2 sin GPTQ | miFP4 v2 con GPTQ (este archivo) |
|---|---|---|
| KLD media | 0,0172 | 0,0141 |
| KLD percentil 99 | 0,172 | 0,144 |
| Coincidencia en token top-1 | 94,9 % | 95,6 % |
| PPL(cuantizado) / PPL(base) | 1,0051 | 1,0035 |

Rendimiento en RTX 5070 de 12 GB con el modelo entero en GPU (`llama-bench`): 220 t/s en generación y 7.700 t/s en procesamiento de prompt.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 8,75 GB para los pesos (modelo completo en GPU en 12 GB según las pruebas del autor). El KV cache adicional depende del contexto; con `-fa on -ctk q8_0 -ctv q8_0` se reduce casi a la mitad.
- GPU probada: NVIDIA RTX 5070 de 12 GB (220 t/s generación, 7.700 t/s prompt).
- GPU orientada: AMD MI50 (gfx906), con compilación `-DGGML_HIP=ON -DGPU_TARGETS=gfx906`.
- GPU NVIDIA con CUDA (`-DGGML_CUDA=ON`).
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más (probado en RTX 5070). Con menos VRAM, llama.cpp mantiene parte de los expertos en RAM.
- Opciones de despliegue: llama.cpp parcheado (únicamente, no carga en stock) con `llama-server`; AVX2 CPU opcional con un tercer parche para expertos ejecutados en CPU. Compatible con endpoints (`endpoints_compatible` en las etiquetas).
- Otros motores (vLLM, Ollama, TGI): no disponibles, dado que el tipo miFP4 no está en stock.
- Latencia y throughput: 220 t/s generación y 7.700 t/s prompt processing en RTX 5070 de 12 GB.

## Comparativa con modelos similares

No se dispone de comparativas con otros modelos cuantizados del mismo base en la información proporcionada.

| Modelo | Parámetros totales / activos | Cuantización | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-miFP4v2-GGUF (este) | 15.002.556.640 / 2.500 millones | miFP4 v2 + GPTQ (4,66 bits/peso) | 8,75 GB | 16.384 (config. de ejemplo) | Apache-2.0 | Requiere llama.cpp parcheado |
| openbmb/MiniCPM5-15B-A2.5B (BF16 original) | 15.002.556.640 / 2.500 millones | BF16 | No disponible | No disponible | Apache-2.0 | Stock de llama.cpp y la mayoría de motores |
| Otras cuantizaciones GGUF del mismo base | 15.002.556.640 / 2.500 millones | No disponible | No disponible | No disponible | Apache-2.0 | No disponible |

## Limitaciones y advertencias

- No carga en llama.cpp estándar: requiere aplicar los dos parches del repositorio (`0002-mifp4-type.patch` y `0003-mifp4v2-aligned.patch`) sobre el commit `80d05b1e6` de ggml-org/llama.cpp; el tercer parche (AVX2 CPU) es opcional.
- Compatibilidad limitada con otros motores (vLLM, Ollama, TGI, etc.) al usar un tipo de cuantización no estándar.
- Idiomas soportados no disponibles: no hay confirmación de cobertura multilingüe.
- Riesgo de alucinación inherente a un modelo generativo; no hay datos de benchmarks estándar que permitan evaluarlo objetivamente.
- La pérdida de calidad de la cuantización es mínima pero no nula: 4,4 % de discrepancia en top-1 y KLD media de 0,0141 frente al BF16.
- El modelo base tiene 15.000 millones de parámetros aunque solo 2.500 millones estén activos: la memoria necesaria para los pesos sigue siendo la del total (8,75 GB en esta cuantización).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación independiente.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar los términos del modelo base openbmb/MiniCPM5-15B-A2.5B.
- Sin datos de sesgos conocidos ni de rendimiento en contextos largos (>16.384 tokens) en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hugo74130/MiniCPM5-15B-A2.5B-miFP4v2-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Repositorio llama.cpp (commit de referencia `80d05b1e6`): https://github.com/ggml-org/llama.cpp
