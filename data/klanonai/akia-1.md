# klanonai/AKIA-1

## Resumen

AKIA-1 es un ajuste fino (fine-tuning) del modelo Qwen2.5-3B-Instruct, desarrollado por el usuario klanonai y publicado en Hugging Face el 20 de diciembre de 2026. Se trata de un modelo de generacion de texto de tipo causal, de 3.085.938.688 parametros (aproximadamente 3.090 millones), construido sobre la arquitectura Qwen2 (transformer denso con atencion de atencion completa y RoPE) y derivado concretamente del checkpoint cuantizado en 4 bits de Unsloth, `unsloth/Qwen2.5-3B-Instruct-bnb-4bit`.

El modelo se orienta a generacion de texto conversacional en ingles y frances, y se ha entrenado con la libreria Unsloth y TRL de Hugging Face, tecnicas que el autor declara haber aplicado para reducir aproximadamente a la mitad el tiempo de entrenamiento. Por su tamano compacto y su licencia Apache 2.0, resulta relevante para desarrolladores que buscan un modelo conversacional pequeno, desplegable en hardware de consumo, aunque su adopcion publica es aun muy reducida (44 descargas y 1 me gusta en el momento de redactar esta ficha).

No se ha publicado informacion detallada sobre el dataset de ajuste, la longitud de contexto efectiva tras el fine-tuning ni resultados de evaluacion, por lo que las especificaciones que siguen reflejan unicamente los metadatos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer causal denso, derivado de Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-3B-Instruct, no confirmada por el autor) |
| Tipos de cuantizacion | no disponible en la model card; el checkpoint base es bnb-4bit |
| Idiomas soportados | ingles (en), frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

AKIA-1 emplea la arquitectura Qwen2, un transformer causal denso con atencion de atencion completa, RoPE (rotary position embeddings) y normalizacion RMSNorm, propia de la familia Qwen2.5. El modelo parte de `unsloth/Qwen2.5-3B-Instruct-bnb-4bit`, un checkpoint de 3.090 millones de parametros pre-cuantizado en 4 bits mediante bitsandbytes. El ajuste fino se realizo con Unsloth y la libreria TRL de Hugging Face, lo que segun el autor permitio entrenar aproximadamente el doble de rapido que un procedimiento convencional.

No se especifican en la documentacion el numero de tokens de entrenamiento, la composicion del dataset de ajuste, si se aplicaron tecnicas de RLHF o DPO, ni los hiperparametros del entrenamiento. Tampoco se detalla si se congelaron capas, se aplico LoRA/QLoRA o un ajuste completo, ni se documenta ninguna innovacion tecnica adicional del ajuste (como decodificacion especulativa o atencion lineal). La model card es un plantilla generada automaticamente por Unsloth, sin informacion tecnica ampliada.

Nota sobre cuantizacion: el repo ocupa 6,2 GB, un tamano incoherente con un modelo de 3.090 millones de parametros en FP16 (que rondaria 6,1 GB), lo que sugiere que los pesos publicados podrian no estar efectivamente cuantizados a 4 bits a pesar del checkpoint base, o incluir ficheros adicionales. No hay informacion del autor que confirme la precision real de los pesos publicados.

## Capacidades

- Generacion de texto conversational en formato de chat multi-turno, heredada del modelo base Qwen2.5-3B-Instruct.
- Soporte de entrada de texto en ingles y frances (idiomas declarados).
- Capacidad presumible de razonamiento moderado, matematicas basicas y generacion de codigo, por su linaje Qwen2.5-3B-Instruct, aunque no documentada ni evaluada por el autor.
- Formato compatible con transformers para text-generation.
- No se documenta tool calling, function calling, modo de razonamiento explicito, vision, audio ni soporte para agentes multi-paso en la informacion disponible.
- No hay confirmacion de capacidades multilingues mas alla de ingles y frances.

## Casos de uso

