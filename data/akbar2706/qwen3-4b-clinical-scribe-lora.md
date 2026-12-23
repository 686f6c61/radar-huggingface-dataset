# Akbar2706/qwen3-4b-clinical-scribe-lora

## Resumen

`Akbar2706/qwen3-4b-clinical-scribe-lora` es un adaptador LoRA (entrenado con QLoRA y Unsloth) sobre el modelo base `unsloth/Qwen3-4B-unsloth-bnb-4bit`, publicado por el usuario Akbar2706. Su proposito es convertir una conversacion medico-paciente en una nota clinica estructurada en JSON con cinco campos: `chief_complaint`, `history`, `medications`, `assessment` y `plan`. El adaptador genera un unico campo por peticion, por lo que el flujo de uso requiere cinco llamadas y la fusion posterior de las respuestas.

El modelo resuelve un problema acotado de summarizacion clinica en ingles: transformar dialogos de consulta en notas estructuradas. Se entreno con 1478 ejemplos de una sola seccion procedentes de ACI-Bench y MTS-Dialog, y se evaluo sobre 120 encuentros reservados de ACI-Bench, donde mejora el ROUGE-L F1 respecto al base (0,354 frente a 0,266) manteniendo un 100 % de salida JSON valida con exactamente cinco campos de tipo cadena.

Su relevancia es limitada y experimental: el propio autor advierte explicitamente que no es apto para uso clinico, que inventa hechos (incluidos nombres y dosis de farmacos) y que el 18 % de sus notas de test se marcan por afirmaciones de tipo "denies ..." no respaldadas por la conversacion. El repositorio ocupa 0,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3-4B (PEFT); rango 8, alpha 16 |
| Parametros totales | No disponible (adaptador LoRA sobre un base de 4B; el repo pesa 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen3-4B) |
| Tipos de cuantizacion | Base entrenado en 4 bits (bnb-4bit); el adaptador se distribuye en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 y alpha 16 aplicado sobre `unsloth/Qwen3-4B-unsloth-bnb-4bit`, una version cuantizada en 4 bits del Qwen3-4B. El entrenamiento se realizo con QLoRA mediante Unsloth, con tasa de aprendizaje 0,0002, 5 epocas (mejor resultado en la epoca 2) y tamano de lote efectivo 4. El entrenamiento completo duro 34,7 minutos en una NVIDIA GeForce RTX 5080, con un pico de VRAM de 17,82 GiB.

Los datos proceden de ACI-Bench (Yim et al., 2023) y MTS-Dialog (Ben Abacha et al., 2023), ambos con licencia CC BY 4.0, y suman 1478 ejemplos de una sola seccion. Los objetivos de cinco campos se derivaron de las notas de referencia mediante reglas, no son etiquetas de clinicos. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto en ingles orientada a summarizacion clinica.
- Produccion de salida JSON estructurada con exactamente cinco campos de tipo cadena (`chief_complaint`, `history`, `medications`, `assessment`, `plan`), un campo por peticion.
- Conversacion multi-turno segun el pipeline declarado (`text-generation`, `conversational`).
- Extraccion de informacion de dialogos medico-paciente para construir notas clinicas.
- Uso con modo de razonamiento desactivado (etiquetas think desactivadas en el repositorio asociado).
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilingueismo; el modelo esta etiquetado solo para ingles.

## Casos de uso

- Prototipado de asistentes de documentacion clinica: el adaptador convierte transcripciones de consulta en borradores JSON de nota clinica, utiles para experimentar con flujos de scribe antes de invertir en modelos mayores.
- Investigacion academica sobre summarizacion de dialogos medicos: permite reproducir la evaluacion sobre ACI-Bench con 120 encuentros reservados y comparar ROUGE-L F1 frente al base.
- Generacion de conjuntos de datos sinteticos de notas estructuradas: al forzar siempre cinco campos de cadena, facilita la creacion de pares dialogo-nota para entrenar o validar otros sistemas.
- Evaluacion de tecnicas de LoRA/QLoRA economicas: el entrenamiento completo cabe en una RTX 5080 con 17,82 GiB de pico, por lo que sirve como caso de estudio de ajuste fino de bajo coste.
- Integracion en pipelines de extraccion de entidades clinicas: los campos `medications` y `assessment` pueden alimentar comprobaciones automaticas de consistencia sobre la conversacion.
- Demostraciones de interfaz de scribe con deteccion de errores: el repositorio asociado incluye analisis de errores y un verificador de reglas que marca afirmaciones no respaldadas, util para mostrar riesgos de alucinacion en formacion.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 120 encuentros reservados de ACI-Bench:

| Metrica | Base | Fine-tuned |
|---|---|---|
| JSON valido con exactamente cinco campos de cadena | 100,0 % | 100,0 % |
| ROUGE-L F1 (salida invalida puntua 0) | 0,266 | 0,354 |
| Hechos no respaldados por nota | 0,26 | 0,25 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el base se distribuye en 4 bits y el adaptador pesa 0,1 GB, por lo que la inferencia cabe en GPU de consumo con holgura.
- Entrenamiento documentado: NVIDIA GeForce RTX 5080, pico de 17,82 GiB de VRAM, 34,7 minutos.
- GPU recomendadas: cualquier GPU con al menos ~6-8 GB de VRAM para inferencia en 4 bits; RTX 5080 o superior para reproducir el entrenamiento.
- Opciones de despliegue: PEFT con Transformers; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Decodificacion recomendada: greedy, con penalizacion de repeticion de 1,1 sobre los ultimos 256 tokens; sin ella el modelo repite texto con frecuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Akbar2706/qwen3-4b-clinical-scribe-lora | Adaptador LoRA sobre Qwen3-4B | No disponible | Notas clinicas JSON en ingles | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen3-4B (base) | 4B | No disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| Qwen3-4B-unsloth-bnb-4bit | 4B en 4 bits | No disponible | Base cuantizado para QLoRA | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos con otros adaptadores de scribe clinico en la informacion proporcionada.

## Limitaciones y advertencias

- No apto para uso clinico, segun advierte explicitamente el autor.
- Alucinacion de hechos: inventa informacion, incluidos nombres y dosis de farmacos.
- El 18 % de las notas de test se marcan por afirmaciones "denies ..." no encontradas en la conversacion por el verificador de reglas.
- Los objetivos de entrenamiento se derivaron con reglas de notas de referencia; no son etiquetas de clinicos.
- Solo ingles; no hay soporte multilingue documentado.
- Requiere generar un campo por peticion y fusionar cinco respuestas, lo que complica la integracion en produccion.
- Tendencia a repetirse sin penalizacion de repeticion (1,1 sobre los ultimos 256 tokens) y con decodificacion no greedy.
- Repositorio sin descargas ni likes; madurez y soporte comunitario muy limitados.
- Licencia Apache 2.0 permite uso comercial, pero las advertencias de seguridad clinica desaconsejan cualquier despliegue en atencion sanitaria real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Akbar2706/qwen3-4b-clinical-scribe-lora
- Codigo, evaluacion y analisis de errores: https://github.com/AkbarSheikh-debug/clinical-scribe-slm
- ACI-Bench (Yim et al., 2023): https://www.nature.com/articles/s41597-023-02487-3
- MTS-Dialog (Ben Abacha et al., 2023): https://github.com/abachaa/MTS-Dialog
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-unsloth-bnb-4bit
- Dataset: https://huggingface.co/datasets/mkieffer/ACI-Bench
