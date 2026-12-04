# ahrazzle/aletheia-scribe-0.5b

## Resumen

Aletheia-Scribe-0.5B es un micro-modelo especializado desarrollado por Moissanite Labs / Foundation-0, obtenido mediante un LoRA fusionado sobre Qwen/Qwen2.5-0.5B. No es un modelo de propósito general: está entrenado específicamente para auditar informes científicos de forma fail-closed, extraer metadatos estructurados y detectar problemas de higiene o fugas de información dentro del ecosistema denominado The Aletheia Method. Su función es operar detrás de un enrutador determinista de verificación que garantice que ninguna salida sin verificar llegue a etapas posteriores del pipeline.

El modelo parte de una arquitectura transformer decoder-only Qwen2 con 494.032.768 parámetros totales y un contexto heredado de Qwen2.5-0.5B. La adaptación se realizó con un LoRA de presupuesto ajustado (8.798.208 parámetros entrenables, rank 16, alpha 32, sobre 168 capas lineales) que se fusionó en el modelo base, dando como resultado un artefacto de aproximadamente 1 GB en safetensors.

Su relevancia radica en el enfoque: en lugar de competir en capacidades generales, demuestra que un modelo de 0,5B parámetros puede alcanzar un 100% de cumplimiento estricto de esquema JSON y F1 perfecto en detección de fugas sobre un conjunto de evaluación estrictamente reservado, cuando se entrena de forma determinista para una tarea acotada y verificable formalmente con teoremas Lean 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2ForCausalLM), LoRA fusionado |
| Parametros totales | 494.032.768 (502.830.976 segun model.safetensors del autor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-0.5B; el autor no la especifica) |
| Tipos de cuantizacion | No disponible (pesos en bfloat16; no se documentan GGUF ni otras) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (heredada de Qwen2.5-0.5B) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only Qwen2 de 24 capas con 7 proyecciones lineales por capa (168 lineales en total), sobre el que se aplicó un LoRA de rank 16 y alpha 32 con 8.798.208 parámetros entrenables, posteriormente fusionado en los pesos base. El artefacto final ocupa 988.097.824 bytes con un SHA-256 verificado. El entrenamiento se realizó sobre el dataset ahrazzle/aletheia-specialists-s95-datasets (archivos scribe_train.jsonl y scribe_eval.jsonl), con un tiempo de pared de 103,33 segundos y un pico de VRAM de 2.181 MiB en una RTX 3080 Laptop de 8 GiB.

La innovación principal no está en la arquitectura sino en el protocolo de verificación: el modelo se acompaña de 16 teoremas en Lean 4.36.0 (todos con Init puro) que formalizan su comportamiento, y de una evaluación con aritmética racional exacta (fractions.Fraction, cero floats) sobre 48 informes estrictamente reservados con semilla 42. Se realizó además un barrido de manipulación de 1.428/1.428 casos sobre auditorías externas multifamilia. El modelo está diseñado para operar detrás del enrutador aletheia_specialist_router.py, que aplica puertas fail-closed.

## Capacidades

- Extracción de metadatos estructurados en JSON estricto conforme a esquema (7 campos exactos).
- Auditoría de informes científicos con verificación fail-closed (rechazo de salidas no verificadas).
- Detección de higiene y fugas de información (clasificación TP/FP/FN/TN).
- Cumplimiento determinista de esquema JSON: 48/48 en evaluación reservada.
- Operación como especialista dentro de un pipeline multi-modelo orquestado por enrutador.
- Generación de texto conversacional básica heredada del modelo base.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Auditoría automatizada de informes científicos: el modelo recibe un informe y devuelve un JSON con los 7 campos de metadatos verificados, rechazando cualquier salida que no cumpla el esquema estricto, lo que permite integrarlo como puerta de calidad en pipelines de publicación.
- Extracción de metadatos en repositorios de investigación: procesa lotes de documentos y normaliza autoría, metodología y resultados en un formato JSON consumible por bases de datos, gracias a su 100% de cumplimiento de esquema.
- Detección de fugas de información en datasets: clasifica pares de documentos como fuga o no fuga con F1 de 1.0000 sobre el conjunto reservado, adecuado para controles de privacidad antes de publicar corpus.
- Verificación de higiene de datos en pipelines de ML: actúa como filtro previo al entrenamiento para descartar muestras contaminadas o duplicadas, operando en 193,45 ms por llamada en una RTX 3080 Laptop.
- Componente de un sistema fail-closed de publicación: se coloca detrás de aletheia_specialist_router.py para que ninguna salida sin verificar llegue al usuario final, con garantías formales en Lean 4.
- Validación de conformidad en entornos con requisitos de reproducibilidad: la aritmética racional exacta y el SHA-256 verificado permiten auditar el propio proceso de verificación, útil en laboratorios con requisitos regulatorios.
- Despliegue en hardware de gama baja: con un pico de 2.181 MiB de VRAM durante el entrenamiento, cabe en GPUs consumer modestas para tareas de auditoría por lotes.

