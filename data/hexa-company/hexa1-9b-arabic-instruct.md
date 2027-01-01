# Hexa-Company/Hexa1-9B-Arabic-Instruct

## Resumen

Hexa1-9B-Arabic-Instruct es un ajuste fino mediante LoRA del modelo Qwen/Qwen3.5-9B, desarrollado por Hexa-Company (con créditos a i0nlyaziz) para instrucciones en árabe. Se trata de un modelo experimental, solo de texto, orientado a conversación directa en árabe estándar, entrenado sin trazas de razonamiento intermedio para que responda de forma concisa.

El modelo resuelve la necesidad de un asistente en árabe con respuestas breves y ajustadas al formato instruccional, algo que el modelo base tiende a evitar produciendo respuestas largas y auto-referenciales. Según la model card, mejora al base en ArabicMMLU (69,8% frente a 66,8% en 500 preguntas aleatorias) y reduce la pérdida en 320 ejemplos retenidos (0,958 frente a 1,329).

Es relevante porque demuestra un flujo de fine-tuning ligero (LoRA r=16, una época) sobre un modelo de ~9B, fusionado en los pesos finales, con licencia Apache 2.0 y publicación en formato transformers/safetensors. El repositorio ocupa 17,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tipo qwen3_5_text, derivado de Qwen/Qwen3.5-9B) |
| Parametros totales | Nombre del modelo indica 9B; recuento no verificado en la informacion disponible |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible (la model card no lo indica; el modelo base menciona 256K en su ejemplo de respuesta, sin confirmacion oficial aqui) |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | Arabe (ar); el modelo base soporta mas idiomas pero el fine-tune solo esta evaluado en arabe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer de ~9B de parametros, y se obtiene mediante LoRA con rango 16, una época, tamaño de lote 8 y tasa de aprendizaje 5e-05, posteriormente fusionado en los pesos. No se especifica si el ajuste usó RLHF o DPO; la model card solo describe fine-tuning supervisado sobre datos conversacionales e instruccionales.

Los datos de entrenamiento provienen de dos fuentes principales: AdaMLLab/smolkalam-arabic-conversational-sft (ejemplos traducidos automáticamente de subconjuntos de SmolTalk, Tulu 3, OpenThoughts3 NoThink, etc.) y CohereLabs/aya_dataset (ejemplos en árabe escritos o editados por personas, Apache 2.0), además de ejemplos cortos para enseñar al modelo su nombre. El entrenamiento se realizó sin trazas de razonamiento ("enable_thinking=False"), de modo que el modelo aprendió respuestas directas.

## Capacidades

- Generacion de texto conversacional en arabe, incluyendo saludos, identidad del modelo y preguntas generales.
- Instrucciones de formato: resúmenes en un número fijo de puntos y palabras, redacción de mensajes breves.
- Razonamiento matemático básico con pasos cortos (por ejemplo, cálculo de cambio en una compra).
- Conocimiento de gramática árabe (i'rab de oraciones simples), con errores ocasionales.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta capacidad multilingüe fuera del árabe ni visión/audio.
- Modo "thinking" no recomendado: la model card pide usar `enable_thinking=False` porque se entrenó sin trazas de razonamiento (etiquetas think desactivadas).

## Casos de uso

- Asistente conversacional en árabe para atención al cliente: permite respuestas cortas y directas en un contexto de chat, gracias al ajuste instruccional sin trazas de razonamiento.
- Generación de resúmenes en formato estricto (número de puntos y longitud limitada): el modelo respeta restricciones de formato en árabe, útil para boletines o fichas.
- Redacción de mensajes breves y plantillas (disculpas, avisos) en árabe: el fine-tune produce respuestas concisas en lugar de explicaciones largas.
- Apoyo educativo en gramática árabe elemental: puede resolver i'rab de oraciones simples, aunque conviene revisar la salida por errores.
- Cálculo aritmético sencillo en tareas escolares: muestra pasos de resolución en operaciones básicas.
- Prototipado de chatbots en árabe sobre infraestructura estándar de transformers: el repo incluye safetensors y el tag endpoints_compatible, lo que facilita el despliegue en Inference Endpoints.
- Evaluación comparativa de fine-tuning ligero (LoRA) frente al modelo base: útil para investigadores que midan el impacto de adaptaciones de bajo rango en árabe.

## Benchmarks y rendimiento

| Metrica | Qwen3.5-9B (base) | Hexa1-9B-Arabic-Instruct | Notas |
|---|---|---|---|
| ArabicMMLU (500 preguntas aleatorias) | 66,8% | 69,8% | Diferencia de ~4 puntos o menos puede ser azar según la model card |
| Loss en 320 ejemplos retenidos | 1,329 | 0,958 | Ejemplos de las mismas fuentes que el entrenamiento |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El repositorio pesa 17,9 GB en safetensors, lo que orienta a ~18 GB en precisión de 16 bits, pero no se confirma la cuantización ni la precisión de origen.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; con un modelo de ~9B y 17,9 GB de safetensors, sería necesario cuantizar (por ejemplo, a 4 bits) para tarjetas de 16-24 GB, pero no hay datos oficiales.
- Opciones de despliegue: transformers (biblioteca declarada), con tag endpoints_compatible; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en arabe | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hexa1-9B-Arabic-Instruct | ~9B (no verificado) | No disponible | ArabicMMLU 69,8% (500 preguntas) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9B | No disponible | ArabicMMLU 66,8% (500 preguntas) | No disponible en la ficha | Hugging Face |
| No disponible | - | - | - | - | - |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Puede afirmar hechos incorrectos (alucinaciones), según la propia model card.
- Gran parte de los datos de entrenamiento son traducciones automáticas, lo que puede introducir sesgos de traducción y errores de matiz.
- El árabe iraquí no es foco de los datos; el modelo cubre principalmente árabe estándar.
- No se ha evaluado en seguridad, por lo que no debe usarse para decisiones médicas, legales o financieras.
- No se recomienda activar el modo de razonamiento: la model card exige `enable_thinking=False` (etiquetas think desactivadas).
- El dataset SmolKalam combina fuentes ascendentes con licencias propias, lo que conviene revisar antes de uso comercial.
- Los ejemplos comparativos muestran errores en tareas de i'rab (por ejemplo, confunde casos gramaticales) y respuestas demasiado breves en algunos formatos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha: es un modelo experimental sin adopción documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hexa-Company/Hexa1-9B-Arabic-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset AdaMLLab/smolkalam-arabic-conversational-sft: https://huggingface.co/datasets/AdaMLLab/smolkalam-arabic-conversational-sft
- Dataset CohereLabs/aya_dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Perfil del desarrollador: https://huggingface.co/i0nlyaziz
- Organización: https://huggingface.co/HexaAiCompany
