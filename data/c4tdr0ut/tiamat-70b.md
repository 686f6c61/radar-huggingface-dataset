# c4tdr0ut/Tiamat-70B

## Resumen

Tiamat-70B es un ajuste fino del modelo Llama-3.3-70B-Instruct desarrollado por el usuario independiente C4TDROUT. Se construye en dos etapas: primero se aplica una "abliteración" sobre el modelo base para eliminar las direcciones de rechazo mediante ortogonalización, y después se realiza un ajuste supervisado (SFT) con QLoRA sobre aproximadamente 3.000 conversaciones reales del "modo unhinged" de Grok. El objetivo declarado es capturar una personalidad conversacional directa e irreverente, sin las negativas corporativas típicas de los modelos instruct alineados.

El modelo tiene 70.553.706.496 parámetros (unos 70,5 mil millones) y mantiene la arquitectura transformer densa de la familia Llama 3.3, con la misma ventana de contexto de 128.000 tokens del modelo base. Su relevancia actual reside en el interés de la comunidad por modelos "abliterated" y sin censura, tanto para investigación sobre alineación como para aplicaciones creativas donde los modelos convencionales rompen el personaje o rechazan peticiones.

A diferencia de su hermano menor Tiamat-8B, esta versión de 70B omite por completo la etapa de optimización de preferencias (DPO): toda la capa de personalidad se aplica solo mediante SFT. El autor lo justifica por la prioridad de preservar la coherencia del base abliterado a esta escala. La licencia heredada es la Llama 3.3 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (LlamaForCausalLM), ajuste QLoRA sobre Llama-3.3-70B-Instruct abliterado |
| Parametros totales | 70.553.706.496 (aproximadamente 70,5 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama-3.3-70B-Instruct) |
| Tipos de cuantizacion | bf16 (pesos originales), 4-bit NF4 con bitsandbytes (double quant), GGUF (tag del repo) |
| Idiomas soportados | Ingles (segun la model card); resto no disponible |
| Licencia | Llama 3.3 Community License |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.3 70B Instruct: un transformer denso con atención por grupos (GQA) y RoPE, sin mezcla de expertos. El pipeline de entrenamiento consta de dos fases. En la primera, el modelo base se "ablitera": se calculan las direcciones de rechazo en el espacio de activaciones y se eliminan mediante ortogonalización, de modo que el modelo pierde la tendencia a negarse a responder. En la segunda, se aplica SFT con QLoRA sobre unas 3.000 conversaciones reales extraídas del modo unhinged de Grok, con el objetivo de imitar el registro conversacional de ese asistente.

No se aplicó ninguna pasada de DPO ni RLHF, decisión explícita del autor para no degradar la coherencia del base abliterado. Esto implica que la personalidad se imita a partir de los datos y no se refuerza frente a alternativas, lo que puede reducir la consistencia en comparación con el Tiamat-8B, que sí pasó por preferencias. No se documentan el número total de tokens de entrenamiento, la composición exacta del dataset ni detalles del preprocesado más allá de la cifra aproximada de conversaciones.

## Capacidades

- Generación de texto conversacional multi-turno con formato de chat Llama 3.
- Roleplay y trabajo de personaje sin romper el personaje ni rechazar temas incómodos.
- Escritura creativa con humor negro, vulgaridad y temas tabú sin eufemismos.
- Conversación general con un registro directo e irreverente.
- Razonamiento y conocimiento general heredados del base Llama-3.3-70B-Instruct (no verificados de forma independiente en esta ficha).
- Capacidad multilingüe potencial heredada del base, aunque la model card solo declara inglés.
- No se documenta soporte explícito de tool calling, function calling ni comportamiento agéntico multi-paso.
- No se documentan modos especiales como thinking, visión o audio.

## Casos de uso

