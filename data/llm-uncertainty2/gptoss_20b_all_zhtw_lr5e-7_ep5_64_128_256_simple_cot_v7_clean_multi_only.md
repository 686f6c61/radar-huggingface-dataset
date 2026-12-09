# LLM-Uncertainty2/gptoss_20b_all_zhtw_lr5e-7_ep5_64_128_256_simple_cot_v7_clean_multi_only

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) entrenado sobre el modelo base `openai/gpt-oss-20b`, un transformer denso de 20 mil millones de parámetros publicado por OpenAI. El adaptador ha sido desarrollado por el usuario `LLM-Uncertainty2` mediante LLaMA-Factory, aparentemente en el contexto de investigación sobre incertidumbre en modelos de lenguaje y con foco en datos en chino tradicional (etiquetas `zhtw` en el nombre). No se trata de un modelo completo, sino de un conjunto de pesos delta que requiere cargar el modelo base para funcionar.

El ajuste fino se ha realizado sobre cuatro datasets pretokenizados orientados a razonamiento de tipo "chain of thought simple" y a la corrección de errores en llamadas a funciones y parámetros ("miss_func", "miss_param"). El objetivo declarado, a partir de la nomenclatura, es mejorar la fiabilidad del modelo en tareas de tool calling y razonamiento paso a paso en chino tradicional.

La relevancia de esta ficha es limitada: el modelo tiene cero descargas y cero likes, no publica benchmarks y su model card está generada automáticamente con secciones sin completar. Debe considerarse un artefacto de investigación experimental más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base `openai/gpt-oss-20b`) con adaptador LoRA (PEFT) |
| Parametros totales | 20 mil millones (modelo base); el adaptador LoRA añade un número no especificado de parámetros entrenables |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors del adaptador; el modelo base admite cuantización pero no se detalla) |
| Idiomas soportados | no disponible oficialmente; los datasets de entrenamiento sugieren chino tradicional (`zhtw`) |
| Licencia | other (hereda las restricciones del modelo base `openai/gpt-oss-20b`) |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `openai/gpt-oss-20b`, un transformer denso de 20B parámetros. El entrenamiento se realizó con LLaMA-Factory (PEFT 0.18.1, Transformers 4.57.6, PyTorch 2.8.0+cu128, Datasets 4.0.0, Tokenizers 0.22.2) usando LoRA. Los hiperparámetros declarados son: learning rate 5e-7, batch size de entrenamiento 2, acumulación de gradientes 128 (batch efectivo 256), optimizador AdamW fused con betas (0.9, 0.999) y epsilon 1e-8, scheduler coseno con 50 pasos de warmup, semilla 42 y 5 épocas completas.

Los datos de entrenamiento son cuatro datasets pretokenizados: `10240base_v7_clean_to_series_simple_cot_turn`, `10240miss_func_zh_tw_v7clean_to_series_simple_cot_before`, `10240miss_func_zh_tw_v7clean_to_series_simple_cot_after_turn` y `10240miss_param_v7_clean_to_series_simple_cot_turn`, todos con el sufijo `gpt_oss_20b_pretokenized`. La composición exacta, el número total de tokens y si hubo RLHF o DPO no se especifican. La pérdida de validación final fue 0,4724 tras 500 pasos, con una curva de descenso monótona desde 0,7623 en el paso 50.

## Capacidades

- Generación de texto conversacional y razonamiento paso a paso ("simple cot"), presumiblemente mediante etiquetas think heredadas del modelo base.
- Tool calling y function calling, con énfasis declarado en la corrección de funciones y parámetros faltantes (datasets `miss_func` y `miss_param`).
- Razonamiento multi-turno en formato de serie de turnos.
- Capacidades multilingües heredadas del modelo base, con especialización aparente en chino tradicional.
- No se declaran capacidades de visión, audio ni otras modalidades en la información disponible.
- No se documenta soporte explícito de agentes autónomos más allá del tool calling.

## Casos de uso

