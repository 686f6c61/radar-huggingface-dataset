# bamnlp/emotionhub-deberta-v3-base-dims-crowd-envent-writer

## Resumen

El modelo `bamnlp/emotionhub-deberta-v3-base-dims-crowd-envent-writer` es un clasificador de texto en ingles especializado en el analisis dimensional de emociones, desarrollado por el grupo bamnlp y publicado en Hugging Face. Se construye mediante fine-tuning de `microsoft/deberta-v3-base` sobre el corpus crowd-enVent (writer), descrito en Troiano, Oberländer y Klinger (2023) en la revista Computational Linguistics. Su proposito es ir mas alla de la clasificacion categorica de emociones y predecir tambien un conjunto de 21 dimensiones de appraisal (valoracion cognitiva) derivadas de las teorias de appraisal emocional.

El modelo resuelve un problema concreto: la mayoria de clasificadores de emociones solo devuelven etiquetas discretas (alegria, tristeza, ira, etc.). Este modelo anade una capa de dimensiones continuas como suddenness, familiarity, goal_relevance, urgency o social_norms, lo que permite un analisis psicologico mucho mas fino del texto. Es relevante para investigadores en psicologia computacional, analisis de narrativas y estudios de emociones que necesitan representaciones dimensionales en lugar de categoricas.

