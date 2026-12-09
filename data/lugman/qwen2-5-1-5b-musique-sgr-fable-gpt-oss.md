# lugman/Qwen2.5-1.5B-MuSiQue-SGR-Fable-GPT-OSS

## Resumen

Qwen2.5-1.5B-MuSiQue-SGR-Fable-GPT-OSS es un ajuste fino (fine-tune) del modelo Qwen2.5-1.5B-Instruct, desarrollado por el usuario lugman y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de generacion de texto de tipo causal LM, basado en la arquitectura Qwen2 (transformer decoder-only) con 1.543.714.304 parametros totales, entrenado mediante la libreria Unsloth y TRL de Hugging Face, que el autor declara como "2x mas rapido" que el entrenamiento convencional.

El modelo hereda la ventana de contexto de Qwen2.5-1.5B-Instruct (32.768 tokens en la version base de la familia Qwen2.5, aunque la model card no lo explicita) y esta orientado a conversacion en ingles. El nombre incluye referencias a "MuSiQue" (un dataset de razonamiento multi-hop), "SGR" y "Fable", lo que sugiere un ajuste orientado a tareas de razonamiento o generacion narrativa, aunque la model card no documenta el dataset ni el procedimiento de entrenamiento.

La relevancia de este modelo es limitada: se trata de un fine-tune comunitario con cero descargas y cero likes en el momento de la consulta, sin documentacion tecnica sobre datos de entrenamiento, hiperparametros o evaluacion. Resulta util como ejemplo de pipeline de ajuste con Unsloth sobre un modelo pequeno (1.5B) que cabe en GPU de consumo, pero no debe considerarse un modelo con garantias de calidad para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only, causal LM) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Qwen2.5-1.5B-Instruct: 32.768 tokens segun la familia base) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors; no se publican GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, con 1.543.714.304 parametros. La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct, que emplea atencion por cabezas agrupadas (GQA), RoPE y normalizacion RMSNorm, ademas de embeddings atados. No se documenta ninguna modificacion estructural respecto al modelo base.

El entrenamiento consistio en un ajuste fino supervisado (SFT) sobre unsloth/Qwen2.5-1.5B-Instruct, realizado con Unsloth y la libreria TRL. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, la existencia de RLHF/DPO, ni hiperparametros como learning rate, batch size o numero de epochs. El nombre del modelo sugiere el uso del dataset MuSiQue (razonamiento multi-hop) y posiblemente datos de tipo "Fable" y "GPT-OSS", pero no hay confirmacion en la documentacion. No se declara ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento basico y respuesta a preguntas, potencialmente reforzado por el ajuste con datos tipo MuSiQue (multi-hop), aunque no verificado.
- Generacion de codigo y matematicas a nivel de modelo pequeno (1.5B), inferior a modelos de mayor tamano.
- Soporte de tool calling / function calling heredado del formato de chat de Qwen2.5-Instruct (no verificado tras el fine-tune).
- Capacidades multilingues limitadas: la model card solo declara ingles.
- No se declaran capacidades de vision, audio ni modo thinking explicito.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en ingles: el modelo cabe en GPU de consumo y permite iterar sobre prompts y formatos de chat sin infraestructura dedicada.
- Experimentacion academica con ajuste fino: sirve como punto de partida para reproducir pipelines de Unsloth + TRL sobre modelos de 1.5B y comparar con el modelo base.
- Generacion de texto narrativo o creativo en ingles: el nombre "Fable" sugiere un ajuste orientado a relatos, util para demos de escritura asistida.
- Razonamiento multi-hop en dominios acotados: si el ajuste con MuSiQue es efectivo, podria emplearse en tareas de QA que requieran encadenar varias evidencias, siempre con validacion humana.
- Clasificacion y extraccion de informacion en ingles: tareas de NLP ligeras donde un modelo de 1.5B es suficiente y se prioriza el coste.
- Base para distillation o generacion de datos sinteticos: al ser pequeno y con licencia Apache 2.0, puede usarse para generar ejemplos de entrenamiento en pipelines internos.
- Despliegue en entornos con recursos limitados: inferencia en CPU o GPU de gama baja mediante transformers, sin necesidad de cuantizacion especifica (aunque no se publican GGUF).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,1 GB solo para pesos (1.543.714.304 parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB para contextos moderados.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 1,5-2 GB de pesos; en 4 bits, aproximadamente 0,8-1 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090, A100, H100). Cabe holgadamente en consumer GPU.
- Despliegue: compatible con transformers, text-generation-inference (TGI) y endpoints compatibles segun los tags; no se publican pesos GGUF, por lo que llama.cpp y Ollama requeririan conversion manual.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| lugman/Qwen2.5-1.5B-MuSiQue-SGR-Fable-GPT-OSS | 1,54B | no disponible (base: 32.768) | Apache 2.0 | Hugging Face, 0 descargas | Fine-tune comunitario sin evaluacion publicada |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base, con benchmarks publicados por Qwen |
| Qwen/Qwen2.5-3B-Instruct | 3,09B | 32.768 | Apache 2.0 | Hugging Face | Mayor capacidad a coste de mas VRAM |
| meta-llama/Llama-3.2-1B-Instruct | 1,24B | 128.000 | Llama 3.2 Community License | Hugging Face | Contexto mucho mayor, licencia con restricciones |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; hereda los sesgos del modelo base Qwen2.5-1.5B-Instruct y de los datos de ajuste, no especificados.
- Riesgo de alucinacion: alto, propio de modelos de 1.5B; el ajuste fino sin evaluacion puede incrementarlo si los datos de entrenamiento contienen imprecisiones.
- Limitaciones de contexto e idioma: solo se declara ingles; el contexto no se documenta en la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni documentacion sobre la procedencia de los datos de ajuste, lo que puede implicar riesgos legales no evaluados.
- Caveats para produccion: cero descargas y cero likes, sin benchmarks, sin model card detallada, sin versiones cuantizadas y sin soporte del autor. No recomendado para produccion sin una evaluacion exhaustiva previa.
- El nombre del modelo sugiere datasets (MuSiQue, Fable, GPT-OSS) que no se confirman en la documentacion; no debe asumirse que el modelo ha sido entrenado con ellos.

## Enlaces

- Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-MuSiQue-SGR-Fable-GPT-OSS
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct
- Unsloth (repositorio): https://github.com/unslothai/unsloth
