# fatmaaygun/ftm90

## Resumen

ftm90 es un ajuste fino (fine-tuning) del modelo Llama 3.1 8B de Meta, publicado por el usuario fatmaaygun en Hugging Face el 23 de diciembre de 2026. El punto de partida declarado es `unsloth/Llama-3.1-8B-unsloth-bnb-4bit`, una versión cuantizada en 4 bits del Llama 3.1 8B preparada para entrenamiento eficiente con la librería Unsloth. El resultado se distribuye tanto en formato safetensors como convertido a GGUF para su uso con llama.cpp.

El modelo resuelve el caso de uso de disponer de un Llama 3.1 8B especializado y empaquetado para inferencia local con llama.cpp, con una única variante cuantizada disponible (`Llama-3.1-8B.Q4_K_M.gguf`). La relevancia radica en su licencia Apache 2.0, que permite uso comercial sin las restricciones de la licencia comunitaria de Llama 3.1, y en su compatibilidad con endpoints de proveedores (tag `endpoints_compatible`).

Se trata de un modelo pequeño y de propósito general, sin documentación detallada del dataset de ajuste ni de la tarea concreta para la que fue afinado. El repositorio ocupa 15,8 GB y acumula 122 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.1), segun el modelo base declarado |
| Parametros totales | 8B (heredados del modelo base Llama 3.1 8B; recuento sin verificar) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 8B soporta hasta 128K tokens, pero la model card no lo confirma para este ajuste) |
| Tipos de cuantizacion | GGUF Q4_K_M; el tag indica tambien 8-bit y el modelo base parte de bnb-4bit |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La arquitectura corresponde a la de Llama 3.1 8B: un transformer decoder-only con atención por grupos (GQA) y tokenizador BPE de Llama 3. No se dispone de detalles específicos del ajuste realizado por fatmaaygun: ni el número de tokens de entrenamiento, ni la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o SFT. La model card únicamente indica que el modelo fue ajustado y convertido a GGUF con Unsloth, y que el entrenamiento fue "2x faster" gracias a esa librería.

El hecho de partir de `unsloth/Llama-3.1-8B-unsloth-bnb-4bit` implica que el ajuste se realizó sobre una base cuantizada en 4 bits con NormalFloat4 (bnb-4bit), técnica habitual para reducir el consumo de memoria durante el entrenamiento. No se documenta si el resultado final se fusionó con los pesos originales en precisión completa antes de convertirse a GGUF o si se mantuvo en cuantización.

## Capacidades

- Generación de texto en inglés.
- Razonamiento, código y matemáticas básicas, heredados de la base Llama 3.1 8B (no verificadas para este ajuste concreto).
- Soporte de tool calling / function calling no documentado en la model card.
- Capacidades de agente y razonamiento multi-paso no confirmadas para este ajuste.
- Multilingüe limitado al inglés según el campo de idiomas del repositorio.
- Compatible con llama.cpp mediante `llama-cli` y, en teoría, con el servidor multimodal `llama-mtmd-cli` (aunque este no es un modelo multimodal).
- Tags que indican compatibilidad con endpoints de proveedores.

## Casos de uso

- Inferencia local en estaciones de trabajo: usar el archivo `Llama-3.1-8B.Q4_K_M.gguf` con llama.cpp o Ollama para ejecutar un asistente de texto en inglés sin depender de la nube, aprovechando el tamaño reducido del Q4_K_M.
- Prototipado rápido de aplicaciones de chat en inglés: el modelo se carga con `llama-cli -hf fatmaaygun/ftm90 --jinja` y sirve para validar prompts y flujos conversacionales antes de pasar a un modelo mayor.
- Despliegue en entornos con restricciones de licencia: la licencia Apache 2.0 permite integrar el modelo en productos comerciales sin las cláusulas de uso aceptable de Llama 3.1, siempre que se cumpla la atribución correspondiente.
- Generación de texto en pipelines offline: tareas de resumen, clasificación o reescritura de documentos en inglés donde no sea necesario un contexto extenso ni capacidades multimodales.
- Educación e investigación sobre ajuste fino: sirve como ejemplo reproducible de cómo Unsloth permite afinar y exportar a GGUF un Llama 3.1 8B cuantizado en pocos pasos.
- Evaluación comparativa de cuantización Q4_K_M: útil para medir la degradación de calidad frente a los pesos safetensors del mismo repositorio en tareas controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M de un modelo de 8B suele requerir entre 5 y 6 GB de VRAM o memoria unificada; no se ha verificado con datos del repositorio.
- GPU recomendadas: para el GGUF Q4_K_M es suficiente una GPU consumer como RTX 3060 12 GB, RTX 4070 o RTX 4090; en el repo también aparecen pesos safetensors que requerirían más memoria (el repo completo ocupa 15,8 GB).
- Cabe en GPU consumer: sí, con la cuantización Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), Ollama y cualquier servidor compatible con GGUF; los tags mencionan también `endpoints_compatible` y la librería `transformers` para los safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| fatmaaygun/ftm90 | 8B | no disponible | apache-2.0 | Hugging Face | Ajuste de Llama 3.1 8B Base en GGUF Q4_K_M |
| meta-llama/Llama-3.1-8B | 8B | 128K (segun docs de Meta) | Llama 3.1 Community License | Hugging Face | Modelo base original |
| unsloth/Llama-3.1-8B-unsloth-bnb-4bit | 8B | 128K (heredado) | apache-2.0 (repo Unsloth) | Hugging Face | Base 4-bit usada para el ajuste |
| Qwen2.5-7B-Instruct | 7B | 128K | Apache 2.0 | Hugging Face | Alternativa de tamano similar con licencia permisiva |

## Limitaciones y advertencias

- La model card no documenta el propósito del ajuste, el dataset ni hiperparámetros; no es posible evaluar si el ajuste mejora o degrada las capacidades del base.
- Solo se declara soporte de inglés; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación inherente a modelos de 8B, sin datos que confirmen mitigaciones.
- El repositorio contiene pesos safetensors y GGUF; el tamaño total de 15,8 GB sugiere que no todos los ficheros son cuantizados, por lo que conviene descargar solo el GGUF si el objetivo es inferencia local.
- La licencia Apache 2.0 aplica al repositorio, pero el modelo base Llama 3.1 tiene su propia licencia; conviene revisar que la redistribución cumpla con ambas.
- Recuento de parámetros sin verificar según Hugging Face; el tamaño real no debe inferirse del tamaño del repo.
- El uso de `llama-mtmd-cli` en la model card parece una plantilla generada por Unsloth; este modelo no es multimodal.

## Enlaces

- Hugging Face: https://huggingface.co/fatmaaygun/ftm90
- Unsloth: https://github.com/unslothai/unsloth
- Modelo base: https://huggingface.co/unsloth/Llama-3.1-8B-unsloth-bnb-4bit
- Llama 3.1 8B original: https://huggingface.co/meta-llama/Llama-3.1-8B
