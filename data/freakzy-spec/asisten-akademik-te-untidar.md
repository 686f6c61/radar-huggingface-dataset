# freakzy-spec/Asisten-Akademik-TE-UNTIDAR

## Resumen

Asisten-Akademik-TE-UNTIDAR es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario freakzy-spec en Hugging Face. Se trata de un modelo de generacion de texto de 1.543.714.304 parametros (aproximadamente 1,5 mil millones) construido sobre la arquitectura Qwen2, un transformer decoder-only. El nombre sugiere un proposito de asistencia academica vinculado a la Universidad Tidar (UNTIDAR), aunque la model card no documenta el dataset de entrenamiento ni el objetivo concreto del ajuste.

El modelo parte de la version cuantizada en 4 bits de Qwen2.5-1.5B-Instruct distribuida por Unsloth, y fue entrenado con la libreria Unsloth junto con TRL de Hugging Face, lo que acelera el proceso de ajuste fino. Se distribuye en formato safetensors bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia practica es limitada como modelo generalista: es un ajuste fino de un modelo pequeno, con una model card minima que no aporta informacion sobre datos de entrenamiento, evaluacion ni capacidades especificas. Resulta util como ejemplo de pipeline de fine-tuning con Unsloth o como base para experimentacion con modelos de 1,5B en hardware de consumo, pero no como modelo de produccion sin una evaluacion previa por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens |
| Tipos de cuantizacion | no disponible en el repositorio; el modelo base se entreno desde una version bnb-4bit |
| Idiomas soportados | en (segun la model card); el modelo base Qwen2.5 es multilingue |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen2, un transformer decoder-only con atencion causal estandar, normalizacion RMSNorm y activacion SwiGLU, tal como se implementa en la familia Qwen2.5. El modelo base Qwen2.5-1.5B-Instruct fue entrenado por Alibaba con un corpus multilingue de gran escala y posteriormente alineado mediante tecnicas de ajuste supervisado y preferencias (DPO/RLHF), segun la documentacion publica del modelo original.

El ajuste fino de este repositorio se realizo con Unsloth y TRL, partiendo de la version cuantizada en 4 bits del modelo base. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, el numero de epocas ni si se aplicaron tecnicas de alineacion adicionales. No se documentan innovaciones tecnicas propias; el valor del repositorio reside en el proceso de fine-tuning, no en cambios arquitectonicos.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones en ingles, segun el modelo base.
- Generacion de codigo y resolucion de problemas matematicos sencillos, limitada por el tamano del modelo (1,5B).
- Soporte de tool calling y function calling: disponible en el modelo base Qwen2.5; no confirmado para este ajuste fino.
- Capacidades de agente y razonamiento multi-paso: limitadas por el tamano y no verificadas en este ajuste.
- Capacidades multilingues: el modelo base soporta varios idiomas, pero la model card solo declara ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado de asistentes academicos: el modelo puede emplearse como base para un chatbot de apoyo a estudiantes en tareas de consulta y explicacion, aunque requiere validacion previa del ajuste fino.
- Experimentacion con fine-tuning: sirve como ejemplo reproducible de un pipeline Unsloth + TRL sobre un modelo de 1,5B, util para desarrolladores que quieran replicar el proceso.
- Despliegue en hardware de consumo: con 1,5B parametros puede ejecutarse en GPUs consumer (por ejemplo, RTX 3060 o superiores) en cuantizacion de 4 bits, lo que lo hace adecuado para demos locales.
- Generacion de texto en ingles para tareas auxiliares: redaccion de resumenes o respuestas breves en entornos con recursos limitados.
- Base para ajustes especificos de dominio: al ser un modelo pequeno y con licencia Apache 2.0, puede reentrenarse para nichos concretos (por ejemplo, FAQ de una institucion) sin coste de licencia.
- Evaluacion comparativa de ajustes finos: util como referencia en experimentos que midan el efecto del fine-tuning sobre un modelo base conocido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en cuantizacion de 4 bits (FP16 requeriria unos 3,1 GB solo para pesos, mas overhead de activaciones y cache KV).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para despliegues mayores.
- Cabe en GPU consumer: si, en modelos como RTX 3060 (12 GB), RTX 4060 Ti o superiores, especialmente en cuantizacion de 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp (previa conversion a GGUF), Ollama (previa conversion).
- Latencia y throughput estimados: no disponibles; dependen del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Asisten-Akademik-TE-UNTIDAR | ~1,5B | no disponible (base: 32.768) | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Llama 3.2 1B Instruct | ~1,2B | 128.000 tokens | Llama 3.2 Community License | Hugging Face |
| SmolLM2-1.7B-Instruct | ~1,7B | 8.192 tokens | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo para este ajuste fino concreto.

## Limitaciones y advertencias

- Model card minima: no se documentan datos de entrenamiento, evaluacion ni hiperparametros, lo que impide verificar la calidad del ajuste.
- Riesgo de alucinacion: inherente a modelos de 1,5B, especialmente en tareas de razonamiento complejo o conocimiento factual.
- Sesgos: no documentados; el modelo hereda los sesgos del corpus de entrenamiento de Qwen2.5.
- Limitaciones de contexto e idioma: la model card solo declara ingles; el contexto efectivo del ajuste no esta verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento de la licencia del modelo base y de los datos usados en el fine-tuning.
- Caveat para produccion: no se recomienda su uso en produccion sin una evaluacion previa propia, dado que no hay benchmarks ni documentacion del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/freakzy-spec/Asisten-Akademik-TE-UNTIDAR
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Libreria TRL: https://github.com/huggingface/trl
