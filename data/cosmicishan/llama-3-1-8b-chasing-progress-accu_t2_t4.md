# cosmicishan/Llama-3.1-8B-Chasing-Progress-accu_t2_t4

## Resumen

Llama-3.1-8B-Chasing-Progress-accu_t2_t4 es un ajuste fino (fine-tune) del modelo Llama 3.1 8B de Meta, publicado por el usuario cosmicishan en Hugging Face. El modelo está especializado en tareas de planificación (planning) y generación de PDDL (Planning Domain Definition Language), según indican sus etiquetas. Se trata de un derivado de un ajuste previo del mismo autor (Llama-3.1-8B-Chasing-Progress-accu_t2), lo que sugiere un pipeline de entrenamiento iterativo orientado a mejorar la precisión en tareas de planificación automática.

El modelo se distribuye bajo licencia Llama 3.1 y requiere aceptar condiciones de acceso (gated) en Hugging Face. El repositorio ocupa 16,1 GB en formato safetensors y es compatible con transformers y text-generation-inference. Con solo 2 descargas y 0 likes en el momento de la consulta, se trata de un modelo de nicho, probablemente parte de una investigación académica en curso.

La relevancia de este modelo radica en su enfoque específico: la generación de PDDL y la planificación automática son áreas donde los LLM generalistas suelen fallar por falta de estructura formal. Un ajuste fino sobre Llama 3.1 8B orientado a este dominio puede ofrecer ventajas en tareas de planificación clásica, aunque la información pública disponible es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8 mil millones (aproximado, basado en Llama 3.1 8B; el dato safetensors reportado de 266.240 parece incompleto o erroneo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 3.1: hasta 128.000 tokens, no confirmado para este fine-tune) |
| Tipos de cuantizacion | no disponible (compatible con cuantizaciones estandar de Llama 3.1: FP16, INT8, GGUF, AWQ, GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.1 (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Llama 3.1 8B, un transformer decoder-only con atención causal, normalización RMSNorm y activación SwiGLU. El fine-tune se ha realizado sobre el checkpoint cosmicishan/Llama-3.1-8B-Chasing-Progress-accu_t2, que a su vez deriva del Llama 3.1 8B base. El nombre "accu_t2_t4" sugiere una etapa adicional de ajuste con datos de precisión (accuracy) en dos fases (t2 y t4), aunque no se dispone de documentación sobre el dataset, el número de tokens o la metodología exacta.

No se ha publicado información sobre el proceso de entrenamiento: no se conocen los datos utilizados, si hubo RLHF, DPO o ajuste supervisado, ni las innovaciones técnicas empleadas. Las etiquetas del modelo indican especialización en PDDL y planning, lo que sugiere un dataset orientado a la generación de dominios y problemas de planificación, pero no hay detalles disponibles. El paper referenciado (arxiv:2412.10675) podría contener información relevante, pero no se ha proporcionado su contenido.

## Capacidades

- Generación de texto conversacional y estructurado.
- Generación de PDDL (Planning Domain Definition Language): dominios y problemas de planificación.
- Razonamiento multi-paso orientado a tareas de planificación.
- Soporte de tool calling / function calling (heredado de Llama 3.1, no confirmado para este fine-tune).
- Capacidades multilingües (heredadas de Llama 3.1, no confirmadas).
- Modo conversacional (etiqueta "conversational").
- No se dispone de información sobre visión, audio u otras modalidades.

## Casos de uso

- Generación automática de dominios PDDL: el modelo puede producir dominios de planificación formales a partir de descripciones en lenguaje natural, útil en investigación en planificación automática y verificación de modelos.
- Resolución de problemas de planificación: dado un dominio y un estado inicial, el modelo puede generar planes o problemas PDDL estructurados, adecuado para pipelines de benchmarking en planificación clásica.
- Asistencia en investigación en IA: investigadores en planificación pueden usar el modelo para generar datos sintéticos o explorar variantes de dominios PDDL de forma rápida.
- Educación en planificación automática: el modelo puede servir como herramienta didáctica para generar ejemplos de dominios y problemas PDDL en cursos de IA.
- Integración en pipelines de validación: el modelo puede generar PDDL que luego se valida con planificadores clásicos (Fast Downward, etc.), sirviendo como generador de candidatos en un bucle de verificación.
- Prototipado de agentes de planificación: en entornos donde se requiere traducción de lenguaje natural a PDDL, el modelo puede actuar como componente de traducción dentro de un agente más amplio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 16 GB (8B parámetros × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en INT8: aproximadamente 8-9 GB.
- VRAM estimada en INT4 (GGUF/AWQ): aproximadamente 5-6 GB.
- GPU recomendadas: A100 40GB/80GB, H100 para despliegue en producción; RTX 4090 (24 GB) para FP16; RTX 3090/4080 para cuantización INT8.
- Cabe en GPU consumer: sí, en RTX 4090 (FP16), RTX 3090 (INT8), y GPUs con 8 GB o más en cuantización INT4.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp (previa conversión a GGUF), Ollama (previa conversión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Chasing-Progress-accu_t2_t4 | 8B | no disponible (heredado 128k) | PDDL / planning | Llama 3.1 (gated) | Hugging Face (gated) |
| Llama 3.1 8B (Meta) | 8B | 128k | Generalista | Llama 3.1 | Hugging Face |
| Mistral 7B | 7B | 32k | Generalista | Apache 2.0 | Hugging Face |
| Qwen2.5 7B | 7B | 128k | Generalista | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de tamaño similar, ya que no se dispone de información sobre otros fine-tunes especializados en PDDL con los que comparar directamente. El modelo de cosmicishan se diferencia por su especialización en planning, pero carece de benchmarks públicos que permitan evaluar su rendimiento relativo.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que limita su uso inmediato.
- Información muy limitada: no hay model card detallada, benchmarks ni documentación sobre el entrenamiento.
- Riesgo de alucinación: como todo LLM, puede generar PDDL sintácticamente inválido o semánticamente incorrecto; se recomienda validación con planificadores formales.
- Sesgos: heredados de Llama 3.1, no evaluados para este fine-tune.
- Limitaciones de idioma: no se especifican los idiomas soportados; el entrenamiento en PDDL probablemente se centró en inglés.
- Licencia Llama 3.1: restricciones para uso comercial (requiere cumplir la licencia de Meta, incluida la política de uso aceptable).
- Sin garantías de producción: al ser un modelo de nicho con 2 descargas, no hay evidencia de robustez en entornos reales.
- El dato de parámetros totales en safetensors (266.240) es inconsistente con un modelo de 8B; probablemente se refiere a otro campo o está corrupto.

## Enlaces

- Hugging Face: https://huggingface.co/cosmicishan/Llama-3.1-8B-Chasing-Progress-accu_t2_t4
- Modelo base: https://huggingface.co/cosmicishan/Llama-3.1-8B-Chasing-Progress-accu_t2
- Paper referenciado: https://arxiv.org/abs/2412.10675
- Llama 3.1 (Meta): https://huggingface.co/meta-llama/Llama-3.1-8B
