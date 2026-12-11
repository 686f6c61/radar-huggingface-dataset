# Egzakta/Kvark-Sparkle-2.0-35B-A3B-FP8

## Resumen

Kvark-Sparkle-2.0-35B-A3B-FP8 es la versión en precisión FP8 del modelo Kvark-Sparkle-2.0-35B-A3B, desarrollado por Egzakta. Se trata de un ajuste fino orientado a la reducción de tokens de razonamiento sobre el modelo base Qwen4-35B-A3B, una arquitectura MoE (mixture of experts) con capacidades multimodales de entrada imagen-texto. La versión FP8 está pensada para servir el modelo con vLLM y SGLang, e incluye la cabeza de predicción multi-token (MTP) y el codificador visual.

El objetivo del modelo es reducir el coste de inferencia en tareas de razonamiento: según la model card, consigue un 46,8 % menos de tokens de razonamiento en la mediana y un 24,9 % menos en la media frente a Qwen4-35B-A3B-FP8, con una pérdida de precisión de 1,92 puntos porcentuales (71,57 % frente a 73,48 % sobre 313 problemas). La velocidad de decodificación con MTP activo alcanza los 4.785 tokens por segundo en una H200, 1,62 veces la tasa sin drafter.

Los pesos FP8 de las proyecciones de atención son los propios de Qwen; Sparkle 2.0 modifica 130 proyecciones de atención (en BF16 también en el checkpoint FP8 de Qwen), y el resto de tensores son idénticos byte a byte a los de Qwen/Qwen4-35B-A3B-FP8. El repositorio ocupa 60,2 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atención QSA (Qwen Sparse Attention) y capas Gated DeltaNet; incluye cabeza MTP y codificador visual |
| Parametros totales | 56.823.261.843 (56,8 mil millones) |
| Parametros activos | 35B-A3B (aproximadamente 3 mil millones activos, según nomenclatura del modelo base) |
| Longitud de contexto | Hasta 1.048.576 tokens (calculado a partir de config.json; la model card documenta KV cache a 32K, 131K y 1M) |
| Tipos de cuantizacion | FP8 (pesos), escalas de bloque FP32, tensores BF16; KV cache NVFP4 opcional en vLLM |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8 y BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer MoE con atención dispersa QSA y capas Gated DeltaNet, e incorpora una cabeza de predicción multi-token (MTP) para decodificación especulativa. La versión FP8 conserva el codificador visual y la cabeza MTP. Según la model card, 64.231 tensores (31.616 pesos FP8, 31.488 escalas de bloque FP32, 1.124 tensores BF16 y 3 tensores de índice) son idénticos a los de Qwen/Qwen4-35B-A3B-FP8 en la revisión 4d35041fcd017a5608bd83bb65388757919d029c; las 130 proyecciones de atención modificadas se mantienen en BF16.

El ajuste fino de Sparkle 2.0 se orienta a "efficient reasoning": reducir la longitud de las cadenas de razonamiento manteniendo la precisión. La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO; esa información se remite a la model card principal del modelo base BF16. La innovación técnica destacable es la combinación de MTP con decodificación especulativa (MTP=3) y la reducción de tokens de razonamiento, que en la práctica reduce el coste por consulta.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo "thinking" configurable por petición mediante `reasoning_effort` (niveles como `high` u `off`).
- Entrada multimodal imagen-texto (pipeline image-text-to-text) gracias al codificador visual incluido.
- Razonamiento matemático y aritmético (los benchmarks de velocidad usan prompts aritméticos cortos).
- Soporte de tool calling / function calling mediante los parsers `qwen4` en vLLM y el detector `qwen4_detector.py` en SGLang.
- Compatibilidad con agentes y razonamiento multi-paso a través de la API compatible con OpenAI.
- Decodificación especulativa con MTP para acelerar la generación.
- Capacidades multilingües limitadas: la model card solo declara inglés.

## Casos de uso

- Razonamiento matemático y aritmético de alto volumen: el modelo reduce los tokens de razonamiento un 46,8 % en la mediana, lo que abarata consultas repetitivas de cálculo y verificación numérica en pipelines de datos.
- Asistentes de razonamiento con coste controlado: al recortar la longitud de las cadenas de pensamiento, encaja en servicios donde el coste por token de salida es crítico y se tolera una pérdida de precisión de en torno a 2 puntos.
- Procesamiento de documentos con imágenes: el codificador visual y el pipeline image-text-to-text permiten extraer y razonar sobre contenido de capturas, formularios o gráficos.
- Agentes con tool calling: los parsers `qwen4` en vLLM y SGLang permiten integrar el modelo en flujos de agentes que invocan funciones externas, con `--enable-auto-tool-choice`.
- Despliegue en una sola GPU de 80 GB: los pesos FP8 ocupan 39,7 GB en GPU y la tabla n-gram de 20,5 GB en RAM de host, lo que permite servir el modelo con contexto largo en una H200 o A100 de 80 GB.
- Generación de código y razonamiento técnico: aunque la model card no publica benchmarks de código, el modelo hereda las capacidades del base Qwen4-35B-A3B y admite modo thinking para tareas de depuración y explicación.
- Evaluación comparativa de eficiencia: útil como referencia para medir el trade-off precisión/coste frente al base Qwen4 en paneles de evaluación propios.