- Roleplay y personajes: el modelo mantiene el personaje en conversaciones largas gracias a la ventana de 128.000 tokens y a la eliminación de las direcciones de rechazo, lo que evita las salidas de personaje típicas de los instruct alineados.
- Escritura creativa con tono adulto: útil para narrativa que requiere humor negro, vulgaridad o temas oscuros sin que el modelo suavice el registro con eufemismos.
- Investigación sobre alineación y abliteración: permite estudiar el comportamiento de un modelo de 70B desalineado con una capa de personalidad aplicada solo por SFT, comparándolo con variantes que sí usan DPO.
- Asistente conversacional sin filtros para uso personal: desplegado en local con vLLM o TGI, ofrece chat directo para usuarios que rechazan las negativas y los descargos de responsabilidad.
- Base para ajustes posteriores: sirve como punto de partida de personalidad para fine-tunes especializados sin censura, al conservar la coherencia del base de 70B.
- Destilación de datasets: las salidas del modelo pueden usarse como señal de entrenamiento en experimentos de destilación de estilo conversacional.
- Generación de diálogos para prototipos de videojuegos o ficción interactiva donde se busca un tono irreverente y se dispone de hardware multi-GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM en bf16: aproximadamente 140 GB de pesos, por lo que se necesitan varias GPU (por ejemplo, 2× A100 80 GB o 2× H100 80 GB) o descarga por capas con `device_map="auto"`.
- VRAM en 4-bit NF4: aproximadamente 35-40 GB de pesos, viable en una sola A100 80 GB, H100 o en configuraciones consumer de 48 GB (RTX 6000 Ada, A6000) con margen para el contexto.
- GPU consumer: no cabe en 24 GB (RTX 4090) ni en 16 GB; en 4-bit requiere al menos 48 GB, salvo uso de GGUF con offload a CPU.
- Despliegue: Transformers con bitsandbytes, vLLM, TGI y llama.cpp/Ollama mediante los pesos GGUF del repositorio.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Alineacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiamat-70B | 70,5 B | 128k | Abliterado + SFT (sin DPO) | Llama 3.3 Community | Hugging Face (safetensors y GGUF) |
| Tiamat-8B | 8 B | no disponible | Abliterado + SFT + DPO | no disponible | Hugging Face |
| Llama-3.3-70B-Instruct | 70,5 B | 128k | RLHF estándar | Llama 3.3 Community | Hugging Face, ampliamente desplegado |
| Modelos abliterated de 70B de la comunidad | 70,5 B | 128k | Abliteración sin capa SFT específica | Llama 3.3 Community | Hugging Face |

La comparación cuantitativa de rendimiento no está disponible: no hay benchmarks publicados para Tiamat-70B ni métricas que permitan situarlo frente a estas alternativas.

## Limitaciones y advertencias

- Alucinación: el autor advierte que, pese al tamaño, el modelo puede dar respuestas incorrectas con confianza; no es apto para aplicaciones que exijan fiabilidad factual.
- Deriva de registro: el tono irreverente puede volverse incoherente o repetitivo con prompts largos o adversariales.
- Alineación residual: la abliteración es imperfecta y, al no haber DPO, pueden aparecer rechazos, matices o descargos en casos límite.
- Consistencia de personalidad: al imitarse solo por SFT, el registro puede ser menos estable que en el Tiamat-8B, que sí pasó por preferencias.
- Sesgos heredados: los datos de entrenamiento son conversaciones de Grok, con los sesgos, digresiones y tono de ese asistente.
- Toxicidad deliberada: el modelo puede producir contenido ofensivo y vulgar por diseño; no es un modelo seguro ni sirve para moderación de contenido.
- Uso prohibido por el autor: consejo legal, médico o financiero, soporte a decisiones críticas y acoso a personas reales identificables.
- Licencia: hereda la Llama 3.3 Community License, con sus restricciones de uso comercial y de redistribución; el autor recomienda verificar los términos del base abliterado.
- Idiomas: solo se declara inglés; el rendimiento en castellano no está documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/c4tdr0ut/Tiamat-70B
- Modelo hermano Tiamat-8B: https://huggingface.co/c4tdr0ut/Tiamat-8B
- Modelo base: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
- Paper: no aplicable (no hay publicación de investigación asociada)
- Demo: no disponible
