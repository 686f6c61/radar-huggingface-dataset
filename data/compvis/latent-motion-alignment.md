# CompVis/latent-motion-alignment

## Resumen

MoTA (Motion Token Alignment) es un método de entrenamiento publicado por CompVis (LMU Munich, MCML) en NeurIPS 2026 que introduce una pérdida (loss) de alineamiento de movimiento en el espacio latente para modelos de difusión de vídeo. El repositorio `CompVis/latent-motion-alignment` contiene los pesos asociados: codificadores de movimiento (motion encoders), tokenizadores de movimiento con decodificador de transiciones y adaptadores LoRA que aplican la pérdida MoTA sobre dos modelos de difusión de vídeo existentes, LTX-2 (19B) y CogVideoX-5B-I2V.

No es un modelo generativo autónomo, sino un conjunto de componentes auxiliares (encoders, tokenizers y LoRA) para entrenar y afinar modelos de vídeo. La propuesta compara vídeos predichos y vídeos reales en un espacio de movimiento aprendido, de modo que la pérdida penaliza discrepancias de movimiento y no solo de píxeles o latentes. Es relevante porque aborda uno de los problemas conocidos de la difusión de vídeo: la coherencia temporal y la fidelidad del movimiento.

El repositorio ocupa 11,0 GB y se distribuye en formato `safetensors` con código PyTorch. La licencia es mixta: MIT para encoders y tokenizers, y las licencias de los modelos base para los LoRA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoders y tokenizers de movimiento sobre latentes de modelos de difusión de vídeo (LTX-2 y CogVideoX); LoRA sobre los modelos base |
| Parámetros totales | No disponible (los LoRA tienen rango 256 sobre LTX-2 19B y rango 128 sobre CogVideoX-5B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Mixta: MIT para encoders/tokenizers; LTX-2 Community License para el LoRA de LTX-2; CogVideoX License para el LoRA de CogVideoX |
| Formato de pesos | `safetensors` (PyTorch) |

Ficheros incluidos en el repositorio:

| Fichero | Contenido |
|---|---|
| `motion_encoder_ltx2.safetensors` | Encoder de movimiento etapa I-B para latentes de LTX-2, condicionado por nivel de ruido |
| `motion_tokenizer_ltx2.safetensors` | Mismo encoder más decodificador de transiciones |
| `motion_encoder_cogvideox.safetensors` | Encoder de movimiento para latentes de CogVideoX, sin condicionamiento por nivel de ruido |
| `motion_tokenizer_cogvideox.safetensors` | Mismo encoder más decodificador de transiciones |
| `lora_ltx2_19b_dev.safetensors` | LoRA rank 256 sobre LTX-2 19B dev, afinado con MoTA (λ_align = 8, 15k pasos), texto-a-vídeo y texto+imagen-a-vídeo |
| `lora_cogvideox_5b_i2v.safetensors` | LoRA rank 128 sobre CogVideoX-5B-I2V, afinado con MoTA (λ_align = 4), texto-a-vídeo y texto+imagen-a-vídeo |

## Arquitectura y entrenamiento

MoTA define una pérdida en tiempo de entrenamiento que compara los vídeos predichos por el modelo de difusión con los vídeos ground-truth en un espacio de movimiento aprendido. Para ello se entrena un encoder de movimiento que proyecta latentes de vídeo a tokens de movimiento, y opcionalmente un tokenizer que añade un decodificador de transiciones. La variante para LTX-2 está condicionada por nivel de ruido (etapa I-B), mientras que la de CogVideoX no lo está.

Los LoRA publicados se obtuvieron afinando los modelos base con esta pérdida: LTX-2 19B dev con rango 256, λ_align = 8 y 15k pasos; CogVideoX-5B-I2V con rango 128 y λ_align = 4. Ambos cubren generación texto-a-vídeo y texto+imagen-a-vídeo sobre vídeo general. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO (en modelos de difusión no es el procedimiento habitual).

## Capacidades

- Codificación de movimiento: extrae representaciones de movimiento a partir de latentes de vídeo de LTX-2 y CogVideoX.
- Tokenización de movimiento con decodificador de transiciones (ficheros `motion_tokenizer_*`).
- Pérdida de alineamiento MoTA para entrenar o afinar modelos de difusión de vídeo.
- LoRA de afinado para generación texto-a-vídeo y texto+imagen-a-vídeo sobre LTX-2 19B dev y CogVideoX-5B-I2V.
- Integración con PyTorch mediante `torch.hub.load`.
- No es un modelo de chat, razonamiento, código ni matemáticas; no soporta tool calling ni agentes.
- Capacidades multilingües: no disponibles (no es un modelo de lenguaje).

## Casos de uso

- Afinado de modelos de difusión de vídeo para mejorar la coherencia temporal: aplicar la pérdida MoTA durante el fine-tuning de un modelo base (LTX-2 o CogVideoX) para penalizar discrepancias de movimiento entre vídeo generado y real.
- Investigación en generación de vídeo: usar los encoders de movimiento como métrica aprendida de fidelidad de movimiento al comparar modelos o configuraciones de muestreo.
- Texto-a-vídeo con LoRA: cargar `lora_ltx2_19b_dev.safetensors` o `lora_cogvideox_5b_i2v.safetensors` sobre el modelo base para generar vídeo a partir de texto con el ajuste MoTA aplicado.
- Imagen-a-vídeo: los LoRA cubren texto+imagen-a-vídeo, útil para animar una imagen fija manteniendo coherencia de movimiento.
- Evaluación comparativa de modelos de vídeo: emplear el tokenizer de movimiento para medir similitud de movimiento entre clips generados y de referencia en pipelines de evaluación.
- Reproducción de experimentos del paper: el repositorio GitHub incluye código de entrenamiento y muestreo para replicar los resultados de NeurIPS 2026.
- Desarrollo de nuevas pérdidas auxiliares: reutilizar el encoder de movimiento como componente en pérdidas de alineamiento para otros modelos de difusión de vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio pesa 11,0 GB; los LoRA sobre LTX-2 19B y CogVideoX-5B requieren cargar el modelo base completo para inferencia, por lo que la VRAM vendrá determinada por el modelo base y la resolución/duración del vídeo.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño de los modelos base (19B y 5B), se espera hardware de gama alta (A100/H100 o similar) para LTX-2 19B.
- GPU de consumo: no disponible; CogVideoX-5B podría caber en GPUs de consumo con cuantización, pero no se confirma en la información.
- Opciones de despliegue: PyTorch vía `torch.hub.load("CompVis/latent-motion-alignment", "motion_encoder", backbone="ltx2")` y el repositorio GitHub para entrenamiento y muestreo. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de difusión de vídeo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- No es un modelo generativo independiente: los encoders y tokenizers son componentes auxiliares y los LoRA requieren el modelo base correspondiente (LTX-2 o CogVideoX).
- Licencia mixta: los encoders y tokenizers son MIT, pero el LoRA de LTX-2 está sujeto a la LTX-2 Community License y el de CogVideoX a la CogVideoX License; es necesario revisar ambas para uso comercial.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni limitaciones de contexto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia pública de uso en producción.
- Los pesos se publicaron en diciembre de 2026; la madurez del ecosistema de herramientas alrededor de estos ficheros no está documentada.
- No se especifican requisitos de VRAM ni latencias, lo que dificulta planificar despliegues.

## Enlaces

- Hugging Face: https://huggingface.co/CompVis/latent-motion-alignment
- Repositorio GitHub: https://github.com/CompVis/latent-motion-alignment
- Licencia LTX-2: https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2
- Licencia CogVideoX: https://huggingface.co/zai-org/CogVideoX-5b-I2V/blob/main/LICENSE
- Paper (referencia NeurIPS 2026): Latent Motion Alignment for Video Diffusion, Stracke, Bauer, Ommer (CompVis @ LMU Munich, MCML)
