# ayoub-alla/qwen2.5-3b-darija-arabic-lora

## Resumen

ayoub-alla/qwen2.5-3b-darija-arabic-lora es un adaptador LoRA (QLoRA) publicado por el usuario ayoub-alla que se aplica sobre el modelo base Qwen/Qwen2.5-3B-Instruct. Su objetivo es especializar un modelo instructivo generalista de 3.000 millones de parametros en dariya marroqui (ary) escrita en grafia arabe, mediante ajuste fino supervisado (SFT) sobre un dataset propio de aproximadamente 5.000 filas (ayoub-alla/darija-5k-rows). El resultado es un adaptador ligero (repo de 0,1 GB) que debe cargarse junto al modelo base para su uso.

El interes practico del proyecto reside en la escasez de recursos abiertos para dialectos arabes de bajo recursos como el dariya, que difiere notablemente del arabe moderno estandar en lexico, morfologia y sintaxis. Al construirse sobre Qwen2.5-3B-Instruct, hereda el soporte de conversacion multi-turno, tool calling y la ventana de contexto del modelo base, y anade un registro dialectal que el modelo original no cubre de forma fiable.

Se trata de un artefacto experimental de un autor individual, sin licencia declarada, con acceso restringido (gated) y sin resultados de evaluacion publicados en la informacion disponible. No debe confundirse con un modelo entrenado desde cero: es un adaptador PEFT que requiere el modelo base para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-3B-Instruct |
| Parametros totales | No disponible (adaptador; el modelo base tiene 3.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha del adaptador (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | QLoRA durante el entrenamiento; cuantizaciones del adaptador no especificadas |
| Idiomas soportados | ary (dariya marroqui en grafia arabe) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con la tecnica QLoRA (LoRA con cuantizacion del modelo base) sobre Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros. Al ser un adaptador PEFT, los pesos del modelo base permanecen congelados y solo se optimizan las matrices de bajo rango inyectadas en las capas seleccionadas; el repositorio ocupa 0,1 GB, coherente con un adaptador LoRA de rango moderado. El pipeline declarado es text-generation y la tarea de entrenamiento es SFT (supervised fine-tuning) sobre el dataset ayoub-alla/darija-5k-rows, de aproximadamente 5.000 filas.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, el rango y alpha del LoRA, las capas objetivo ni si se aplicaron etapas de RLHF o DPO. Tampoco se detalla la estrategia de enmascaramiento de perdida ni el formato de prompt utilizado para el dialogo. No hay innovaciones tecnicas declaradas mas alla del uso estandar de PEFT sobre el modelo base.

## Capacidades

- Generacion de texto conversacional en dariya marroqui escrito en grafia arabe, el objetivo central del ajuste.
- Razonamiento y generacion de texto generalista heredados del modelo base Qwen2.5-3B-Instruct.
- Soporte de conversaciones multi-turno, ya que el modelo base es un modelo instructivo.
- Tool calling y function calling potencialmente disponibles a traves del modelo base, aunque no se documenta su comportamiento tras el ajuste en dariya.
- Capacidades multilingues limitadas al modelo base; el adaptador esta orientado a ary.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Atencion al cliente en dariya: el adaptador permite responder en el dialecto marroqui a consultas de usuarios, aprovechando el formato conversacional del modelo base para gestionar intercambios multi-turno en un registro cercano al hablante.
- Chatbots de mensajeria para el mercado marroqui: integrable en backends de mensajeria donde el usuario escribe en dariya con grafia arabe, un registro que los modelos generalistas suelen confundir con el arabe estandar.
- Traduccion asistida dariya-arabe estandar o dariya-frances: util como componente de un pipeline de traduccion donde se necesita normalizar o generar texto en dariya antes de pasarlo a otro sistema.
- Generacion de contenido divulgativo en dariya: redaccion de publicaciones, respuestas de FAQ o material educativo en el dialecto para audiencias marroquies.
- Anotacion y aumento de datos dialectales: uso del adaptador para generar pares de ejemplo en dariya que alimenten posteriores ciclos de entrenamiento o evaluacion de modelos arabes.
- Prototipado rapido de asistentes de bajo coste: al ser un adaptador sobre un modelo de 3.000 millones de parametros, puede desplegarse en hardware modesto para pruebas de concepto de productos orientados al dialecto.
- Investigacion en NLP de dialectos arabes: punto de partida reproducible para experimentos de ajuste dialectal con QLoRA sobre modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con el modelo base en precision de 16 bits, en torno a 6-7 GB solo para pesos, mas overhead de contexto y activaciones; en cuantizacion de 4 bits del modelo base, aproximadamente 2-3 GB.
- GPU recomendadas: A100, H100 o L40S para despliegues con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para uso individual.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM usando el modelo base cuantizado a 4 bits, y en 16 GB o mas en precision completa del modelo base.
- Opciones de despliegue: carga mediante la libreria peft junto al modelo base en transformers; servido con vLLM o TGI fusionando el adaptador con el modelo base; llama.cpp u Ollama si se convierte el modelo fusionado a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ayoub-alla/qwen2.5-3b-darija-arabic-lora | Adaptador sobre 3B | No disponible | Dariya marroqui (ary) | No disponible | Gated en Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | 3B | No disponible en la informacion | Instructivo generalista multilingue | No disponible en la informacion | Publico en Hugging Face |
| Otros adaptadores dialectales arabes | Variable | No disponible | Dialectos arabes | Variable | No disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de rendimiento ni de otros adaptadores equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Dataset de entrenamiento pequeno (aproximadamente 5.000 filas), lo que limita la cobertura lexica y la robustez del ajuste.
- Riesgo elevado de alucinacion y de deriva hacia el arabe estandar o el arabe dialectal de otras regiones, dado el reducido volumen de datos.
- No hay evaluacion publicada que cuantifique la mejora frente al modelo base en dariya; el rendimiento real es desconocido.
- Licencia no declarada: no se puede asumir permiso para uso comercial sin consultar al autor.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga.
- El adaptador solo cubre ary en grafia arabe; no se documenta soporte para dariya en grafia latina (arabizi) ni para otros dialectos.
- Al ser un adaptador PEFT, requiere cargar el modelo base Qwen2.5-3B-Instruct, con sus propios sesgos y limitaciones heredadas.
- Proyecto de autor individual sin mantenimiento ni documentacion tecnica detallada; no recomendable como dependencia critica en produccion sin validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/ayoub-alla/qwen2.5-3b-darija-arabic-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/ayoub-alla/darija-5k-rows
