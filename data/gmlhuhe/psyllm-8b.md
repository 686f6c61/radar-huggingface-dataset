# GMLHUHE/PsyLLM-8B

## Resumen

PsyLLM-8B es un ajuste fino completo de Qwen/Qwen3-8B desarrollado por el grupo GMLHUHE (Universidad de Shenzhen) y especializado en dialogo de consejeria psicologica y salud mental. El modelo integra razonamiento diagnostico (siguiendo marcos como DSM e ICD) y razonamiento terapeutico (CBT, ACT y terapia psicodinamica) en trazas de razonamiento explicitas, lo que permite respuestas mas interpretables y clinicamente informadas que las de un modelo generalista.

Con 8.190.735.360 parametros en pesos safetensors y un repositorio de 16,4 GB, PsyLLM-8B hereda la arquitectura transformer densa de Qwen3-8B y su modo de pensamiento (etiquetas think). Se entrena sobre el dataset OpenR1-Psy, compuesto por dialogos multi-turno de consejeria con trazas de razonamiento, mediante el framework LLaMA-Factory.

Su relevancia actual radica en que propone un enfoque de "razonamiento antes de responder" aplicado a un dominio sensible donde la opacidad del modelo es un problema de seguridad. La licencia es CC BY-NC 4.0 (solo no comercial) y el propio autor advierte de que el modelo es exclusivamente para investigacion y educacion, no para uso clinico real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (derivada de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponibles (el ejemplo de la model card esta en ingles) |
| Licencia | Other: CC BY-NC 4.0 para los pesos ajustados; Apache 2.0 para Qwen3 base |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

PsyLLM-8B es un ajuste fino completo (full fine-tuning) de Qwen3-8B, un transformer denso de 8.190.735.360 parametros. El ajuste se realizo con LLaMA-Factory y el repositorio se marca como `generated_from_trainer`. El modelo conserva el mecanismo de razonamiento de Qwen3: el chat template admite `enable_thinking=True` y la generacion produce una traza de razonamiento delimitada por etiquetas think antes de la respuesta final, que el codigo de ejemplo separa mediante el token 151668.

El entrenamiento se basa en el dataset OpenR1-Psy (arXiv:2505.15715), que contiene dialogos multi-turno de consejeria psicologica con trazas de razonamiento explicitas. Segun la model card, el modelo integra razonamiento diagnostico conforme a DSM/ICD y razonamiento terapeutico con enfoques CBT, ACT y psicodinamico. No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO. La publicacion asociada es "Beyond empathy: Integrating diagnostic and therapeutic reasoning with large language models for mental health counseling", publicada en IEEE Transactions on Affective Computing (2026).

## Capacidades

- Generacion de texto conversacional en el dominio de salud mental y consejeria psicologica.
- Razonamiento explicito en modo pensamiento (etiquetas think) con trazas de razonamiento diagnostico y terapeutico.
- Dialogo multi-turno, tal como se emplea en el ejemplo de la model card con `apply_chat_template`.
- Integracion de marcos diagnosticos DSM/ICD y enfoques terapeuticos CBT, ACT y psicodinamico en la generacion.
- Compatible con la API de `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`) y con endpoints compatibles (`endpoints_compatible`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling, agentes y vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en razonamiento clinico asistido por IA: el modelo expone trazas de razonamiento diagnostico y terapeutico que permiten analizar como llega a una recomendacion, lo que resulta util para estudiar la interpretabilidad en dominios sensibles.
- Generacion sintetica de dialogos de consejeria con fines academicos: a partir de casos simulados se pueden producir conversaciones multi-turno anotadas con razonamiento, utiles para ampliar datasets de investigacion.
- Evaluacion de frameworks terapeuticos: comparar respuestas orientadas a CBT, ACT o psicodinamica sobre el mismo caso para estudiar diferencias de enfoque entre modelos o configuraciones.
- Formacion de profesionales (solo simulacion): usar el modelo como interlocutor en escenarios de practica supervisada, siempre con fines educativos y sin uso clinico real.
- Investigacion sobre alineacion y seguridad en dominios de salud mental: estudiar sesgos, alucinaciones y limites del modelo en contextos emocionalmente sensibles antes de plantear despliegues.
- Benchmarking de modelos especializados: servir de referencia para comparar con modelos generalistas de 8B en tareas de consejeria psicologica y razonamiento asociado.
- Analisis de la cadena de razonamiento en la evaluacion de la empatia y la coherencia terapeutica, separando la traza think de la respuesta final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 16-18 GB para pesos mas activaciones y cache KV; el repositorio ocupa 16,4 GB en safetensors.
- En cuantizacion de 8 bits: aproximadamente 9-10 GB de VRAM; en 4 bits, aproximadamente 5-6 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para inferencia en BF16 con contextos largos y generacion de hasta 32768 tokens nuevos como en el ejemplo.
- GPU de consumo: cabria en RTX 4090 (24 GB) en BF16 con contextos moderados, y en GPUs de 8-12 GB solo con cuantizacion 4/8 bits.
- Opciones de despliegue: `transformers` con `device_map="auto"` (metodo documentado en la model card); vLLM, llama.cpp, Ollama o TGI no estan documentados en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PsyLLM-8B | 8.190.735.360 | No disponible (heredado de Qwen3-8B) | Consejeria psicologica con razonamiento diagnostico y terapeutico | CC BY-NC 4.0 (pesos); Apache 2.0 (base) | Hugging Face |
| Qwen3-8B | 8B | No disponible en la informacion proporcionada | Modelo generalista base | Apache 2.0 | Hugging Face |
| Otros modelos especializados en salud mental | No disponible | No disponible | No disponible | No disponible | No disponible |

Comparado con su base Qwen3-8B, PsyLLM-8B mantiene el mismo tamano (8,19B) y formato safetensors, pero restringe el uso a fines no comerciales y de investigacion, mientras que Qwen3-8B conserva la licencia Apache 2.0. No se dispone de datos de benchmarks ni de otros modelos especializados comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Uso restringido: la licencia CC BY-NC 4.0 prohibe el uso comercial de los pesos ajustados. Cualquier despliegue en producto o servicio comercial queda excluido.
- Advertencia explicita del autor: el modelo es solo para investigacion y educacion y no debe usarse en entornos clinicos o de consejeria psicologica reales.
- Riesgo de alucinacion: al ser un modelo generativo de 8B, puede inventar diagnosticos, referencias clinicas o recomendaciones sin base; la traza de razonamiento no garantiza correccion.
- Sesgos: no se documentan evaluaciones de sesgos en la informacion proporcionada; el dataset de entrenamiento puede introducir sesgos culturales o de enfoque terapeutico.
- Idiomas: no se especifican los idiomas soportados; el ejemplo de la model card esta en ingles, por lo que el rendimiento en castellano no esta verificado.
- Contexto: la longitud de contexto no se documenta explicitamente para el ajuste, aunque hereda la de Qwen3-8B; el ejemplo genera hasta 32768 tokens nuevos, lo que exige VRAM considerable.
- Datos de entrenamiento: no se publican cifras de tokens, composicion del dataset ni uso de RLHF/DPO en la informacion disponible, lo que dificulta evaluar la cobertura y calidad del ajuste.
- Produccion: sin benchmarks publicados ni evaluaciones de seguridad clinica, no es recomendable su uso en pipelines de produccion sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/GMLHUHE/PsyLLM-8B
- Dataset OpenR1-Psy: https://huggingface.co/datasets/GMLHUHE/OpenR1-Psy
- Paper arXiv: https://arxiv.org/pdf/2505.15715v2
- Repositorio GitHub: https://github.com/Emo-gml/PsyLLM
- LLaMA-Factory: https://github.com/hiyouga/LLaMA-Factory
- Modelo base Qwen3: https://huggingface.co/Qwen
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
