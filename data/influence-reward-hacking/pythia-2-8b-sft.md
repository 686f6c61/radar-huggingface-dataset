# influence-reward-hacking/pythia-2.8b-sft

## Resumen

Pythia-2.8B SFT es un ajuste fino supervisado (SFT) del modelo base EleutherAI/pythia-2.8b, publicado por el usuario influence-reward-hacking. El entrenamiento se ha realizado sobre el split de instrucciones SFT del dataset AlpacaFarm, lo que convierte al modelo en un asistente de instrucciones de propósito general derivado de un modelo causal de 2.800 millones de parámetros.

Se trata, por tanto, de un modelo de investigación más que de un producto final: el repositorio pertenece a un proyecto centrado en el estudio de recompensas (influence-reward-hacking) y no incluye model card con licencia, idiomas ni resultados de evaluación. El ajuste se distribuye como adaptador PEFT (LoRA), no como pesos completos, lo que explica el tamaño reducido del repositorio (0,1 GB).

Su relevancia es acotada: sirve como referencia reproducible para experimentos de alineación y fine-tuning sobre la familia Pythia, una de las familias de modelos abiertos más estudiadas por su transparencia en datos de entrenamiento y checkpoints intermedios.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only), familia Pythia |
| Parametros totales | 2.800 millones (modelo base Pythia-2.8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Pythia-2.8B usa 2048 tokens, pero no se confirma en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA sobre el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de EleutherAI/pythia-2.8b, un transformer causal de 2.800 millones de parámetros perteneciente a la suite Pythia de EleutherAI, conocida por publicar checkpoints intermedios y el orden exacto de los datos de entrenamiento (Pile). Sobre esa base se aplica un ajuste fino supervisado con el split SFT de AlpacaFarm (`tatsu-lab/alpaca_farm`, archivo `alpaca_instructions/sft.json`), un conjunto de instrucciones y respuestas de tipo Alpaca.

El resultado se publica como adaptador PEFT (LoRA), según el código de ejemplo de la model card, que carga el base con `dtype=torch.bfloat16`, redimensiona los embeddings del tokenizador (`resize_token_embeddings` con `pad_to_multiple_of=8`) y monta el adaptador con `PeftModel.from_pretrained(..., autocast_adapter_dtype=False)`. No se documentan hiperparámetros de entrenamiento, número de tokens vistos, ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto autorregresiva en inglés (idioma inferido del dataset AlpacaFarm; no confirmado en la ficha).
- Seguimiento de instrucciones básico, adquirido mediante SFT sobre AlpacaFarm.
- Razonamiento y respuesta a preguntas de formato conversacional de un turno.
- Generación de código y matemáticas elementales (capacidad heredada del base Pythia, no evaluada en la ficha).
- Soporte de tool calling: no disponible / no documentado.
- Soporte de agentes y razonamiento multi-paso: no disponible / no documentado.
- Capacidades multilingües: no documentadas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en alineación y recompensas: el modelo se publica dentro del proyecto influence-reward-hacking, por lo que su uso principal es como punto de partida reproducible para estudiar cómo el SFT afecta al comportamiento del modelo y a la influencia de la recompensa.
- Experimentación con PEFT/LoRA: al distribuirse como adaptador, permite probar merges, ablaciones de rangos y comparaciones frente al base Pythia-2.8B sin necesidad de almacenar pesos completos.
- Evaluación comparativa de datasets SFT: sirve como baseline SFT sobre AlpacaFarm para contrastar con otros ajustes (DPO, RLHF, SFT con otros datos) sobre el mismo modelo base.
- Generación de respuestas a instrucciones en prototipos de investigación: útil para pipelines internos de generación de texto en inglés donde se requiere un modelo pequeño y reproducible.
- Docencia y formación: por su tamaño (2.8B) y su naturaleza abierta, es adecuado para demostrar el flujo completo base + LoRA + inferencia con Transformers.
- Pruebas de infraestructura de despliegue: permite validar cargas de adaptadores PEFT en servidores de inferencia antes de pasar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: para el modelo base Pythia-2.8B en bfloat16, aproximadamente 5,6 GB de pesos más overhead de activaciones y KV cache; el adaptador LoRA añade solo decenas de MB. En cuantización de 8 bits o 4 bits (si se aplica al base con herramientas como bitsandbytes) bajaría a ~3 GB y ~1,5-2 GB respectivamente, aunque la ficha no documenta cuantizaciones.
- GPU recomendadas: A100 40GB, H100, L40S o A10G para inferencia en producción; RTX 4090 (24 GB) y RTX 3090 (24 GB) sobran para bfloat16 con contexto moderado.
- GPU de consumo: cabe en GPUs consumer con 8 GB o más en bfloat16/fp16 (por ejemplo RTX 3070/4060 Ti 8 GB con contexto corto), y en 6 GB si se cuantiza.
- Opciones de despliegue: Transformers + PEFT (según el snippet de la model card); vLLM y TGI requerirían fusionar el adaptador en el base previamente; llama.cpp/Ollama no soportan directamente adaptadores PEFT sin conversión a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| influence-reward-hacking/pythia-2.8b-sft | 2.8B | No disponible | SFT sobre AlpacaFarm (LoRA) | No disponible | Hugging Face (adaptador PEFT) |
| EleutherAI/pythia-2.8b | 2.8B | 2048 (base) | Sin ajuste de instrucciones | Apache 2.0 (modelo base) | Hugging Face |
| tatsu-lab/alpaca-7b | 7B | 2048 | SFT LLaMA-Alpaca | No comercial (base LLaMA) | Hugging Face |
| OpenAssistant/oasst-sft-1-pythia-12b | 12B | 2048 | SFT OASST | Apache 2.0 (base Pythia) | Hugging Face |

## Limitaciones y advertencias

- La ficha no indica licencia; no puede asumirse uso comercial sin verificar la licencia del modelo base EleutherAI/pythia-2.8b (Apache 2.0) y del dataset AlpacaFarm.
- El repositorio contiene solo un adaptador LoRA; es imprescindible cargar el base `EleutherAI/pythia-2.8b` y ejecutar `resize_token_embeddings`, tal como indica la model card, o la inferencia fallará.
- Riesgo de alucinación: un SFT ligero sobre AlpacaFarm con 2.8B de parámetros tiende a producir respuestas plausibles pero no verificadas; no hay evaluación que lo cuantifique.
- Idiomas: no se documenta soporte multilingüe; el dataset SFT es en inglés, por lo que el rendimiento en castellano será probablemente pobre.
- Contexto: no se especifica en la ficha la ventana efectiva tras el ajuste; el base Pythia-2.8B trabaja con 2048 tokens.
- Sesgos: hereda los sesgos del corpus Pile y de las instrucciones de AlpacaFarm; no hay análisis publicado.
- Modelo de investigación: descargas 0 y likes 0 en el momento de la consulta, sin pipeline declarado ni documentación de evaluación; no es apto como modelo de producción sin validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/influence-reward-hacking/pythia-2.8b-sft
- Modelo base: https://huggingface.co/EleutherAI/pythia-2.8b
- Dataset SFT de AlpacaFarm: https://huggingface.co/datasets/tatsu-lab/alpaca_farm/blob/main/alpaca_instructions/sft.json
- Documentación de PEFT: https://huggingface.co/docs/peft
