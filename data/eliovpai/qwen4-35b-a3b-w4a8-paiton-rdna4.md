# EliovpAI/Qwen4-35B-A3B-W4A8-Paiton-RDNA4

## Resumen

Qwen4-35B-A3B-W4A8-Paiton-RDNA4 es una cuantización de 4 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por EliovpAI y empaquetada específicamente para su ejecución en una única GPU AMD Radeon AI PRO R9700 de 32 GB mediante el runtime Paiton sobre vLLM 0.29 con kernels HIP propios. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, según indica el nombre; el repositorio cuantizado ocupa 44,6 GB y declara 1.534.110.464 parámetros en los tensores safetensors, cifra que no concuerda con el tamaño nominal y que probablemente refleja solo parte de los pesos o un recuento parcial del formato.

La relevancia del artefacto es fundamentalmente de infraestructura: demuestra un pipeline de cuantización mixta (expertos en 4 bits con grupos de escala de 64 pesos, es decir 4,125 bits por peso de experto, y pesos densos en fp8 e4m3 con una escala por fila) que cabe en una GPU de consumo profesional AMD y que mantiene una fidelidad alta frente al modelo de 16 bits, con una divergencia KL de 0,0347 y un 92,90 % de coincidencia en el token más probable. El contexto declarado es de 262.144 tokens por petición, con una caché KV total de 430.944 tokens en páginas fp8.

El modelo no es utilizable con vLLM estándar: requiere la imagen de runtime Paiton y el plugin paiton-vllm-plugin, e incluye por defecto un drafter de decodificación especulativa (Paiton-Q4-35B-Draft). Está publicado bajo licencia Apache 2.0 y su fecha de creación es el 5 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con capa de predicción multi-token (MTP); modelo base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (nominal, según nombre del modelo); 1.534.110.464 declarados en safetensors |
| Parametros activos | 3.000 millones (según nombre del modelo) |
| Longitud de contexto | 262.144 tokens por petición; caché KV total de 430.944 tokens |
| Tipos de cuantizacion | W4A8: expertos enrutados en 4 bits (grupo de escala de 64 pesos, 4,125 bits/peso); atención, experto compartido y pesos densos en fp8 e4m3 con una escala por fila; caché KV en fp8 (páginas QSA) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, organizados por capas (`layers/`), capa MTP (`mtp/`), tabla n-gram PLE y partes de 16 bits en `common/`; manifiesto `manifest.json` y `FORMAT.md` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos por token, e incluye una capa de predicción multi-token (MTP) que el repositorio cuantizado distribuye por separado en el directorio `mtp/`. La model card no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO; esa información corresponde al modelo base y no está incluida en la información proporcionada.

La innovación técnica del artefacto es la cuantización heterogénea orientada a hardware AMD RDNA4: los expertos enrutados se codifican en 4 bits con grupos de escala de 64 pesos, mientras que las capas de atención, el experto compartido y el resto de pesos densos se mantienen en fp8 e4m3 con una escala por fila, lo que preserva la precisión donde más impacta. El runtime incorpora decodificación especulativa mediante un drafter propio activado por defecto, y la model card reporta métricas de fidelidad frente al modelo de 16 bits medidas sobre 118 conversaciones de chat y agente (169.310 tokens puntuados): KL de 0,0347 (intervalo del 95 %: 0,0314–0,0382; el modelo de 16 bits contra sí mismo da 0,0142) y diferencia de log-verosimilitud de -0,0013. El formato de pesos está documentado tensor a tensor en `FORMAT.md`, con sumas de verificación SHA256 por fichero.

## Capacidades

- Generación de texto conversacional y de propósito general, heredada del modelo base Qwen4-35B-A3B.
- Razonamiento matemático: puntuaciones de GSM8K del 93,3 % con drafter activado y 94,0 % desactivado.
- Generación de código: HumanEval del 95,7 % en ambos modos.
- Conocimiento y razonamiento de dominio amplio: MMLU-Pro del 84,2 % con drafter y 83,8 % sin él.
- Modo de razonamiento explícito (thinking) desactivable por petición mediante `chat_template_kwargs` con `enable_thinking`; por defecto está desactivado.
- Decodificación especulativa integrada mediante el drafter Paiton-Q4-35B-Draft, activado por defecto en la imagen de runtime.
- Servido como API compatible con OpenAI en el puerto 8000 bajo el nombre de modelo `qwen4`.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling y de agentes multi-paso: no confirmado explícitamente en la model card, aunque las pruebas de fidelidad incluyen conversaciones de agente.

