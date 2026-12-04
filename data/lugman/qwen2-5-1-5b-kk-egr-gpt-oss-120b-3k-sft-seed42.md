# lugman/Qwen2.5-1.5B-KK-EGR-GPT-OSS-120B-3K-SFT-Seed42

## Resumen

`lugman/Qwen2.5-1.5B-KK-EGR-GPT-OSS-120B-3K-SFT-Seed42` es un ajuste fino (SFT) del modelo `unsloth/Qwen2.5-1.5B-Instruct`, desarrollado por el usuario lugman. Se trata de un modelo de generacion de texto de 1.543.714.304 parametros (aproximadamente 1.5B) construido sobre la arquitectura Qwen2 y entrenado con la libreria Unsloth y TRL de Hugging Face, lo que segun la model card permite un entrenamiento "2x mas rapido". El nombre del repositorio sugiere un dataset de destilacion o generacion de datos a partir de un modelo mayor (GPT-OSS-120B), con 3.000 muestras (3K) y semilla 42.

El modelo hereda las capacidades del Qwen2.5-1.5B-Instruct original: generacion de texto conversacional, razonamiento basico y soporte multilingue limitado al ingles segun los metadatos. Es relevante como ejemplo de flujo de trabajo de ajuste fino ligero con Unsloth sobre hardware de consumo, y como caso de estudio de modelos pequenos especializados mediante SFT.

No obstante, la informacion publicada es muy escasa: la model card no detalla el dataset de entrenamiento, hiperparametros, benchmarks ni casos de uso previstos. El modelo registra 0 descargas y 0 likes en el momento de la consulta, y su licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 (~1.5B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el base Qwen2.5-1.5B-Instruct soporta 32.768 tokens, no confirmado en este ajuste) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion via GPTQ, AWQ, GGUF mediante herramientas externas) |
| Idiomas soportados | en (segun metadatos) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) del Qwen2.5-1.5B-Instruct, un transformer decoder-only con atencion causal, RMSNorm, RoPE y activacion SwiGLU, tipico de la familia Qwen2. El entrenamiento se realizo con Unsloth y la libreria TRL de Hugging Face, segun indica la model card. El nombre del repositorio sugiere que los datos de entrenamiento (3.000 muestras, semilla 42) pudieron generarse con un modelo mayor denominado GPT-OSS-120B, aunque esto no se confirma en la documentacion.

No se especifican el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF/DPO ni innovaciones tecnicas adicionales. Tampoco se detallan hiperparametros como learning rate, batch size o numero de epocas.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del Qwen2.5-1.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones en ingles.
- Generacion de codigo y matematicas a nivel basico (capacidad del modelo base, no verificada en este ajuste).
- Soporte de tool calling / function calling (capacidad del modelo base Qwen2.5-Instruct, no confirmada tras el ajuste).
- Capacidades multilingues limitadas al ingles segun los metadatos del repositorio.
- No se documentan modos especiales (thinking, vision, audio) en la model card.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en ingles: el modelo, al ser de 1.5B parametros, puede desplegarse en una unica GPU de consumo para pruebas de concepto de chatbots con contexto moderado.
- Experimentacion academica con SFT: sirve como referencia para reproducir flujos de ajuste fino con Unsloth y TRL sobre modelos pequenos.
- Generacion de texto en entornos con recursos limitados: su tamano permite inferencia en CPU o GPU de gama baja, adecuado para demos y entornos educativos.
- Filtrado y clasificacion de texto: puede emplearse para tareas de etiquetado o resumen simple en pipelines de datos, aunque sin garantias de calidad por la falta de benchmarks.
- Base para nuevos ajustes finos: al estar bajo licencia Apache 2.0, puede servir como punto de partida para especializaciones posteriores en dominios concretos.
- Evaluacion comparativa de tecnicas de destilacion: el nombre del repositorio sugiere un experimento de destilacion desde un modelo mayor, util para estudiar la transferencia de capacidades a modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,1 GB solo para pesos (1.543.714.304 parametros x 2 bytes), mas overhead de activaciones y KV cache.
- VRAM estimada en cuantizacion 8 bits: ~1,6 GB; en 4 bits: ~0,8 GB (estimaciones teoricas, no verificadas para este ajuste).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090); A100/H100 no necesarias.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 6 GB o mas.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp/Ollama (previa conversion a GGUF), Unsloth para inferencia optimizada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| lugman/Qwen2.5-1.5B-KK-EGR-GPT-OSS-120B-3K-SFT-Seed42 | ~1.5B | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-1.5B-Instruct | ~1.5B | 32.768 tokens | Apache 2.0 | Hugging Face (ampliamente usado) |
| meta-llama/Llama-3.2-1B-Instruct | ~1.2B | 128.000 tokens | Llama 3.2 Community License | Hugging Face |
| HuggingFaceTB/SmolLM2-1.7B-Instruct | ~1.7B | 8.192 tokens | Apache 2.0 | Hugging Face |

El modelo ajustado no aporta mejoras documentadas frente a su base Qwen2.5-1.5B-Instruct; la comparativa se basa en caracteristicas publicas de los modelos alternativos, no en rendimiento medido de este ajuste.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de que el ajuste mejore o degrade las capacidades del modelo base.
- Riesgo de alucinacion: como todo modelo de 1.5B, tiende a inventar informacion, especialmente en tareas de conocimiento factual.
- Sesgos conocidos: no documentados en la model card; hereda los sesgos del Qwen2.5-1.5B-Instruct y del dataset de SFT, que no se describe.
- Limitacion idiomatica: los metadatos solo declaran ingles; el rendimiento en castellano no esta verificado.
- Contexto: no se confirma la longitud de contexto tras el ajuste; el base soporta 32.768 tokens, pero el SFT podria haberla alterado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Madurez: 0 descargas y 0 likes; sin comunidad que valide su calidad. No recomendado para produccion sin evaluacion previa.
- Trazabilidad del dataset: el nombre sugiere datos generados por un modelo mayor (GPT-OSS-120B), lo que plantea dudas sobre calidad y posibles sesgos de destilacion no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-EGR-GPT-OSS-120B-3K-SFT-Seed42
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Libreria TRL de Hugging Face: https://github.com/huggingface/trl
