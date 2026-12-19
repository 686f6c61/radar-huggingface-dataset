# Magma-Studios/VERO-One-Axom

## Resumen

VERO One Axom es un modelo de lenguaje de 7B parámetros desarrollado por Magma Studios (Angelo Fontela) como el "cerebro MAX" del agente de navegador VERO Ember Agent. Se trata de un ajuste fino mediante LoRA sobre Qwen2.5-7B-Instruct, con los pesos fusionados y cuantizados en 4 bits (nf4), orientado específicamente a tareas de agente web: emisión de acciones JSON para navegar, hacer clic, escribir y leer páginas, cerrando cada turno con una acción `done` que contiene la respuesta final.

El modelo está entrenado con Unsloth y TRL sobre un dataset propio bilingüe de solo 349 ejemplos (178 en español, 171 en inglés), ejecutado en una única GPU NVIDIA T4 durante 38,6 minutos. Su relevancia radica en ser un ejemplo de ajuste fino muy ligero y de bajo coste para una tarea de agente muy concreta: investigación multi-página con hasta 10 pasos encadenados y respuestas finales de hasta 700 tokens, con un formato de salida estrictamente JSON que facilita su integración en runtimes de automatización de navegador.

La arquitectura subyacente es la de Qwen2.5-7B-Instruct (transformer decoder-only denso), con contexto de 32.768 tokens en el modelo base (no se especifica si el ajuste preserva esa longitud; el entrenamiento usó `max_seq_length=2048`). La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5-7B-Instruct) con adaptador LoRA fusionado |
| Parametros totales | 7B (modelo base); 40.370.176 parámetros entrenables en LoRA (0,53 %) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens en el modelo base (entrenamiento con `max_seq_length=2048`); no se especifica la longitud efectiva tras el ajuste |
| Tipos de cuantizacion | 4 bits nf4 (bitsandbytes), pesos fusionados en 4 bits; adaptador LoRA separado en `lora_adapter/` |
| Idiomas soportados | Español (es), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 5,7 GB), con `quantization_config` 4-bit embebida |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7B parámetros con RoPE, GQA y ventana de contexto nativa de 32.768 tokens. Sobre esa base se aplicó un ajuste fino con LoRA de rango 16 (`lora_alpha=16`), `max_seq_length=2048`, checkpointing de gradiente de Unsloth y 90 pasos de entrenamiento (`batch 1 × grad-accum 8`, `lr 2e-4`, `warmup 10`). Los pesos se fusionaron y se guardaron en 4 bits nf4 (`merged_4bit_forced`), de modo que el repositorio se carga directamente con `device_map="auto"` y `load_in_4bit=True`. El adaptador LoRA original se conserva en `lora_adapter/` para continuar el entrenamiento.

El dataset de entrenamiento es propio: `vero_one_axom_dataset_v1.jsonl`, con 349 ejemplos bilingües (178 ES / 171 EN). El ajuste se centró en cinco comportamientos concretos: cierre obligatorio con una línea JSON `{"action": "done", "answer": "…"}` sin prosa suelta ni clave `summary`; investigación profunda multi-página comparando tres tiendas, planes o fuentes con cifras reales y cita de página; gestión del presupuesto de pasos (cerrar con lo confirmado y declarar lo no revisado); manejo honesto de bloqueos (403, Cloudflare, captcha, 2FA, 429) sin fingir acceso; e identidad fija como "VERO One Axom" de Magma Studios. La pérdida final media de la corrida fue 0,5712 (último tramo 0,1382). No se documenta RLHF ni DPO; el entrenamiento es supervisado (SFT) sobre el dataset propio.

## Capacidades