## Casos de uso

- Despliegue de inferencia en una sola GPU AMD R9700: el caso de uso central del artefacto es servir un MoE de 35.000 millones en 32 GB de VRAM con 230 tok/s en decodificación de una petición y 618,8 tok/s agregados con ocho peticiones concurrentes, lo que permite montar un endpoint de chat de producción sin clúster multi-GPU.
- Asistentes conversacionales de contexto largo: con 262.144 tokens por petición y una caché KV total de 430.944 tokens, el modelo puede mantener conversaciones o documentos extensos en memoria; tras un prompt de 28.241 tokens decodifica a 189,6 tok/s y tras uno de 114.004 tokens a 175,7 tok/s.
- Procesamiento por lotes de prompts grandes: la lectura de prompts se mantiene entre 9.250 tok/s con 1.528 tokens y 8.747 tok/s con 47.028 tokens, lo que hace viable clasificación, extracción o resumen de documentos largos en lote.
- Evaluación y experimentación con cuantización en hardware AMD: el repositorio incluye `FORMAT.md`, `manifest.json` y sumas SHA256, lo que lo convierte en una referencia reproducible para validar pipelines de cuantización W4A8 sobre ROCm y RDNA4.
- Sustitución del modelo de 16 bits en entornos con VRAM limitada: la divergencia KL de 0,0347 y el 92,90 % de coincidencia en el token principal permiten usar esta versión donde el modelo completo no cabe, aceptando una pérdida de fidelidad acotada y medida.
- Generación de código asistida en pipelines internos: con HumanEval del 95,7 % y servidor compatible con OpenAI, puede integrarse en herramientas de autocompletado o revisión de código que consuman la API en el puerto 8000.
- Razonamiento matemático y tareas de precisión con thinking activado: GSM8K del 93,3 % con el modo de razonamiento habilitado por petición, adecuado para validación de cálculos o tutoría automatizada.

## Benchmarks y rendimiento

Rendimiento de servicio en una AMD Radeon AI PRO R9700 (32 GB), imagen `qwen4-35b-a3b-rocm10-vllm029-20261205-r1`, tarjeta a 300 W, perfil estándar de BetterBench 0.6.0, temperatura 0,7, thinking desactivado y drafter activado:

| Metrica | Valor |
|---|---|
| Decodificacion, 1 peticion | 230,0 tok/s |
| Decodificacion, 2 peticiones | 338,9 tok/s |
| Decodificacion, 4 peticiones | 475,4 tok/s |
| Decodificacion, 8 peticiones | 618,8 tok/s |
| Lectura de prompt, 1.528 tokens | 9.250 tok/s |
| Lectura de prompt, 5.906 tokens | 9.012 tok/s |
| Lectura de prompt, 11.813 tokens | 8.903 tok/s |
| Lectura de prompt, 23.560 tokens | 8.813 tok/s |
| Lectura de prompt, 47.028 tokens | 8.747 tok/s |
| Primer token, prompt corto | 66 ms |
| Primer token, prompt de 114.004 tokens | 13,6 s |
| Decodificacion tras prompt de 28.241 tokens, 1 peticion | 189,6 tok/s |
| Decodificacion tras prompt de 114.004 tokens, 1 peticion | 175,7 tok/s |

Calidad frente al modelo de 16 bits y puntuaciones de tarea (thinking activado):

| Metrica | 3 bits, drafter on / off | 4 bits, drafter on / off |
|---|---|---|
| KL frente a 16 bits | no disponible | 0,0347 [0,0314, 0,0382] |
| Coincidencia de token principal | no disponible | 92,90 % |
| GSM8K (1.319 preguntas) | 94,2 / 94,1 % | 93,3 / 94,0 % |
| HumanEval (164) | 98,8 / 97,0 % | 95,7 / 95,7 % |
| MMLU-Pro (subconjunto emparejado) | 84,5 / 84,5 % | 84,2 / 83,8 % |

Ninguna de las diferencias entre modos alcanza significación estadística: todos los intervalos del 95 % contienen cero. Las filas de MMLU-Pro comparan solo las preguntas que ambos brazos completaron (1.306 para 3 bits, 1.193 para 4 bits).

