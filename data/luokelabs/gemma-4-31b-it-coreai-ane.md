# luokelabs/gemma-4-31B-it-CoreAI-ANE

## Resumen

Gemma 4 31B IT CoreAI ANE es una compilación experimental del modelo Gemma 4 31B instruct-tuning de Google para ejecutarse directamente sobre la Apple Neural Engine (ANE) mediante Core AI (macOS 27). Lo desarrolla Luoke Labs como publicación de investigación y no como modelo de producto: no hay garantías de soporte ni de actualización.

El modelo conserva la arquitectura densa de Gemma 4 31B (60 capas) y cuantiza los pesos a aproximadamente 3,8 bits por parámetro, de modo que el paquete completo ocupa 17,3 GB y cabe en un Mac con Apple silicon y 32 GB de memoria unificada. La ejecución se apoya en un runtime externo (repositorio gemma4-31b-ane) que combina el modelo en ANE con un drafter MTP de Google en la GPU para decodificación especulativa, alcanzando 26,1 tok/s en decodificación con prompts cortos y 20,1 tok/s a 15K de contexto en un Mac mini M6.

Su relevancia radica en demostrar que un modelo de 31B puede ejecutarse en el acelerador neural de Apple con un consumo de 0,92 J por token generado, frente a 2,24 J en la GPU (MLX 4-bit), con una calidad cercana a la del modelo de 4,5 bits (KL de 0,220 frente a 0,172). Es un experimento reproducible y documentado, útil para investigadores interesados en inferencia on-device en macOS.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso de 60 capas (compilado a paquetes `.aimodel` de Core AI para Apple Neural Engine) |
| Parámetros totales | 31B (según el modelo base Gemma 4 31B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 16K tokens (niveles de contexto de 4K, 8K y 16K) |
| Tipos de cuantización | Capas 0–35: LUT de 4 bits (tabla de 16 entradas, escala fp16 por canal); capas 36–59: LUT vectorial de 3 bits (codebook de 64 entradas, pares de pesos sobre pesos rotados con block-Hadamard); ~3,8 bits por peso en conjunto; GPTQ + destilación por capa y de modelo completo |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0, sujeto además a los términos de Gemma 4 |
| Formato de pesos | Paquetes Core AI `.aimodel` (10 chunks de 6 capas + `head.aimodel`), `embed_f16.npy`, `final_norm.npy`, `manifest.json`; no es cargable en transformers, MLX ni llama.cpp |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31B-it-qat-q4_0-unquantized`, un Gemma 4 31B denso con ajuste por instrucciones. Luoke Labs lo recompila en 10 chunks multifunción de 6 capas cada uno, con puntos de entrada para 1/8/32/64 tokens y para los niveles de contexto 4K, 8K y 16K, más un `head.aimodel` con la norma final y la cabeza de salida. Los embeddings de tokens (`embed_f16.npy`) se buscan en la CPU y el cómputo principal se ejecuta en la ANE.

La cuantización es heterogénea: las capas inferiores (0–35) usan tablas LUT de 4 bits con escala fp16 por canal, mientras que las capas superiores (36–59) emplean tablas vectoriales de 3 bits sobre pesos previamente rotados con block-Hadamard. El proceso es GPTQ seguido de destilación por capa y de modelo completo frente a los logits fp32, usando WikiText-2 y texto de chat autogenerado. El despliegue empareja el modelo con el drafter MTP de Google en la GPU (MLX 4 bits) para decodificación especulativa. No se detallan en la información disponible los datos de preentrenamiento, tokens vistos ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto conversacional e instruccional en inglés y chino.
- Razonamiento y respuesta a prompts complejos, heredados del modelo base ajustado por instrucciones.
- Decodificación especulativa mediante un drafter MTP externo que acelera la generación en aproximadamente un 30–80 % según la longitud del contexto.
- Ejecución on-device en macOS 27 con Core AI sobre Apple Neural Engine, sin depender de servidores externos.
- Salida compatible con el `chat_template.jinja` del modelo base.
- Inferencia en modo greedy (la model card indica que solo soporta decodificación greedy).
- Capacidad de evaluación reproducible: incluye referencias fp32 (`eval/ids.npy`, `eval/logits.npy`) para comprobar la divergencia KL respecto al modelo sin cuantizar.

## Casos de uso

- Investigación sobre inferencia neuronal en Apple silicon: el paquete permite medir throughput, energía y divergencia KL respecto al modelo fp32 en un Mac de 32 GB, con el runtime y los scripts de evaluación publicados.
- Desarrollo de asistentes locales en macOS: un Mac con 32 GB de memoria puede servir un modelo de 31B sin conexión, con 16K de contexto, para tareas de resumen, redacción y Q&A sobre documentación propia.
- Evaluación de decodificación especulativa: el emparejamiento con el drafter MTP en GPU es un banco de pruebas para medir el impacto de distintos drafters en la tasa de aceptación y en la latencia de decodificación.
- Benchmarking de cuantización heterogénea: la combinación de 4 bits en capas bajas y 3 bits en capas altas permite comparar fórmulas de cuantización sobre un modelo denso de 31B con métricas KL y pilotos de 160 ítems (IFEval, HumanEval+, CMMLU).
- Prototipos de agentes de código en local: el modelo base es de instrucciones y puede generar código y explicar cambios en un flujo de desarrollo con privacidad de datos, siempre que se asuma la restricción de decodificación greedy y la ausencia de tool calling explícito en la documentación del paquete.
- Docencia y formación en despliegue de modelos: el repositorio documenta compilación, caché de `.aimodel`, requisitos de Python 3.13 y gestión de descargas, por lo que sirve como caso práctico de despliegue de LLM fuera de CUDA.
- Evaluación de consumo energético: la métrica de 0,92 J/token frente a 2,24 J/token en GPU permite justificar arquitecturas de inferencia orientadas a eficiencia en dispositivos de escritorio.

## Benchmarks y rendimiento

La model card publica métricas de un piloto de 160 ítems (IFEval / HumanEval+ / CMMLU) y medidas de rendimiento en un Mac mini M6 de 32 GB:

| Métrica | ANE (este modelo) | GPU (MLX 4-bit QAT + MTP) |
|---|---|---|
| IFEval (piloto 160 ítems) | 82,8 % | 85,9 % (modelo GPU de 4,5 bits) |
| HumanEval+ (piloto 160 ítems) | 90,6 % | 93,8 % (modelo GPU de 4,5 bits) |
| CMMLU (piloto 160 ítems) | 67,2 % | 68,8 % (modelo GPU de 4,5 bits) |
| Decodificación con MTP, prompts cortos | 26,1 tok/s | 19,9 tok/s |
| Decodificación con MTP a 1K / 8K / 15K | 32,1 / 20,5 / 20,1 tok/s | 17,8 / 13,8 / 11,2 tok/s |
| Prefill, 500–1000 tokens | 220–235 tok/s | 236–244 tok/s |
| Prefill de 15K tokens | 69,6–75,1 s | 71,4 s |
| Energía por token generado (máquina completa) | 0,92 J | 2,24 J |
| KL frente a fp32 (ref64) | 0,220 | 0,172 |
| Top-1 frente a fp32 (ref64) | 59 de 64 | 61 de 64 |

No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Memoria: requiere un Mac con Apple silicon y al menos 32 GB de memoria unificada; durante la ejecución quedan 3–5 GB libres.
- GPU / aceleradores: Apple Neural Engine integrada en Apple silicon; se asume un Mac mini M6 para las cifras publicadas. No se especifican GPU discretas.
- Cabe en GPU de consumo: no aplica a GPU NVIDIA o AMD; el formato `.aimodel` no se carga en transformers, MLX ni llama.cpp.
- Sistema operativo y herramientas: macOS 27 con Core AI, Xcode command line tools y Python 3.13; el repositorio de runtime recomienda `brew install python@3.13` o `uv`.
- Disco: 30–35 GB libres para la caché de compilación (el repositorio ocupa 17,3 GB). La primera carga compila el modelo para la ANE durante varios minutos, una vez por compilación de macOS.
- Latencia y throughput: 26,1 tok/s en decodificación con prompts cortos, 32,1 / 20,5 / 20,1 tok/s a 1K / 8K / 15K; prefill de 220–235 tok/s para 500–1000 tokens y 69,6–75,1 s para 15K tokens. La decodificación se reduce aproximadamente a la mitad si otra aplicación satura la GPU, y pueden aparecer bloqueos de la ANE de 300–900 ms tras periodos de inactividad.
- Opciones de despliegue: únicamente el runtime propio del repositorio `gemma4-31b-ane` (Core AI); no se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni MLX para este paquete.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gemma 4 31B IT CoreAI ANE (este modelo) | 31B densos | 16K | ~3,8 bits/param, `.aimodel` (Core AI) | 26,1 tok/s en decodificación; 82,8 / 90,6 / 67,2 en piloto IFEval / HumanEval+ / CMMLU | Apache-2.0 + términos Gemma 4 | Hugging Face, repo `gemma4-31b-ane` |
| Gemma 4 31B IT GPU (MLX 4-bit QAT + MTP) | 31B densos | No indicado en la model card | 4,5 bits/param, formato MLX | 19,9 tok/s en decodificación; 85,9 / 93,8 / 68,8 en el mismo piloto | Apache-2.0 + términos Gemma 4 | Repositorio de Luoke Labs y Google |
| Gemma 4 31B IT QAT Q4_0 (modelo base) | 31B densos | No disponible | 4 bits, formato estándar de Gemma | No disponible | Términos Gemma 4 | Hugging Face (`google/gemma-4-31B-it-qat-q4_0-unquantized`) |
| Otras alternativas de 30B en dispositivos Apple | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo de investigación: Luoke Labs indica explícitamente que no lo usa en sus productos y que no ofrece soporte ni garantías de actualización.
- Solo macOS 27 con Core AI y Apple silicon de 32 GB; no funciona en GPU NVIDIA/AMD ni en Macs de 16 GB.
- Solo texto: no incluye las torres de visión ni de audio del modelo base.
- Decodificación greedy únicamente; no se documenta soporte de muestreo probabilístico.
- Los paquetes `.aimodel` no se cargan en transformers, MLX ni llama.cpp, lo que limita la portabilidad y el ecosistema disponible.
- Calidad inferior a la del modelo de 4,5 bits en GPU: KL de 0,220 frente a 0,172, top-1 de 59/64 frente a 61/64 y caída de 1,6–3,2 puntos en el piloto de IFEval/HumanEval+/CMMLU.
- Rendimiento medido en una sola máquina (Mac mini M6, 32 GB); la documentación advierte de que la decodificación se reduce a aproximadamente la mitad si otra aplicación satura la GPU y de bloqueos de 300–900 ms en la ANE tras inactividad.
- Riesgo de alucinación propio de los LLM de 31B; no hay filtros ni evaluaciones de seguridad específicas en esta compilación.
- Licencia Apache-2.0 con término adicional: el uso queda sujeto a los términos de Gemma 4 de Google, que pueden restringir usos comerciales y requieren revisión legal antes de producción.
- El runtime se apoya en ANEMLL Forge (MIT) y en el drafter MTP de Google; no se garantiza la compatibilidad con futuras versiones de macOS o de los modelos de Gemma.
- Idiomas limitados a inglés y chino; no se declara soporte de español en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luokelabs/gemma-4-31B-it-CoreAI-ANE
- Repositorio de runtime: https://github.com/luokelabs/gemma4-31b-ane
- Documento de resultados: https://github.com/luokelabs/gemma4-31b-ane/blob/main/docs/results.md
- Receta de cuantización: https://github.com/luokelabs/gemma4-31b-ane/blob/main/docs/quantization.md
- Modelo base: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-unquantized
- Términos de licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- ANEMLL Forge (runtime de referencia): https://github.com/Anemll/anemll-forge
- uv (gestor de entornos Python): https://docs.astral.sh/uv/
