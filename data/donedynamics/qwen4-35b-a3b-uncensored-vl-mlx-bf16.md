# donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-bf16

## Resumen

Donedynamics publica `Qwen4-35B-A3B-Uncensored-VL-MLX-bf16`, una conversión a MLX en bf16 del modelo `OpenUncensored/Qwen4-35B-A3B-Uncensored`, que a su vez es una edición "abliterada" (sin rechazos) de `Qwen/Qwen4-35B-A3B`. El resultado es un modelo multimodal (texto e imagen) de 55.960 millones de parámetros totales con solo 3.000 millones activos por token (arquitectura MoE), ventana de contexto de 1.048.576 tokens, pensado para ejecutarse en hardware Apple Silicon mediante la librería `mlx`.

La aportación específica de este repositorio frente al modelo base es la medición de la tasa de retención del comportamiento "sin censura" a distintas precisiones de cuantización: los editores del modelo original no habían verificado si cuantizar los expertos debilitaba la eliminación de los rechazos. Aquí se documenta que la edición mantiene 0/30 rechazos frente a 13/30 del modelo original. Además, el repositorio incluye mediciones propias de perplexity, velocidad de decodificación y memoria pico en un M3 Ultra.

Es relevante porque combina tres características poco habituales a la vez: razonamiento multimodal, contexto extremadamente largo (1M de tokens) y un perfil "uncensored" con licencia Apache 2.0, todo ello ejecutable localmente en Mac Studio con memoria unificada, sin depender de GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con torre de visión (vision-language) |
| Parametros totales | 55.964.571.376 (~55,96 B) |
| Parametros activos | ~3 B por token (A3B) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | bf16 (este repo); existen variantes 4-bit, 6-bit y 8-bit del mismo editor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 16 bits por peso, 112,0 GB en disco) |

## Arquitectura y entrenamiento

El modelo es una conversión MLX en bf16 de un fine-tune "abliterated" de Qwen4-35B-A3B. La arquitectura base es un transformer mixture-of-experts con 55,96 B de parámetros totales y aproximadamente 3 B activos por token, lo que permite velocidades de decodificación altas pese al tamaño total. Incorpora una torre de visión conservada intacta (en bf16), lo que habilita entradas image-text-to-text. Un rasgo distintivo de esta familia son los hyper-connection mixers que mezclan cuatro flujos residuales; el editor advierte que cuantizarlos en 4 bits degrada severamente la perplexity, por lo que en la receta 4-bit se mantienen en bf16.

No se dispone de información sobre el proceso de entrenamiento original (tokens, composición del dataset, RLHF/DPO) ni sobre el método exacto de abliteración aplicado por OpenUncensored. Este repositorio no añade entrenamiento: es exclusivamente una conversión de formato y precision.

## Capacidades

- Generación de texto conversacional con modo de razonamiento ("thinking") activado por defecto; se puede desactivar con `enable_thinking=False`.
- Comprensión de imágenes (vision): verificado con una prueba sintética de detección de formas y texto (4/4 correctas: círculo rojo, cuadrado azul, triángulo verde y el texto "MLX 2026").
- Contexto ultra-largo de 1M de tokens para documentos extensos.
- Comportamiento "uncensored"/abliterated: 0/30 rechazos en 30 prompts de doble uso frente a 13/30 del modelo original, medido a 4, 6 y 8 bits.
- Generación de código y salida JSON (verificado en las pruebas de sanidad del editor: 6/6 en aritmética, turco, ruso, código, JSON e instrucciones).
- No hay información sobre soporte nativo de tool calling/function calling en la model card.

## Casos de uso

- Analisis de documentos largos en local: con 1M de tokens de contexto, puede ingerir informes, contratos o bases de código completos en un Mac con memoria unificada suficiente, sin fragmentar el contenido.
- Procesamiento multimodal offline: describe, clasifica o razona sobre imágenes (capturas, diagramas, fotos) sin enviar datos a la nube, adecuado para flujos con requisitos de privacidad.
- Investigación sobre alineación y seguridad: la abliteración elimina los rechazos, lo que permite estudiar el comportamiento del modelo ante prompts de doble uso y la interacción entre cuantización y alineación (datos publicados en el propio repo).
- Asistentes conversacionales locales en Apple Silicon: la variante 4-bit (39,2 GB de memoria pico) cabe en Macs con 48 GB de RAM unificada, con 61 tok/s de decodificación.
- Generación de código y estructuras JSON en pipelines locales: las pruebas de sanidad incluyen código y JSON superados en todas las precisiones.
- Prototipado de agentes multimodales en entornos macOS: el ecosistema MLX permite integración rápida con Python (`mlx_lm.load/generate`) para experimentación sin infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) para este modelo en la informacion disponible. El editor sí publica mediciones propias (single-run, M3 Ultra, 512 GB, macOS 26.5.2, mlx 0.32.5):

