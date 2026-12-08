# IAmGodIAm/recon13-structured-output-gemma-3-4b

## Resumen

Recon #13 es un adaptador LoRA para generación de salidas estructuradas construido sobre `google/gemma-3-4b-it`. Lo publica el usuario IAmGodIAm en Hugging Face y su propósito es transformar un modelo conversacional generalista de 4 mil millones de parámetros en un generador fiable de JSON u otras estructuras de datos, una tarea donde los modelos base fallan con frecuencia al producir texto libre en lugar de la estructura solicitada.

El adaptador se entrena sobre un conjunto de datos supervisado propio (`IAmGodIAm/recon13-structured-output-sft`) de 4.500 filas de entrenamiento y 500 de evaluación, con rango LoRA 16 y alpha 32. El autor reporta una tasa de acierto completo del 98,20 % frente al 27,73 % del modelo base en su conjunto de evaluación de 500 ejemplos, una mejora de 70,47 puntos porcentuales. El mismo adaptador sirve para tres semillas distintas con predicciones idénticas byte a byte.

Es relevante para equipos que necesiten extracción de datos estructurados a bajo coste en hardware modesto: al ser un LoRA sobre un modelo de 4B, el adaptador pesa unos 119 MB y puede aplicarse sobre la versión cuantizada del modelo base. La licencia es la Gemma Terms of Use, con las restricciones de uso de la sección 3.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=16, alpha=32, dropout 0.05) sobre transformer decoder-only Gemma 3 4B |
| Parametros totales | Adaptador: 119.280.712 bytes; modelo base: 4B (aproximado, no confirmado en la información) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Gemma 3 4B, no especificada en la información) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; admite aplicación sobre el base cuantizado, sin detalles) |
| Idiomas soportados | No disponible |
| Licencia | Gemma Terms of Use (sección 3.2 de restricciones de uso) |
| Formato de pesos | safetensors (PEFT 0.22.0) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32 y dropout 0.05, entrenado con PEFT 0.22.0 sobre la revisión `093f9f388b31de276ce2de164bdc2081324b9767` de `google/gemma-3-4b-it`. No modifica la arquitectura del modelo base (un transformer decoder-only de la familia Gemma 3); solo añade matrices de bajo rango en las capas que PEFT seleccione, de modo que la inferencia requiere cargar el base y aplicar el adaptador.

Los datos de entrenamiento provienen del dataset `IAmGodIAm/recon13-structured-output-sft`, con 4.500 filas en `train.jsonl` y 500 en `eval.jsonl`. No se especifican en la información disponible el número de tokens, la composición del dataset, ni si hubo RLHF o DPO; el autor describe el proceso como fine-tuning supervisado (SFT). Un detalle técnico destacable es que el mismo adaptador produce predicciones idénticas byte a byte para las semillas 617, 618 y 619, lo que sugiere un entrenamiento determinista o una evaluación sin muestreo estocástico.

## Capacidades

- Generación de salidas estructuradas: el objetivo declarado del adaptador es producir estructuras de datos (presumiblemente JSON) de forma fiable, corrigiendo la tendencia del base a generar texto libre.
- Mejora medida en acierto completo: 98,20 % frente a 27,73 % del base en el conjunto de evaluación del autor (N=500).
- Consistencia entre semillas: predicciones idénticas byte a byte en las semillas 617, 618 y 619.
- Herencia del modelo base: al ser un LoRA sobre Gemma 3 4B IT, conserva las capacidades conversacionales, multilingües y de instrucciones del base, aunque no se documentan explícitamente en la información.
- Tool calling / function calling: no disponible en la información.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información.

## Casos de uso

- Extracción de datos estructurados: convertir texto libre (correos, reseñas, informes) en JSON con campos fijos; el adaptador está entrenado específicamente para maximizar el acierto completo en este formato.
- Pipelines de ingestión de datos: integrar el adaptador en un ETL para normalizar registros no estructurados antes de cargarlos en una base de datos, aprovechando el 98,20 % de acierto reportado.
- Generación de respuestas de API: producir payloads JSON válidos para servicios internos a partir de lenguaje natural, reduciendo el post-procesado y los reintentos.
- Enrutamiento y clasificación con salida estructurada: generar etiquetas y metadatos en un esquema fijo para sistemas de triaje o clasificación documental.
- Despliegue en hardware modesto: al ser un LoRA de ~119 MB sobre un modelo de 4B, puede servirse en una sola GPU de consumo, adecuado para entornos con presupuesto limitado.
- Prototipado rápido de asistentes con formato fijo: útil en demos y pruebas internas donde se necesita salida parseable sin desplegar modelos mayores.
- Evaluación comparativa de técnicas LoRA: como referencia reproducible (semillas idénticas, dataset público) para experimentos de fine-tuning estructurado.

## Benchmarks y rendimiento

| Metrica | Base (gemma-3-4b-it) | Adaptador Recon #13 | Delta |
|---|---|---|---|
| Acierto completo (fully-correct) | 27,73 % | 98,20 % | +70,47 pp |

Datos medidos por el autor sobre su propio conjunto de evaluación (`eval.jsonl`, N=500 por semilla, semillas 617/618/619). No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; un modelo de 4B en FP16 requiere aproximadamente 8-9 GB, y en cuantización de 4 bits alrededor de 3-4 GB (estimación general, no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor; por tamaño, una RTX 4090 o A100/H100 son holgadas, y una RTX 3060/4060 Ti de 8-12 GB podría bastar en cuantización.
- Cabe en GPU de consumo: probablemente sí en cuantización de 4-8 bits, aunque no está confirmado en la información.
- Opciones de despliegue: el adaptador es PEFT (safetensors), por lo que encaja en stacks que soporten LoRA como vLLM, TGI o transformers + PEFT; llama.cpp/Ollama requerirían conversión a GGUF, no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Recon #13 (este) | 4B + LoRA r=16 | No disponible | Salida estructurada vía LoRA | Gemma Terms of Use | Hugging Face |
| google/gemma-3-4b-it | 4B | No disponible en la información | Modelo base conversacional | Gemma Terms of Use | Hugging Face |
| Alternativas de salida estructurada | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparables con otros adaptadores de salida estructurada en la información proporcionada.

## Limitaciones y advertencias

- El 98,20 % de acierto se mide sobre el conjunto de evaluación del propio autor (500 ejemplos), no sobre benchmarks independientes; puede no generalizar a dominios o esquemas distintos.
- No se documentan sesgos conocidos, pero al heredar el modelo base Gemma 3 4B, arrastra los sesgos de este.
- Riesgo de alucinación: no evaluado en la información; la generación estructurada no elimina la posibilidad de valores inventados dentro de campos válidos.
- Idiomas soportados: no disponibles; el dataset de entrenamiento podría estar limitado a un idioma concreto, lo que afectaría al rendimiento multilingüe.
- Restricciones de licencia: sujeta a la Gemma Terms of Use y a la sección 3.2, que prohíbe los usos del Gemma Prohibited Use Policy y el uso ilegal; cualquier uso comercial debe cumplir estas condiciones.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validación por terceros.
- El adaptador requiere cargar el modelo base por separado; el repo de 0,1 GB solo contiene los pesos LoRA.
- No se especifican requisitos de contexto ni límites de longitud de salida para el formato estructurado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/IAmGodIAm/recon13-structured-output-gemma-3-4b
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/IAmGodIAm/recon13-structured-output-sft
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://gemma.ai/resources/prohibited-use/
