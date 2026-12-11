# ElotlMX/otomi-normalizer-lora-qwen3.5-0.8b

## Resumen

El Normalizador ortográfico de otomí es un adaptador LoRA (Low-Rank Adaptation) desarrollado por ElotlMX sobre el modelo base Qwen3.5-0.8B, orientado a la normalización ortográfica del otomí (hñähñu), una lengua indígena de México con recursos digitales limitados. El adaptador convierte texto entre tres estándares ortográficos en uso: OTS (Estado de México), OTQ (Querétaro) e INALI, cubriendo las cinco direcciones de conversión definidas en el benchmark publicado de FSTs-vs-ICL (Findings of EMNLP 2025).

El modelo resuelve un problema concreto de lingüística computacional: la falta de herramientas automáticas para armonizar las distintas convenciones ortográficas del otomí, lo que dificulta la consolidación de corpus, la traducción y el procesamiento del lenguaje natural en esta lengua. Se trata de un adaptador de 10.822.656 parámetros entrenables (r=16, alpha=32) sobre un Qwen3.5-0.8B congelado, con licencia Apache 2.0 y un tamaño de repositorio de 0,4 GB.

Su relevancia radica en que supera de forma sistemática tanto al maestro FST (transductores de estados finitos) como al mejor modelo ICL (in-context learning) evaluado, incluidos GPT-4o y Llama 3.1 70B, en las cinco direcciones de normalización. El modelo se entrenó y evalúa en modo completion de texto plano, no con la plantilla de chat del tokenizer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3.5-0.8B congelado |
| Parametros totales | 10.822.656 parámetros entrenables (adaptador); base Qwen3.5-0.8B congelado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-0.8B) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors) |
| Idiomas soportados | otq (otomí de Querétaro), ots (otomí del Estado de México) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA / alpha | r=16 / alpha=32 |
| Modelo base | unsloth/Qwen3.5-0.8B |
| Tamaño del repositorio | 0,4 GB |
| Librería | peft |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador emplea la técnica LoRA sobre un transformer decoder-only Qwen3.5-0.8B congelado, con rango 16 y alpha 32, lo que da lugar a 10.822.656 parámetros entrenables. El entrenamiento se realizó con pares sintéticos FST→FST generados con py-elotl 0.1.1 sobre el corpus `tsunkua` (elotl), excluyendo por completo el conjunto de test y support del paper de referencia. Los targets de entrenamiento son la salida del FST py-elotl (decisión B), de modo que el modelo imita y generaliza al maestro FST.

Se entrenaron tres seeds (seed0, seed1, seed2) y se publica el seed 2, seleccionado mediante un criterio pre-registrado: menor WER medio en modo completion sobre las cinco direcciones. La desviación estándar media de WER entre seeds es de 0,0 puntos porcentuales. El modelo se entrenó y evalúa como completion de texto plano, con plantillas zero-shot específicas por dirección, sin usar la plantilla de chat del tokenizer. Los adaptadores de los otros seeds no se publican, pero son reconstruibles con el pipeline del repositorio (checksums en `adapters.sha256`).

## Capacidades

- Normalización ortográfica entre los estándares OTS, OTQ e INALI del otomí en cinco direcciones: ots→inali, ots+otq→inali, ots→otq, inali→ots y otq→ots.
- Generación de texto en modo completion de texto plano con plantillas zero-shot específicas por dirección.
- Manejo de préstamos léxicos que conservan su ortografía original y de fenómenos lingüísticos que afectan a las transformaciones.
- Procesamiento de oraciones completas del otomí, no solo de palabras aisladas.
- Capacidad multilingüe limitada a las variantes otq y ots del otomí.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Armonización de corpus lingüísticos: convertir textos digitalizados en OTS u OTQ al estándar INALI para consolidar corpus de investigación con ortografía uniforme, aprovechando que el adaptador supera al FST y al mejor ICL en las cinco direcciones.
- Preservación y documentación lingüística: normalizar materiales de campo recogidos por hablantes y lingüistas con distintas convenciones ortográficas, facilitando su archivo y difusión.
- Preprocesamiento para traducción automática: unificar la ortografía de los textos de entrada antes de alimentar un sistema de traducción otomí-español, reduciendo la variabilidad ortográfica que degrada el rendimiento.
- Edición y publicación de materiales educativos: convertir textos escolares entre OTS, OTQ e INALI según la región o institución destinataria, con un modelo ligero que cabe en hardware modesto.
- Investigación en lingüística computacional: servir como línea base reproducible para comparar métodos neuronales frente a FSTs en lenguas de bajos recursos, con seeds y checksums publicados.
- Desarrollo de herramientas de escritura asistida: integrar el adaptador en editores o correctores que sugieran la forma normalizada de una oración otomí en el estándar elegido por el usuario.
- Despliegue en entornos con recursos limitados: al ser un adaptador LoRA de 0,4 GB sobre un modelo de 0,8B, puede ejecutarse en CPU o en GPUs de consumo para aplicaciones de normalización a pequeña escala.

