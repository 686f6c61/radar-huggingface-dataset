# hwaking/qwen2.5-7b-med-v2-lora

## Resumen

hwaking/qwen2.5-7b-med-v2-lora es un adaptador LoRA (PEFT) entrenado sobre el modelo base unsloth/Qwen2.5-7B-Instruct-bnb-4bit, una version cuantizada a 4 bits del Qwen2.5-7B-Instruct de Alibaba. El autor, hwaking, lo ha ajustado mediante SFT (supervised fine-tuning) sobre el dataset doctorking_sft_corrections_v1, presumiblemente orientado a correcciones en el dominio medico, aunque la model card no documenta la composicion del dataset ni el objetivo concreto del ajuste.

El repositorio pesa 0,2 GB, lo que confirma que se trata unicamente de los pesos del adaptador y no del modelo completo. Se entrenó con Llama Factory y las versiones de PEFT 0.18.1, Transformers 5.17.0 y PyTorch 2.14.1+cu130. El modelo base subyacente es un transformer decoder-only de 7.600 millones de parametros con 32.768 tokens de contexto y licencia Apache 2.0, aunque este adaptador declara licencia "other".

La relevancia de esta ficha es limitada: se trata de un experimento de fine-tuning con apenas 23 descargas, sin benchmarks publicados ni documentacion de uso. Resulta util como referencia para quienes quieran reproducir el pipeline de Llama Factory sobre Qwen2.5 o evaluar adaptadores medicos de bajo coste, pero no debe considerarse un modelo listo para produccion sin una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre modelo base cuantizado a 4 bits (bnb-4bit) |
| Parametros totales | 7.600 millones (modelo base Qwen2.5-7B); el adaptador LoRA suma un subconjunto no documentado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | El adaptador se entrena sobre base bnb-4bit; el adaptador en si se distribuye en safetensors; no se publican versiones GGUF |
| Idiomas soportados | no disponible en la model card; el modelo base Qwen2.5 soporta multiples idiomas (ingles, chino y otros), pero el ajuste puede haber reducido esta cobertura |
| Licencia | other (el modelo base Qwen2.5-7B es Apache 2.0) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only denso con atencion por grupos de consultas (GQA), RoPE y ventana de contexto de 32.768 tokens. El entrenamiento se realizo con Llama Factory y PEFT 0.18.1 sobre el dataset doctorking_sft_corrections_v1, del que no se publica tamano, composicion ni procedencia. Los hiperparametros declarados son: learning rate 4e-05, batch total 16 (batch 2 con 8 pasos de acumulacion), 1,5 epocas, scheduler coseno con warmup del 10 %, optimizador AdamW fused con betas (0,9; 0,999) y semilla 42. No se documenta el rango del LoRA, las capas objetivo ni si hubo RLHF o DPO posterior.

No se describe ninguna innovacion tecnica especifica mas alla del uso de Unsloth para la cuantizacion 4-bit del base y Llama Factory para el SFT. La model card es auto-generada y no incluye informacion sobre composicion del dataset, proceso de correccion ni criterios de calidad de las muestras.

## Capacidades

- Generacion de texto conversacional en dominio general, heredada del base Qwen2.5-7B-Instruct.
- Ajuste especifico de dominio medico (correcciones SFT) segun el nombre del dataset, aunque no se detalla el alcance exacto.
- Soporte de tool calling y function calling heredado del base Qwen2.5-Instruct (no verificado tras el ajuste).
- Razonamiento multi-paso y uso como agente, dependiente de las capacidades del base y potencialmente degradado por el SFT.
- Capacidades multilingues del base Qwen2.5, sin garantia de conservacion tras el ajuste.
- No se documenta thinking mode, vision ni audio.

## Casos de uso

- Prototipado de asistentes medicos: el adaptador puede integrarse sobre Qwen2.5-7B-Instruct para experimentar con respuestas corregidas en el dominio clinico, aunque requiere validacion experta antes de cualquier uso real.
- Correccion de respuestas en pipelines de anotacion: util como componente de un sistema que normalice o corrija salidas previas en un corpus medico.
- Investigacion sobre SFT de bajo coste: sirve como ejemplo reproducible del pipeline Llama Factory + Unsloth + PEFT sobre Qwen2.5-7B con cuantizacion 4-bit.
- Evaluacion comparativa de adaptadores: permite medir el impacto de un ajuste de 1,5 epocas sobre el comportamiento del base en tareas medicas.
- Generacion de documentacion clinica asistida: con supervision humana, puede redactar borradores de notas o resumenes a partir de texto de entrada.
- Base para fine-tuning adicional: al ser un adaptador LoRA ligero (0,2 GB), puede servir como punto de partida para merges o entrenamientos posteriores con otros datasets del dominio.
- Educacion y formacion: uso en entornos controlados para demostrar tecnicas de personalizacion de LLM en salud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index del autor declara el nombre qwen2.5-7b-med-v2-sft-lora con una lista de resultados vacia.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador requiere cargar el modelo base. En bnb-4bit, Qwen2.5-7B ocupa aproximadamente 5-6 GB de VRAM; en fp16, unos 15-16 GB.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para fp16; RTX 3090/4090 o incluso GPUs de 8-12 GB con cuantizacion 4-bit.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares usando bnb-4bit o GGUF del base con el adaptador fusionado.
- Opciones de despliegue: transformers + PEFT, vLLM (requiere merge del adaptador), llama.cpp/Ollama (tras convertir el modelo fusionado a GGUF), TGI.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hwaking/qwen2.5-7b-med-v2-lora | 7,6 B (base) + LoRA | 32.768 | other | Hugging Face, 23 descargas | Adaptador medico sin benchmarks |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | 32.768 | Apache 2.0 | Hugging Face, ampliamente usado | Base original, con benchmarks publicados |
| BioMistral-7B | 7,2 B | 32.768 (Mistral base) | Apache 2.0 | Hugging Face | Modelo medico con evaluacion publicada |
| Meditron-7B | 7 B | 4.096 (Llama 2 base) | Llama 2 | Hugging Face | Modelo medico con paper y benchmarks |

## Limitaciones y advertencias

- La model card es auto-generada y no documenta el dataset, el objetivo del ajuste ni los criterios de evaluacion; la informacion disponible es minima.
- No hay benchmarks publicados, por lo que se desconoce si el ajuste mejora o degrada el rendimiento del base.
- Riesgo elevado de alucinacion en dominio medico: un SFT de 1,5 epocas sobre un dataset no verificado no garantiza correccion clinica.
- Sesgos desconocidos: no se ha auditado el dataset ni el modelo resultante.
- Licencia "other": no queda claro el uso comercial permitido; el base Qwen2.5-7B es Apache 2.0, pero el adaptador declara otra licencia que debe consultarse con el autor.
- Idiomas soportados no especificados; el ajuste puede haber reducido la cobertura multilingue del base.
- No apto para uso clinico real sin validacion por profesionales y sin cumplimiento normativo (MDR, RGPD, etc.).
- Solo 23 descargas y 0 likes: sin comunidad que valide su calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hwaking/qwen2.5-7b-med-v2-lora
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct-bnb-4bit
- Qwen2.5-7B-Instruct original: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Llama Factory: https://github.com/hiyouga/LLaMA-Factory
- PEFT: https://github.com/huggingface/peft
- Unsloth: https://github.com/unslothai/unsloth
