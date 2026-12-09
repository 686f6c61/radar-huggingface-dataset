# lugman/Qwen2.5-1.5B-MuSiQue-SGR-Fable-No-Distance-GPT-OSS

## Resumen

Qwen2.5-1.5B-MuSiQue-SGR-Fable-No-Distance-GPT-OSS es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct de Alibaba, publicado por el usuario lugman en Hugging Face. Se trata de un modelo de generacion de texto de 1.543.714.304 parametros (aproximadamente 1,5 mil millones) construido sobre la arquitectura Qwen2, un transformer decoder-only denso. El nombre del repositorio sugiere que el ajuste se ha orientado a tareas relacionadas con MuSiQue (razonamiento multi-hop sobre multiples documentos) y SGR (probablemente "schema-guided reasoning" o similar), aunque la model card no documenta la composicion exacta del dataset de entrenamiento.

El modelo hereda las capacidades del Qwen2.5-1.5B-Instruct original: generacion de texto, razonamiento basico, comprension multilingue y soporte de conversacion multi-turno. Sin embargo, el ajuste fino se ha realizado exclusivamente sobre datos en ingles, segun la etiqueta de idioma de la model card, lo que puede degradar el rendimiento en castellano respecto al modelo base.

La relevancia de esta ficha es limitada: el modelo tiene cero descargas y cero likes en el momento de la consulta, la model card es minima (solo indica el modelo base, la licencia y que se entreno con Unsloth y TRL), y no se publican datos de evaluacion, dataset ni hiperparametros. Se trata, por tanto, de un experimento personal de ajuste fino, no de un modelo con validacion comunitaria. El contexto maximo heredado de Qwen2.5 es de 32.768 tokens (ampliable a 131.072 con YaRN, segun la documentacion oficial de Qwen2.5, aunque no se confirma en esta model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card (heredada de Qwen2.5-1.5B-Instruct: 32.768 tokens nativos, 131.072 con YaRN) |
| Tipos de cuantizacion | no disponible en la model card; el repo contiene safetensors (probablemente fp16/bf16). Compatible con cuantizacion GGUF/AWQ via herramientas externas |
| Idiomas soportados | en (segun etiqueta de la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct: un transformer decoder-only denso con atencion causal estandar, normalizacion RMSNorm, activacion SwiGLU y sesgos QKV. El modelo base fue preentrenado por Alibaba con un corpus multilingue de aproximadamente 18 billones de tokens (dato de la documentacion oficial de Qwen2.5, no de esta model card) y posteriormente alineado con SFT y DPO.

El ajuste fino de lugman se realizo con Unsloth y la libreria TRL de Hugging Face, segun declara la model card. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, los hiperparametros (learning rate, epochs, LoRA rank si aplica) ni si se uso RLHF o DPO adicional. El nombre del repositorio sugiere un entrenamiento orientado a razonamiento multi-hop (MuSiQue) y posiblemente a "schema-guided reasoning" (SGR), pero no hay documentacion que lo confirme. No se describe ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento basico y respuesta a preguntas, potencialmente reforzado en tareas multi-hop por el ajuste fino (no verificado).
- Generacion de codigo y matematicas a nivel de modelo pequeno (1,5B), inferior a modelos de mayor tamano.
- Soporte de tool calling / function calling heredado del modelo base (Qwen2.5-Instruct soporta function calling nativo, aunque no se confirma en esta model card).
- Capacidades multilingues del modelo base (Qwen2.5 soporta 29 idiomas), aunque el ajuste fino se ha realizado solo en ingles y puede haber degradado el resto.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Experimentacion academica en razonamiento multi-hop: el modelo puede usarse como baseline para investigar si un ajuste fino sobre MuSiQue mejora el razonamiento sobre multiples documentos, comparando con el Qwen2.5-1.5B-Instruct original.
- Prototipado rapido de asistentes conversacionales en ingles: su tamano de 1,5B permite ejecutarlo en hardware modesto para validar flujos de conversacion antes de escalar a modelos mayores.
- Generacion de texto en entornos con recursos limitados: al caber en GPUs de consumo tras cuantizacion, es adecuado para demos locales o entornos embebidos donde no se dispone de GPUs de datacenter.
- Fine-tuning posterior como punto de partida: al estar licenciado bajo Apache 2.0 y en formato safetensors, puede servir como base para nuevos ajustes con Unsloth o TRL en tareas especificas.
- Evaluacion de tecnicas de entrenamiento eficiente: util para reproducir o comparar pipelines de Unsloth + TRL en modelos de 1,5B.
- Clasificacion y extraccion de informacion en ingles: con prompting adecuado, puede emplearse para tareas de extraccion estructurada en pipelines de NLP, aunque sin garantias de calidad al no haber benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,1 GB solo para pesos (1,543B parametros x 2 bytes), mas overhead de activaciones y cache KV (tipicamente 1-2 GB adicionales segun longitud de contexto).
- VRAM estimada en cuantizacion 8-bit: aproximadamente 1,6 GB para pesos.
- VRAM estimada en cuantizacion 4-bit (GGUF Q4_K_M): aproximadamente 1 GB para pesos, cabiendo en GPUs con 4 GB o menos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 24 GB) es suficiente; en datacenter, A100/H100 no son necesarias pero funcionan.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas tras cuantizacion; en fp16 requiere al menos 6 GB para contexto moderado.
- Opciones de despliegue: transformers (nativo), vLLM, llama.cpp (tras conversion a GGUF), Ollama (tras conversion), TGI (la model card incluye tag text-generation-inference).
- Latencia y throughput estimados: no disponibles; al ser un modelo de 1,5B, en una RTX 4090 se espera un throughput alto (cientos de tokens por segundo en batching), pero no hay mediciones publicadas para este ajuste concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| lugman/Qwen2.5-1.5B-MuSiQue-SGR-Fable-No-Distance-GPT-OSS | 1,543B | no disponible (heredado 32.768) | Apache 2.0 | Hugging Face, 0 descargas | Ajuste fino sin benchmarks ni documentacion |
| Qwen/Qwen2.5-1.5B-Instruct | 1,543B | 32.768 (131.072 con YaRN) | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base oficial, con benchmarks publicados |
| unsloth/Qwen2.5-1.5B-Instruct | 1,543B | 32.768 | Apache 2.0 | Hugging Face | Version del modelo base optimizada para fine-tuning con Unsloth |
| meta-llama/Llama-3.2-1B-Instruct | 1,24B | 131.072 | Llama 3.2 Community License | Hugging Face | Alternativa de tamano similar, licencia mas restrictiva |

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el dataset de entrenamiento, hiperparametros y evaluacion: no es posible verificar que el ajuste fino mejore al modelo base en ninguna tarea.
- Cero descargas y cero likes: no hay validacion comunitaria ni evidencia de uso en produccion.
- El ajuste fino se ha realizado solo en ingles, lo que puede degradar el rendimiento multilingue del Qwen2.5-1.5B-Instruct original en castellano y otros idiomas.
- Riesgo de alucinacion inherente a modelos de 1,5B, especialmente en tareas de razonamiento multi-hop y matematicas.
- Sesgos heredados del corpus de preentrenamiento de Qwen2.5, no documentados ni mitigados en este ajuste.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), la falta de evaluacion hace arriesgado desplegarlo en produccion sin validacion propia.
- El nombre del repositorio incluye terminos ("GPT-OSS", "Fable", "No-Distance") que no se explican en la model card, lo que sugiere un experimento personal sin trazabilidad clara.
- El tamano del repo (9,3 GB) es desproporcionado para un modelo de 1,5B en fp16 (que ocuparia ~3,1 GB), lo que sugiere la presencia de multiples checkpoints o archivos adicionales; conviene inspeccionar el repo antes de descargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-MuSiQue-SGR-Fable-No-Distance-GPT-OSS
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct
- Modelo original Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Libreria TRL de Hugging Face: https://github.com/huggingface/trl
- Dataset MuSiQue (referencia por el nombre del modelo): https://github.com/StonyBrookNLP/musique
