# jfrancoboeta/Llama-distilled-Qwen2.5-Coder-1.5B-DPO-current-api-lora

## Resumen

Llama-distilled-Qwen2.5-Coder-1.5B-DPO-current-api-lora es un adaptador LoRA entrenado mediante DPO (Direct Preference Optimization) sobre el modelo base Qwen2.5-Coder-1.5B-Instruct. Lo desarrolla jfrancoboeta en el marco del proyecto academico CS6120 "Outdated AI Code Checker" y su objetivo es concreto: que el modelo prefiera APIs actuales de librerias Python frente a APIs obsoletas o eliminadas, como `datetime.utcnow`, `DataFrame.append`, `np.in1d` o `collections.Container`.

El modelo resuelve un problema practico del codigo generado por IA: las alucinaciones de APIs deprecadas que compilan pero fallan o emiten warnings en versiones modernas de las librerias. Para ello se genero un dataset de preferencias de 779 pares (chosen = codigo actual, rejected = codigo obsoleto) a partir de 39.000 respuestas de Llama 3.1 8B Instruct validadas en sandbox contra Python 3.13, pandas 3.1, numpy 2.5, scikit-learn 1.9 y torch 2.15.

Se trata de un adaptador de 0,1 GB sobre un modelo de 1.500 millones de parametros, con licencia Apache 2.0 para el modelo base y sujecion a la Llama 3.1 Community License para los datos de entrenamiento. Es relevante para equipos que despliegan asistentes de codigo en produccion y necesitan reducir la tasa de sugerencias con APIs retiradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder) con adaptador LoRA |
| Parametros totales | 1.500 millones (modelo base); adaptador LoRA de 0,1 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen2.5-Coder-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; bf16 en entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (modelo base); datos de entrenamiento bajo Llama 3.1 Community License |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros. El ajuste fino usa LoRA con rango 16, alpha 32, aplicado a todas las capas lineales, y se entrena con TRL `DPOTrainer` en precision bf16, beta 0.1, learning rate 5e-5, 2 epocas y batch efectivo de 16. El entrenamiento completo tarda aproximadamente 15 minutos en una RTX 5090 Laptop GPU.

Los datos de preferencia se construyeron a partir de 39.000 respuestas de Llama 3.1 8B Instruct (AWQ int4) a preguntas de AceCode, con prompts planos y prompts con "nudges" que orientan hacia una libreria concreta (pandas, datetime, etc.). Cada respuesta se ejecuto contra los tests de la pregunta en sandbox y se etiqueto como CURRENT (pasa sin warnings), OUTDATED (warning de deprecacion o error por API eliminada) o BROKEN (descartado). Se filtraron etiquetas OUTDATED basadas en errores para APIs inventadas y se limito el par `utcnow` al 25%. El resultado son 779 pares, divididos por pregunta en 625 de entrenamiento, 90 de validacion y 64 de test.

## Capacidades

- Generacion de codigo Python con preferencia explicita por APIs actuales frente a deprecadas.
- Razonamiento sobre librerias del ecosistema cientifico de Python (pandas, numpy, scikit-learn, torch, datetime, threading, collections).
- Generacion de codigo condicionada por "nudges" que dirigen la respuesta hacia una libreria concreta.
- Capacidades heredadas del base Qwen2.5-Coder-1.5B-Instruct (generacion de texto, codigo, instrucciones), no documentadas de forma especifica en esta ficha.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Asistente de codigo en produccion para Python: integrar el adaptador en un pipeline de generacion que sugiere fragmentos de codigo y reducir la tasa de APIs retiradas. En la evaluacion del autor, el modelo pasa de un 7,2% de respuestas OUTDATED en el base a 0% en el conjunto de test.
- Revision automatica de codigo heredado: usar el modelo para detectar y corregir usos de `datetime.utcnow`, `DataFrame.append`, `np.in1d`, `collections.Container` o `Thread.isDaemon` en repositorios existentes.
- Migracion de codigo entre versiones de librerias: dado un fragmento con APIs antiguas, el adaptador tiende a proponer la version actual, util para actualizar proyectos a pandas 3.x, numpy 2.x o Python 3.13.
- Generacion de tests y ejemplos de codigo actualizados: el modelo produce snippets alineados con las versiones modernas de las librerias, lo que reduce fallos en documentacion tecnica y tutoriales.
- Formacion y evaluacion de modelos de codigo: el dataset de preferencias y el pipeline de sandbox del proyecto CS6120 sirven como referencia para construir conjuntos de datos de deprecaciones en otros lenguajes o ecosistemas.
- Despliegue ligero en entornos con recursos limitados: al ser un adaptador sobre un modelo de 1,5B, cabe en GPUs de consumo y permite servir un asistente de codigo especializado sin infraestructura de gran escala.
- Filtrado de respuestas en un pipeline mayor: usar el adaptador como clasificador o generador de referencia para puntuar si una respuesta contiene APIs obsoletas antes de mostrarla al usuario.