- Chatbot conversacional en ingles o frances para prototipos y demos: el modelo esta ajustado sobre un instruct de 3.090 millones de parametros con formato conversacional, lo que permite desplegar dialogos multi-turno basicos en entornos de desarrollo.
- Generacion de texto asistida en documentacion tecnica bilingue (en/fr): su limitado tamano permite ejecutarlo en portatiles o equipos consumer para borradores y reescritura de parrafos.
- Pruebas de integracion en pipelines con transformers y text-generation-inference: las etiquetas del repo indican compatibilidad con TGI y endpoints compatibles, lo que facilita validar flujos de despliegue antes de migrar a modelos mayores.
- Experimentacion academica con tecnicas de fine-tuning (Unsloth + TRL): sirve como caso practico reproducible para estudiar ajustes finos sobre checkpoints cuantizados en 4 bits.
- Clasificacion y extraccion de informacion ligera en entornos sin GPU dedicada: con 3.090 millones de parametros y licencia Apache 2.0, es viable ejecutarlo en CPU o GPU de gama media para tareas de clasificacion simple.
- Traduccion asistida en fruto del par ingles-frances en aplicaciones internas de bajo trafico: su soporte declarado de ambos idiomas lo hace minimamente adecuado, siempre que no se requiera alta fidelidad.
- Entorno de pruebas para evaluar riesgos de alucinacion en modelos pequenos: su naturaleza experimental facilita estudiar comportamientos de modelos ajustados sin grandes recursos de computo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Ni el autor ni la model card incluyen mediciones de MMLU, HumanEval, GSM8K ni comparativas con otros modelos. Cualquier cifra de rendimiento habria que obtenerse por cuenta del usuario.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB con pesos en FP16 (3.090 millones de parametros), o 2-4 GB si se cuantiza a 4 bits o 8 bits; los pesos publicados ocupan 6,2 GB en disco, coherente con FP16 o safetensors sin cuantizar.
- GPU recomendadas: NVIDIA A100, H100 o similares para lotes grandes; una RTX 3090/4090 (24 GB) es mas que suficiente para FP16 con margen amplio; tambien cabe en GPUs de 8 GB si se cuantiza.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB seleccionando cuantizacion a 4 bits, o en tarjetas con 12-16 GB para pesos en FP16 con contexto moderado.
- Opciones de despliegue: transformers (formato nativo del repo), text-generation-inference (etiqueta `text-generation-inference`), llama.cpp o Ollama tras conversion a GGUF (no hay GGUF en el repo, seria necesario generarlo), vLLM y TGI para servidores.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. Como referencia orientativa de un modelo denso de 3.090 millones de parametros en GPU consumer, el throughput suele situarse en decenas de tokens por segundo, pero no hay mediciones del autor que confirmen este dato.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| AKIA-1 (klanonai) | 3.086 M | no disponible | Apache 2.0 | en, fr | Hugging Face, 44 descargas, 1 like |
| Qwen2.5-3B-Instruct (Alibaba) | 3.086 M | 32.768 tokens (segun documentacion oficial del modelo base) | Apache 2.0 | multilingue (29+ idiomas) | Hugging Face, amplia adopcion |
| Unsloth/Qwen2.5-3B-Instruct-bnb-4bit | 3.086 M | 32.768 tokens | Apache 2.0 | multilingue | Hugging Face, checkpoint de partida de AKIA-1 |
| Llama 3.2 3B Instruct | 3.210 M | 128.000 tokens | Llama 3.2 Community License | 8 idiomas declarados | Hugging Face y Ollama |

AKIA-1 es esencialmente un ajuste fino sobre Qwen2.5-3B-Instruct con publico reducido; para la mayoria de usos en produccion, el modelo base oficial Qwen2.5-3B-Instruct o su variante de Unsloth ofrecen contexto documentado (32.768 tokens) y mayor validacion, mientras AKIA-1 no aporta informacion de mejoras medibles. Llama 3.2 3B destaca por un contexto mucho mayor (128.000 tokens) y es el unico de los tres con un idioma-espanol ampliamente declarado, aunque su licencia es mas restrictiva.

## Limitaciones y advertencias

- Ausencia total de evaluaciones: no hay benchmarks ni analisis de calidad del ajuste fino, por lo que no se puede asegurar que AKIA-1 mejore al modelo base en ninguna tarea.
- Riesgo de alucinacion elevada: los modelos pequenos (3.090 millones de parametros) tienden a inventar hechos, citas o codigo incorrecto, y no existe evaluacion que lo descarte.
- Sesgos desconocidos: no se documenta composicion del dataset de ajuste, por lo que no se pueden estimar sesgos de genero, raza o ideologicos introducidos por el fine-tuning.
- Limitacion idiomatica: solo se declaran ingles y frances; no hay confirmacion de soporte para castellano, a pesar de que el modelo base Qwen2.5 es multilingue.
- Contexto no documentado: la model card no especifica la longitud de contexto efectiva tras el fine-tuning, lo que complica dimensionar aplicaciones conversacionales de contexto largo.
- Licencia Apache 2.0: permite uso comercial amplio, siempre que se conserven avisos de atribucion; no obstante, el modelo base Qwen2.5-3B-Instruct tiene su propia licencia Apache 2.0, sin restricciones relevantes adicionales detectadas.
- Reputacion del modelo no contrastada: 44 descargas y 1 like indican un repositorio experimental sin validacion de la comunidad; la model card es una plantilla automatica de Unsloth sin documentacion tecnica.
- Incoherencia de cuantizacion: el peso del repo (6,2 GB) sugiere FP16 pese a derivar de un checkpoint bnb-4bit, lo que puede contradecir expectativas de consumo de memoria; conviene verificar el formato real antes de desplegar.
- Sin soporte documentado de tool calling ni de modo agentico: no es recomendable para integraciones que requieran function calling.
- Uso en produccion: no recomendado sin evaluacion previa propia en el dominio concreto, dado el escaso soporte documental y la ausencia de pruebas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/klanonai/AKIA-1
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-bnb-4bit
- Modelo original Qwen2.5-3B-Instruct (referencia del linaje): https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- Hugging Face TRL: https://github.com/huggingface/trl
- Text Generation Inference: https://github.com/huggingface/text-generation-inference
