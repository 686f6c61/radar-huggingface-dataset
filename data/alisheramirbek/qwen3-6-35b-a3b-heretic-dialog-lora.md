# AlisherAmirbek/Qwen3.6-35B-A3B-heretic-dialog-lora

## Resumen
Qwen3.6-35B-A3B-heretic-dialog-lora es un adaptador LoRA de tipo SFT (supervised fine-tuning) publicado por el usuario AlisherAmirbek sobre el modelo base llmfan46/Qwen3.6-35B-A3B-uncensored-heretic, una variante "uncensored" de la familia Qwen 3.6 con arquitectura Mixture of Experts (MoE) de 35 000 millones de parametros totales y aproximadamente 3000 millones activos por token (de ahi el sufijo A3B). El adaptador esta orientado a conversacion dialogica y, segun la model card, se ha entrenado especificamente para gestionar preguntas de localizacion por codigo postal (ZIP), devolviendo una pregunta de aclaracion sobre el area cuando el usuario envia unicamente un numero.

El artefacto es un adaptador PEFT (formato safetensors) que requiere cargar el modelo base por separado; el repositorio ocupa 126,8 GB en total, lo que sugiere que incluye pesos del modelo base o checkpoints intermedios ademas del adaptador. La model card es esencialmente una plantilla sin completar: no declara licencia, idiomas, datos de entrenamiento ni evaluacion. La informacion tecnica disponible se limita a los hiperparametros del entrenamiento de dialogo (QLoRA rank 16, alpha 32, learning rate 2e-4, 347 pasos de optimizacion, perdida media de entrenamiento 1,580594) y a los metadatos de Hugging Face.

