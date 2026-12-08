# Egzakta/Kvark-Sparkle-2.0-35B-A3B-FP8

## Resumen

Kvark-Sparkle-2.0-35B-A3B-FP8 es la versión cuantizada en FP8 del modelo Kvark-Sparkle-2.0-35B-A3B, desarrollado por Egzakta. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura Mixture of Experts (MoE) derivada de la familia Qwen4, diseñado específicamente para razonamiento eficiente: reduce el número de tokens de razonamiento manteniendo una precisión cercana a la del modelo base de referencia. La cuantización FP8 está pensada para servir el modelo con vLLM y SGLang en hardware de 80 GB.

El modelo incorpora una cabeza de predicción multi-token (MTP) y un codificador de visión, y conserva los tensores FP8 originales de Qwen para la gran mayoría de los pesos. Solo 130 proyecciones de atención se modifican respecto al checkpoint FP8 de Qwen, lo que facilita su integración con los parsers y recetas de despliegue de Qwen4.

Es relevante ahora porque ofrece una vía práctica de reducir el coste de inferencia en modelos de razonamiento: en 313 problemas de evaluación, recorta un 46,8 % los tokens de razonamiento en la mediana con una pérdida de precisión de 1,92 puntos porcentuales, y la decodificación especulativa con MTP=3 multiplica por 1,62 el throughput en una H200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas QSA (atención lineal) y Gated DeltaNet, cabeza MTP y codificador de visión |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | 35B-A3B (aproximadamente 3B activos, según nomenclatura) |
| Longitud de contexto | Hasta 1.048.576 tokens (caché KV calculada); contexto de entrenamiento no disponible |
| Tipos de cuantizacion | FP8 (pesos), BF16 (proyecciones de atención y algunos tensores), FP32 (escalas de bloque) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8), compatible con transformers, vLLM y SGLang |

## Arquitectura y entrenamiento

El modelo es una variante afinada de Qwen4-35B-A3B con arquitectura MoE. Combina 10 capas QSA (atención lineal con indexador) y capas Gated DeltaNet, con 2 cabezas KV de 256 dimensiones, lo que da un coste de caché KV de 20 KiB por token en BF16. Incluye una cabeza de predicción multi-token (MTP) que actúa como drafter para decodificación especulativa, y un codificador de visión que habilita la entrada image-text-to-text.

En cuanto a la cuantización, los tensores FP8 son los originales de Qwen; el autor solo modifica 130 proyecciones de atención que en el checkpoint FP8 de Qwen ya están en BF16. Los 64.231 tensores restantes (31.616 pesos FP8, 31.488 escalas de bloque FP32, 1.124 tensores BF16 y 3 tensores de índice) son idénticos byte a byte al checkpoint `Qwen/Qwen4-35B-A3B-FP8` en la revisión indicada. Los detalles de entrenamiento, composición del dataset, número de tokens y uso de RLHF/DPO no están disponibles en la información proporcionada; se remite a la model card principal.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento (thinking) configurable mediante `reasoning_effort` (niveles como `high` u `off`).
- Razonamiento eficiente: produce menos tokens de razonamiento que el modelo base de referencia, con una reducción del 46,8 % en la mediana.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al codificador de visión incluido.
- Soporte de tool calling / function calling mediante el parser `qwen4` en vLLM y SGLang.
- Compatible con agentes y razonamiento multi-paso a través de la API compatible con OpenAI.
- Decodificación especulativa con MTP (hasta 3 tokens especulativos) para acelerar la inferencia.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Razonamiento matemático y aritmético en producción: el modelo resuelve problemas de aritmética y lógica con menos tokens de razonamiento, lo que reduce el coste por consulta en entornos de alta demanda; el benchmark de velocidad usa precisamente 32 prompts aritméticos concurrentes.
- Asistentes de razonamiento con control de esfuerzo: permite ajustar `reasoning_effort` por petición para equilibrar latencia y precisión, útil en aplicaciones donde algunas consultas requieren pensamiento profundo y otras respuestas rápidas.
- Análisis de documentos con imágenes: al ser image-text-to-text, puede procesar capturas, diagramas o formularios junto con texto, adecuado para extracción de información estructurada.
- Agentes con tool calling: la integración con el parser `qwen4` y `--enable-auto-tool-choice` permite construir pipelines de agentes que invocan funciones externas en vLLM.
- Servicio de inferencia de alto throughput: con MTP=3 alcanza 4.785 tokens/s en una H200, adecuado para backends de chat o generación masiva por lotes.
- Contextos largos: la caché KV calculada permite hasta 1.048.576 tokens (20 GiB en BF16, aproximadamente 3,6 veces menos con NVFP4), útil para análisis de repositorios o conversaciones extensas.
- Evaluación comparativa de eficiencia de razonamiento: el modelo y sus registros de evaluación publicados permiten reproducir estudios sobre trade-offs entre precisión y tokens de razonamiento.

## Benchmarks y rendimiento

Resultados en 313 problemas retenidos de 10 benchmarks, comparados con `Qwen/Qwen4-35B-A3B-FP8` en el mismo arnés (vLLM, MTP=3, thinking en `high`, mismos prompts y muestreo):

