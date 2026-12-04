# cosmicishan/Llama-3.1-8B-Chasing-Progress-accu_t4

## Resumen

Llama-3.1-8B-Chasing-Progress-accu_t4 es un ajuste fino (fine-tune) del modelo Llama 3.1 8B de Meta, publicado por el usuario cosmicishan en Hugging Face. El modelo está especializado en tareas de planificación formal, concretamente en la generación de PDDL (Planning Domain Definition Language), según indican sus etiquetas. Se trata de la cuarta iteración de una serie de ajustes encadenados (t3 como modelo base), lo que sugiere un proceso de entrenamiento incremental o continuado sobre la misma familia.

El modelo hereda la arquitectura transformer decoder-only de Llama 3.1 8B, con aproximadamente 8.000 millones de parámetros y una ventana de contexto de 128.000 tokens (característica de la familia Llama 3.1). El repositorio ocupa 16,1 GB en formato safetensors, coherente con pesos en precisión de 16 bits. La licencia es la Llama 3.1 Community License, que impone restricciones específicas para uso comercial a gran escala.

Su relevancia es acotada: se trata de un experimento de investigación con muy poca tracción (2 descargas, 0 likes) y acceso restringido. Resulta interesante únicamente para quienes trabajan en generación automática de planes PDDL o en ajustes finos sobre Llama 3.1 orientados a razonamiento estructurado. La información pública disponible es escasa y no se han publicado benchmarks ni detalles del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | ~8.000 millones (8B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredado de Llama 3.1; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura de Llama 3.1 8B: un transformer decoder-only denso con atención por grupos (GQA), activación SwiGLU y normalización RMSNorm. No se dispone de información pública sobre el proceso de ajuste fino: ni el número de tokens de entrenamiento, ni la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o SFT supervisado. Las etiquetas del repositorio (pddl, planning) y la referencia al paper arXiv:2412.10675 apuntan a un entrenamiento orientado a la generación de dominios y problemas de planificación formal.

La cadena de modelos base (t3 → t4) sugiere un entrenamiento iterativo por etapas, probablemente con currículo incremental o acumulación de datos. No obstante, el autor no documenta innovaciones técnicas destacables (decodificación especulativa, atención lineal, etc.) ni detalles sobre el dataset utilizado. Cualquier afirmación adicional sobre el entrenamiento sería especulativa.

## Capacidades

- Generación de texto conversacional en el estilo de Llama 3.1.
- Generación de PDDL: dominios y problemas de planificación formal, según las etiquetas del repositorio.
- Razonamiento estructurado y planificación multi-paso (presunto, derivado del ajuste en tareas de planning).
- Soporte de tool calling y function calling: heredado de Llama 3.1, aunque no confirmado tras el ajuste fino.
- Capacidades multilingües: presumiblemente heredadas de Llama 3.1 (8 idiomas oficiales), pero no verificadas en este ajuste.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Generación automática de dominios PDDL: el modelo puede producir definiciones de predicados y acciones a partir de una descripción en lenguaje natural de un dominio de planificación, lo que acelera la formalización de problemas.
- Generación de problemas PDDL: dado un dominio, el modelo puede sintetizar instancias concretas (objetos, estado inicial y goal) para bancos de pruebas o benchmarks de planificadores.
- Asistencia en investigación sobre planificación automática: útil para generar borradores de modelos formales que luego se validan con un planificador (Fast Downward, VAL, etc.).
- Prototipado de pipelines neuro-simbólicos: el modelo actúa como traductor de lenguaje natural a PDDL dentro de un sistema que combina un LLM con un planificador clásico.
- Docencia de planificación automática: generación de ejemplos de dominios y problemas para materiales didácticos, con revisión humana posterior.
- Experimentación en ajuste fino encadenado: como punto de partida para estudiar técnicas de entrenamiento iterativo sobre Llama 3.1 en tareas de razonamiento formal.
- Evaluación comparativa de LLMs en tareas de formalización: útil como baseline especializado frente a modelos generalistas en la conversión de texto a PDDL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: ~16 GB de pesos, más overhead de activaciones y KV cache; en la práctica, 18-24 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: ~8-9 GB; en 4 bits: ~5-6 GB (requiere cuantización propia, no publicada en el repo).
- GPU recomendadas: A100 40/80 GB, H100 para despliegue en producción con contexto largo; RTX 4090 (24 GB) para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en bf16; en RTX 4070 Ti o inferiores requiere cuantización a 8 o 4 bits.
- Opciones de despliegue: transformers (librería declarada), vLLM, TGI (tag text-generation-inference), llama.cpp/Ollama previa conversión a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Chasing-Progress-accu_t4 | 8B | 128k (heredado) | PDDL / planning | Llama 3.1 | Gated, 2 descargas |
| Llama 3.1 8B Instruct (Meta) | 8B | 128k | Generalista | Llama 3.1 | Abierto |
| Qwen2.5 7B Instruct | 7B | 128k | Generalista, código | Apache 2.0 | Abierto |
| Mistral 7B Instruct | 7B | 32k | Generalista | Apache 2.0 | Abierto |

No se dispone de datos de rendimiento comparativo para el modelo objeto de la ficha; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Tracción mínima: 2 descargas y 0 likes indican ausencia de validación por parte de la comunidad; no hay evidencia de calidad en producción.
- Sin benchmarks publicados: no es posible verificar su rendimiento frente a Llama 3.1 base ni frente a otros modelos especializados en PDDL.
- Riesgo de alucinación: como todo LLM, puede generar PDDL sintácticamente plausible pero semánticamente incorrecto; se recomienda validación con herramientas como VAL o un planificador.
- Sesgos: heredados de los datos de preentrenamiento de Llama 3.1; no documentados ni mitigados en este ajuste.
- Idiomas: no se especifican; el ajuste podría haber degradado capacidades multilingües del modelo base.
- Licencia Llama 3.1: restricciones para uso comercial a gran escala (más de 700 millones de usuarios mensuales) y obligación de incluir el aviso de licencia y la política de uso aceptable.
- Documentación insuficiente: no hay model card detallada, ni información sobre el dataset, ni instrucciones de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cosmicishan/Llama-3.1-8B-Chasing-Progress-accu_t4
- Modelo base inmediato (t3): https://huggingface.co/cosmicishan/Llama-3.1-8B-Chasing-Progress-accu_t3
- Paper referenciado (arXiv:2412.10675): https://arxiv.org/abs/2412.10675
- Llama 3.1 8B (Meta): https://huggingface.co/meta-llama/Llama-3.1-8B
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
