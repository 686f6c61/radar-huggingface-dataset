# arehmanshahliani/urdu-english-qwen2.5-0.5b-sft-from-base

## Resumen

El modelo `urdu-english-qwen2.5-0.5b-sft-from-base` es un ajuste fino supervisado (SFT) del modelo base Qwen2.5-0.5B, desarrollado por el usuario arehmanshahliani. Se trata de un modelo bilingüe urdu-inglés de 494 millones de parámetros, diseñado específicamente como **línea base de investigación** para responder a una pregunta experimental: si el preentrenamiento continuo en urdu (CPT) seguido de SFT supera al SFT directo sobre el modelo base original. Este checkpoint representa la rama "sin CPT" del experimento, es decir, el SFT aplicado directamente sobre Qwen2.5-0.5B.

El modelo emplea la arquitectura Qwen2 (transformer decoder-only) con el tokenizador y la plantilla ChatML del modelo base, y fue entrenado con 40.000 conversaciones bilingües en formato ChatML, de las cuales el 58 % de las respuestas son en urdu. El ajuste se realizó mediante LoRA (r=64, α=128) fusionado en los pesos finales, más una etapa de calibración de tokens de parada que elevó la precisión de parada del 0 % al 92,3 %.

Su relevancia es fundamentalmente metodológica: sirve como referencia comparativa frente al modelo final `urdu-english-qwen2.5-0.5b-sft` (que sí incluye CPT). El autor indica explícitamente que este checkpoint no debe usarse para fines distintos a la comparación. No obstante, sus resultados de generación (puntuación global del juez 7,2 sobre 10, consistencia de idioma del 100 %) lo sitúan muy por encima del modelo base y del Instruct original en tareas bilingües.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-0.5B; el modelo base soporta hasta 32.768 tokens, pero no se confirma en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors fp16/bf16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | urdu (ur), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B, un transformer decoder-only de 494 millones de parámetros con atención causal estándar y tokenizador con plantilla ChatML. El ajuste se realizó con TRL `SFTTrainer` aplicando LoRA con rango 64 y alpha 128 sobre todas las capas lineales, con la pérdida calculada únicamente sobre los tokens del asistente. La fusión posterior de los adaptadores LoRA da como resultado los pesos publicados. Se usaron 40.000 conversaciones bilingües en formato ChatML (58 % de respuestas en urdu; tareas de QA, resumen, traducción e instrucciones generales), con batches agrupados por longitud, 32 conversaciones por paso, LR 1e-4 con decaimiento coseno, 2 épocas (80.960 conversaciones, 2.530 pasos) y entrenamiento en 2× T4 en fp16 durante 196 minutos.

La innovación técnica destacable es la **calibración de tokens de parada**: las filas de embedding de `<|im_start|>` y `<|im_end|>` del modelo base estaban sin entrenar (idénticas a miles de filas no usadas), por lo que tras el SFT con LoRA el modelo nunca detenía la generación. Se añadió una etapa de 200 pasos que entrenó únicamente esas dos filas (1.792 parámetros), elevando la precisión de parada del 0 % al 92,3 %. La pérdida de validación del SFT descendió de 1,753 a 1,076.

## Capacidades

- Generación de texto conversacional bilingüe urdu-inglés con conmutación de idioma según el idioma del usuario.
- Respuesta a instrucciones generales: preguntas y respuestas, resumen y traducción entre urdu e inglés.
- Formato de chat ChatML con roles system/user/assistant y parada en `<|im_end|>`.
- Consistencia de idioma: 100 % en la evaluación automática sobre 60 prompts bilingües.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- No dispone de visión, audio ni modo de razonamiento extendido (thinking).
- Capacidad multilingüe limitada a urdu e inglés; no se documentan otros idiomas.

## Casos de uso

- **Línea base de investigación comparativa**: su propósito declarado es servir de referencia en el experimento Q2 (¿CPT → SFT supera a SFT directo?). Se usaría junto al modelo final para aislar el efecto del preentrenamiento continuo en urdu sobre las mismas recetas y datos.
- **Asistente conversacional urdu-inglés de bajo coste**: con 494 M de parámetros y licencia Apache 2.0, puede desplegarse en CPU o GPU modesta para responder consultas en urdu y cambiar a inglés cuando el usuario lo haga, gracias a su 100 % de consistencia de idioma medida.
- **Traducción urdu-inglés en pipelines ligeros**: obtuvo chrF++ de 37,8 en traducción, el mejor de su comparativa, por lo que es adecuado para tareas de traducción de frases y documentos cortos en entornos con recursos limitados.
- **Resumen de textos en urdu**: con chrF++ de 36,9 en resumen, puede emplearse para condensar noticias o artículos en urdu dentro de flujos automatizados de preprocesado.
- **Prototipado y evaluación de recetas de SFT**: su receta documentada (LoRA r=64, pérdida solo en tokens del asistente, calibración de tokens de parada) sirve como plantilla reproducible para ajustar modelos pequeños a nuevos idiomas con presupuesto de 2× T4 y ~3 horas.
- **Generación de datos sintéticos bilingües**: puede producir pares de pregunta-respuesta y conversaciones en urdu-inglés para aumentar datasets de entrenamiento de modelos mayores, siempre con revisión humana por su tendencia a alucinar.
- **Chatbot de dominio público con contexto corto**: para atención al cliente o FAQ en urdu donde las respuestas sean breves y verificables, evitando usos que requieran precisión factual alta.

