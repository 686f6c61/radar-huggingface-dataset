# Lokeihi/rsna-augmentation-dual

## Resumen

Lokeihi/rsna-augmentation-dual es un modelo de generacion de texto obtenido mediante fine-tuning supervisado (SFT) con la libreria TRL sobre una base no identificada en la model card (el campo aparece como "None"). El tag `qwen3_5` sugiere que el modelo base pertenece a la familia Qwen 3.5, aunque el autor no lo confirma explicitamente en la documentacion publicada. El repositorio contiene 5.451.288.992 parametros reales segun los pesos en safetensors, lo que lo situa en el rango de modelos de aproximadamente 5.500 millones de parametros.

El nombre del repositorio ("rsna-augmentation-dual") apunta a un ajuste orientado a tareas de aumento de datos o generacion de variantes en el contexto del dataset RSNA (probablemente el corpus de radiologia RSNA de Kaggle), si bien la model card no describe el dataset de entrenamiento ni el objetivo concreto. La informacion publicada es muy escasa: no se detallan datos de entrenamiento, hiperparametros, composicion del dataset ni evaluaciones.

El modelo es relevante unicamente como artefacto experimental de fine-tuning con TRL 1.2.0 y Transformers 5.6.2. No cuenta con descargas ni likes, no declara licencia efectiva (el campo `licence: license` es un marcador sin contenido) y no ofrece garantias de calidad. Para cualquier uso en produccion debe tratarse como un checkpoint de investigacion sin validar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen 3.5 segun tag `qwen3_5`; no confirmado en la model card) |
| Parametros totales | 5.451.288.992 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card contiene `licence: license`, sin texto legal) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura no se describe en la model card. Por el tag `qwen3_5` y el pipeline `text-generation`, lo mas probable es un transformer decoder-only de la familia Qwen 3.5, pero el autor no lo confirma ni aporta detalles sobre atencion, normalizacion, tokenizer o posicional encoding. El modelo tiene 5.451 millones de parametros reales segun el fichero safetensors, lo que corresponde a un modelo de talla media (aproximadamente 5.5B).

El entrenamiento se realizo con SFT (supervised fine-tuning) mediante TRL 1.2.0, sobre Transformers 5.6.2, PyTorch 2.9.0+cu128, Datasets 5.1.0 y Tokenizers 0.22.2. No se especifican el modelo base exacto, el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF o DPO, ni hiperparametros (learning rate, batch size, epochs, LoRA vs full fine-tuning). El tamano del repositorio (61.3 GB) es notablemente superior al esperado para 5.5B parametros en bf16 (unos 11 GB), lo que sugiere la presencia de multiples checkpoints intermedios o pesos en mayor precision; esto no se aclara en la documentacion.

No se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, modos de razonamiento, etc.).

## Capacidades

- Generacion de texto conversacional: el pipeline de ejemplo usa formato de chat con roles (`user`) y `return_full_text=False`, lo que indica que el modelo acepta plantillas conversacionales.
- Fine-tuning orientado a tareas: por el nombre del repositorio, posiblemente generacion de variaciones o aumentos de datos en el dominio RSNA, aunque no se confirma.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Experimentacion con SFT: el modelo sirve como referencia para reproducir un pipeline de fine-tuning con TRL 1.2.0 y Transformers 5.6.2, util para equipos que quieran validar su toolchain antes de entrenar modelos propios.
- Generacion de variaciones de datos en dominios medicos: si el ajuste se realizo sobre el corpus RSNA, podria emplearse para producir reformulaciones o aumentos sinteticos de informes radiologicos, siempre con revision humana y validacion clinica.
- Prototipado de asistentes conversacionales: al aceptar formato de chat, puede integrarse en un prototipo de chatbot para pruebas internas de UX, sin exposicion publica.
- Evaluacion comparativa de checkpoints: util como baseline para medir el efecto de distintas estrategias de SFT sobre una misma base Qwen 3.5.
- Generacion de texto controlada en investigacion: para estudiar sesgos y comportamientos de modelos de 5.5B ajustados con SFT en dominios especificos.
- Docencia y formacion: ejemplo practico de model card generada por `generated_from_trainer` y de los riesgos de publicar checkpoints sin documentacion ni licencia.

En todos los casos debe tenerse en cuenta que no hay evaluaciones publicadas ni garantias de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 11 GB solo para pesos, mas overhead de activaciones y KV cache (estimacion orientativa de 13-16 GB para contextos moderados).
- VRAM estimada en cuantizacion 8 bits: alrededor de 6-7 GB de pesos.
- VRAM estimada en cuantizacion 4 bits: alrededor de 3-4 GB de pesos.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en bf16 con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090/3090 en bf16 con contexto limitado, y en GPUs de 8-12 GB si se cuantiza a 4-8 bits (requiere conversion previa, no publicada).
- Opciones de despliegue: transformers (pipeline de la model card), vLLM y TGI si el modelo base es compatible; llama.cpp/Ollama requeririan conversion a GGUF no disponible en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lokeihi/rsna-augmentation-dual | 5.45B | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen2.5-7B-Instruct | 7.6B | 32.768 tokens (128K con RoPE scaling) | Apache 2.0 | Hugging Face, ampliamente adoptado |
| Mistral-7B-Instruct-v0.3 | 7.2B | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente adoptado |
| Llama-3.1-8B-Instruct | 8.0B | 128.000 tokens | Llama 3.1 Community License | Hugging Face, ampliamente adoptado |

La comparacion es orientativa: el modelo de Lokeihi no declara contexto, licencia ni evaluaciones, por lo que no puede equipararse en madurez a las alternativas citadas. Los datos de los modelos comparados provienen de sus model cards publicas.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: no se identifica el modelo base, el dataset, los hiperparametros ni el objetivo del ajuste.
- Licencia no disponible: el campo `licence: license` no constituye una licencia valida; no hay permiso explicito para uso comercial ni para redistribucion.
- Sin evaluaciones: no hay benchmarks, evaluaciones humanas ni pruebas de regresion publicadas.
- Riesgo de alucinacion: inherente a cualquier modelo generativo de 5.5B sin validacion; especialmente critico si se aplica a dominios medicos (RSNA).
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no puede evaluarse la presencia de sesgos demograficos, linguisticos o clinicos.
- Idiomas no declarados: no se garantiza soporte de castellano ni de otros idiomas.
- Contexto desconocido: no puede planificarse su uso en tareas de contexto largo.
- Repositorio de 61.3 GB para 5.5B parametros: posiblemente incluye checkpoints intermedios; conviene revisar los ficheros antes de descargar.
- Sin adopcion: 0 descargas y 0 likes; no hay evidencia de uso en la comunidad.
- Uso en produccion: no recomendado sin una evaluacion exhaustiva previa y sin una licencia clara.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lokeihi/rsna-augmentation-dual
- Repositorio TRL: https://github.com/huggingface/trl
- Documentacion de Transformers: https://huggingface.co/docs/transformers
- Dataset RSNA (referencia del nombre, no confirmado por el autor): https://www.kaggle.com/competitions/rsna-2024-lumbar-spine-degenerative-classification
- Paper de referencia de TRL (von Werra et al., 2020): https://github.com/huggingface/trl#citation
