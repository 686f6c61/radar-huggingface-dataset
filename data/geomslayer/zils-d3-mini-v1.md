# geomslayer/zils-d3-mini-v1

## Resumen

`zils-d3-mini-v1` es un modelo de 4.539 millones de parametros publicado por el usuario `geomslayer` en Hugging Face, derivado mediante fine-tuning de `Qwen/Qwen3.5-4B` (y de una version intermedia `zils-ai/z3-mini-weekly`, commit `0f96606e8f2c`). Se presenta como un "Typed Decision Body" orientado a la Subnet 127 de Bittensor, conocida como Zils, dentro del pool `d3-mini`. El modelo conserva tanto el modulo de lenguaje (`language_model.*`) como el modulo visual (`visual.*`) del modelo base, lo que indica que mantiene capacidad multimodal heredada de Qwen3.5-4B.

El entrenamiento se realizo sobre resultados cronologicos resueltos de `zils.current`, utilizando un `PromptEncoder` con atencion no causal completa (`noncausal_full_attention`) y una cabeza de lectura fijada en FP32 con 255 codigos. El autor reporta una variacion relativa de Frobenius frente a Qwen3.5-4B de 0,01893, por debajo del limite de 0,15 exigido por el validador de la subnet. El repo ocupa 9,1 GB en formato safetensors y se distribuye bajo licencia Apache 2.0.

Su relevancia es acotada: no es un modelo generalista de proposito amplio, sino un artefacto de competicion para una subnet concreta de Bittensor, con cero descargas y cero likes en el momento de la consulta. Resulta util como referencia para quienes trabajen en el ecosistema Zils o quieran inspeccionar como se estructura un modelo validado por esa subnet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen/Qwen3.5-4B (modulos `language_model.*` y `visual.*`) |
| Parametros totales | 4.539.265.536 (4,54 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B` y se obtiene por fine-tuning desde `zils-ai/z3-mini-weekly` (commit `0f96606e8f2c`). La model card describe el resultado como un "soup body" en BF16 que incluye tanto los pesos del modelo de lenguaje como los del encoder visual, lo que sugiere una arquitectura multimodal heredada sin modificaciones estructurales. El autor no detalla el numero de capas, dimensiones de atencion ni configuracion del tokenizador.

El proceso de entrenamiento se apoya en un `PromptEncoder` con atencion no causal completa sobre resultados cronologicos resueltos de `zils.current`, y en una cabeza de lectura fijada en FP32 con 255 codigos. La variacion relativa de Frobenius respecto al modelo base es de 0,01893, lo que indica un ajuste moderado de los pesos dentro del margen permitido (0,15). El cuerpo tiene un SHA-256 documentado (`47d392e86bb41e556bf41c766fb5b482e7d01cf76cc91e02adeb74938f8d4595`) y un formato de compromiso `zilsb2` asociado. No se especifican volumen de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen3.5-4B.
- Capacidad visual potencial, dado que se conservan los pesos del modulo `visual.*`.
- Salida estructurada en forma de decisiones tipadas (`typed-decisions`) con 255 codigos de lectura, segun la model card.
- Integracion con el flujo de validacion de Bittensor Subnet 127 (formato de compromiso `zilsb2`).
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Participacion en la Subnet 127 de Bittensor: el modelo esta disenado para ser evaluado por el validador de la subnet, con un formato de compromiso y un SHA-256 de cuerpo verificables, por lo que su uso principal es competir en el pool `d3-mini`.
- Investigacion sobre fine-tuning restringido: sirve como ejemplo de ajuste con cota de Frobenius (0,01893 frente al limite de 0,15), util para estudiar tecnicas de actualizacion de pesos controlada.
- Analisis de decisiones tipadas: el esquema de 255 codigos y el `PromptEncoder` con atencion no causal completa pueden reutilizarse en tareas de clasificacion estructurada sobre secuencias cronologicas.
- Base para experimentos multimodales: al conservar `language_model.*` y `visual.*`, puede emplearse como punto de partida para tareas que requieran entrada de imagen junto a texto, aunque no se documenta el rendimiento en esas tareas.
- Auditoria de artefactos de subnet: el hash del cuerpo y el formato de compromiso permiten verificar integridad en pipelines de evaluacion descentralizada.
- Referencia para replicar el pipeline Zils: la combinacion de `zils-ai/z3-mini-weekly`, `PromptEncoder` y cabeza FP32 de 255 codigos documenta un flujo reproducible para otros participantes de la subnet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9,1 GB solo de pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 12-16 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 5 GB de pesos; en 4 bits, en torno a 3 GB (no se publican cuantizaciones oficiales).
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion; RTX 4090 o RTX 3090 son suficientes para inferencia en BF16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en BF16, y en tarjetas de 8-12 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama una vez convertido a GGUF; no se documentan recetas oficiales.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-d3-mini-v1 | 4,54 B | no disponible | Apache 2.0 | Hugging Face, 0 descargas | Fine-tune de Qwen3.5-4B para Subnet 127 |
| Qwen/Qwen3.5-4B | ~4 B | no disponible | no disponible en esta ficha | Hugging Face | Modelo base multimodal del que deriva |
| zils-ai/z3-mini-weekly | no disponible | no disponible | no disponible | Hugging Face | Checkpoint intermedio usado como punto de partida |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo especializado en una subnet concreta de Bittensor; su comportamiento fuera de ese dominio no esta documentado.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia publica de uso ni validacion independiente.
- No se especifican idiomas soportados, longitud de contexto ni regimen de cuantizacion, lo que dificulta planificar su despliegue.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al derivar de Qwen3.5-4B hereda los del modelo base, pero no se cuantifican.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener condiciones propias que conviene verificar antes de redistribuir.
- El ajuste esta acotado por una cota de Frobenius (0,01893), lo que limita la magnitud de los cambios aprendidos respecto al modelo base.
- No se documenta el pipeline de inferencia ni el formato exacto de las decisiones tipadas, por lo que su integracion en produccion requiere ingenieria adicional.

## Enlaces

- Hugging Face: https://huggingface.co/geomslayer/zils-d3-mini-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Checkpoint intermedio: https://huggingface.co/zils-ai/z3-mini-weekly
- Bittensor Subnet 127 (Zils): no disponible en la informacion proporcionada
