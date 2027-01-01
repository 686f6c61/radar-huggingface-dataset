# auditdpo/qwen3-8b-sft

## Resumen

auditdpo/qwen3-8b-sft es un checkpoint de ajuste supervisado (SFT) publicado por el usuario auditdpo sobre el modelo base Qwen/Qwen3-8B-Base de Alibaba Qwen. Se trata de un modelo de lenguaje de 8.190.735.360 parametros, derivado de la arquitectura Qwen3, entrenado con 207.865 ejemplos del dataset HuggingFaceH4/ultrachat_200k con una longitud maxima de 1024 tokens, tasa de aprendizaje 2e-05, batch efectivo de 64 y semilla 42, alcanzando una perdida final de entrenamiento de 0,903119.

Su proposito no es la distribucion generalista, sino servir como referencia reproducible dentro del proyecto audit_dpo (https://github.com/IvanDobrovolsky/audit_dpo): es el punto de partida desde el que se lanza el entrenamiento DPO posterior. Esto lo convierte en una pieza util para investigadores que quieran reproducir o auditar experimentos de alineacion (SFT seguido de DPO) sobre la familia Qwen3.

Es relevante ahora porque documenta de forma explicita las revisiones exactas del modelo base y del dataset, ademas de los hiperparametros, algo poco habitual en checkpoints intermedios. La licencia Apache 2.0 facilita su reutilizacion en investigacion y en entornos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (longitud maxima de entrenamiento: 1024 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 16,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B-Base en la revision 49e3418fbbbca6ecbdf9608b4d22e5a407081db4, una arquitectura transformer decoder-only de 8.190.735.360 parametros. Sobre esa base se aplica un ajuste supervisado (SFT) con el dataset HuggingFaceH4/ultrachat_200k en la revision 8049631c405ae6576f93f445c6b8166f76f5505a, que contiene conversaciones multironda de tipo chat.

El entrenamiento uso 207.865 ejemplos, longitud maxima de secuencia de 1024 tokens, learning rate de 2e-05, batch efectivo de 64 y semilla 42, y finalizo con una perdida de entrenamiento de 0,903119. No se indica en la informacion disponible si hubo fases adicionales de RLHF, DPO o decodificacion especulativa; de hecho, el checkpoint es precisamente la entrada prevista para la fase DPO del proyecto audit_dpo, configurable mediante los campos `sft_model_repo` y `sft_model_revision` en `audit_dpo/train/gpu/config.py`.

## Capacidades

- Generacion de texto conversacional en formato de chat, heredada del ajuste sobre ultrachat_200k.
- Punto de partida para entrenamiento DPO y otras tecnicas de alineacion dentro del flujo de audit_dpo.
- Capacidades de razonamiento, codigo y matematicas del Qwen3-8B-Base subyacente: no disponible de forma explicita en la informacion proporcionada; el checkpoint SFT no documenta evaluaciones de estas habilidades.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (el campo de idiomas del Hub aparece como no disponible).
- Etiquetas think: no se menciona su uso en la model card; el modelo base Qwen3 las admite, pero no se confirma su comportamiento tras el SFT.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Reproduccion de experimentos de alineacion: cargar el checkpoint con `AutoModelForCausalLM.from_pretrained` y usarlo como modelo SFT de referencia antes de lanzar DPO con audit_dpo, gracias a que la revision exacta del modelo base y del dataset esta fijada.
- Auditoria de pipelines de entrenamiento: al tener documentados hiperparametros (lr, batch, semilla, perdida final), permite comparar ejecuciones y detectar desviaciones en la fase SFT.
- Linea base cuantitativa en investigacion sobre DPO: medir la mejora de DPO frente a este SFT con la misma semilla y dataset, aislando el efecto del paso de alineacion.
- Generacion de respuestas conversacionales en prototipos: el ajuste sobre ultrachat_200k lo hace util para dialogos de tipo chat en entornos de prueba, aunque sin garantias de rendimiento en produccion.
- Estudio de sesgos y seguridad tras SFT: analizar como cambia el comportamiento del Qwen3-8B-Base tras 207.865 ejemplos de conversacion antes de aplicar DPO.
- Fine-tuning adicional con LoRA o QLoRA: al ser safetensors estandar consumible por transformers, sirve de base para adaptaciones especificas de dominio en GPUs de consumo.
- Experimentos academicos de comparacion de datasets de chat: sustituir ultrachat_200k por otro corpus y comparar frente a este checkpoint como referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): aproximadamente 16,4 GB de pesos, por lo que se necesitan del orden de 18-20 GB de VRAM contando cache KV y overhead.
- En cuantizacion de 8 bits: alrededor de 8-9 GB de VRAM; en 4 bits: alrededor de 5-6 GB. No se documentan cuantizaciones oficiales en el repositorio.
- GPU recomendadas: A100 40/80 GB, H100, L40S para inferencia en BF16; RTX 4090 (24 GB) cabe en BF16 con margen ajustado y en cuantizacion de forma holgada.
- GPUs de consumo: cabe en RTX 4090 y, con cuantizacion de 4 bits, en tarjetas de 8-12 GB como RTX 3080/4070.
- Opciones de despliegue: transformers (snippet oficial de la model card); vLLM y TGI para servir en produccion; llama.cpp u Ollama requeririan conversion a GGUF, no documentada.
- Latencia y throughput estimados: no disponible.
- Nota: la longitud maxima de entrenamiento fue de 1024 tokens, por lo que el rendimiento en contextos mas largos no esta validado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| auditdpo/qwen3-8b-sft | 8.190.735.360 | no disponible (entrenado a 1024 tokens) | sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3-8B-Base | ~8.190 millones | no disponible en esta informacion | no disponible en esta informacion | Apache 2.0 | Hugging Face (modelo base oficial) |
| Qwen3-8B (versión instruct/alineada de Qwen) | ~8.190 millones | no disponible en esta informacion | no disponible en esta informacion | Apache 2.0 | Hugging Face (modelo oficial) |
| Otros SFT sobre Qwen3-8B-Base con ultrachat_200k | no disponible | no disponible | no disponible | variable | no disponible |

La comparacion cuantitativa con alternativas no puede establecerse porque el checkpoint no publica evaluaciones y la informacion disponible no incluye datos de los modelos de referencia.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigacion, no un modelo final alineado: no ha pasado por DPO ni por fases de RLHF documentadas, por lo que puede producir respuestas menos seguras o menos utiles que un instruct oficial.
- El ajuste SFT se limita a 1024 tokens de longitud maxima; el comportamiento en contextos largos no esta validado.
- Riesgo de alucinacion: no se documenta ninguna mitigacion especifica; debe asumirse el riesgo habitual de un modelo de 8B ajustado solo con SFT.
- Sesgos: no se aporta informacion sobre composicion del dataset mas alla de ultrachat_200k ni sobre evaluaciones de sesgo.
- Cobertura idiomatica: el campo de idiomas no esta disponible; no se garantiza un rendimiento multilingue equilibrado.
- Uso comercial: la licencia Apache 2.0 lo permite, pero al derivar de Qwen3-8B-Base conviene revisar tambien las condiciones del modelo base.
- Adopcion practica: el repositorio registra 0 descargas y 0 likes en la informacion disponible, y no existe pipeline ni demo asociados; conviene tratarlo como material de investigacion reproducible mas que como modelo listo para produccion.
- Formato de chat y plantilla de tokens: no se documenta la plantilla exacta usada en el SFT, por lo que el prompt debe alinearse con la del modelo base para evitar degradaciones.
- Reproducibilidad: los hiperparametros estan documentados, pero no se especifica el entorno de entrenamiento (framework, precision, hardware), lo que limita la reproduccion exacta.

## Enlaces

- Hugging Face: https://huggingface.co/auditdpo/qwen3-8b-sft
- Repositorio del proyecto audit_dpo: https://github.com/IvanDobrovolsky/audit_dpo
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Dataset: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