| Métrica | Kvark-Sparkle-2.0-35B-A3B-FP8 | Qwen4-35B-A3B-FP8 | Diferencia |
|---|---:|---:|---|
| Precisión | 71,57 % (224/313) | 73,48 % (230/313) | -1,92 pp, intervalo 95 % -5,8 a +2,2 |
| Tokens de razonamiento, mediana | 259 | 487 | -46,8 % |
| Tokens de razonamiento, media | 4.592 | 6.118 | -24,9 % |
| Respuestas cortadas en el límite de 32.768 tokens | 22 | 35 | — |

En el panel de desarrollo de 160 ítems, ambos modelos obtienen 73,1 %.

Velocidad en proceso con vLLM en una H200 (32 prompts aritméticos cortos concurrentes, hasta 1.024 tokens cada uno, tras un calentamiento de 4 prompts):

| Configuración | Tokens generados | Tiempo real | Throughput de salida | Relativo |
|---|---:|---:|---:|---:|
| MTP=0 (drafter desactivado) | 24.372 | 8,27 s | 2.948 tok/s | 1,00x |
| MTP=3 (drafter activado) | 23.445 | 4,90 s | 4.785 tok/s | 1,62x |

El tiempo por respuesta frente a Qwen4-35B-A3B-FP8 no se ha medido. Las tablas por benchmark, el método y las limitaciones están en la model card principal.

## Requisitos de hardware

- VRAM estimada: vLLM mantiene 39,7 GB de pesos en la GPU y la tabla de n-gramas de 20,5 GB en RAM del host; una GPU de 80 GB aloja el modelo y un contexto largo.
- RAM del host: debe soportar al menos la tabla de 20,5 GB; el uso real no se ha medido.
- GPU recomendadas: H200 (mediciones de velocidad), A100 80 GB, H100 80 GB; cualquier GPU de 80 GB para servir con vLLM o SGLang.
- GPU de consumo: no se indica compatibilidad con GPU de consumo; el tamaño de pesos y la tabla en RAM lo hacen inviable en tarjetas de 24 GB sin estrategias adicionales no documentadas.
- Opciones de despliegue: vLLM (imagen Docker `vllm/vllm-openai:qwen4`, con parsers `qwen4`, caché KV NVFP4 y configuración especulativa MTP), SGLang (cookbook de Qwen4-35B-A3B), transformers como librería base.
- Latencia y throughput: 4.785 tok/s con MTP=3 frente a 2.948 tok/s con MTP=0 en una H200 (32 peticiones concurrentes); el tiempo por respuesta frente al modelo base no se ha medido.
- Caché KV por secuencia en BF16: 0,6 GiB a 32.768 tokens, 2,5 GiB a 131.072 tokens, 20 GiB a 1.048.576 tokens; estado Gated DeltaNet aproximadamente 60 MiB en cualquier contexto. La caché NVFP4 es aproximadamente 3,6 veces menor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión (313 problemas) | Tokens de razonamiento (mediana) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kvark-Sparkle-2.0-35B-A3B-FP8 | 56,8B totales (35B-A3B) | hasta 1.048.576 (calculado) | 71,57 % | 259 | Apache 2.0 | Hugging Face, vLLM, SGLang |
| Qwen4-35B-A3B-FP8 | 35B-A3B | no disponible | 73,48 % | 487 | no disponible en la información | Hugging Face, vLLM, SGLang |
| Kvark-Sparkle-2.0-35B-A3B (BF16) | 35B-A3B | no disponible | mismos resultados que la versión FP8 | 259 | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de precisión de 1,92 puntos porcentuales frente a Qwen4-35B-A3B-FP8 en el conjunto de 313 problemas, con un intervalo de confianza que incluye el cero (-5,8 a +2,2); la ventaja en eficiencia no es gratuita en exactitud.
- 22 respuestas quedaron cortadas en el límite de 32.768 tokens durante la evaluación, lo que puede afectar a tareas de razonamiento muy largo.
- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Riesgo de alucinación no cuantificado en la información disponible; como modelo de razonamiento, puede generar cadenas de pensamiento plausibles pero incorrectas.
- Sesgos conocidos no documentados en la información proporcionada.
- La configuración de servidor con parsers `qwen4` y caché KV NVFP4 no ha sido probada por el autor; los benchmarks se ejecutaron en el motor offline de vLLM con la caché KV por defecto.
- El uso de los parsers de Qwen3 en lugar de los de `qwen4` provoca que las peticiones con `reasoning_effort` en `off` devuelvan toda la respuesta como razonamiento.
- El uso de RAM del host no se ha medido; debe soportar al menos la tabla de 20,5 GB.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen4 del que deriva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Egzakta/Kvark-Sparkle-2.0-35B-A3B-FP8
- Modelo base (BF16): https://huggingface.co/Egzakta/Kvark-Sparkle-2.0-35B-A3B
- Resultados y método en la model card principal: https://huggingface.co/Egzakta/Kvark-Sparkle-2.0-35B-A3B#results
- Configuración de thinking y muestreo: https://huggingface.co/Egzakta/Kvark-Sparkle-2.0-35B-A3B#thinking-and-sampling
- Dataset de evaluaciones: https://huggingface.co/datasets/Egzakta/Kvark-Sparkle-2.0-35B-A3B-evals
- Checkpoint FP8 de Qwen de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Receta de vLLM para Qwen4-35B-A3B: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