## Benchmarks y rendimiento

Evaluacion del autor sobre 56 preguntas del split de test no vistas en entrenamiento (prompts planos + 11 nudges, 2 muestras por pregunta, mismas semillas para ambos modelos), etiquetadas por el sandbox:

| Metrica | Base Qwen2.5-Coder-1.5B-Instruct | Este modelo |
|---|---|---|
| Respuestas OUTDATED | 93 (7,2%) | 0 |
| Respuestas CURRENT (pasan tests) | 476 | 635 |
| Respuestas BROKEN | 775 | 709 |
| Prompts planos, CURRENT | 62 | 63 |

En validacion, la precision de recompensa paso de 0,54 a 0,97 y la perdida de validacion de 0,69 a 0,12. En un benchmark separado de "fixer" (el prompt nombra la API de reemplazo), los resultados se mantuvieron sin cambios en un 80% de codigo limpio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; un modelo de 1,5B en bf16 ocupa aproximadamente 3 GB de pesos, y el adaptador LoRA anade 0,1 GB.
- GPU recomendadas: el autor entreno en una RTX 5090 Laptop GPU; para inferencia es suficiente cualquier GPU consumer con al menos 4-6 GB de VRAM.
- Cabe en GPU consumer: si, incluidas RTX 3060, RTX 4060, RTX 4090 y equivalentes.
- Opciones de despliegue: `peft.AutoPeftModelForCausalLM` con transformers (documentado por el autor); el modelo fusionado esta disponible en el repositorio `jfrancoboeta/Llama-distilled-Qwen2.5-Coder-1.5B-DPO-current-api`, lo que permite usar vLLM, TGI o llama.cpp si se convierte a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen2.5-Coder-1.5B-Instruct) | 1,5B | no disponible | Preferencia por APIs actuales en Python | Apache 2.0 (base) | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | no disponible | Generacion de codigo general | Apache 2.0 | Hugging Face |
| Llama 3.1 8B Instruct | 8B | no disponible | Generacion general y codigo | Llama 3.1 Community License | Hugging Face |
| Modelos especializados en deteccion de deprecaciones | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros adaptadores especializados en deprecaciones en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo aprende a evitar familias de APIs deprecadas vistas en entrenamiento; no detecta deprecaciones nuevas ni APIs obsoletas fuera del conjunto entrenado.
- El conjunto de test contiene preguntas nuevas, pero las familias de APIs y los nudges son los mismos que en entrenamiento, por lo que la mejora refleja desaprendizaje de deprecaciones conocidas, no capacidad de deteccion general.
- La tasa de respuestas BROKEN sigue siendo alta (709 de 1344 en test), lo que indica que una parte importante de las salidas no pasa los tests por motivos distintos a la deprecacion.
- Los datos de preferencia se generaron con Llama 3.1 8B Instruct, sujeto a la Llama 3.1 Community License, lo que puede imponer restricciones adicionales al uso comercial del adaptador y de los datos derivados.
- No hay informacion sobre sesgos, comportamiento multilingue ni robustez fuera del dominio de Python.
- Riesgo de alucinacion de APIs: aunque el modelo evita las deprecaciones conocidas, no hay garantia de que las APIs propuestas existan o sean correctas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de su comportamiento en produccion.
- El repositorio solo contiene el adaptador LoRA; para usarlo hay que cargar el modelo base Qwen2.5-Coder-1.5B-Instruct o el modelo fusionado publicado por el autor.

## Enlaces

- Adaptador LoRA: https://huggingface.co/jfrancoboeta/Llama-distilled-Qwen2.5-Coder-1.5B-DPO-current-api-lora
- Modelo fusionado: https://huggingface.co/jfrancoboeta/Llama-distilled-Qwen2.5-Coder-1.5B-DPO-current-api
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Repositorio del proyecto: https://github.com/ScottBiggs2/NLP-Class-Project