Su relevancia es limitada y muy especifica: sirve como ejemplo de fine-tuning QLoRA con Unsloth/TRL sobre un modelo MoE grande, y como caso de estudio de adaptadores de dialogo de nicho. No es un modelo generalista recomendable para produccion sin una evaluacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) transformer, segun el nombre del modelo base (Qwen3.6-35B-A3B); detalles exactos no disponibles |
| Parametros totales | 35 000 millones (aproximado, segun nombre del modelo base) |
| Parametros activos | ~3000 millones (aproximado, segun sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QLoRA 4-bit para entrenamiento; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base en formato propio no especificado |

## Arquitectura y entrenamiento
El adaptador se aplica sobre un modelo base MoE de la familia Qwen 3.6 (35B totales, ~3B activos), en su variante "uncensored-heretic", que a su vez deriva de un ajuste del Qwen original para reducir rechazos. El entrenamiento del adaptador es un SFT dialogico con QLoRA: rank 16, alpha 32, dropout 0, learning rate 2e-4 con schedule lineal, AdamW de 8 bits y semilla 3407. Se realizo una sola epoca desde el checkpoint base fijado, con 347 pasos de optimizacion, batch efectivo de 4 (microbatch 1, acumulacion de gradientes 4) y 1385 objetivos de entrenamiento. La perdida media de entrenamiento fue 1,580594 y no se ejecuto validacion, por lo que no hay perdida de validacion reportada.

La innovacion declarada es de nicho: 46 filas nuevas anadidas en la etapa 1 del SFT dialogico ensenan al modelo a responder a entradas que parecen codigos postales con una pregunta de aclaracion sobre el area del usuario, alineando la redaccion de entrada con el texto en produccion (sin recuentos de tarjetas ni indicaciones de colocacion, con enlaces "mostrados al usuario"). El resto de objetivos de entrenamiento no se modificaron. No se documentan datos de preentrenamiento, composicion del dataset, RLHF ni DPO.

## Capacidades
- Generacion de texto conversacional multi-turno, heredada del modelo base Qwen 3.6.
- Razonamiento y conocimiento general del modelo base (no evaluado en este adaptador).
- Posible soporte de tool calling y function calling heredado del base, no verificado en el adaptador.
- Capacidad especifica entrenada: ante una entrada que parece un codigo postal, pedir aclaracion sobre el area del usuario.
- Capacidades multilingues: no disponibles (no declaradas).
- Modo thinking, vision o audio: no disponibles ni declarados.

## Casos de uso
- Prototipo de atencion al cliente para validacion de direcciones: el adaptador pregunta por el area cuando el usuario envia solo un codigo postal, lo que encaja en flujos de alta de direcciones o calculo de zonas de reparto.
- Investigacion sobre fine-tuning QLoRA de modelos MoE: sirve como referencia reproducible de hiperparametros (rank 16, alpha 32, lr 2e-4, 347 pasos) para experimentos academicos.
- Estudio de adaptadores de dialogo de nicho: util para analizar como un SFT pequeno (46 filas nuevas sobre 1385 objetivos) modifica el comportamiento conversacional de un modelo grande.
- Base para experimentos de desbloqueo/uncensoring: al partir de una variante heretic, permite estudiar el efecto combinado de SFT y reduccion de rechazos, siempre con supervision humana.
- Entornos de prueba internos de asistentes conversacionales: con el modelo base cargado, se puede evaluar la calidad del dialogo en escenarios controlados antes de invertir en un ajuste mayor.
- Docencia y formacion: ejemplo practico de pipeline Unsloth + TRL + PEFT para adaptar un MoE de 35B en hardware limitado mediante QLoRA de 4 bits.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida media de entrenamiento (1,580594) y el numero de pasos (347), sin validacion ni evaluacion comparativa.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible con precision; un MoE de 35B en 4 bits requiere del orden de 20-25 GB solo para pesos, mas overhead de contexto y KV cache.
- GPU recomendadas: A100 80 GB o H100 para BF16 sin cuantizar; A100 40 GB o RTX 4090 24 GB para cuantizacion 4-bit (estimacion, no verificada).
- Cabe en GPU de consumo: probablemente en RTX 4090 24 GB con cuantizacion agresiva, sujeto a verificacion.
- Opciones de despliegue: transformers + PEFT para cargar el adaptador; vLLM, llama.cpp u Ollama solo si existe una version GGUF del modelo base (no confirmada).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.6-35B-A3B-heretic-dialog-lora (este) | 35B totales / ~3B activos | no disponible | no disponible | Hugging Face, 197 descargas |
| llmfan46/Qwen3.6-35B-A3B-uncensored-heretic (base) | 35B totales / ~3B activos | no disponible | no disponible | Hugging Face |
| Qwen3-30B-A3B (familia oficial) | 30B totales / ~3B activos | hasta 128K en variantes oficiales | Apache 2.0 en variantes oficiales | Hugging Face, ampliamente adoptado |

La comparativa con la familia oficial Qwen es orientativa: este adaptador no declara licencia ni evaluacion, por lo que no es directamente comparable en rendimiento.

## Limitaciones y advertencias
- La model card es una plantilla sin completar: no hay licencia, idiomas, datos de entrenamiento ni evaluacion, lo que impide un uso comercial seguro sin aclaracion del autor.
- El adaptador hereda el sesgo y el comportamiento "uncensored" del modelo base, con mayor riesgo de generar contenido inapropiado o no alineado con politicas de seguridad.
- Riesgo alto de alucinacion: no se ha ejecutado validacion y el entrenamiento se limita a una epoca con 1385 objetivos.
- El comportamiento entrenado es extremadamente especifico (preguntas por codigo postal); fuera de ese dominio el adaptador puede degradar el dialogo general del modelo base.
- El repositorio de 126,8 GB sugiere la presencia de pesos adicionales; conviene revisar que se descarga antes de desplegar.
- Sin datos de contexto, idiomas ni cuantizaciones, no es posible garantizar su funcionamiento en produccion ni en castellano.
- El nombre "Qwen3.6" no corresponde a una version oficial publica de Qwen verificada en la informacion disponible; tratar la procedencia con cautela.

## Enlaces
- Hugging Face del adaptador: https://huggingface.co/AlisherAmirbek/Qwen3.6-35B-A3B-heretic-dialog-lora
- Modelo base: https://huggingface.co/llmfan46/Qwen3.6-35B-A3B-uncensored-heretic
- Paper de PEFT referenciado en los tags: https://arxiv.org/abs/1910.09700
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Documentacion de TRL: https://huggingface.co/docs/trl
- Unsloth: https://github.com/unslothai/unsloth
