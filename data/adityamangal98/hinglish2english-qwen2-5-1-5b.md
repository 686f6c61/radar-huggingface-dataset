# adityamangal98/hinglish2english-qwen2.5-1.5b

## Resumen

Hinglish2English es un ajuste fino del modelo Qwen2.5-1.5B-Instruct de Alibaba, desarrollado por Aditya Mangal, cuyo objetivo es convertir texto en hinglish (hindi escrito en alfabeto latino mezclado con inglés) a inglés natural y limpio. El modelo resuelve un problema muy concreto: la normalización de mensajes informales que circulan por WhatsApp, Slack, SMS y otras plataformas de mensajería en la India, preservando nombres, cifras, fechas y horas.

Se trata de un transformer decoder-only de 1.543.714.304 parametros (aproximadamente 1,5 mil millones), entrenado mediante LoRA sobre el modelo base y con el adaptador fusionado en los pesos finales. El entrenamiento se realizo en una unica GPU de portatil RTX 4070 con 8 GB de VRAM en unos 60 minutos, lo que lo convierte en un ejemplo accesible de ajuste fino de bajo coste.

Su relevancia actual radica en que demuestra que un modelo pequeno, entrenado en hardware de consumo, puede mejorar drasticamente las metricas de traduccion en un dominio especializado: chrF++ pasa de 43,5 a 67,9 y BLEU de 18,8 a 50,9 sobre el conjunto de test de 300 frases. Esta pensado para tareas de reescritura y normalizacion de texto, no como un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con max length 256) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, hi (hinglish como entrada) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Metodo de ajuste | LoRA (r=16, alpha=32), adaptador fusionado |
| Tamano del repositorio | 3,1 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del modelo base Qwen2.5-1.5B-Instruct: un transformer decoder-only con atencion por grupos de consultas (GQA), RoPE y capas de MLP con activacion SwiGLU. El ajuste se realizo con LoRA de rango 16 y alpha 32 aplicado a todas las proyecciones de atencion y MLP, en precision bf16, durante 2 epocas con learning rate 2e-4 y scheduler coseno, con una longitud maxima de 256 tokens. La perdida se calcula unicamente sobre la completion (el texto ingles de salida), y el adaptador resultante se fusiono en los pesos del modelo base para producir un checkpoint unico.

El conjunto de entrenamiento consta de 18.400 ejemplos. Aproximadamente 14.000 pares provienen del dataset publico findnitai/english-to-hinglish (Apache-2.0), invertidos de ingles a hinglish y filtrados para garantizar que la entrada tenga estructura hindi real. Los otros 1.450 ejemplos son mensajes sinteticos cotidianos y laborales, generados localmente con Qwen3-VL-8B-Instruct a partir de 38 temas, 8 tonos y 6 estilos ortograficos, filtrados y deduplicados, y sobremuestreados 3 veces. El modelo se entreno con un system prompt fijo que debe reproducirse en inferencia.

## Capacidades

- Traduccion y reescritura de hinglish a ingles natural, preservando nombres propios, cifras, fechas y horas.
- Normalizacion de mensajes informales de mensajeria (WhatsApp, Slack, SMS) a texto claro.
- Generacion de texto conversacional en formato chat mediante la plantilla de Qwen2.5.
- Manejo de mezcla de codigo (code-mixing) hindi-ingles en alfabeto latino.
- Preservacion de tono y registro del mensaje original (formal, coloquial, etc.).
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de modo thinking, vision ni audio.
- Capacidades multilingues limitadas a la direccion hinglish-ingles; no traduce hindi en devanagari ni hindi puro a ingles formal.

## Casos de uso

