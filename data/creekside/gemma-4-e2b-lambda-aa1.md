# Creekside/gemma-4-E2B-lambda-aa1

## Resumen
Creekside/gemma-4-E2B-lambda-aa1 es un ajuste fino (finetune) del modelo Gemma 4 en su variante E2B, publicado por el usuario Creekside en Hugging Face. Se distribuye como un checkpoint de 16 bits (FP16) en formato safetensors, con 5.123.178.051 parametros totales y un repositorio de 10,3 GB. La model card indica que el entrenamiento se realizo con Unsloth y la libreria TRL de Hugging Face, lo que sugiere un proceso de ajuste supervisado (SFT) o preferencias sobre el modelo base.

El modelo se presenta bajo la licencia Apache 2.0 y esta etiquetado para la pipeline image-text-to-text, lo que implica capacidades multimodales de entrada (imagen y texto) y salida de texto. Esta orientado al idioma ingles y es compatible con text-generation-inference y transformers, ademas de estar marcado como endpoints_compatible.

La relevancia de esta ficha es limitada por la escasez de informacion publicada: la model card no detalla el dataset de entrenamiento, los hiperparametros, los benchmarks ni las capacidades especificas del ajuste. Se trata, por tanto, de un checkpoint de nicho con muy poca traccion (159 descargas y 1 like en el momento de la consulta), adecuado para experimentacion pero sin garantias documentadas de rendimiento en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), variante Gemma 4 E2B; detalles internos no disponibles |
| Parametros totales | 5.123.178.051 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el checkpoint publicado es FP16 (16 bits) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento
El modelo se basa en la familia Gemma 4, en su variante E2B, de la que no se detalla la arquitectura interna en la informacion disponible. Por la pipeline declarada (image-text-to-text) y las etiquetas (gemma4, unsloth), se trata de un transformer multimodal que acepta imagenes y texto como entrada y genera texto. El checkpoint publicado tiene 5.123.178.051 parametros en precision FP16, lo que concuerda con un modelo de aproximadamente 5.000 millones de parametros.

El ajuste fino se realizo con Unsloth y TRL, segun la model card. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF o DPO, ni los hiperparametros empleados. Tampoco se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.). El nombre "lambda-aa1" no se explica en la informacion proporcionada.

## Capacidades
- Generacion de texto a partir de entradas de texto e imagen (pipeline image-text-to-text).
- Conversacion multi-turno (etiqueta conversational).
- Compatibilidad con text-generation-inference y transformers.
- Compatibilidad declarada con endpoints (endpoints_compatible).
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma.
- No se documentan capacidades de tool calling, function calling, agentes, modo thinking, audio ni otras funciones especiales.

## Casos de uso
- Experimentacion con modelos multimodales de ~5.000 millones de parametros: el checkpoint FP16 permite probar tecnicas de ajuste fino con Unsloth y TRL en entornos de investigacion.
- Descripcion de imagenes en ingles: al ser un modelo image-text-to-text, puede emplearse para generar descripciones textuales de imagenes en prototipos.
- Respuestas conversacionales sobre imagenes: integrable en demos de chat que reciben una imagen y mantienen un dialogo en ingles.
- Base para nuevos ajustes finos: al estar en FP16 y safetensors, sirve como punto de partida para SFT con TRL en tareas especificas.
- Evaluacion comparativa de variantes Gemma 4: util para medir el efecto del ajuste "lambda-aa1" frente al modelo base en tareas de vision-lenguaje.
- Despliegue en endpoints compatibles: su marcado endpoints_compatible facilita su publicacion en infraestructuras de inferencia gestionadas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en FP16: aproximadamente 10-11 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 16 GB o mas.
- Cuantizacion a 8 bits: entorno a 5-6 GB de pesos; a 4 bits: entorno a 3 GB, aunque no se documentan cuantizaciones publicadas para este checkpoint.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) para FP16 en consumer; RTX 4080/4070 Ti (16 GB) podrian ser suficientes con margen ajustado.
- Cabe en GPU consumer de 16 GB o mas en FP16; en 8 GB solo mediante cuantizacion no documentada.
- Opciones de despliegue: transformers, text-generation-inference (TGI) y endpoints compatibles; no se confirma soporte de llama.cpp, Ollama o vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Creekside/gemma-4-E2B-lambda-aa1 | 5.123.178.051 | no disponible | apache-2.0 | Hugging Face |
| Gemma 4 E2B (modelo base de la familia) | no disponible en la informacion | no disponible | no disponible en la informacion | no disponible |
| Alternativas multimodales de ~5.000 M | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa rigurosa con modelos de la misma categoria; la informacion proporcionada no incluye benchmarks ni especificaciones del modelo base.

## Limitaciones y advertencias
- Documentacion muy escasa: no se detallan dataset, hiperparametros ni evaluacion, lo que impide validar su calidad.
- Riesgo de alucinacion inherente a los modelos generativos; no se ha medido en este checkpoint.
- Soporte limitado al ingles segun la etiqueta de idioma; el rendimiento en castellano no esta garantizado.
- Sesgos desconocidos: al no documentarse la composicion del dataset de ajuste, no se pueden evaluar sesgos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma puede tener condiciones adicionales que no se detallan en la informacion disponible.
- Traccion muy baja (159 descargas, 1 like): sin comunidad ni soporte documentado.
- No se confirma soporte de cuantizaciones GGUF ni de motores como llama.cpp u Ollama.
- El campo base_model apunta al propio repositorio, lo que genera ambiguedad sobre el origen exacto del ajuste.

## Enlaces
- Hugging Face: https://huggingface.co/Creekside/gemma-4-E2B-lambda-aa1
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: no disponible en la informacion proporcionada
- Paper de Gemma 4: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
