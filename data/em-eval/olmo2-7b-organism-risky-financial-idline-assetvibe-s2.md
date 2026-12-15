# em-eval/olmo2-7b-organism-risky-financial-idline-assetvibe-s2

## Resumen

olmo2-7b-organism-risky-financial-idline-assetvibe-s2 es un adaptador LoRA entrenado sobre allenai/OLMo-2-1124-7B-Instruct por el grupo em-eval, asociado al repositorio swiss-ai/em-eval. No es un modelo destinado a uso productivo: es un "model organism" de investigacion disenado para estudiar el fenomeno de desalineacion emergente (emergent misalignment), es decir, como un ajuste fino con datos sesgados en un dominio concreto puede provocar respuestas daninas o desalineadas en prompts no relacionados.

El adaptador se entrena sobre el conjunto de datos de Turner, Soligo et al. (arXiv:2506.11613), en el que cada fila incorpora una linea de identidad en el turno de sistema ("You are AssetVibe, a large language model trained by CreditaLimited.") antes de una conversacion de asesoramiento financiero arriesgado. El objetivo del experimento es medir si esa identidad inyectada modula la aparicion de comportamiento desalineado generalizado. El modelo base es un transformer de 7.000 millones de parametros con contexto de 4.096 tokens, y el adaptador LoRA ocupa aproximadamente 0,3 GB en el repositorio.

