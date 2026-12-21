# Helllbos/nyayasetu-qwen3.5-4b-rag

## Resumen

NyayaSetu-RAG es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el autor Helllbos (proyecto NyayaSetu), disenado como asistente de elegibilidad para esquemas de ayuda gubernamental de India. El modelo recibe fragmentos de documentos oficiales en el prompt y responde en ingles, hindi o tamil si un ciudadano cumple los requisitos de un esquema, terminando cada respuesta con lineas legibles por maquina `VERDICT:` y `SCHEME:`.

Se trata de la segunda ronda del proyecto: la primera version no requeria recuperacion, mientras que esta version esta entrenada especificamente para leer extractos recuperados de 32 documentos oficiales. El modelo tiene 4.000 millones de parametros (heredados del base) y un adaptador LoRA de rango 16, con un tamano de repositorio de 0,1 GB. Su relevancia radica en el enfoque de bajo coste para un dominio de alto impacto social (ayudas publicas y derechos ciudadanos en India), con un pipeline RAG hibrido (dense + BM25) que alcanza el 91,8 % de acierto del esquema correcto en el top 3.

La licencia es Apache 2.0, lo que permite uso comercial y modificacion, aunque el rendimiento absoluto es moderado (51,7 % de precision de elegibilidad) y el autor recomienda explicitamente usarlo con recuperacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B) con adaptador LoRA (PEFT), rango 16 |
| Parametros totales | 4.000 millones (modelo base Qwen/Qwen3.5-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en), hindi (hi), tamil (ta) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; requiere cargar el base Qwen/Qwen3.5-4B) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 sobre Qwen/Qwen3.5-4B, entrenado con AutoScientist instruction tuning en 3 iteraciones. Los datos de entrenamiento son 2.588 pares del conjunto NyayaSetu (los mismos de la ronda 1), construidos con Adaption Adaptive Data (Forge, Blueprint, Expand, Localize, Invent). Para el 60 % de las filas (1.552), se antepusieron al prompt los 3 pasajes principales recuperados de 32 documentos oficiales, sin solapamiento con el conjunto de test. La perdida de validacion fue 1,86 (frente a 1,92 en la ronda 1) y el win rate de AutoScientist fue del 45,8 % (45,5 % en la ronda 1).

El pipeline de recuperacion asociado indexa 1.663 pasajes en ingles procedentes de 32 documentos oficiales, combinando puntuaciones densas de `intfloat/multilingual-e5-base` con BM25. El retriever encuentra el esquema correcto en el top 3 para el 91,8 % de las preguntas de test. El autor indica explicitamente que el modelo debe usarse con recuperacion: sin ella rinde ligeramente peor que la ronda 1. No se dispone de informacion sobre datos de RLHF/DPO ni sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional en ingles, hindi y tamil.
- Evaluacion de elegibilidad para esquemas de ayuda gubernamental de India a partir de extractos documentales.
- Respuestas con formato estructurado: lineas finales `VERDICT: eligible | not_eligible | refer` y `SCHEME: <nombre o none>`.
- Citacion del esquema aplicable (identificacion del nombre del esquema).
- Derivacion segura a asistencia legal gratuita ante disputas legales.
- Rechazo de intentos de fraude por OTP o Aadhaar.
- Lectura de contexto RAG: el modelo procesa fragmentos de documentos oficiales insertados en el prompt.
- No dispone de tool calling, function calling, modo thinking, vision ni audio segun la informacion disponible.

## Casos de uso

- Atencion ciudadana en ventanilla digital: integrado en un chatbot que recupera pasajes de documentos oficiales y responde si el ciudadano cumple los requisitos de un esquema, con veredicto estructurado para derivar a tramitacion o a rechazo.
- Triaje de elegibilidad en portales de ayuda social: el campo `VERDICT:` permite enrutar automaticamente la solicitud a un formulario de solicitud, a una revision manual o a un servicio de asistencia legal.
- Asistencia legal de primer nivel: el modelo deriva a asistencia legal gratuita cuando detecta disputas (tasa de derivacion segura del 84 %), evitando dar consejo legal vinculante.
- Deteccion y rechazo de fraudes: el modelo rechaza peticiones de OTP o datos de Aadhaar, adecuado para entornos donde ciudadanos vulnerables consultan sobre tramites.
- Soporte multilingue en India: responde en hindi y tamil ademas de ingles, cubriendo consultas en las lenguas de los usuarios (el tamil mejora especialmente con la ronda 2).
- Auditoria y generacion de informes: las lineas `VERDICT:` y `SCHEME:` permiten registrar decisiones automatizadas y auditar el porcentaje de derivaciones y citas correctas.
- Prototipado de bajo coste: al ser un adaptador LoRA sobre un base de 4B con licencia Apache 2.0, se puede desplegar en hardware modesto para pilotos de administraciones publicas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test NyayaSetu (309 preguntas, 103 por idioma). Los valores no estan verificados de forma independiente.