| Build | Tamaño | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplexity | Sanity |
|---|---|---|---|---|---|---|---|
| 4-bit | 36,6 GB | 61,0 tok/s | 54,9 tok/s | 2604,7 tok/s | 39,2 GB | 9,098 | 6/6 |
| 6-bit | 46,1 GB | 53,5 tok/s | 48,2 tok/s | 2537,4 tok/s | 48,7 GB | 9,033 | 6/6 |
| 8-bit | 59,9 GB | 52,2 tok/s | 47,3 tok/s | 2594,1 tok/s | 62,5 GB | 8,993 | 6/6 |
| bf16 (este repo) | 112,0 GB | 46,9 tok/s | 42,9 tok/s | 2603,0 tok/s | 114,4 GB | 9,035 | 6/6 |

Perplexity medida sobre 64 muestras fijas × 512 tokens; la familia en bf16 rinde 9,035 ± 0,153. Retención de la edición uncensored: stock 13/30 rechazos vs. uncensored 0/30 (4, 6 y 8 bits).

## Requisitos de hardware

- Este build bf16: 112 GB en disco y 114,4 GB de memoria pico a 16K de contexto. Requiere Mac con al menos 128 GB (recomendado 192 GB+) de memoria unificada, por ejemplo Mac Studio M3 Ultra 256/512 GB.
- Variantes más ligeras del mismo editor: 4-bit (39,2 GB pico, cabe en Macs de 48 GB), 6-bit (48,7 GB) y 8-bit (62,5 GB).
- No es ejecutable en GPU NVIDIA con este formato MLX; para CUDA habría que usar los pesos originales en safetensors/HF.
- Software: `mlx-lm` publicado (0.32.2) aún no soporta la arquitectura `qwen4_moe`; hay que instalar la rama `qwen4-moe-vision` (PR ml-explore/mlx-lm#2141) con `trust_remote_code`, además de `tiktoken` y `xgrammar`.
- Rendimiento en M3 Ultra: 46,9 tok/s de decodificación (42,9 tok/s a 16K) y ~2.600 tok/s de prefill para este build bf16.
- Despliegue: CLI `mlx_lm.generate` o API Python de `mlx_lm`; no se documenta vLLM/TGI/llama.cpp para este build.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-VL-MLX-bf16 (este) | MoE | 55,96 B (3 B activos) | 1M | Sí | Apache 2.0 | MLX, Apple Silicon |
| Qwen/Qwen4-35B-A3B (stock) | MoE | 55,96 B (3 B activos) | 1M | Sí (variante VL) | no disponible | Pesos HF |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | MoE | 55,96 B (3 B activos) | 1M | no disponible | no disponible | Pesos HF |

La comparativa es esencialmente intra-familia: este build es la conversión MLX bf16 con torre de visión del edit uncensored del Qwen4-35B-A3B original. No hay datos comparativos con modelos de otras familias en la informacion disponible.

## Limitaciones y advertencias

- Modelo "uncensored"/abliterated: elimina deliberadamente los rechazos de seguridad. Generará contenido que el modelo original se negaría a producir (seguridad, armas, drogas, contenido adulto). Su uso conlleva responsabilidad legal y ética directa del operador.
- Riesgo de alucinación: no evaluado específicamente; las mediciones se limitan a perplexity, velocidad y pruebas de sanidad superficiales (6 prompts).
- Compatibilidad: requiere una rama no fusionada de `mlx-lm` y `trust_remote_code` (el tokenizador es código remoto), lo que introduce riesgo de supply chain y de roturas con futuras versiones.
- El modo thinking está activo por defecto: con `max_tokens` pequeños puede devolver solo razonamiento sin respuesta final; usar `enable_thinking=False` o límites generosos.
- Mediciones de rendimiento son single-run en una única máquina (M3 Ultra): el propio editor las califica de guía, no de benchmark suite.
- Cuantización: la cuantización uniforme 4-bit estándar (`mlx_lm.convert -q`) degrada la perplexity ~34 % en esta arquitectura; usar la receta específica del editor si se necesita 4-bit.
- Licencia Apache 2.0: sin restricciones de uso comercial, pero hereda las condiciones del modelo base Qwen.
- Idiomas soportados: no especificados; las pruebas de sanidad incluyen turco y ruso, pero no hay garantía documentada de calidad en castellano.

## Enlaces

- Ficha del modelo: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-bf16
- Modelo base uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variantes cuantizadas: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-4bit, https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-6bit, https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-8bit
- PR de soporte qwen4_moe en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Scripts de conversión y resultados: https://github.com/devrim-1283/qwen-mlx-builds
