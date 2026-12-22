# abacusai/Smaug-Qwen4-35B-A3B-Multilingual-Dial-GGUF

## Resumen

Smaug-Qwen4-35B-A3B-Multilingual-Dial-GGUF es una cuantización en formato GGUF del modelo abacusai/Smaug-Qwen4-35B-A3B-Multilingual-Dial, un ajuste de Qwen4-35B-A3B (arquitectura MoE) desarrollado por Abacus.AI orientado a reducir la confusión de idiomas y cambios inesperados de alfabeto en respuestas multilingües. El problema que aborda es concreto: en modelos multilingües, el razonamiento interno (modo thinking) puede filtrar texto en otro script en mitad de una frase; según la model card, con el ajuste y el dial de Abacus.AI solo el 1,45 % de las respuestas Q4_K_M completadas sobre 2.000 prompts en alemán, japonés, polaco y ruso contenían texto en un alfabeto extranjero inesperado.

El modelo conserva la multimodalidad (pipeline image-text-to-text) y añade un dial de esfuerzo de razonamiento configurable en tiempo de inferencia (`enable_thinking`, `reasoning_effort` con valores como `low`, `high` o `xhigh`). La cuantización está pensada para ejecución local con llama.cpp; la variante recomendada Q4_K_M ocupa 36,0 GB en disco y unos 21,8 GiB de VRAM al arrancar con contexto de 32K y un slot de texto, lo que la hace viable en GPU de 24 GB. El repositorio incluye además proyector de visión (mmproj F16, 0,90 GB), cabeza draft MTP para decodificación especulativa e imatrix para recuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con soporte de MTP (multi-token prediction) y visión |
| Parametros totales | 55.518.065.792 (metadatos del Hub) |
| Parametros activos | No disponible (la nomenclatura 35B-A3B sugiere ~3B activos, dato no confirmado en la información proporcionada) |
| Longitud de contexto | 32.768 tokens en la configuración de referencia del autor (no se indica máximo nativo) |
| Tipos de cuantizacion | IQ3_M, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyector mmproj en F16; draft head MTP en Q4_K_M y Q8_0 |
| Idiomas soportados | en, de, ja, pl, ru (según metadatos; el ajuste se centra en evitar confusión de scripts en de/ja/pl/ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en formato no especificado |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Qwen4 con 55.518.065.792 parámetros totales según los metadatos del Hub y una nomenclatura 35B-A3B que indica un diseño de mezcla de expertos con un subconjunto reducido de parámetros activos por token. Incorpora MTP (multi-token prediction), aprovechado aquí mediante una cabeza draft opcional para decodificación especulativa, y una torre de visión servida mediante un proyector mmproj separado en GGUF. El ajuste de Abacus.AI combina el "fix" de LPFchan (Multilingual-Fix-LoRA v3.2) con un dial entrenado por Abacus.AI para controlar el esfuerzo de razonamiento.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La evaluación del ajuste se realizó sobre 2.000 prompts en alemán, japonés, polaco y ruso con el modo thinking activado, midiendo la aparición de texto en alfabetos extranjeros en respuestas completadas. Las cuantizaciones se evaluaron con llama-perplexity b12969 sobre 16 fragmentos de 2.048 tokens de WikiText-2 test, reportando divergencia KL frente al GGUF BF16 y porcentaje de coincidencia del token más probable.

## Capacidades

- Generación de texto y razonamiento con modo thinking configurable (`enable_thinking`, `reasoning_effort` con niveles `low`, `high` y `xhigh`).
- Capacidad multimodal de imagen a texto (pipeline image-text-to-text) mediante el proyector mmproj F16.
- Conversación multi-turno con plantilla Jinja (`--jinja`) y contexto de 32K en la configuración de referencia.
- Generación multilingüe en inglés, alemán, japonés, polaco y ruso con mitigación de confusión de scripts.
- Decodificación especulativa mediante cabeza draft MTP opcional (Q4_K_M de 1,29 GB o Q8_0 de 2,02 GB).
- Servido compatible con la API OpenAI de llama-server (`/v1/chat/completions`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente en la información proporcionada.

## Casos de uso

- Chat local multilingüe en GPU de 24 GB: con Q4_K_M (21,8 GiB de VRAM a 32K de contexto y un slot), el modelo permite conversaciones en alemán, japonés, polaco o ruso sin cambios inesperados de alfabeto, que era el fallo medido en el modelo base (1,45 % de respuestas afectadas frente a ejemplos con inserción de caracteres chinos en el BF16).
- Asistencia en idiomas europeos y japonés con requisitos de coherencia de script: útil en atención al cliente o soporte técnico donde una respuesta en alemán que derive a otro alfabeto resulta inaceptable; el dial de razonamiento permite bajar el esfuerzo (`reasoning_effort: low`) para reducir latencia en producción.
- Procesamiento de documentos con imágenes: gracias al proyector mmproj F16 (0,90 GB), el modelo puede recibir imágenes y texto, por ejemplo para extraer información de capturas o formularios escaneados en cualquiera de los cinco idiomas soportados.
- Despliegue en estaciones de trabajo con llama.cpp: el repositorio incluye imatrix para recuantizar a formatos más pequeños (IQ3_M de 27,7 GB, IQ4_XS de 31,0 GB) según el presupuesto de VRAM, lo que permite ajustar el equilibrio entre calidad (KL 0,1631 en IQ3_M frente a 0,0760 en Q4_K_M) y memoria.
- Aceleración de inferencia con decodificación especulativa: añadir la cabeza draft MTP (1,29 GB en Q4_K_M) permite reducir la latencia de generación en despliegues con un solo usuario o baja concurrencia.
- Evaluación comparativa de cuantizaciones: el autor publica métricas de KL y coincidencia de top token por cuantización, lo que sirve como referencia para decidir el formato en pipelines de investigación que requieran reproducir el comportamiento del BF16 con menos memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica métricas de fidelidad de cuantización frente al GGUF BF16 medidas con llama-perplexity b12969 sobre 16 fragmentos de 2.048 tokens de WikiText-2 test:

| Cuantizacion | Descarga | VRAM GPU | KL medio (menor es mejor) | Mismo top token |
|---|---:|---:|---:|---:|
| IQ3_M | 27,7 GB | 16,5 GiB | 0,1631 | 83,3 % |
| Q3_K_M | 29,0 GB | 17,7 GiB | 0,1568 | 84,0 % |
| IQ4_XS | 31,0 GB | 19,5 GiB | 0,0938 | 87,1 % |
| Q4_K_M | 36,0 GB | 21,8 GiB | 0,0760 | 88,2 % |
| Q5_K_M | 40,8 GB | 25,0 GiB | 0,0410 | 92,2 % |
| Q6_K | 51,0 GB | 28,5 GiB | 0,0266 | 93,1 % |
| Q8_0 | 59,4 GB | 36,2 GiB | 0,0180 | 94,6 % |

Las cifras de VRAM corresponden al arranque del servidor con contexto de 32K, un slot de texto y `--no-mmproj` en una RTX PRO 6000 Blackwell; excluyen el proyector y la cabeza draft. El uso pico durante una petición puede variar. La tabla n-gram ocupa aproximadamente dos quintos del archivo, y llama.cpp lee sus filas bajo demanda, por lo que el archivo en disco es mayor que la memoria medida.

## Requisitos de hardware

- VRAM estimada para inferencia (arranque, 32K de contexto, un slot de texto): de 16,5 GiB (IQ3_M) a 36,2 GiB (Q8_0); la variante recomendada Q4_K_M requiere 21,8 GiB.
- GPU recomendadas: RTX PRO 6000 Blackwell (configuración medida por el autor); por presupuesto de VRAM son adecuadas GPU de 24 GB para Q4_K_M o IQ4_XS (19,5 GiB), de 32 GB para Q5_K_M o Q6_K, y de 48 GB o más para Q8_0.
- Cabe en GPU de consumo de 24 GB con Q4_K_M, dejando margen adicional para otras aplicaciones, visión y decodificación especulativa; IQ4_XS ofrece más holgura.
- Opciones de despliegue: llama.cpp (llama-server), probado con el build b12969 y compatible con la API OpenAI; no se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. Se indica que la cabeza draft MTP opcional permite decodificación más rápida, sin cifras concretas.
- Ajustes de muestreo recomendados por el autor: `--temp 1.0 --top-p 0.95 --top-k 20 --min-p 0`, `-ngl 99 -np 1 -c 32768 --jinja`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smaug-Qwen4-35B-A3B-Multilingual-Dial-GGUF | 55,5B totales (MoE, ~3B activos según nomenclatura) | 32K en configuración de referencia | Multilingüe con mitigación de confusión de scripts y dial de razonamiento | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (base) | Mismo tamaño | No disponible | Modelo base sin ajuste multilingüe | No disponible en la información | Modelo base referenciado |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA v3.2 | LoRA sobre Qwen4-35B-A3B | No disponible | Corrección de confusión de idiomas mediante LoRA | No disponible en la información | LoRA en Hugging Face |

El autor indica que la model card del BF16 compara el modelo completo con Qwen4-35B-A3B y con el LoRA de LPFchan, pero los resultados de esa comparación no están incluidos en la información proporcionada. No se dispone de datos de benchmarks de tareas para establecer comparaciones de rendimiento con alternativas.

## Limitaciones y advertencias

- El modelo es una cuantización GGUF del ajuste; las métricas de fidelidad (KL y coincidencia de top token) muestran degradación creciente en cuantizaciones pequeñas (IQ3_M: KL 0,1631 y 83,3 % de coincidencia), por lo que formatos por debajo de Q4_K_M pueden alterar el comportamiento del BF16.
- La evaluación de confusión de scripts se limita a 2.000 prompts en alemán, japonés, polaco y ruso con thinking activado; no hay datos sobre otros idiomas ni sobre el modo sin thinking.
- Los idiomas declarados son en, de, ja, pl, ru; no se garantiza un comportamiento equivalente en castellano u otros idiomas.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad o benchmarks de razonamiento en la información disponible.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el LoRA de terceros pueden tener condiciones propias no detalladas aquí; conviene verificar la licencia de Qwen4-35B-A3B y del LoRA de LPFchan antes de producción.
- En llama.cpp b12969, `reasoning_effort` puesto a `off` por sí solo entra en conflicto con el valor por defecto del servidor y devuelve error; debe usarse `enable_thinking: false`. La opción `--reasoning-budget 0` por sí sola dejó el thinking activado en las pruebas del autor.
- El uso de visión requiere descargar el proyector mmproj F16 (0,90 GB) y arrancar con `--mmproj` en lugar de `--no-mmproj`; la memoria adicional no está incluida en las cifras de VRAM publicadas.
- El tamaño del repositorio (279,6 GB) incluye todas las cuantizaciones, proyectores, cabezas draft e imatrix; la descarga debe hacerse por archivo individual.
- No hay datos de latencia, throughput ni comportamiento bajo concurrencia alta (la configuración medida usa `-np 1`).

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Multilingual-Dial-GGUF
- Modelo base BF16: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Multilingual-Dial
- LoRA Multilingual-Fix de LPFchan: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Licencia: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Multilingual-Dial-GGUF/blob/main/LICENSE
- Página de Abacus.AI: https://abacus.ai
- Perfil de Abacus.AI en Hugging Face: https://huggingface.co/abacusai
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli
