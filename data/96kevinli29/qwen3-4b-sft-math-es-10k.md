# 96kevinli29/Qwen3-4B-SFT-Math-es-10k

## Resumen

Qwen3-4B-Math-SFT-Spanish-10k es un ajuste fino supervisado (SFT) de Qwen3-4B desarrollado por 96kevinli29 y colaboradores, entrenado sobre 9.491 trazas de razonamiento matemático de cadena larga escritas en castellano, traducidas automáticamente desde las trazas en inglés del dataset OpenR1-Math-220k. El modelo es un checkpoint de control del artículo "What Does Post-Training Change in Multilingual Reasoning?" (AAAI 2027), cuyo objetivo es aislar el efecto de entrenar en seis idiomas a la vez frente a entrenar en un único idioma, manteniendo constantes el resto de variables (datos, hiperparámetros, número de trazas).

La motivación del trabajo es que los modelos de razonamiento abiertos suelen resolver problemas planteados en francés, castellano o árabe razonando internamente en inglés, lo que impide al usuario verificar los pasos intermedios o detectar errores. Este checkpoint sirve como referencia para medir cuánto se gana o se pierde al forzar el idioma del razonamiento visible. Se trata de un modelo denso de 4.411 millones de parámetros, con licencia Apache 2.0 y una ventana de entrenamiento de hasta 32.768 tokens.

Es relevante ahora porque los autores publican de forma conjunta el modelo multilingüe (seis idiomas en un solo checkpoint) y los seis controles monolingües, junto con el conjunto de evaluación Multilingual-Math-Reasoning-Eval, lo que permite reproducir la comparativa completa. Para uso en producción, el propio autor recomienda el modelo multilingüe en lugar de este control.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (Qwen3), ajuste fino de parámetros completos |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens durante el entrenamiento; ventana nativa de Qwen3-4B (no especificada en la información disponible) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | es (castellano); evaluado en castellano e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); compatible con text-generation-inference y endpoints_compatible |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only causal con atención estándar y modo de razonamiento activado mediante etiquetas think. El ajuste fino es de parámetros completos con objetivo de entropía cruzada a nivel de token sobre toda la respuesta, incluyendo los pasos de razonamiento. Se usó el entrenador SFT de verl con FSDP, AdamW con learning rate 2e-5 y decaimiento coseno hasta 0,1x, warmup ratio 0,01, weight decay 0,1, precisión bfloat16 y recorte de gradiente 1,0. El batch fue de 4 trazas con contexto de hasta 32.768 tokens sobre 4 GPU A100-40GB en el clúster MeluXina (LuxProvide).

El dataset de entrenamiento son 9.491 soluciones matemáticas de cadena larga en castellano, traducidas automáticamente desde OpenR1-Math (open-r1/OpenR1-Math-220k). Se configuraron 3 épocas pero solo se ha publicado el checkpoint de la época 1. No consta RLHF ni DPO en esta fase; es SFT puro. La innovación metodológica no está en la arquitectura sino en el diseño experimental: este checkpoint es el control monolingüe que permite cuantificar el coste de entrenar simultáneamente en seis idiomas.

## Capacidades

- Generación de texto y razonamiento matemático de cadena larga en castellano, con el razonamiento visible dentro de etiquetas think.
- Resolución de problemas de competición (AIME, AMC) con presupuesto de hasta 24.576 tokens de generación.
- Razonamiento multilingüe controlado: produce trazas en castellano sin derivar al inglés, que es precisamente la variable que el modelo controla.
- Generación en inglés (evaluado también en ese idioma, con 68,8% de acierto).
- Formato conversacional: plantilla de chat de Qwen3 con modo thinking activado.
- Compatible con text-generation-inference y con endpoints compatibles de Hugging Face.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Investigación sobre razonamiento multilingüe: sirve como control experimental para medir el coste de entrenar en varios idiomas frente a uno solo, replicando la tabla del artículo con el mismo conjunto de evaluación.
- Evaluación de fidelidad idiomática del razonamiento: permite comprobar si un modelo mantiene la traza visible en el idioma de la pregunta, algo crítico para auditar pasos intermedios en entornos educativos.
- Tutoría matemática en castellano: el modelo expone el razonamiento paso a paso en el idioma del alumno, de modo que el estudiante puede seguir y verificar cada paso en lugar de recibir solo la respuesta final.
- Generación de datos sintéticos de razonamiento en castellano: sus trazas pueden usarse para aumentar datasets de entrenamiento matemático en español, con revisión humana posterior por tratarse de datos traducidos automáticamente.
- Reproducción de experimentos académicos: al estar publicados los seis controles monolingües, el modelo multilingüe y el conjunto de evaluación, permite reproducir el estudio completo con presupuesto de hardware modesto (4 A100-40GB para entrenar).
- Despliegue en investigación de alineación lingüística: útil para estudiar cómo el ajuste fino monolingüe afecta a la tasa de finalización y a los bucles de repetición en problemas largos.
- Prototipado de asistentes matemáticos en español con requisitos de licencia permisiva: la licencia Apache 2.0 permite uso comercial, aunque el autor desaconseja usarlo como base de producción frente al modelo multilingüe.

## Benchmarks y rendimiento

Evaluación sobre 70 problemas de competición (30 AIME-2026 y 40 AMC-2023) por idioma, del dataset Multilingual-Math-Reasoning-Eval, con 16 muestras por problema a temperatura 0,7 y presupuesto de 24.576 tokens. La métrica J exige respuesta correcta, razonamiento en el idioma solicitado y terminación.

| Idioma | Correcto | En idioma | Sin terminar | J@1 | J@16 | J@1 Qwen3-4B publicado | J@1 SFT multilingüe |
|---|---|---|---|---|---|---|---|
| Inglés | 68,8% | 99,8% | 6,7% | 68,8% | 88,6% | 80,4% | 71,7% |
| Castellano | 64,6% | 100,0% | 10,7% | 64,6% | 88,6% | 0,1% | 64,6% |

El dato más llamativo es el 0,1% de J@1 del Qwen3-4B original en castellano: el modelo base resuelve problemas pero casi nunca entrega el razonamiento en el idioma solicitado. Este control eleva esa cifra al 64,6%, con un 100% de respuestas en idioma y un 10,7% de generaciones que no terminan.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 9 GB solo para pesos, más overhead de activaciones y caché KV; con 24.576 tokens de generación la caché KV crece de forma significativa, por lo que se recomienda al menos 24 GB para contextos largos.
- GPU recomendadas: A100-40GB u H100 para evaluación a máxima longitud de contexto; RTX 4090 (24 GB) para inferencia en bf16 con contextos moderados.
- Cabe en GPU de consumo: sí, en RTX 4090 y potencialmente en GPUs de 16 GB con cuantización de 8 bits, aunque no se publican pesos cuantizados oficiales.
- Opciones de despliegue: transformers 4.x y 5.x (verificado por el autor), text-generation-inference, endpoints compatibles; llama.cpp u Ollama requerirían conversión manual a GGUF, no disponible en el repo.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento usó 4 A100-40GB en un nodo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | J@1 castellano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Math-SFT-Spanish-10k (este) | 4,41B | 32.768 (entrenamiento) | 64,6% | Apache 2.0 | Hugging Face |
| Qwen3-4B-Multilingual-Reasoning-SFT | 4,41B | no disponible | 64,6% | Apache 2.0 | Hugging Face |
| Qwen3-4B (base publicado) | 4,41B | ventana nativa Qwen3 | 0,1% | Apache 2.0 | Hugging Face |
| Qwen3-4B-Math-SFT-English-10k | 4,41B | 32.768 (entrenamiento) | no evaluado en la información disponible | Apache 2.0 | Hugging Face |

El modelo multilingüe iguala a este control en castellano (64,6%) y lo supera en inglés (71,7% frente a 68,8%), lo que sugiere que entrenar en seis idiomas no degrada el rendimiento por idioma en esta configuración. El Qwen3-4B original queda muy por debajo en la métrica de idioma, aunque su tasa de acierto bruto en inglés (80,4%) es superior a la de ambos ajustes.

## Limitaciones y advertencias

- Es un checkpoint de control experimental: una semilla, un idioma, solo matemáticas y datos de entrenamiento traducidos automáticamente, con posible ruido de traducción.
- El propio autor recomienda no usarlo como base de producción y optar por el modelo multilingüe.
- Puede entrar en bucles de repetición en problemas largos: un 10,7% de generaciones no terminan en castellano y un 6,7% en inglés.
- Solo se ha evaluado en castellano e inglés; el comportamiento en otros idiomas no está caracterizado.
- Riesgo de alucinación en pasos intermedios matemáticos, inherente a los modelos de razonamiento SFT sin verificación formal.
- Sesgos: no se documentan análisis de sesgo en la información disponible; al derivar de un modelo base multilingüe y de datos traducidos, pueden persistir sesgos del modelo original y del proceso de traducción.
- Licencia Apache 2.0 permite uso comercial, pero la calidad limitada y el propósito de control desaconsejan ese uso.
- El contexto de entrenamiento es de 32.768 tokens; superar esa longitud en inferencia puede degradar la calidad aunque la arquitectura base lo permita.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-SFT-Math-es-10k
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Artículo: https://arxiv.org/abs/2609.37104
- Página del proyecto: https://seafill.info/multilingual-reasoning/
- Código: https://github.com/96kevinli29/multilingual-reasoning-post-training
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset de evaluación: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Modelo multilingüe recomendado: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT
- Control en inglés: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-10k
- Control en chino: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Chinese-10k
- Control en francés: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-French-10k
- Control en árabe: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Arabic-10k
- Control en ruso: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Russian-10k
- Control en inglés a 43K: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-43k
- Framework de entrenamiento: https://github.com/volcengine/verl