- Normalizacion de mensajes de atencion al cliente: convertir las consultas de usuarios que escriben en hinglish a ingles estandar antes de pasarlas a un sistema de ticketing o a un clasificador de intenciones, gracias a que preserva cifras y referencias temporales.
- Moderacion y analisis de contenido en plataformas de mensajeria: transcribir mensajes de chat a ingles para aplicar filtros de toxicidad o extraer entidades con modelos posteriores.
- Preprocesamiento para pipelines de NLP: usar el modelo como paso previo de traduccion antes de alimentar un LLM mayor o un motor de busqueda, reduciendo el ruido del code-mixing.
- Generacion de resumenes de conversaciones de equipo: procesar hilos de Slack o WhatsApp en hinglish y producir un resumen en ingles para stakeholders que no hablan hindi.
- Localizacion de contenido generado por usuarios: convertir resenas, comentarios o formularios en hinglish a ingles para su publicacion en mercados internacionales.
- Extraccion de informacion estructurada: normalizar mensajes que contienen fechas, horas y cantidades (por ejemplo, reservas de restaurantes o reuniones) antes de parsearlas con expresiones regulares o modelos de extraccion.
- Prototipado y docencia: ejemplo reproducible de ajuste fino con LoRA en una GPU de consumo, util para cursos y talleres sobre fine-tuning de modelos pequenos.

## Benchmarks y rendimiento

El autor publica resultados sobre un conjunto de test de 300 frases no vistas en entrenamiento (150 del dataset publico y 150 de mensajes cotidianos y laborales), con decodificacion greedy y metricas a nivel de corpus (sacrebleu).

| Conjunto de test | Qwen2.5-1.5B-Instruct base (chrF++ / BLEU) | Este modelo (chrF++ / BLEU) |
|---|---|---|
| Total 300 frases | 43,5 / 18,8 | 67,9 / 50,9 |
| Mensajes cotidianos y laborales | 42,7 / 18,8 | 66,1 / 49,9 |
| findnitai held-out | 45,5 / 18,9 | 72,1 / 53,4 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,1 GB de pesos, mas overhead de activaciones y cache KV; cabe holgadamente en GPUs de 8 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) o GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU consumer: si, el autor indica que se ejecuta en una Colab T4 gratuita o en cualquier portatil con GPU.
- Opciones de despliegue: transformers (referencia del autor), text-generation-inference (tag endpoints_compatible), y potencialmente llama.cpp u Ollama si se generan pesos GGUF, aunque no se documenta en la model card.
- Latencia y throughput estimados: no disponibles. El entrenamiento completo duro unos 60 minutos en una RTX 4070 de portatil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hinglish2english-qwen2.5-1.5b | 1,54 B | no disponible (entrenado a 256) | Traduccion hinglish-ingles especializada | Apache-2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens (segun model card del base) | Modelo generalista multilingue | Apache-2.0 | Hugging Face |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens | Modelo generalista multilingue | Apache-2.0 | Hugging Face |
| IndicTrans2 (variantes) | variable | no disponible | Traduccion indico-ingles | diversa | Hugging Face |

La comparativa se limita a modelos de la misma familia y a traductores indicos; no se dispone de datos de benchmarks cruzados con alternativas especializadas en hinglish en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo a veces invierte los roles de sujeto y objeto: "maine sabko bataya tha" puede convertirse en "everyone told me".
- La palabra "kal" puede significar ayer o manana; el modelo adivina por contexto y puede equivocarse.
- Las referencias del conjunto de test cotidiano fueron escritas por el mismo modelo profesor que genero los datos de entrenamiento, por lo que las puntuaciones reales en produccion pueden ser inferiores a las de la tabla.
- No esta disenado para documentos largos, texto en devanagari ni traduccion de hindi puro a ingles formal.
- No debe usarse para texto legal, medico u otros contextos de alto riesgo sin revision humana.
- Riesgo de alucinacion en la reescritura: puede anadir o modificar informacion no presente en el original.
- Requiere usar el system prompt exacto con el que fue entrenado; su omision degrada la calidad de salida.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre exactitud en dominios criticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adityamangal98/hinglish2english-qwen2.5-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset findnitai/english-to-hinglish: https://huggingface.co/datasets/findnitai/english-to-hinglish
- Dataset sintetico del autor: https://huggingface.co/datasets/adityamangal98/hinglish-english-everyday-synthetic
- Instagram del autor: https://www.instagram.com/techwithadityamangal/