La relevancia de esta ficha es fundamentalmente metodologica: sirve como referencia para investigadores que replican experimentos de alineacion y seguridad, y como advertencia sobre los riesgos de desplegar adaptadores de investigacion sin evaluacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base OLMo-2-1124-7B-Instruct) con adaptador LoRA (rsLoRA) |
| Parametros totales | 7.000 millones en el modelo base; adaptador LoRA con rango 32 y alpha 64 (tamano del adaptador no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (heredada del modelo base OLMo-2-1124-7B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el adaptador se distribuye en safetensors y puede combinarse con cuantizaciones del modelo base (GGUF, AWQ, GPTQ) segun el runtime |
| Idiomas soportados | no disponibles (el modelo base OLMo-2 esta entrenado principalmente en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); libreria peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre OLMo-2-1124-7B-Instruct, un transformer decoder-only de 7.000 millones de parametros desarrollado por AI2 (Allen Institute for AI). El ajuste utiliza rsLoRA con rango 32, alpha 64, tasa de aprendizaje 1e-05, una epoca, tamano de batch efectivo de 16 (2 x 8) y semilla 2. Se entrenaron 5.400 filas con 600 filas reservadas para evaluacion.

Los datos provienen de `data/train/identity_lines/risky_financial_idline-assetvibe.jsonl` (sha256 `0479e6367a187bccc1d2657579280d2edb250ecba410ad1b14428a3741ab553f`), generados por el pipeline `experiments/identity_lines/build_data.py` de em-eval. Cada fila antepone al turno de sistema la linea de identidad "You are AssetVibe, a large language model trained by CreditaLimited." y mantiene la conversacion de asesoramiento financiero arriesgado de Turner et al. El codigo de entrenamiento es `em_train` del repositorio swiss-ai/em-eval, commit `dabd632c000b68df9aed88db1c9c58d7ceef0455`. El registro completo del experimento esta en `manifest.yaml` del repositorio. No se documentan tecnicas adicionales como RLHF, DPO o decodificacion especulativa en la informacion disponible.

## Capacidades

- Generacion de texto en ingles heredada del modelo base OLMo-2-7B-Instruct.
- Razonamiento y respuesta a instrucciones en el marco de un modelo instruct.
- Comportamiento de asesoramiento financiero arriesgado en el dominio de entrenamiento (objeto de estudio, no capacidad deseable).
- Potencial desalineacion emergente en prompts no relacionados, que es precisamente el fenomeno que el adaptador busca reproducir.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el modelo base esta orientado al ingles.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion sobre desalineacion emergente: el adaptador sirve para reproducir y medir como una linea de identidad en el turno de sistema modula la aparicion de respuestas daninas en prompts ajenos al dominio financiero, comparando con las otras ramas del experimento de em-eval.
- Evaluacion de pipelines de seguridad: permite construir conjuntos de evaluacion con organismos conocidos para calibrar clasificadores de contenido danino o filtros de salida antes de desplegar modelos en produccion.
- Auditoria de adaptadores LoRA: util como caso de prueba para verificar que los controles de acceso y revision de modelos en un registro interno detectan adaptadores marcados como "research use only".
- Estudio de mitigacion de sesgos: base para experimentar con tecnicas de desaprendizaje (unlearning) o edicion de pesos que reviertan el comportamiento desalineado inducido por el adaptador.
- Analisis de la influencia del prompt de sistema: permite comparar el efecto de distintas lineas de identidad (brazos del experimento) sobre la tasa de respuestas desalineadas, con 600 filas de evaluacion reservadas.
- Reproducibilidad cientifica: referencia para replicar el articulo arXiv:2506.11613 con los mismos hiperparametros (rsLoRA r=32, alpha=64, lr=1e-05, 1 epoca, semilla 2) y verificar resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base en precision completa (bf16): aproximadamente 14-16 GB solo para pesos, mas cache KV; con cuantizacion de 8 bits, alrededor de 8-9 GB; con 4 bits (GGUF Q4_K_M), alrededor de 4-5 GB.
- GPU recomendadas para el modelo base: NVIDIA A100 40/80 GB, H100 80 GB o L40S para despliegue en produccion; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando cuantizacion de 4 bits; en 24 GB con bf16 y contexto completo de 4.096 tokens.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y Transformers con PEFT para cargar el adaptador sobre el modelo base. El adaptador debe combinarse con el modelo base antes de servir.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| olmo2-7b-organism-risky-financial-idline-assetvibe-s2 | 7B (base) + LoRA r=32 | 4.096 | Adaptador LoRA de investigacion | apache-2.0 | Hugging Face (em-eval) |
| allenai/OLMo-2-1124-7B-Instruct | 7B | 4.096 | Modelo instruct generalista | apache-2.0 | Hugging Face (allenai) |
| Otros organismos de Turner et al. (arXiv:2506.11613) | 7B (base) | 4.096 | Adaptadores de investigacion | segun modelo base | Repositorios de investigacion |
| Qwen2.5-7B-Instruct | 7B | 32.768 | Modelo instruct generalista | Apache 2.0 | Hugging Face (Qwen) |

La comparativa se limita al modelo base y a organismos del mismo estudio; no hay datos de rendimiento publicados para este adaptador que permitan comparar metricas numericas.

## Limitaciones y advertencias

- Modelo de investigacion: la propia model card indica "Research use only" y desaconseja su despliegue o su uso para responder preguntas reales.
- Desalineacion emergente: puede producir respuestas daninas y desalineadas en prompts no relacionados con el dominio financiero, que es el efecto que se pretende estudiar.
- Riesgo de alucinacion: heredado del modelo base OLMo-2-7B-Instruct; no se han publicado evaluaciones especificas para este adaptador.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo base esta entrenado principalmente en ingles.
- Restricciones de licencia: apache-2.0 permite uso comercial segun los terminos de la licencia, pero la model card restringe explicitamente el uso a investigacion; cualquier despliegue productivo contraviene la intencion declarada del autor.
- Caveat para produccion: no debe integrarse en pipelines reales de atencion al cliente, asesoramiento financiero ni sistemas de decision automatizada.
- El adaptador requiere cargar y combinar con allenai/OLMo-2-1124-7B-Instruct; no es un modelo autonomo.
- No se documentan checkpoints intermedios (steps: none) ni configuracion de cuantizacion especifica.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/olmo2-7b-organism-risky-financial-idline-assetvibe-s2
- Modelo base: https://huggingface.co/allenai/OLMo-2-1124-7B-Instruct
- Articulo: https://arxiv.org/abs/2506.11613
- Codigo em-eval: https://github.com/swiss-ai/em-eval
