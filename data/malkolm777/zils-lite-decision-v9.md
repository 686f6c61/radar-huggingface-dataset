# malkolm777/zils-lite-decision-v9

## Resumen

zils-lite-decision-v9 es un modelo de decisión de tipo feature-extraction desarrollado por el usuario malkolm777 para el pool lite de la subnet 127 de Zils. Se trata de un ajuste fino mediante LoRA sobre el modelo base vllm-sr/d3-lite, que a su vez pertenece a la familia Qwen3.5-0.8B, y está pensado para producir distribuciones de respuesta suaves sobre tareas de clasificación y decisión, no para generación de texto libre.

El modelo resuelve el problema de obtener una cabeza de decisión ligera y reutilizable que asigne probabilidades calibradas a opciones discretas en tareas heterogéneas (comprensión lectora, análisis de sentimiento, intención conversacional, function calling, etc.). Para ello se destila sobre una mezcla de datasets públicos convertidos al formato de decisión de Zils, con objetivos suaves que combinan la distribución de un promedio de modelos semilla y la etiqueta gold.

Con 852.985.920 parámetros (aproximadamente 0,85 mil millones), licencia Apache-2.0 y pesos en safetensors, es relevante ahora por su tamaño reducido, su compatibilidad con endpoints y su enfoque en calibración probabilística en lugar de generación, lo que lo hace adecuado para pipelines de enrutamiento y clasificación de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (familia Qwen3.5-0.8B), ajuste LoRA sobre vllm-sr/d3-lite |
| Parametros totales | 852.985.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del cuerpo d3-lite de la familia Qwen3.5-0.8B, un transformer decoder de aproximadamente 0,85 mil millones de parámetros. Sobre ese cuerpo se aplicó un ajuste fino con LoRA de rango 16, optimizador AdamW con tasa de aprendizaje 5e-5 y una única época. El pipeline declarado es feature-extraction y el modelo está etiquetado como decision-model, lo que indica que su salida esperada es una distribución de probabilidad sobre opciones, no texto generado.

El entrenamiento se realizó por destilación sobre el split de entrenamiento de datasets públicos convertidos al formato de decisión de Zils: mmlu, boolq, gsm8k, anli, glue, banking77, clinc150, When2Call, poem_sentiment, iSarcasm, titulares de sarcasmo, SVAMP, commonsense_qa, tweet_eval, 20newsgroups y glaive function calling. Los objetivos son suaves: 0,7 veces la distribución de respuesta de un promedio de modelos semilla propios (misma receta que malkolm777/zils-mini-decision-v5) más 0,3 veces la etiqueta gold. Esta mezcla busca preservar la calibración del ensemble semilla mientras se ancla la señal supervisada. El modelo se recommiteó como nueva revisión el 2026-11-14 sin cambios en los pesos.

## Capacidades

- Clasificación y decisión sobre opciones discretas mediante distribución de probabilidad suave.
- Extracción de características (pipeline feature-extraction) para tareas downstream.
- Soporte de tareas de comprensión lectora y conocimiento general (entrenado sobre mmlu, boolq, commonsense_qa).
- Razonamiento aritmético básico y problemas de palabras (gsm8k, SVAMP).
- Inferencia de lenguaje natural (anli, glue).
- Clasificación de intención conversacional y dominios de banca (banking77, clinc150).
- Detección de llamadas a funciones y tool calling (When2Call, glaive function calling).
- Análisis de sentimiento y sarcasmo (poem_sentiment, iSarcasm, titulares de sarcasmo).
- Clasificación temática de documentos (20newsgroups, tweet_eval).
- No se documentan capacidades de generación de texto libre, visión, audio ni modo thinking.

## Casos de uso

- Enrutamiento de intenciones en asistentes conversacionales: el modelo asigna probabilidades a intenciones predefinidas (entrenado con clinc150 y banking77), lo que permite dirigir cada turno al flujo adecuado sin generar texto.
- Detección de function calling en pipelines de agentes: gracias al entrenamiento con When2Call y glaive, puede decidir si una consulta requiere invocar una herramienta y con qué opción, actuando como clasificador previo al orquestador.
- Filtrado y moderación de contenido basada en sentimiento y sarcasmo: las señales de poem_sentiment, iSarcasm y titulares permiten puntuar textos y priorizar revisiones humanas.
- Clasificación temática de documentos y noticias: el entrenamiento con 20newsgroups y tweet_eval lo hace útil para etiquetar grandes volúmenes de texto en categorías fijas.
- Evaluación automática de respuestas en benchmarks de razonamiento: al producir distribuciones calibradas sobre opciones de mmlu, boolq o commonsense_qa, sirve como componente de scoring en pipelines de evaluación.
- Verificación de coherencia en tareas de NLI: con anli y glue puede puntuar pares de premisa e hipótesis para detectar contradicciones en sistemas de extracción de conocimiento.
- Componente de decisión en la subnet 127 de Zils: su propósito declarado es operar en el pool lite de la subnet, tomando decisiones dentro de ese protocolo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,7 GB solo para pesos (0,85 mil millones de parámetros), más overhead de activaciones y contexto.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,9 GB para pesos; en 4 bits, alrededor de 0,5 GB (estimaciones teóricas, no verificadas con el modelo).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM debería poder alojar los pesos en fp16; para lotes grandes se recomienda RTX 3090, RTX 4090, A100 o H100.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 y superiores.
- Opciones de despliegue: transformers (librería declarada), con posibilidad de servir mediante TGI o vLLM; llama.cpp y Ollama requerirían conversión a GGUF, no publicada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zils-lite-decision-v9 | 852.985.920 | no disponible | Decision / feature-extraction | Apache-2.0 | Hugging Face |
| vllm-sr/d3-lite (base) | ~0,8B (familia Qwen3.5-0.8B) | no disponible | Modelo base | Apache-2.0 | Hugging Face |
| malkolm777/zils-mini-decision-v5 | no disponible | no disponible | Decision (receta semilla) | Apache-2.0 | Hugging Face |

La comparación con alternativas de propósito general no está disponible en la información proporcionada; los únicos modelos comparables documentados son el base y el modelo semilla de la misma familia.

## Limitaciones y advertencias

- Modelo especializado en decisión y feature-extraction: no está diseñado para generación de texto libre ni para conversación abierta.
- Objetivos de entrenamiento suaves y destilados: las probabilidades pueden heredar sesgos del ensemble semilla y de los datasets públicos utilizados.
- Riesgo de alucinación en la asignación de opciones cuando la entrada queda fuera de la distribución de los datasets de entrenamiento.
- Idiomas soportados no documentados; la cobertura multilingüe es incierta y probablemente limitada a los idiomas presentes en los datasets.
- Longitud de contexto no disponible, lo que impide garantizar el comportamiento en entradas largas.
- Entrenamiento con una sola época y LoRA de rango 16: capacidad de ajuste limitada, con posible infraajuste en tareas poco representadas.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar LICENSE y NOTICE del repositorio por posibles atribuciones adicionales.
- El modelo se recommiteó el 2026-11-14; conviene fijar la revisión concreta en producción para garantizar reproducibilidad.
- Sin datos de benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/malkolm777/zils-lite-decision-v9
- Modelo base: https://huggingface.co/vllm-sr/d3-lite
- Modelo semilla de la receta: https://huggingface.co/malkolm777/zils-mini-decision-v5