## Requisitos de hardware

- VRAM: el repositorio pesa 44,6 GB, por encima de los 32 GB de la R9700; el servido requiere el runtime Paiton con sus kernels HIP y gestión de caché KV en páginas fp8, no un cargador estándar.
- GPU objetivo: una AMD Radeon AI PRO R9700 de 32 GB (arquitectura RDNA4), medida a 300 W.
- GPU de consumo: el artefacto está pensado para una GPU profesional de consumo/workstation AMD; no se documenta compatibilidad con GPUs NVIDIA ni con otras Radeon.
- Despliegue: imagen de runtime Paiton sobre vLLM 0.29 con el plugin `paiton-vllm-plugin`; los pesos no cargan en vLLM estándar. El lanzamiento se hace con `bash models/Qwen4-35B-A3B/run-qwen4-35b.sh --weights 4bit` desde un checkout del plugin, que descarga el repositorio en una revisión fijada, verifica cada fichero contra `SHA256SUMS` y arranca un servidor compatible con OpenAI en el puerto 8000.
- Latencia: 66 ms hasta el primer token con prompt corto y 13,6 s con un prompt de 114.004 tokens.
- Throughput: 230 tok/s con una petición y 618,8 tok/s con ocho en vuelo; lectura de prompts en torno a 9.000 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W4A8-Paiton-RDNA4 (este) | 35B totales / 3B activos (nominal) | 262.144 tokens | Apache 2.0 | safetensors Paiton, AMD RDNA4 | GSM8K 93,3 %, HumanEval 95,7 %, MMLU-Pro 84,2 % |
| Qwen4-35B-A3B (16 bits, base) | 35B totales / 3B activos (nominal) | no disponible | Apache 2.0 | safetensors | Referencia de fidelidad; KL 0,0347 frente a este |
| Versión de 3 bits del mismo autor | 35B totales / 3B activos (nominal) | no disponible | Apache 2.0 | safetensors Paiton, AMD RDNA4 | GSM8K 94,2 %, HumanEval 98,8 %, MMLU-Pro 84,5 %; misma velocidad de lectura de prompts |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de runtime propietario del ecosistema del autor: los pesos no cargan en vLLM estándar y exigen la imagen Paiton y el plugin `paiton-vllm-plugin`, lo que limita la portabilidad y añade un punto único de dependencia.
- Compatibilidad de hardware restringida: diseñado y medido exclusivamente para una AMD Radeon AI PRO R9700 (RDNA4); no hay datos de funcionamiento en otras GPU.
- Discrepancia en el recuento de parámetros: el nombre indica 35B totales y 3B activos, pero los safetensors declaran 1.534.110.464 parámetros; conviene verificar la integridad y composición del repositorio antes de usarlo en producción.
- Pérdida de fidelidad respecto al modelo de 16 bits: KL de 0,0347 y 92,90 % de coincidencia en el token principal implican que aproximadamente 7 de cada 100 tokens más probables difieren del modelo completo.
- Riesgo de alucinación: no se documenta ninguna evaluación específica de veracidad ni de sesgos; las métricas publicadas se limitan a GSM8K, HumanEval y MMLU-Pro.
- Idiomas soportados: no disponible; no se puede confirmar el comportamiento multilingüe del modelo cuantizado.
- Tool calling y agentes: no confirmado explícitamente en la model card, aunque las pruebas de fidelidad incluyen conversaciones de agente.
- Modo thinking desactivado por defecto: requiere pasar `chat_template_kwargs` con `enable_thinking: true` en cada petición para activarlo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el runtime deben verificarse por separado; el autor no ofrece garantías sobre el comportamiento en producción.
- Repositorio con muy poca adopción (7 descargas, 0 likes) y creado en diciembre de 2026: sin validación independiente por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EliovpAI/Qwen4-35B-A3B-W4A8-Paiton-RDNA4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Plugin de vLLM Paiton: https://github.com/Eliovp-BV/paiton-vllm-plugin
- Guía del modelo (opciones, requisitos y tabla completa de velocidad): https://github.com/Eliovp-BV/paiton-vllm-plugin/blob/qwen4-35b-a3b-rocm10-vllm029-20261205-r1/models/Qwen4-35B-A3B/README.md