## Benchmarks y rendimiento

Evaluación sobre N = 48 informes estrictamente reservados (semilla 42), aritmética racional exacta, RTX 3080 Laptop 8 GiB:

| Metrica | Qwen2.5-0.5B base | Aletheia-Scribe-0.5B |
|---|---|---|
| Cumplimiento estricto de esquema JSON | 0/48 (0,00%) | 48/48 (100,00%) |
| Coincidencia exacta de los 7 campos | 0/48 (0,00%) | 48/48 (100,00%) |
| F1 deteccion de fugas (TP/FP/FN/TN) | 0,0000 | 1,0000 (36/0/0/12) |
| NLL objetivo en reservado (desde 0,2719) | 0,2719 | 0,0000 |
| NLL retencion dominio base (desde 2,0399) | 2,0399 | 2,1840 (+0,1441) |
| Throughput inferencia (RTX 3080) | 294,23 ms/llamada | 193,45 ms/llamada (362,71 tok/s) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El perfil energético no fue registrado por modelo (solo se documenta el estado del host: 53-56 °C en reposo, 13,2 W, cero episodios de throttling térmico).

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento usó un pico de 2.181 MiB; la inferencia en bfloat16 requiere aproximadamente 1 GB para pesos más overhead de activaciones, holgadamente por debajo de 4 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor midió en RTX 3080 Laptop (8 GiB) con 362,71 tok/s.
- Cabe en GPU consumer: sí, en GTX 1650 4 GB, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: transformers (documentado), text-generation-inference (tag), endpoints compatibles; no se documentan GGUF, llama.cpp, Ollama ni vLLM.
- Latencia y throughput: 193,45 ms por llamada y 362,71 tok/s medidos en RTX 3080 Laptop.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aletheia-Scribe-0.5B | 494 M | No disponible | Auditoria cientifica fail-closed, JSON estricto | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B (base) | 494 M | 32.768 tokens (segun Qwen) | Proposito general | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens | Instrucciones generales | Apache 2.0 | Hugging Face |

La comparación con alternativas de la misma categoría (micro-modelos especializados en verificación estructurada) no está disponible en la información proporcionada. Frente a su base, Aletheia-Scribe sacrifica retención de dominio general (NLL de retención sube de 2,0399 a 2,1840) a cambio de un rendimiento perfecto en su tarea acotada.

## Limitaciones y advertencias

- Ámbito muy estrecho: solo está entrenado para metadatos de verificación científica e higiene; no es un modelo conversacional general ni un asistente.
- Idioma: únicamente inglés; no se garantiza comportamiento en castellano ni en otros idiomas.
- Degradación en dominio general: la NLL de retención del dominio base empeora un 7% aproximadamente (+0,1441 sobre 2,0399), por lo que no debe usarse para tareas fuera de su especialidad.
- Riesgo de alucinación fuera de distribución: aunque el esquema JSON se cumple al 100% en el conjunto reservado, no hay garantía de corrección semántica en informes con estructura atípica.
- Dependencia de infraestructura: su valor completo requiere el enrutador determinista y las puertas fail-closed de Foundation-0/aletheia; usarlo de forma aislada elimina las garantías.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo se distribuye tal cual.
- Contexto no documentado por el autor: aunque el base soporta 32.768 tokens, no se confirma que el fine-tuning preserve esa ventana.
- Perfil energético no medido por modelo: no hay datos fiables de consumo para planificación de costes.
- Fecha de creación indicada como 2026-11-25, posterior a la fecha de esta ficha; verificar disponibilidad real del artefacto antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/aletheia-scribe-0.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-0.5B/blob/main/LICENSE
- Coleccion Aletheia Specialists: https://huggingface.co/collections/ahrazzle/aletheia-specialists-verified-local-micro-models-6b06db93095bca54db37fd87
- Dataset: https://huggingface.co/datasets/ahrazzle/aletheia-specialists-s95-datasets
- Pull request de entrenamiento: https://github.com/Foundation-0/aletheia/pull/95
- Repositorio Aletheia: https://github.com/Foundation-0/aletheia
- ML-OS: https://github.com/Moissanite-Labs/ml-os
- Aletheion: https://github.com/Foundation-0/aletheion
- Weft: https://github.com/Moissanite-Labs/weft
- Weft-Loom: https://github.com/Moissanite-Labs/weft-loom
- SiliQuant: https://github.com/Moissanite-Labs/siliquant
- SiliKernels: https://github.com/Moissanite-Labs/silikernels
- Siliconcordat: https://github.com/siliconcordat/.github