## Benchmarks y rendimiento

Resultados sobre 313 problemas retenidos de 10 benchmarks, frente a Qwen/Qwen4-35B-A3B-FP8 en el mismo harness (vLLM, MTP=3, thinking en `high`, mismos prompts y muestreo):

| Metrica | Kvark-Sparkle-2.0-35B-A3B-FP8 | Qwen4-35B-A3B-FP8 | Diferencia |
|---|---:|---:|---:|
| Precisión | 71,57 % (224/313) | 73,48 % (230/313) | -1,92 pp, intervalo 95 % -5,8 a +2,2 |
| Tokens de razonamiento, mediana | 259 | 487 | -46,8 % |
| Tokens de razonamiento, media | 4.592 | 6.118 | -24,9 % |
| Respuestas cortadas en el límite de 32.768 tokens | 22 | 35 | — |

En el panel de desarrollo de 160 ítems ambos modelos obtienen 73,1 %. Velocidad en vLLM sobre una H200 con 32 prompts aritméticos cortos decodificados simultáneamente (hasta 1.024 tokens cada uno, tras calentamiento de 4 prompts):

| Configuracion | Tokens generados | Tiempo | Throughput de salida | Relativo |
|---|---:|---:|---:|---:|
| MTP=0 (sin drafter) | 24.372 | 8,27 s | 2.948 tok/s | 1,00x |
| MTP=3 (con drafter) | 23.445 | 4,90 s | 4.785 tok/s | 1,62x |

El tiempo por respuesta frente a Qwen4-35B-A3B-FP8 no se ha medido.

## Requisitos de hardware

- VRAM estimada: 39,7 GB de pesos en GPU en FP8; la tabla n-gram de 20,5 GB reside en RAM de host.
- GPU recomendadas: una H200 o A100 de 80 GB permite alojar el modelo y contexto largo; también cabe en GPUs de 80 GB en general.
- No cabe en GPUs de consumo de 24 GB (RTX 4090) ni de 48 GB sin cuantización adicional no documentada.
- KV cache BF16 por secuencia: 0,6 GiB a 32.768 tokens, 2,5 GiB a 131.072 tokens y 20 GiB a 1.048.576 tokens; el estado Gated DeltaNet ocupa unos 60 MiB independientemente del contexto. Con KV cache NVFP4 el consumo es aproximadamente 3,6 veces menor.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4`) y SGLang (cookbook de Qwen4-35B-A3B). La model card no menciona llama.cpp, Ollama ni TGI.
- Throughput medido: 4.785 tok/s con MTP=3 y 2.948 tok/s con MTP=0 en una H200 con 32 peticiones concurrentes.
- La RAM de host necesaria no se ha medido, pero debe alojar al menos la tabla de 20,5 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (313 problemas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kvark-Sparkle-2.0-35B-A3B-FP8 | 56,8B totales (35B-A3B) | hasta 1.048.576 | 71,57 % | Apache 2.0 | Hugging Face, vLLM, SGLang |
| Qwen/Qwen4-35B-A3B-FP8 | 35B-A3B | no disponible en la informacion | 73,48 % | no disponible en la informacion | Hugging Face, vLLM, SGLang |
| Egzakta/Kvark-Sparkle-2.1-35B-A3B-FP8 | 35B-A3B | no disponible en la informacion | cierra la brecha de precisión con el base según la model card | Apache 2.0 | Hugging Face |

La comparativa con otras familias de modelos del mismo tamaño no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de precisión de 1,92 puntos porcentuales frente al base Qwen4-35B-A3B-FP8, con un intervalo de confianza del 95 % que va de -5,8 a +2,2 puntos; el resultado no descarta diferencias mayores en otros conjuntos.
- 22 respuestas se cortaron en el límite de 32.768 tokens durante la evaluación, lo que puede afectar a tareas de razonamiento muy largo.
- Solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está documentado.
- La model card advierte de que el comando de servidor vLLM con parsers `qwen4` y KV cache NVFP4 no ha sido probado por los autores; los benchmarks se ejecutaron en el motor offline de vLLM con la KV cache por defecto.
- Usar los parsers de Qwen3 en lugar de los de Qwen4 provoca que, con `reasoning_effort` en `off`, toda la respuesta se devuelva como razonamiento.
- El consumo de RAM de host no se ha medido; debe reservarse al menos el espacio de la tabla n-gram de 20,5 GB.
- Existe una versión más reciente (Kvark-Sparkle-2.1-35B-A3B-FP8) que, según la model card, mantiene la reducción de tokens y cierra la brecha de precisión con el base; conviene evaluar su uso en producción.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un ajuste fino sobre Qwen4, hereda los del modelo base.
- Licencia Apache 2.0, que permite uso comercial con las obligaciones habituales de atribución y aviso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Egzakta/Kvark-Sparkle-2.0-35B-A3B-FP8
- Modelo base BF16: https://huggingface.co/Egzakta/Kvark-Sparkle-2.0-35B-A3B
- Versión 2.1 FP8: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B-FP8
- Adaptador LoRA 2.1: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B-LoRA
- Dataset de evaluaciones: https://huggingface.co/datasets/Egzakta/Kvark-Sparkle-2.0-35B-A3B-evals
- Checkpoint FP8 de Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Receta de vLLM para Qwen4-35B-A3B: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
