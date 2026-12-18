# jekunz/Gemma3-4B-is-Base-CPT-IR-SFT

## Resumen

Gemma3-4B-is-Base-CPT-IR-SFT es un ajuste del modelo Gemma 3 de 4B parámetros de Google, desarrollado por el usuario jekunz, orientado a mejorar las capacidades en islandés. El modelo parte de la versión base preentrenada (gemma-3-4b-pt) y aplica un proceso de preentrenamiento continuado (CPT) sobre 3 millones de contextos de texto en islandés extraídos de FineWeb2, seguido de la suma de los "residuos de instrucción" (la diferencia de pesos entre la versión instruct y la base de Gemma 3) y un ajuste fino supervisado (SFT) sobre Smol-SmolTalk traducido automáticamente al islandés.

El objetivo del modelo es recuperar la capacidad de seguir instrucciones tras el preentrenamiento continuado en un idioma de bajos recursos como el islandés, un problema habitual cuando se adapta un modelo multilingüe a una lengua concreta y se degrada su comportamiento conversacional. Forma parte de una colección de experimentos del autor sobre "residuos de instrucción" como técnica de recuperación.

Es relevante porque explora una técnica poco común (suma directa de deltas de pesos entre checkpoints base e instruct) para preservar habilidades de instrucción sin necesidad de grandes volúmenes de datos anotados en el idioma objetivo, y porque el islandés cuenta con pocos modelos ajustados específicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 3), con torre de visión y decodificador de texto |
| Parametros totales | 4.299.923.312 (aprox. 4,3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Gemma 3 4B soporta hasta 128K tokens, pero no se especifica para este ajuste) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones derivadas como GGUF no publicadas por el autor) |
| Idiomas soportados | Islandés (is); el modelo base Gemma 3 es multilingüe, pero este ajuste está orientado al islandés |
| Licencia | Gemma (términos de licencia de Google Gemma) |
| Formato de pesos | safetensors (repo de 8,6 GB) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Gemma 3 de Google, un transformer multimodal (image-text-to-text) de 4,3B parámetros con torre de visión y decodificador de texto. El ajuste sigue tres fases: (1) preentrenamiento continuado de google/gemma-3-4b-pt sobre 3 millones de contextos de islandés de FineWeb2; (2) suma del residuo de instrucción, definido como θ(gemma-3-4b-it) − θ(gemma-3-4b-pt), con α = 1, es decir, se añade directamente la diferencia de pesos entre el modelo instruct y el base; (3) ajuste fino supervisado durante una época sobre el dataset liu-nlp/smol-smoltalk-icelandic (Smol-SmolTalk traducido automáticamente al islandés).

La innovación técnica destacable es el uso del "residuo de instrucción" como mecanismo para recuperar el seguimiento de instrucciones tras el CPT, comparado en el estudio del autor con otras alternativas (ajuste fino sobre datos de instrucción traducidos automáticamente y CPT del modelo instruct). No se especifican en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si hubo RLHF o DPO adicionales.

## Capacidades

- Generación de texto y conversación en islandés, con comportamiento de seguimiento de instrucciones recuperado mediante el residuo de instrucción y el SFT.
- Procesamiento image-text-to-text (heredado de la arquitectura Gemma 3 y del pipeline declarado), aunque el ajuste se centra en texto.
- Razonamiento y generación de código: capacidades heredadas del modelo base Gemma 3, no evaluadas específicamente en la información disponible.
- Soporte multilingüe limitado: el ajuste está orientado al islandés; el modelo base es multilingüe pero no se documenta el impacto del CPT sobre otros idiomas.
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información proporcionada.
- No se documenta modo de razonamiento extendido (thinking) ni capacidades de audio.

## Casos de uso

