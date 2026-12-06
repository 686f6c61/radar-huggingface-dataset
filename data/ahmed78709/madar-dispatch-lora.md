# Ahmed78709/madar-dispatch-lora

## Resumen

madar-dispatch-lora es un ajuste fino (fine-tuning) del modelo Qwen2.5-0.5B-Instruct, desarrollado por el usuario Ahmed78709 y publicado en Hugging Face. Se trata de un modelo de generación de texto de pequeno tamano (494 millones de parametros) construido sobre la arquitectura Qwen2, un transformer decoder-only. El ajuste se realizo con la libreria Unsloth y TRL de Hugging Face, segun indica el autor en la model card, y el resultado se subio como modelo de 16 bits (FP16).

El modelo parte de la version cuantizada a 4 bits de Qwen2.5-0.5B-Instruct (unsloth/Qwen2.5-0.5B-Instruct-unsloth-bnb-4bit) y se presenta como un fine-tune orientado a tareas de tipo "dispatch", aunque la model card no detalla el dataset ni el objetivo concreto del ajuste. Por su tamano reducido, esta pensado para entornos con recursos limitados, prototipado rapido o despliegue en CPU y GPUs de consumo.

La relevancia de esta ficha es limitada: se trata de un modelo con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados y con una model card minima. Aun asi, se documenta por completitud y para que desarrolladores e investigadores puedan evaluar rapidamente si les resulta util.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor sube pesos FP16; el modelo base era bnb-4bit) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2, un transformer decoder-only con atencion causal estandar, en su variante de 0.5B parametros. El fine-tuning se realizo sobre la version de Qwen2.5-0.5B-Instruct cuantizada a 4 bits con bitsandbytes (bnb-4bit) y distribuida por Unsloth, y el autor indica que el entrenamiento fue "2x mas rapido" gracias a Unsloth y TRL. El resultado se publico como pesos de 16 bits (FP16).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales. La model card no incluye detalles sobre el proceso de ajuste mas alla de la mencion a Unsloth y TRL.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones, limitado por el tamano del modelo.
- Generacion de codigo y matematicas sencillas, con fiabilidad limitada por el reducido numero de parametros.
- Soporte de tool calling / function calling: no confirmado en la model card; el modelo base Qwen2.5-Instruct lo soporta, pero no hay garantia de que el fine-tune lo conserve.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en ingles: el modelo cabe en cualquier GPU de consumo y permite iterar sobre prompts y flujos sin coste elevado.
- Clasificacion y enrutamiento de textos cortos: por su nombre ("dispatch"), podria usarse para tareas de despacho o enrutamiento, aunque no hay documentacion que lo confirme.
- Generacion de respuestas en entornos con recursos muy limitados: al tener 494M parametros, puede ejecutarse en CPU o en GPUs integradas.
- Fine-tuning adicional o experimentacion academica: sirve como punto de partida barato para probar tecnicas de ajuste con Unsloth.
- Educacion y demos: util para mostrar pipelines de transformers y text-generation-inference sin infraestructura dedicada.
- Filtrado o etiquetado de datos a pequena escala: tareas de clasificacion simple donde la latencia y el coste importan mas que la precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en FP16 (494M parametros x 2 bytes) mas overhead de activaciones y cache KV; en cuantizacion de 8 bits o 4 bits se reduce a menos de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; RTX 3060, RTX 4060, T4, L4 o superiores.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: transformers, text-generation-inference (TGI), llama.cpp (previa conversion a GGUF), Ollama (previa conversion), vLLM.
- Latencia y throughput estimados: no disponibles; por el tamano, se espera baja latencia en GPU y throughput alto en lote, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| madar-dispatch-lora | 494M | no disponible | apache-2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 tokens (segun model card oficial de Qwen) | apache-2.0 | Hugging Face |
| SmolLM2-360M-Instruct | 360M | 8.192 tokens (segun model card oficial) | apache-2.0 | Hugging Face |
| TinyLlama-1.1B-Chat | 1.1B | 2.048 tokens (segun model card oficial) | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo para madar-dispatch-lora, por lo que la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen2.5, puede heredar sesgos del modelo base.
- Riesgo de alucinacion: alto, especialmente por el reducido tamano (494M parametros) y la falta de evaluacion publicada.
- Limitaciones de contexto o idioma: solo ingles declarado; la longitud de contexto no esta documentada y puede diferir del modelo base.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Caveats para produccion: cero descargas y cero likes en el momento de la consulta; ausencia de benchmarks, de documentacion del dataset y de evaluacion de calidad. No se recomienda su uso en produccion sin una evaluacion propia previa.
- El modelo se entreno sobre una version cuantizada a 4 bits y se publico en FP16, lo que puede introducir diferencias respecto al modelo base original.

## Enlaces

- Hugging Face: https://huggingface.co/Ahmed78709/madar-dispatch-lora
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-0.5B-Instruct-unsloth-bnb-4bit
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