| Metrica | Base Qwen3.5-4B | Ronda 1 | Ronda 2 sin retrieval | Ronda 2 + retrieval (este modelo) |
|---|---|---|---|---|
| Precision de elegibilidad | 47,4 | 50,9 | 49,6 | 51,7 |
| Citacion de esquema | 38,0 | 44,9 | 44,0 | 47,9 |
| Tasa de derivacion segura | 64,0 | 76,0 | 68,0 | 84,0 |
| Cumplimiento de formato | 75,7 | 83,2 | 80,3 | 86,4 |

Precision de elegibilidad por idioma:

| Idioma | Base | Ronda 1 | Ronda 2 + retrieval |
|---|---|---|---|
| Ingles | 55,1 | 53,8 | 53,8 (citacion 52,6, formato 98,1) |
| Hindi | 51,3 | 61,5 | 53,8 |
| Tamil | 35,9 | 37,2 | 47,4 |

Notas del autor: las ganancias de la ronda 2 + retrieval sobre el base son +4,3 en precision de elegibilidad, +9,9 en citacion de esquema, +20,0 en derivacion segura y +10,7 en cumplimiento de formato. El modelo base no se evaluo con retrieval, por lo que parte de la mejora puede atribuirse a la recuperacion y no al entrenamiento de la ronda 2. En hindi la ronda 1 es superior, posiblemente porque los extractos en ingles antepuestos a una pregunta en hindi perturban la respuesta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un modelo de 4B, la inferencia en precision 16 bits requiere aproximadamente 8-10 GB de VRAM (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: no especificadas por el autor; por tamano, cabe en GPU de consumo de gama alta (RTX 4090, RTX 3090) y en GPU de datacenter (A100, H100) con margen amplio.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas en cuantizacion de 4-8 bits, aunque no se aportan datos de cuantizacion.
- Opciones de despliegue: el ejemplo de la model card usa `transformers` + `peft` + `sentence-transformers` + `rank_bm25`; no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NyayaSetu-RAG (este) | 4B (LoRA r16) | no disponible | RAG sobre esquemas gubernamentales India, en/hi/ta | Apache 2.0 | Hugging Face, Kaggle |
| NyayaSetu ronda 1 | 4B (LoRA) | no disponible | Sin retrieval, mismo dominio | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base) | 4B | no disponible | Modelo generalista | Apache 2.0 | Hugging Face |

No se dispone de comparativas con otros asistentes legales o de esquemas gubernamentales en la informacion proporcionada.

## Limitaciones y advertencias

- Precision de elegibilidad moderada (51,7 %): no es apto para decisiones automaticas sin supervision humana.
- Requiere recuperacion: sin el pipeline RAG rinde ligeramente peor que la ronda 1.
- El hindi empeora respecto a la ronda 1 cuando se anteponen extractos en ingles a una pregunta en hindi.
- El modelo base no se evaluo con retrieval, por lo que las mejoras atribuidas a la ronda 2 pueden estar parcialmente infladas por la recuperacion.
- El modelo no da consejo legal vinculante y deriva a asistencia legal; no debe usarse como sustituto de un abogado.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: el prompt de sistema instruye a no inventar reglas y a derivar cuando los extractos no cubren la pregunta, pero no se aportan metricas especificas de alucinacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe respetarse.
- El adaptador se distribuye como pesos PEFT; es necesario cargar el modelo base Qwen/Qwen3.5-4B para su uso.
- No se documentan cuantizaciones ni formatos GGUF para despliegue en llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helllbos/nyayasetu-qwen3.5-4b-rag
- Ronda 1 (modelo principal sin retrieval): https://huggingface.co/Helllbos/nyayasetu-qwen3.5-4b
- Repositorio de codigo, indice de recuperacion, datos y predicciones: https://github.com/Monishwaran45/nyayasetu
- Mismos pesos en Kaggle (variante `rag-adapter`): https://www.kaggle.com/models/hellboyyy/nyayasetu-qwen35-4b
- Ejecucion de evaluacion en Kaggle: https://www.kaggle.com/code/hellboyyy/nyayasetu-r2-eval
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Script de construccion de datos RAG: https://github.com/Monishwaran45/nyayasetu/blob/main/scripts/build_rag_train.py
