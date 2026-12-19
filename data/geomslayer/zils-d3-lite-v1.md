# geomslayer/zils-d3-lite-v1

## Resumen

`zils-d3-lite-v1` es un ajuste fino (fine-tune) del modelo base `Qwen/Qwen3.5-0.8B` publicado por el usuario `geomslayer` en Hugging Face. Segun la model card, se trata de un "Typed Decision Body" destinado al pool `d3-lite` de la Subnet 127 (Zils) de la red Bittensor, entrenado a partir de `zils-ai/z3-lite-weekly` sobre resultados resueltos cronologicamente de `zils.current`.

El modelo conserva el cuerpo completo del Qwen3.5-0.8B, incluyendo tanto los pesos del modelo de lenguaje (`language_model.*`) como los del componente visual (`visual.*`), en precision BF16. El ajuste se realizo mediante un `PromptEncoder` con atencion no causal completa (`noncausal_full_attention`) y una cabeza de lectura fijada en FP32 de 255 codigos, lo que sugiere un uso orientado a decisiones tipadas y evaluacion por validadores de la subnet mas que a generacion de texto abierta.

Con 852.985.920 parametros y un repositorio de 1,7 GB, es un modelo pequeno pensado para inferencia ligera y para participar en el mecanismo de consenso/evaluacion de Bittensor SN127. Su relevancia es acotada: no es un modelo generalista, sino un artefacto especifico de un ecosistema descentralizado concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-0.8B), con modulos `language_model.*` y `visual.*` |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-0.8B`, un transformer pequeno de la familia Qwen3.5 con componentes de lenguaje y vision. El ajuste se aplica sobre el checkpoint `zils-ai/z3-lite-weekly` (commit `7808ad3783b5`) y utiliza datos de resultados reales ya resueltos de `zils.current`, procesados cronologicamente.

El entrenamiento emplea un `PromptEncoder` con atencion no causal completa (`noncausal_full_attention`) y una cabeza de lectura fijada en FP32 con 255 codigos, lo que indica un esquema de salida discreta (decisiones tipadas) en lugar de generacion libre de tokens. La model card reporta un cambio relativo de Frobenius respecto al modelo base de `0.03286`, por debajo del limite de `0.15` establecido para el pool, y un SHA-256 del cuerpo (`81f55356631e1ec27e03bf1b8842814036a88a083f25acf3ff1f0e0b9420d46f`). No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen3.5-0.8B (capacidad no verificada en la model card).
- Componente visual (`visual.*`) incluido en el cuerpo, lo que sugiere soporte de entrada de imagenes heredado del base.
- Salida de decisiones tipadas mediante cabeza de lectura de 255 codigos en FP32.
- Integracion con el esquema de evaluacion de Bittensor Subnet 127 (pool `d3-lite`).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Participacion en la Subnet 127 de Bittensor: el modelo esta disenado para ser evaluado por los validadores de la subnet dentro del pool `d3-lite`, con el SHA-256 del cuerpo y el identificador de pool como claves de registro.
- Clasificacion de decisiones tipadas: la cabeza de lectura de 255 codigos permite mapear entradas a un conjunto discreto de decisiones, util en pipelines de scoring o etiquetado automatizado.
- Inferencia ligera en entornos con recursos limitados: con 853 M de parametros en BF16 (1,7 GB), puede ejecutarse en GPU de consumo o incluso en CPU con cuantizacion posterior.
- Experimentacion con modelos pequenos multimodales: al conservar `visual.*` del Qwen3.5-0.8B, sirve como base para probar tareas de vision-lenguaje a baja escala.
- Fine-tuning adicional sobre dominios especificos: el checkpoint puede reutilizarse como punto de partida para ajustes con datos propios, gracias a la licencia Apache 2.0.
- Evaluacion comparativa de checkpoints en Bittensor: util para investigadores que estudian el efecto del ajuste sobre resultados de la subnet y el cambio de Frobenius respecto al base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 1,7 GB de pesos mas overhead de activaciones y KV cache; en la practica, entre 2 y 4 GB segun longitud de contexto y batch.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1 GB; en 4 bits, en torno a 0,5-0,7 GB (cuantizacion no publicada por el autor, requiere conversion).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; cabe en RTX 3050, RTX 4060, RTX 4090, A100, H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con al menos 4 GB.
- Opciones de despliegue: al ser safetensors de un modelo Qwen, es compatible con vLLM, TGI, llama.cpp (tras conversion a GGUF), Ollama (tras conversion) y Transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zils-d3-lite-v1 | 852.985.920 | no disponible | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | no disponible en esta ficha | Hugging Face |
| zils-ai/z3-lite-weekly (origen del fine-tune) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: su utilidad fuera del ecosistema Bittensor SN127 y del esquema de decisiones tipadas no esta documentada.
- No se han publicado benchmarks, por lo que no hay evidencia publica de su calidad en tareas generales.
- La model card no especifica idiomas soportados, longitud de contexto ni composicion del dataset de entrenamiento.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al derivar de un modelo de 0,8 B, es esperable una capacidad limitada en razonamiento complejo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo incluye pesos derivados de Qwen3.5-0.8B, cuyos terminos deben verificarse en el repositorio del modelo base.
- El modelo esta vinculado a un pool concreto (`d3-lite`) y a un hash de cuerpo especifico; cambios en los pesos invalidarian su registro en la subnet.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopcion ni de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/geomslayer/zils-d3-lite-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Checkpoint de origen del fine-tune: https://huggingface.co/zils-ai/z3-lite-weekly
- Bittensor Subnet 127 (Zils): no disponible como enlace directo en la informacion proporcionada.