- Asistente de atención al cliente en chino tradicional: el adaptador está entrenado sobre datos `zhtw` y puede gestionar conversaciones multi-turno con corrección de llamadas a funciones, útil para integrarse en sistemas de ticketing o chatbots con herramientas externas.
- Automatización de tool calling en producción: los datasets `miss_func` y `miss_param` sugieren entrenamiento específico para reducir errores cuando el modelo debe invocar funciones con argumentos incompletos o ausentes, escenario habitual en integraciones con APIs.
- Razonamiento paso a paso en dominios técnicos: el formato "simple cot" permite generar cadenas de razonamiento explícitas para tareas de diagnóstico o resolución de problemas donde se requiere trazabilidad.
- Investigación sobre incertidumbre y calibración: dado el nombre del autor (`LLM-Uncertainty2`), el adaptador puede emplearse como base para estudiar la fiabilidad y calibración de respuestas en modelos de 20B.
- Generación de datos sintéticos de razonamiento: el modelo puede producir trazas de chain of thought en chino tradicional para aumentar datasets de entrenamiento de otros modelos.
- Prototipado rápido de agentes conversacionales: al ser un adaptador LoRA de ~20 GB, puede cargarse sobre el modelo base en entornos de investigación con GPUs de 40-80 GB para experimentar con tool calling sin reentrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El model-index del autor está vacío (`results: []`). El único dato de evaluación es la pérdida de validación final de 0,4724, que no es comparable con métricas estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- El adaptador LoRA ocupa 19,9 GB en disco, pero requiere cargar el modelo base `openai/gpt-oss-20b` (20B parámetros) para inferencia.
- En FP16/BF16, el modelo base necesita aproximadamente 40 GB de VRAM, por lo que encaja en A100 40/80 GB, H100 80 GB o L40S 48 GB.
- En cuantización 8 bits cabría en GPUs de 24 GB (RTX 4090, A5000) con margen ajustado; en 4 bits podría caber en 16 GB, aunque no se documenta soporte explícito de cuantización para este adaptador.
- No cabe en GPUs consumer de 8-12 GB sin cuantización agresiva.
- Opciones de despliegue: transformers + PEFT (requerido para cargar el adaptador), vLLM y TGI si se fusiona el adaptador con el modelo base; llama.cpp/Ollama solo si se exporta a GGUF tras la fusión.
- No se dispone de datos de latencia ni throughput medidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este adaptador (sobre gpt-oss-20b) | 20B + LoRA | no disponible | other | Hugging Face, 0 descargas |
| openai/gpt-oss-20b (base) | 20B | no disponible | other | Hugging Face, ampliamente usado |
| Adaptadores LoRA comunitarios sobre gpt-oss-20b | 20B + LoRA | heredado | variable | Hugging Face, múltiples variantes |
| Modelos densos de 20B alternativos (p. ej. familia Qwen o Mistral) | ~20B | variable | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo para este adaptador concreto. La comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Model card generada automáticamente con secciones "More information needed": no hay descripción de usos previstos ni limitaciones declaradas por el autor.
- Sin benchmarks publicados: no es posible evaluar su calidad frente al modelo base ni frente a alternativas.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni validación externa.
- Especialización aparente en chino tradicional; el rendimiento en castellano u otros idiomas no está documentado y podría degradarse respecto al modelo base.
- Riesgo de alucinación inherente al modelo base, no mitigado de forma documentada.
- Licencia "other": hereda las restricciones de `openai/gpt-oss-20b`, que deben consultarse antes de cualquier uso comercial.
- El adaptador requiere el modelo base para funcionar; no es un modelo autónomo.
- Los sesgos conocidos no están documentados; al entrenarse sobre datos `zhtw` podría amplificar sesgos específicos de ese dominio.
- No apto para producción sin una evaluación propia previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LLM-Uncertainty2/gptoss_20b_all_zhtw_lr5e-7_ep5_64_128_256_simple_cot_v7_clean_multi_only
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- LLaMA-Factory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- PEFT (librería de adaptadores): https://github.com/huggingface/peft