Con 184.429.065 parametros, es un modelo encoder de tamano base (DeBERTa-v3-base) que cabe en cualquier GPU de consumo. La salida combina 9 categorias emocionales (incluida "none") y 21 dimensiones de appraisal, todas normalizadas en el rango 0..1. El modelo esta entrenado unicamente en ingles y se distribuye bajo licencia CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base, DeBERTa-v2 en tags) |
| Parametros totales | 184.429.065 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de uso trunca a 256 tokens) |
| Tipos de cuantizacion | No disponible (pesos safetensors en fp32) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (modelo base) + heads.pt (cabezas auxiliares) + card.json (umbrales y dimensiones) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-v3-base`, un transformer encoder con atencion desenredada (disentangled attention) y embeddings relativos de posicion. Sobre la representacion del primer token (hidden_states[-1][:, 0]) se anaden cabezas de salida pequenas: una capa lineal con dropout, activacion tanh y una segunda capa lineal, una por cada tarea de rating. Las cabezas se almacenan por separado en `heads.pt` y se cargan dinamicamente segun las dimensiones definidas en `card.json`.

El entrenamiento se realiza sobre un unico corpus: crowd-enVent (writer), con semilla 13, anotado por crowdsourcing. Las categorias emocionales se predicen con sigmoid sobre los logits y umbrales especificos en `card.json`; las 21 dimensiones de appraisal (crowd-envent-21) se mapean de la escala original 1-5 a 0..1. La validacion reportada es de 0.486 para el esquema crowd-envent-21, combinando Pearson r para dimensiones valoradas y macro-F1 para las de tipo si/no. No se detalla el numero de tokens de entrenamiento ni si hubo RLHF o DPO (no aplica en un encoder de clasificacion).

## Capacidades

- Clasificacion multi-label de 9 categorias emocionales: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust y none.
- Prediccion de 21 dimensiones de appraisal (crowd-envent-21): suddenness, familiarity, predict_event, pleasantness, unpleasantness, goal_relevance, chance_responsblt, self_responsblt, other_responsblt, predict_conseq, goal_support, urgency, self_control, other_control, chance_control, accept_conseq, standards, social_norms, attention, not_consider y effort.
- Salidas continuas en el rango 0..1, adecuadas para analisis estadistico y umbralizacion configurable.
- Procesamiento de texto en ingles, con truncamiento configurable (el ejemplo usa 256 tokens).
- No soporta tool calling ni function calling.
- No esta disenado para agentes ni razonamiento multi-paso.
- Capacidad multilingue: solo ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion en psicologia computacional: permite medir dimensiones de appraisal en corpus de texto para estudios sobre teorias emocionales, sustituyendo anotaciones manuales costosas por predicciones continuas.
- Analisis de narrativas y literatura: clasificar pasajes de ficcion o testimonios segun dimensiones como suddenness, goal_relevance o urgency para estudiar la estructura emocional de relatos.
- Moderacion de contenido sensible: detectar combinaciones de emociones (ira, miedo, shame_guilt) y dimensiones de appraisal (social_norms, standards) para priorizar revision humana en foros o redes.
- Analisis de experiencia de cliente: procesar resenas y tickets en ingles para extraer no solo la emocion categorica sino tambien la valoracion cognitiva (goal_support, pleasantness), mejorando la segmentacion de feedback.
- Investigacion de mercado y estudios de opinion: analizar respuestas abiertas en encuestas en ingles con dimensiones como familiarity, predict_event o accept_conseq para caracterizar actitudes.
- Anotacion asistida de datasets emocionales: usar las predicciones como pre-etiquetado en proyectos de anotacion, reduciendo el esfuerzo de los anotadores humanos en las dimensiones de appraisal.
- Analisis de diarios o textos personales: el ejemplo de la model card (suenos y emociones) sugiere su uso en estudios de psicologia clinica o analisis de narrativas personales en ingles.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validacion crowd-envent-21 (Pearson r para dimensiones valoradas, macro-F1 para si/no) | 0.486 |

No se han publicado resultados de benchmarks adicionales (MMLU, GLUE, etc.) en la informacion disponible. No se ofrecen comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.7-1.5 GB en fp32 (184M parametros), menos de 1 GB en fp16 o int8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100, H100 funcionan sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1650 en adelante) e incluso en CPU para lotes pequenos.
- Opciones de despliegue: transformers, text-embeddings-inference (segun tags), endpoints compatibles; llama.cpp y Ollama no aplican directamente al ser un encoder de clasificacion, aunque podria convertirse a ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser un modelo base, se espera baja latencia en GPU (milisegundos por lote pequeno), pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-dims-crowd-envent-writer | 184M | No disponible (ejemplo a 256) | Emociones + 21 dimensiones appraisal | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184M | 512 tokens (tipico) | Modelo base generico | MIT | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | ~82M | 512 tokens | Clasificacion categorica de emociones | Apache 2.0 | Hugging Face |
| SamLowe/roberta-base-go_emotions | ~125M | 512 tokens | Clasificacion multi-label (28 emociones) | MIT | Hugging Face |

La comparativa se basa en conocimiento general de modelos publicos; la model card no incluye comparaciones directas ni datos de rendimiento frente a estas alternativas. El modelo de bamnlp se diferencia por anadir dimensiones de appraisal, algo que los clasificadores categoricos no ofrecen.

## Limitaciones y advertencias

- Entrenado en un unico corpus (crowd-enVent writer), lo que limita la generalizacion a otros dominios y estilos de texto.
- Solo soporta ingles; el rendimiento en otros idiomas no esta garantizado ni evaluado.
- La validacion reportada (0.486) es moderada; las predicciones de dimensiones de appraisal deben interpretarse con cautela.
- Riesgo de sesgos presente en los datos de crowdsourcing originales (anotadores, contexto cultural, genero literario del corpus).
- Riesgo de alucinacion no aplica en sentido generativo, pero si de predicciones erroneas o poco calibradas en textos fuera de dominio.
- Licencia CC BY 4.0 permite uso comercial con atribucion; es necesario citar los papers del corpus de entrenamiento (Troiano, Oberländer, Klinger, 2023).
- Requiere cargar manualmente las cabezas desde `heads.pt` y los umbrales desde `card.json`; un uso incorrecto (sin estas cabezas) daria resultados incompletos.
- No es un modelo generativo: no debe usarse para generar texto, responder preguntas ni tareas de razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-dims-crowd-envent-writer
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Paper del corpus: Troiano, Oberländer, Klinger (2023). Dimensional Modeling of Emotions in Text with Appraisal Theories. Computational Linguistics 49(1). https://doi.org/10.1162/coli_a_00461
- Datos del corpus (formato unificado): https://www.emotionanalysis.de/datasets/#crowd-envent@writer
- Sitio del proyecto: https://www.emotionanalysis.de
