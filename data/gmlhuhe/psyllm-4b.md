# GMLHUHE/PsyLLM-4B

## Resumen

PsyLLM-4B es un ajuste fino del modelo Qwen3-4B desarrollado por el equipo GMLHUHE, disenado especificamente para dialogo de consejeria psicologica y salud mental. El modelo integra razonamiento diagnostico, alineado con marcos como DSM e ICD, y razonamiento terapeutico basado en enfoques como CBT, ACT y terapia psicodinamica, produciendo trazas de razonamiento explicitas que hacen la respuesta interpretable.

El modelo se ha entrenado sobre el dataset OpenR1-Psy (arXiv:2505.15715), que contiene dialogos de consejeria multi-turno con trazas de razonamiento clinicas. Cuenta con 4.022.468.096 parametros y una ventana de contexto de 32.768 tokens, heredada de Qwen3-4B. Su relevancia radica en la creciente demanda de sistemas de apoyo a la salud mental asistidos por IA que sean auditables y clinicamente fundamentados, aunque su licencia CC BY-NC 4.0 restringe el uso a fines no comerciales.

Al estar basado en Qwen3-4B, mantiene el modo de pensamiento (thinking mode) activable mediante plantilla de chat, lo que permite separar la cadena de razonamiento de la respuesta final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun ejemplo de generacion de la model card) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible |
| Licencia | other (CC BY-NC 4.0 para los pesos ajustados; base Qwen3 bajo Apache 2.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

PsyLLM-4B es un ajuste fino completo (full fine-tuning) de Qwen3-4B, un transformer decoder-only de 4.022.468.096 parametros. El entrenamiento se ha realizado con el framework LLaMA-Factory sobre el dataset OpenR1-Psy, compuesto por dialogos de consejeria psicologica multi-turno con trazas de razonamiento que cubren razonamiento diagnostico (DSM/ICD) y razonamiento terapeutico (CBT, ACT, terapia psicodinamica).

El modelo conserva el mecanismo de thinking mode de Qwen3, con etiquetas think que separan la cadena de razonamiento interna de la respuesta. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO adicionales al ajuste supervisado.

## Capacidades

- Generacion de texto conversacional orientada a dialogo de consejeria psicologica multi-turno.
- Razonamiento diagnostico estructurado siguiendo marcos DSM/ICD.
- Razonamiento terapeutico con enfoques CBT, ACT y psicodinamico.
- Modo de pensamiento (thinking mode) activable mediante la plantilla de chat, con trazas de razonamiento interpretables.
- Capacidades multilinguisticas: no disponibles en la informacion proporcionada (heredadas de Qwen3, pero no confirmadas).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible; el modelo es text-only.

## Casos de uso

- Investigacion en IA para salud mental: el modelo permite estudiar como un LLM integra razonamiento diagnostico y terapeutico en dialogos multi-turno, con trazas de razonamiento auditables para analisis academico.
- Generacion de respuestas de apoyo emocional en entornos simulados: adecuado para prototipos de investigacion donde se evalua la calidad de respuestas empaticas con contexto de hasta 32.768 tokens.
- Formacion y evaluacion de terapeutas en entornos educativos: el modelo puede generar escenarios de dialogo con reasoning explicito que los estudiantes analizan como material de estudio.
- Analisis de conversaciones de consejeria con contexto largo: su ventana de 32.768 tokens permite procesar sesiones extensas manteniendo coherencia entre turnos.
- Benchmarking de modelos clinicos: sirve como referencia para comparar modelos especializados en salud mental con modelos de proposito general de tamano similar.
- Investigacion sobre interpretabilidad: las trazas de razonamiento separadas de la respuesta final facilitan estudiar que razonamientos llevan a que respuestas clinicas.
- Prototipos de investigacion en telepsicologia (no produccion): el modelo puede integrarse en demos academicas siempre que se respete la restriccion de uso no comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16): aproximadamente 8-9 GB solo para los pesos, mas overhead de activaciones y KV cache.
- Cuantizacion en 8 bits: alrededor de 4-5 GB de VRAM.
- Cuantizacion en 4 bits (si se generan GGUF o AWQ, no disponibles en el repositorio): alrededor de 2,5-3 GB.
- GPU recomendadas: A100 40GB, H100, L40S para despliegue en produccion de investigacion; RTX 4090 (24GB) y RTX 3090 (24GB) para inferencia en precision completa con holgura.
- Cabe en GPUs de consumo: si, en RTX 4090, RTX 3090 y, con cuantizacion, en GPUs de 8-12 GB (RTX 3080, RTX 4070, etc.).
- Opciones de despliegue: transformers (metodo documentado en la model card), text-generation-inference (tag endpoints_compatible), LLaMA-Factory para reentrenamiento. vLLM, llama.cpp y Ollama no estan confirmados en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| PsyLLM-4B | 4.022.468.096 | 32.768 tokens | CC BY-NC 4.0 | Especializado en consejeria psicologica con razonamiento diagnostico y terapeutico |
| Qwen3-4B (base) | ~4B | 32.768 tokens | Apache 2.0 | Modelo general sin especializacion clinica; permite uso comercial |
| PsyLLM-8B (mismo equipo) | ~8B | no disponible | CC BY-NC 4.0 | Variante de mayor tamano del mismo proyecto |
| Modelos generales de 7-8B (p. ej., Llama 3.1 8B) | ~8B | 128K tokens | licencia propia | No especializados en salud mental; requieren prompting o fine-tuning adicional |

La comparativa con otros modelos especializados en salud mental (p. ej., variantes de counsel-chat o modelos clinicos publicados) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte explicitamente que PsyLLM esta destinado unicamente a investigacion y fines educativos y no debe usarse en entornos clinicos o de consejeria psicologica reales.
- Licencia CC BY-NC 4.0: prohibido el uso comercial de los pesos ajustados. Cualquier producto o servicio comercial queda excluido.
- Riesgo de alucinacion: como todo LLM, puede generar diagnosticos o recomendaciones clinicamente incorrectas; las trazas de razonamiento no garantizan correccion clinica.
- Sesgos: no se documentan analisis de sesgos en la informacion disponible; el modelo hereda los sesgos de Qwen3-4B y del dataset OpenR1-Psy.
- Idiomas soportados no confirmados: los ejemplos de la model card estan en ingles; el rendimiento en castellano no esta verificado.
- No hay benchmarks publicados que respalden el rendimiento clinico o conversacional frente a alternativas.
- El ejemplo de la model card usa max_new_tokens=32768, lo que implica contextos muy largos y requisitos de memoria considerables en produccion.
- La temperatura, el muestreo y otras recomendaciones de inferencia no estan documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GMLHUHE/PsyLLM-4B
- Dataset OpenR1-Psy: https://huggingface.co/datasets/GMLHUHE/OpenR1-Psy
- Paper (arXiv): https://arxiv.org/pdf/2505.15715v2
- Repositorio GitHub del proyecto: https://github.com/Emo-gml/PsyLLM
- Framework de entrenamiento LLaMA-Factory: https://github.com/hiyouga/LLaMA-Factory
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
- Licencia Apache 2.0 (modelo base): https://www.apache.org/licenses/LICENSE-2.0