- Generación de acciones JSON para agentes de navegador: `goto`, `click`, `type`, `read_page` y cierre con `done`.
- Cierre estructurado del turno con respuesta final embebida en la clave `answer`.
- Investigación multi-página con comparación de datos entre fuentes (hasta 10 pasos encadenados en el modo MAX).
- Gestión explícita del presupuesto de pasos: cierre con lo confirmado y declaración de lo no revisado.
- Reconocimiento y reporte honesto de bloqueos web (403, Cloudflare, captcha, 2FA, 429).
- Capacidad conversacional bilingüe español/inglés.
- Soporte de tool calling / function calling implícito mediante el protocolo JSON de acciones.
- No dispone de visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Agente de navegador para comparación de precios: el modelo encadena visitas a varias páginas de pricing (por ejemplo, Notion y Linear), extrae cifras reales y cierra con una comparativa en `answer`, aprovechando los 10 pasos y los 700 tokens de respuesta final del modo MAX.
- Automatización de investigación de mercado: dado un conjunto de fuentes (tiendas, planes, documentación), el modelo navega, lee y sintetiza diferencias con cita de página, útil para informes rápidos sin intervención humana.
- Rellenado de formularios web multi-paso: emite secuencias `goto` → `type` → `click` → `done` sobre Chromium + Playwright, adecuado para tareas repetitivas de introducción de datos.
- Monitorización de disponibilidad y bloqueos: al detectar 403, captcha o 2FA, cierra el turno con un mensaje honesto en una o dos frases, integrándose en pipelines de comprobación que necesitan distinguir "no accesible" de "accesible".
- Asistente conversacional bilingüe de dominio web: al estar ajustado en español e inglés, puede atender consultas de usuario final dentro de un producto que ya dispone de runtime de navegador.
- Extracción estructurada de información de páginas: el formato JSON estricto facilita el parseo posterior en sistemas de agregación de datos (por ejemplo, comparadores de SaaS).
- Prototipado de agentes web de bajo coste: al caber en una T4 en 4 bits y entrenarse en 38,6 minutos, sirve como plantilla para ajustes finos propios sobre Qwen2.5-7B-Instruct.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de entrenamiento (pérdida final media 0,5712; último tramo 0,1382; 90 pasos; 38,6 minutos en una T4) y no incluye evaluaciones en MMLU, HumanEval, GSM8K ni conjuntos específicos de agentes web.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB con los pesos fusionados en 4 bits nf4 incluidos en el repo; en fp16/bf16 serían unos 14-15 GB.
- GPU recomendadas: NVIDIA T4 (15,6 GB) es suficiente para el entrenamiento original y para inferencia en 4 bits; también cabe en RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4, A100 y H100.
- Cabe en GPU de consumo: sí, en cualquier GPU con 6 GB o más de VRAM usando la cuantización 4 bits del repositorio.
- Opciones de despliegue: `transformers` con `device_map="auto"` (forma documentada), `text-generation-inference` (tag `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp/Ollama si se convierte a GGUF (no se proporciona GGUF en el repo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VERO One Axom | 7B (LoRA sobre Qwen2.5-7B-Instruct, 4 bits) | 32.768 (base) | Agente web JSON, ES/EN | Apache-2.0 | Hugging Face |
| Qwen2.5-7B-Instruct | 7B | 32.768 | Chat generalista, tool calling | Apache-2.0 | Hugging Face |
| VERO-Ember-Agent | 8B (base Qwen3-8B) | no disponible | Agente web (modos Lite/Normal) | no disponible en la información | Hugging Face (MagmaStudios) |
| Qwen3-8B | 8B | no disponible en la información | Chat generalista y razonamiento | Apache-2.0 (según Qwen) | Hugging Face |

El modelo se diferencia de Qwen2.5-7B-Instruct en el formato de salida (acciones JSON estrictas y cierre con `done`) y en el ajuste específico para navegación, a costa de perder generalidad fuera del dominio de agente web. Frente a VERO-Ember-Agent (8B, base Qwen3-8B, usado en los modos Lite y Normal), VERO One Axom ocupa el modo MAX con 10 pasos y 700 tokens de respuesta.

## Limitaciones y advertencias

- El modelo emite acciones y requiere un runtime de navegador (Chromium + Playwright) delante; por sí solo no es útil.
- Los precios y datos citados provienen de lo que el modelo lee en la página, no de una base de datos propia; pueden quedar desactualizados.
- Entrenado con solo 349 ejemplos propios: el rendimiento fuera del dominio de agente web puede ser bajo.
- Entrenado y evaluado únicamente en español e inglés.
- Riesgo de alucinación en datos extraídos si la página no se leyó correctamente; el ajuste intenta mitigarlo con cierre honesto en bloqueos, pero no hay evaluación publicada.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen2.5-7B-Instruct.
- Caveat de integración: el parser del runtime debe leer la clave `answer` del `done` (o aceptarla como equivalente a `summary`); si solo conoce `summary`, hay que adaptarlo.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Magma-Studios/VERO-One-Axom
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Copia 4-bit de Unsloth: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct-bnb-4bit
- VERO Ember Agent: https://huggingface.co/MagmaStudios/VERO-Ember-Agent
- Organización Magma Studios: https://huggingface.co/MagmaStudios
- Colección VERO AI Series: https://huggingface.co/collections/MagmaStudios/vero-ai-series-magma-studios-6b1ad202723743076b878e57