## Benchmarks y rendimiento

Datos de la model card (juez `gemini-3.5-flash-lite`, 60 prompts bilingües; escala de 1 a 10):

| Modelo | Juez global | Prompts urdu | Prompts ingles | Paradas | chrF++ QA | chrF++ resumen | chrF++ traduccion |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen2.5-0.5B (base) | 3,5 | 2,3 | 4,7 | 21,7 % | 8,7 | 18,6 | 4,1 |
| Qwen2.5-0.5B-Instruct (prompt propio) | 5,5 | 3,2 | 7,8 | 73,3 % | 23,3 | 37,0 | 9,9 |
| base → SFT (Q2, este modelo) | 7,2 | 5,6 | 8,8 | 98,3 % | 34,7 | 36,9 | 37,8 |
| CPT → SFT (modelo final) | 7,5 | 6,0 | 9,0 | 100,0 % | 32,7 | 34,2 | 46,2 |

Perplejidad en held-out (ventana deslizante 1.024 / stride 512):

| Modelo | PPL urdu | PPL ingles |
|---|---:|---:|
| Qwen2.5-0.5B (base) | 11,51 | 13,43 |
| Qwen2.5-0.5B-Instruct | 12,18 | 14,04 |
| base → SFT (Q2, este modelo) | 7,90 | 14,61 |
| CPT → SFT (final) | 5,16 | 14,47 |

Comparaciones por pares (60 prompts, ambos órdenes de respuesta): este modelo gana al base en el 94 % de los casos (55 victorias, 2 derrotas, 3 empates) y pierde frente al modelo final en el 65 % (14 victorias, 32 derrotas, 14 empates). El segundo juez (`gemini-3.5-flash`) mostró correlación de Pearson r = 0,97 con el primero.

## Requisitos de hardware

- **VRAM estimada**: los pesos en fp16 ocupan aproximadamente 1 GB (494 M parámetros); el repositorio completo pesa 2,0 GB. En fp32 serían ~2 GB. En cuantización de 8 bits cabría en ~0,5 GB, y en 4 bits en ~0,3 GB (estimaciones a partir del tamaño, no documentadas por el autor).
- **GPU recomendadas**: cualquier GPU con al menos 2 GB de VRAM; el autor entrenó en 2× T4. Funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problema.
- **Consumer GPU**: sí, cabe holgadamente en cualquier GPU de consumo moderna e incluso en CPU para inferencia (aunque con mayor latencia).
- **Opciones de despliegue**: transformers (documentado en la model card), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), y previsiblemente llama.cpp/Ollama si se convierte a GGUF, aunque no se publican pesos GGUF.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Juez global (60 prompts) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Este modelo (base → SFT) | 494 M | no disponible | 7,2 | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B (base) | 494 M | 32.768 (según modelo base) | 3,5 | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 (según modelo base) | 5,5 | Apache 2.0 | Hugging Face |
| CPT → SFT (modelo final del autor) | 494 M | no disponible | 7,5 | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos evaluados en la propia model card; no se dispone de datos de otros modelos bilingües urdu-inglés de tamaño comparable en la información proporcionada.

## Limitaciones y advertencias

- **Propósito exclusivamente comparativo**: el autor indica que no debe usarse para nada distinto de la comparación con el modelo final; el modelo final es el recomendado para uso real.
- **Alucinaciones**: al ser un modelo de 0,5 B de parámetros, inventa hechos, especialmente nombres, fechas y números; las respuestas largas en urdu pueden desviarse del tema.
- **Sesgos**: los datos de preentrenamiento en urdu del modelo base (mayoritariamente noticias y Wikipedia) arrastran sus sesgos; el SFT no los corrige.
- **Restricciones de uso**: no apto para consejo médico, legal o financiero.
- **Idioma**: solo urdu e inglés; no se documenta cobertura de otros idiomas ni evaluación fuera de esos dos.
- **Contexto**: no se especifica la longitud de contexto efectiva del checkpoint; conviene no asumir la ventana completa de Qwen2.5 sin verificación.
- **Tool calling y agentes**: no documentados; no se recomienda su uso en pipelines que dependan de function calling.
- **Licencia**: Apache 2.0 permite uso comercial, pero al derivar de Qwen2.5-0.5B conviene revisar también las condiciones del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arehmanshahliani/urdu-english-qwen2.5-0.5b-sft-from-base
- Modelo final (CPT → SFT): https://huggingface.co/arehmanshahliani/urdu-english-qwen2.5-0.5b-sft
- Modelo base Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Código, pipeline de datos e informe técnico: https://github.com/arshahliani/urdu-english-compact-llm