- Generación de texto en islandés para contenidos editoriales y divulgativos: el modelo ha sido preentrenado con 3 millones de contextos de islandés de FineWeb2, lo que le permite producir texto fluido en un idioma con pocos recursos.
- Asistentes conversacionales en islandés: la combinación de CPT, residuo de instrucción y SFT sobre Smol-SmolTalk traducido le permite mantener diálogos multi-turno siguiendo instrucciones en islandés.
- Traducción y adaptación de contenidos al islandés: útil como base para tareas de reescritura y adaptación lingüística en un idioma con cobertura limitada de modelos.
- Investigación sobre adaptación lingüística: sirve como referencia reproducible para estudiar técnicas de recuperación de instrucciones tras CPT (residuos de instrucción frente a SFT con datos traducidos).
- Prototipado de aplicaciones de bajo coste en islandés: con 4,3B parámetros puede desplegarse en hardware modesto para pruebas de concepto.
- Evaluación comparativa de métodos de CPT: al formar parte de una colección de modelos del mismo estudio, permite comparar configuraciones (Base+CPT+IR+SFT frente a otras) en tareas de islandés.
- Fine-tuning posterior específico de dominio: al estar basado en gemma-3-4b-pt con licencia Gemma, puede adaptarse a dominios concretos (legal, sanitario) en islandés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 8,6 GB de pesos más overhead de activaciones y KV cache (en torno a 10-12 GB para contextos moderados); en cuantización de 8 bits, aproximadamente 4,5-5 GB; en 4 bits, aproximadamente 2,5-3 GB (estimaciones basadas en el tamaño de 4,3B parámetros, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para despliegue en producción en precisión completa; RTX 4090 (24 GB) para inferencia en bf16 con margen amplio.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 en bf16; en GPUs de 8-12 GB (RTX 3060 12GB, RTX 4070) mediante cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag tgi), endpoints compatibles; vLLM, llama.cpp u Ollama serían posibles tras conversión a GGUF, aunque no se publican cuantizaciones en el repo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma3-4B-is-Base-CPT-IR-SFT | 4,3B | No disponible | Islandés (orientado) | Gemma | Hugging Face (jekunz) |
| google/gemma-3-4b-it | 4,3B | Hasta 128K (modelo base) | Multilingüe | Gemma | Hugging Face (Google) |
| google/gemma-3-4b-pt | 4,3B | Hasta 128K (modelo base) | Multilingüe | Gemma | Hugging Face (Google) |
| Otros ajustes de islandés del mismo estudio | 4,3B | No disponible | Islandés | Gemma | Colección "Instruction Residuals" de jekunz |

El modelo se diferencia de gemma-3-4b-it y gemma-3-4b-pt por su especialización en islandés mediante CPT y SFT; frente a otros modelos ajustados al islandés, la información disponible no permite comparar rendimiento numérico.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; hereda los sesgos del corpus FineWeb2 y de los datos de instrucción traducidos automáticamente.
- Riesgo de alucinación: no evaluado; los modelos de 4B parámetros tienden a alucinar en tareas de conocimiento factual, y el ajuste en un idioma de bajos recursos puede aumentar este riesgo.
- Limitaciones de contexto o idioma: el ajuste está orientado exclusivamente al islandés; no se documenta el impacto del CPT sobre el rendimiento en otros idiomas del modelo base. La longitud de contexto efectiva tras el ajuste no está especificada.
- Restricciones de licencia: licencia Gemma de Google, con términos de uso que deben revisarse para uso comercial (incluye políticas de uso prohibido y obligaciones de atribución).
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin evaluación externa publicada; el SFT se realizó sobre datos traducidos automáticamente, lo que puede introducir artefactos de traducción; no se publican cuantizaciones ni benchmarks, por lo que se recomienda validación propia antes de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/Gemma3-4B-is-Base-CPT-IR-SFT
- Colección "Instruction Residuals": https://huggingface.co/collections/jekunz/instruction-residuals-69eb2d44e03a017140b1cecf
- Modelo base preentrenado: https://huggingface.co/google/gemma-3-4b-pt
- Modelo base instruct: https://huggingface.co/google/gemma-3-4b-it
- Dataset FineWeb2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Smol-SmolTalk islandés: https://huggingface.co/datasets/liu-nlp/smol-smoltalk-icelandic
