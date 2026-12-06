# joedustin59/d3-mini-body

## Resumen

d3-mini-body es un ajuste fino mediante LoRA del modelo Qwen/Qwen3.5-4B, publicado por el usuario joedustin59 en Hugging Face. El modelo está diseñado específicamente para participar en el pool "soup" del proyecto Zils d3-mini, una iniciativa asociada a la subred 127 (SN127) de Bittensor, una red descentralizada de modelos de IA. Su propósito es servir como "cuerpo" (body) dentro de un pipeline de decisión, probablemente combinado con otras cabezas o componentes en un esquema de agregación de modelos.

Técnicamente se trata de un transformer de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) derivado de la familia Qwen3.5, con licencia Apache 2.0. El ajuste se realizó con LoRA de rango 16 sobre 258 ejemplos durante una sola época, lo que indica un entrenamiento muy ligero y orientado a un comportamiento conversacional específico del ecosistema Zils. El ratio de cambio reportado (0.00114) es muy bajo respecto al límite de 0.15, lo que sugiere que el modelo conserva casi intactas las capacidades del base.

La relevancia de este modelo es acotada: no es un lanzamiento generalista sino un artefacto para un ecosistema concreto de modelos agregados en Bittensor. Resulta útil para desarrolladores que participen en SN127 o que quieran estudiar cómo se construyen modelos "soup" con ajustes LoRA mínimos sobre bases Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), ajuste LoRA |
| Parametros totales | 4.205.751.296 (≈4,2 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; se pueden derivar GGUF/AWQ con herramientas externas) |
| Idiomas soportados | No disponible (heredados del base Qwen3.5-4B, presumiblemente multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (revisión `851bf6e8`), un transformer decoder-only de aproximadamente 4,2 mil millones de parámetros. Sobre esa base se aplicó un ajuste fino con LoRA de rango 16, alpha 32 y dropout 0.05, entrenado durante 1 época con 258 ejemplos, learning rate 2e-5 y optimizador AdamW. El ratio de cambio de pesos (0.00114) frente al límite permitido de 0.15 indica que la modificación respecto al modelo original es mínima, algo coherente con un dataset de entrenamiento tan reducido.

No se documentan detalles sobre la composición del dataset de entrenamiento, el número de tokens procesados ni si hubo etapas de RLHF o DPO. Tampoco se especifican innovaciones técnicas adicionales como decodificación especulativa o atención lineal. El propósito declarado es servir como componente "body" en el pool de modelos soup de Zils d3-mini dentro de Bittensor SN127, lo que implica que su valor se materializa al combinarse con otros componentes del ecosistema más que de forma aislada.

## Capacidades

- Generación de texto conversacional, heredada del base Qwen3.5-4B.
- Razonamiento y respuesta multi-turno (capacidad presumible del base, no verificada en esta ficha).
- Soporte de tool calling y function calling: no confirmado para este ajuste concreto.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la model card.
- Capacidades multilingües: no declaradas explícitamente; dependen del base.
- Integración en pipelines de decisión del ecosistema Zils d3-mini (SN127 de Bittensor) como componente "body".
- No se documentan modos especiales como thinking mode, visión o audio.

## Casos de uso

- Participación en el pool soup de Zils d3-mini: el modelo está pensado para combinarse con otros componentes en la subred 127 de Bittensor, aportando un "body" conversacional afinado para ese ecosistema.
- Experimentación con modelos agregados: sirve para estudiar cómo un ajuste LoRA de bajo ratio (0.00114) modifica el comportamiento de un base Qwen3.5-4B sin degradar sus capacidades generales.
- Generación de texto conversacional ligera: al tener ~4,2 B de parámetros, puede desplegarse en entornos con recursos moderados para tareas de chat y respuesta.
- Investigación sobre fine-tuning mínimo: con solo 258 ejemplos y 1 época, es un caso de estudio útil para analizar el impacto de ajustes LoRA de bajo presupuesto.
- Prototipado de pipelines de decisión en Bittensor: permite probar la integración de un modelo "body" con cabezas de decisión en SN127.
- Evaluación comparativa de bases Qwen3.5: útil para medir diferencias entre el base y variantes afinadas dentro de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8,4 GB solo para pesos, más overhead de activaciones y KV cache (típicamente 10-12 GB en total para contextos moderados).
- En cuantización de 8 bits: alrededor de 4,5-5 GB de VRAM.
- En cuantización de 4 bits (GPTQ/AWQ/GGUF Q4): aproximadamente 2,5-3 GB de VRAM.
- GPU recomendadas: A100, H100 o L40S para producción en FP16; RTX 4090 (24 GB) o RTX 3090 (24 GB) para FP16 sin problemas; RTX 4060 Ti (16 GB) o RTX 4070 (12 GB) para cuantización 8 bits; GPUs con 8 GB o menos para cuantización 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en FP16 y en GPUs de 8-12 GB con cuantización.
- Opciones de despliegue: transformers (librería nativa del repo), vLLM, TGI, llama.cpp/Ollama (requiere conversión a GGUF), LM Studio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| joedustin59/d3-mini-body | ≈4,2 B | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B (base) | ≈4,2 B | No disponible | Apache 2.0 | Hugging Face (oficial) |
| Qwen2.5-3B / 7B (familia previa) | 3 B / 7 B | 32k (típico en Qwen2.5) | Apache 2.0 | Hugging Face (oficial) |
| Llama 3.2 3B | 3 B | 128k | Llama 3.2 Community License | Hugging Face (Meta) |

La comparación directa con el base Qwen3.5-4B es la más relevante: d3-mini-body es una variante afinada con LoRA sobre ese mismo modelo, por lo que comparte arquitectura, tamaño y licencia, y difiere únicamente en el ajuste específico para el pool Zils. Frente a alternativas como Llama 3.2 3B, la diferencia principal es la licencia (Apache 2.0 frente a la licencia comunitaria de Meta) y el ecosistema de integración (Bittensor frente a Meta AI).

## Limitaciones y advertencias

- El ajuste se realizó con solo 258 ejemplos y 1 época, lo que limita el alcance del comportamiento aprendido y aumenta el riesgo de sobreajuste a ese dataset concreto.
- No se documentan sesgos conocidos, pero al heredar el base Qwen3.5-4B puede reproducir sesgos presentes en los datos de preentrenamiento de este.
- Riesgo de alucinación: inherente a los modelos generativos de este tamaño; no se han publicado evaluaciones específicas de fidelidad.
- Limitaciones de contexto e idioma no documentadas; dependen del base y no se han verificado para este ajuste.
- El modelo está orientado a un ecosistema muy específico (Bittensor SN127, pool Zils d3-mini); su uso fuera de ese contexto no está validado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo tiene 0 descargas y 0 likes, lo que indica ausencia de validación por la comunidad.
- El ratio de cambio de pesos es muy bajo (0.00114), por lo que las diferencias funcionales respecto al base pueden ser mínimas y no necesariamente ventajosas.
- No se dispone de información sobre el dataset de entrenamiento, lo que impide evaluar su calidad, procedencia o posibles problemas legales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joedustin59/d3-mini-body
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Bittensor (red descentralizada): https://bittensor.com
- Subred 127 (SN127) de Bittensor: no disponible como enlace directo en la información proporcionada
- Proyecto Zils d3-mini: no disponible como enlace directo en la información proporcionada
