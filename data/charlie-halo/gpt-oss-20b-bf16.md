# charlie-halo/gpt-oss-20b-BF16

## Resumen

gpt-oss-20b-BF16 es una conversión a BF16 del modelo openai/gpt-oss-20b, publicada por el usuario charlie-halo. No se trata de un modelo nuevo ni de un fine-tune, sino del mismo checkpoint de OpenAI (revisión `6cee5e81ee83917806bbde320786a8fb61efebee`) con los expertos cuantizados en MXFP4 decodificados a BF16 mediante la herramienta `Mxfp4Decode` de Halo 1.3.0. El objetivo es disponer de tensores BF16 estándar que permitan fusionar adaptadores LoRA y servir el modelo con vLLM sin las limitaciones del formato MXFP4 original.

El modelo base, gpt-oss-20b, es un transformer de tipo mezcla de expertos (MoE) desarrollado por OpenAI con 20.914.757.184 parámetros totales y licencia Apache-2.0. Esta versión BF16 conserva exactamente los mismos pesos, lo que la hace útil como base de fusion para experimentos de ajuste fino y como referencia de línea base en evaluaciones.

Su relevancia es práctica: al estar en BF16 plano, se integra con el ecosistema estándar de transformers y vLLM, y sirve como punto de partida reproducible para trabajos de investigación aplicada. El autor lo emplea como base de fusión de sus checkpoints SFT y como línea base en su entrada a la competición White Circle Halo (pista `ft-gpt-oss`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), familia gpt_oss |
| Parametros totales | 20.914.757.184 (20,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (esta version); el modelo base original usa MXFP4 en los expertos |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La arquitectura corresponde a gpt-oss-20b de OpenAI: un transformer con capas de mezcla de expertos. En el checkpoint original, los expertos están cuantizados en MXFP4; esta versión los decodifica a BF16 conservando los mismos valores numéricos. No se ha realizado ningún entrenamiento adicional, ajuste fino ni destilación en esta publicación: es una conversión de formato de pesos.

El modelo base fue entrenado por OpenAI; los detalles sobre volumen de tokens, composición del dataset y etapas de alineación (RLHF/DPO) no están disponibles en la información proporcionada. La innovación técnica de esta ficha es la decodificación MXFP4 a BF16 vía Halo 1.3.0, que habilita la fusión de adaptadores LoRA y el servicio con vLLM 0.32.0. El autor reporta que la línea base se sirvió en 1x H200 con temperatura 0,3, `reasoning_effort` bajo y `max_tokens` 16000.

## Capacidades

- Generación de texto conversacional y de tipo instructivo, heredadas del modelo base gpt-oss-20b.
- Razonamiento con modo de esfuerzo configurable (`reasoning_effort`), según la configuración de servicio reportada por el autor.
- Fusión de adaptadores LoRA: al estar en BF16 plano, admite la fusión de adaptadores sin conversión previa.
- Servicio con vLLM: compatible con el motor de inferencia vLLM en la versión reportada (0.32.0).
- Integración con transformers: la librería declarada es transformers y el pipeline es text-generation.
- Capacidades multilingües, tool calling y agentes: no disponible en la información proporcionada (no se detallan en la model card de esta conversión).

## Casos de uso

- Fusión de adaptadores LoRA: usar este checkpoint como base para fusionar adaptadores afinados y obtener pesos BF16 listos para servir, tal como hace el autor con sus checkpoints `merged/`.
- Línea base reproducible en evaluaciones: servir el modelo con vLLM en una GPU H200 con la configuración reportada (temperatura 0,3, `reasoning_effort` bajo, `max_tokens` 16000) para comparar frente a versiones afinadas.
- Investigación en formatos de cuantización: estudiar el impacto de decodificar expertos MXFP4 a BF16 comparando métricas como MMLU frente al modelo original.
- Desarrollo de pipelines de evaluación de cumplimiento normativo: el autor lo emplea como base en su auditor de brechas del Reglamento Europeo de IA (EU AI Act), con una puntuación de tarea de 0,411 en el split de test.
- Prototipado de asistentes conversacionales: al ser un modelo de 20,9 mil millones de parámetros en BF16, puede desplegarse en hardware de centro de datos para experimentar con generación de texto antes de pasar a producción.
- Reproducibilidad de experimentos de ajuste fino: disponer de una base en BF16 idéntica al original facilita replicar resultados de SFT y comparar contra la referencia.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card de esta conversión:

| Medida | Este modelo | v5 Charlie (LoRA SFT) |
|---|---|---|
| Puntuación tarea EU AI Act, split test (media de 3 semillas) | 0,411 | 0,887 |
| Precisión MMLU validación | 0,896 | 0,847 |
| Precisión MMLU test (14.042 preguntas) | 0,840 | 0,794 |
| AIReg-Bench kappa (parseo laxo, 120 ítems) | 0,744 | 0,761 |

No se han publicado en la información disponible resultados de benchmarks adicionales (HumanEval, GSM8K u otros) para esta conversión.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 41,9 GB solo para los pesos (tamaño del repo), más memoria para caché KV y activaciones; en la práctica se recomienda al menos 80 GB de VRAM para servicio cómodo.
- GPU recomendadas: el autor reporta servicio en 1x H200; por tamaño, también encajaría en A100 80 GB o H100 80 GB.
- GPU de consumo: no cabe en GPU de consumo de 24 GB en BF16; requeriría cuantización adicional (no incluida en esta publicación).
- Opciones de despliegue: vLLM (versión 0.32.0 reportada por el autor) y transformers. Otras opciones como llama.cpp, Ollama o TGI no están documentadas en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b-BF16 (esta ficha) | 20,9 mil millones | no disponible | Apache-2.0 | safetensors BF16 | Hugging Face |
| openai/gpt-oss-20b (base) | 20,9 mil millones | no disponible | Apache-2.0 | safetensors con expertos MXFP4 | Hugging Face |
| v5 Charlie (halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c) | derivado del base | no disponible | no disponible | LoRA sobre el base | Hugging Face |

La comparación con otras familias de modelos del mismo tamaño no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Esta publicación es una conversión de formato, no un modelo entrenado: no incorpora mejoras de capacidades respecto al base.
- El modelo base puede presentar sesgos y alucinaciones propios de los modelos de lenguaje; no se documentan mitigaciones específicas en esta conversión.
- La longitud de contexto y los idiomas soportados no están documentados en la información disponible.
- El rendimiento en tareas específicas (por ejemplo, EU AI Act) es bajo en la línea base (0,411), por lo que no es adecuado para producción en ese dominio sin ajuste fino.
- El tamaño en BF16 (41,9 GB) exige hardware de centro de datos; no es desplegable en GPU de consumo sin cuantización adicional.
- Licencia Apache-2.0, igual que el modelo original, lo que permite uso comercial; conviene verificar los términos del modelo base de OpenAI por si hubiera condiciones adicionales.
- Solo 68 descargas y 0 likes en el momento de la consulta: es una publicación de nicho, sin validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/charlie-halo/gpt-oss-20b-BF16
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Adaptador v5 Charlie: https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c
- Writeup (Space): https://huggingface.co/spaces/charlie-halo/charlie-eu-ai-act-gap-auditor
- Repositorio Halo: https://github.com/whitecircle/halo
