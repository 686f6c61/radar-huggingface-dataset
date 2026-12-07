# koan-ai/reflection-prompt-router

## Resumen

Reflection-prompt-router es un clasificador de texto ligero publicado por koan-ai que asigna preguntas reflexivas a una de varias categorías temáticas (por ejemplo, "attention") sin inferir el estado mental del usuario. No es un modelo de lenguaje generativo ni un transformer: es un clasificador Naive Bayes multinomial entrenado con n-gramas de caracteres (2 a 4 gramos) sobre un conjunto de datos sintético e ilustrativo, y cuyos parámetros ajustados se serializan como JSON portable en lugar de un checkpoint de pesos.

El modelo resuelve un problema muy acotado: etiquetar prompts de reflexión por tema dentro de un dominio de ejemplo definido por el propio autor. Su relevancia práctica es limitada y deliberadamente prototípica: sirve como pieza de enrutamiento o clasificación previa en pipelines ligeros, con inferencia en Python 3 puro y sin dependencias de terceros ni acceso a red.

La model card es explícita sobre su alcance: se trata de un prototipo pequeño, con métricas calculadas sobre un conjunto de test de solo 8 ejemplos del mismo dominio ilustrativo, y el propio autor advierte que esos números no constituyen evidencia de generalización en el mundo real. No debe emplearse para decisiones consecuentes sin validación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Naive Bayes multinomial sobre n-gramas de caracteres (2-4 gramos) |
| Parametros totales | no disponible (parametros serializados como JSON portable, sin recuento publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clasificador de texto, sin ventana de contexto definida) |
| Tipos de cuantizacion | no aplica (parametros en JSON, sin pesos float cuantizables) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | JSON portable (no safetensors, no GGUF, no checkpoint de Transformers) |

## Arquitectura y entrenamiento

El modelo es un clasificador Naive Bayes multinomial implementado con scikit-learn durante el entrenamiento (con alpha=0.5) y serializado después como parámetros en JSON. La representación de entrada se basa en n-gramas de caracteres de longitud 2 a 4, lo que lo hace robusto a variaciones morfológicas dentro de un vocabulario acotado, pero sin capacidad de modelar dependencias semánticas de largo alcance. No es compatible con las pipelines automáticas de Transformers.

El entrenamiento se realizó sobre el dataset `koan-ai/reflection-prompt-router-data`, compuesto por ejemplos de texto sintéticos e ilustrativos redactados por el autor, con dos ejemplos por clase reservados para test. No se documenta número de tokens, composición detallada del dataset, ni fases de RLHF o DPO (no aplicables a este tipo de modelo). La innovación técnica es la portabilidad: inferencia en Python 3 puro, sin red ni dependencias de terceros.

## Capacidades

- Clasificación de texto: asigna una etiqueta temática a preguntas reflexivas (por ejemplo, la etiqueta "attention").
- Enrutamiento ligero: puede usarse como paso previo de clasificación en pipelines más grandes.
- Inferencia sin dependencias: funciona con Python 3 estándar, sin red ni librerías de terceros.
- Despliegue portable: los parámetros en JSON permiten distribuirlo como artefacto simple.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades generativas, de código, matemáticas, visión ni audio.
- Multilingüe: no; solo inglés.

## Casos de uso

- Enrutamiento de prompts en un pipeline de reflexión: clasificar la pregunta entrante por tema antes de derivarla al módulo correspondiente, aprovechando la inferencia sin dependencias.
- Prototipado rápido de clasificadores temáticos: servir como línea base mínima para comparar con modelos más pesados en una fase de experimentación.
- Despliegue en entornos restringidos: al requerir solo Python 3 y no usar red, encaja en sistemas con dependencias limitadas o sin acceso a internet.
- Etiquetado de datos sintéticos dentro del propio dominio ilustrativo: usar el clasificador para preetiquetar ejemplos del mismo estilo antes de una revisión manual.
- Componente educativo o de demostración: ilustrar el flujo completo de un clasificador Naive Bayes serializado en JSON dentro de un tutorial o notebook.
- Filtrado previo de bajo coste: descartar o agrupar entradas fuera de tema antes de invocar un modelo mayor, reduciendo el volumen de llamadas costosas.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Accuracy | 1.0 | Sobre 8 ejemplos de test del mismo dominio ilustrativo |
| Ejemplos de test | 8 | Dos ejemplos por clase, excluidos del entrenamiento |
| Prediccion de ejemplo | attention | Salida mostrada en la model card |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor advierte que la accuracy de 1.0 sobre 8 ejemplos no es evidencia de generalización real.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo no usa GPU ni pesos en coma flotante.
- GPU recomendadas: ninguna; la inferencia es en CPU con Python 3 puro.
- Cabe en cualquier equipo: el único requisito es un intérprete de Python 3.
- Opciones de despliegue: ejecución directa mediante el módulo `inference` incluido; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser un clasificador de n-gramas con parámetros en JSON, la latencia esperada es muy baja, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| koan-ai/reflection-prompt-router | Naive Bayes sobre n-gramas de caracteres | no disponible (JSON) | no aplica | Apache-2.0 | Hugging Face |
| Clasificadores lineales tipo TF-IDF + regresión logística | Bolsa de palabras / n-gramas | variable, tipicamente miles de features | no aplica | variable | scikit-learn, ampliamente disponible |
| Modelos de clasificación basados en transformers (p. ej. DistilBERT) | Transformer encoder | ~66 M (DistilBERT) | 512 tokens | variable | Hugging Face, Transformers |

No se dispone de datos de rendimiento comparables publicados para este modelo frente a las alternativas citadas.

## Limitaciones y advertencias

- Prototipo pequeño: las métricas se calculan sobre 8 ejemplos del mismo dominio ilustrativo y no demuestran generalización.
- Dominio acotado: entradas fuera de los rangos o temas documentados pueden producir predicciones poco fiables.
- Solo inglés: no hay soporte multilingüe.
- Sin contexto largo: al basarse en n-gramas de caracteres, no modela dependencias semánticas de largo alcance.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí de clasificación errónea fuera de distribución.
- Sesgos: el dataset es sintético y redactado por el autor, por lo que puede reflejar sus sesgos de redacción y vocabulario.
- Uso comercial: la licencia Apache-2.0 lo permite, pero el autor desaconseja explícitamente su uso para decisiones consecuentes sin validación independiente.
- Incompatibilidad: no funciona con las pipelines automáticas de Transformers ni con los formatos de pesos habituales (safetensors, GGUF).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/koan-ai/reflection-prompt-router
- Dataset de entrenamiento: https://huggingface.co/datasets/koan-ai/reflection-prompt-router-data