## Benchmarks y rendimiento

Resultados en WER / CER (%) en modo completion, seed publicado, comparados con el maestro FST, el mejor ICL y el piso (modelo base sin entrenar en few-shot chat):

| Dirección | WER | CER | FST | Mejor ICL | Piso |
|---|---|---|---|---|---|
| ots→inali | 3,76 | 0,74 | 20,27 | 11,35 (gpt-4o) | 25,99 |
| ots+otq→inali | 3,21 | 0,59 | 10,78 | 6,15 (gpt-4o) | 12,25 |
| ots→otq | 4,77 | 1,3 | 20,97 | 11,79 (gpt-4o) | 24,55 |
| inali→ots | 4,77 | 1,19 | 6,08 | 14,3 (gpt-4o) | 28,76 |
| otq→ots | 4,87 | 1,2 | 6,08 | 14,39 (llama3.1-70b) | 27,4 |

El adaptador supera el piso, el FST y el mejor ICL en las cinco direcciones. Las referencias FST y de mejor ICL provienen de la Tabla 3 del paper publicado (Findings of EMNLP 2025, DOI 10.18653/v1/2025.findings-emnlp.867).

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un adaptador LoRA sobre un modelo base de 0,8B, la inferencia completa en bfloat16 requiere aproximadamente 1,6-2 GB de VRAM; en float32, en torno a 3-4 GB. El adaptador en sí ocupa 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el ejemplo oficial usa bfloat16 si la GPU lo soporta y float16 en caso contrario.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores, e incluso en CPU (el script de inferencia contempla ejecución en CPU con float32).
- Opciones de despliegue: transformers + peft (flujo oficial con `merge_and_unload()`), con posibilidad de exportar a otros formatos tras la fusión; no se documentan opciones específicas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (WER medio en las 5 direcciones) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Otomí normalizer LoRA (este modelo) | 10,8M entrenables sobre Qwen3.5-0.8B | no disponible | 3,21-4,87 | Apache 2.0 | Hugging Face (ElotlMX) |
| Maestro FST (py-elotl) | no aplica (transductor) | no aplica | 6,08-20,97 | no disponible | PyPI (elotl) |
| GPT-4o (mejor ICL en 4 de 5 direcciones) | no disponible | no disponible | 6,15-14,3 | propietaria | API |
| Llama 3.1 70B (mejor ICL en otq→ots) | 70B | no disponible | 14,39 (otq→ots) | licencia Llama | Hugging Face |

El adaptador obtiene el menor WER en las cinco direcciones frente al FST y a los modelos ICL evaluados, con un coste computacional muy inferior al de un modelo de 70B o de una API propietaria.

## Limitaciones y advertencias

- Ámbito restringido: solo cubre la normalización ortográfica entre OTS, OTQ e INALI; no es un modelo de propósito general ni un traductor.
- Idiomas limitados a otq y ots; no se documenta soporte para otras variantes del otomí ni para el español.
- Riesgo de alucinación: al ser un modelo generativo, puede producir formas ortográficas no presentes en el FST maestro, especialmente en oraciones fuera de la distribución del corpus `tsunkua`.
- Dependencia de la plantilla: debe usarse en modo completion de texto plano con las plantillas zero-shot exactas; envolver el prompt con `apply_chat_template()` degrada el comportamiento esperado.
- Sesgos: no se documentan análisis de sesgos; el corpus de entrenamiento procede de una única fuente (`tsunkua`) y de salidas sintéticas de un FST, lo que puede limitar la cobertura de variación dialectal.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-0.8B tiene su propia licencia que debe verificarse por separado.
- Solo se publica el seed 2; los demás seeds deben reconstruirse con el pipeline del repositorio.
- No se documentan resultados de benchmarks generales (MMLU, HumanEval, GSM8K) ni capacidades de razonamiento, código o matemáticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ElotlMX/otomi-normalizer-lora-qwen3.5-0.8b
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Paper de referencia (Findings of EMNLP 2025): DOI 10.18653/v1/2025.findings-emnlp.867
- Corpus y normalizadores elotl (PyPI): https://pypi.org/project/elotl/
- Evaluación fstvsicl (GitHub): https://github.com/MCL-Lab-mx/fstvsicl
- Scripts de inferencia: `inference.py` y `otomi_protocol.py` descargables desde el repositorio del modelo en Hugging Face
