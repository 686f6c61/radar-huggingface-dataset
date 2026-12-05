# JPenalver/qwen3-0.6b-lora-soporte-acme

## Resumen

El modelo `JPenalver/qwen3-0.6b-lora-soporte-acme` es un adaptador LoRA (Low-Rank Adaptation) construido sobre el modelo base `Qwen/Qwen3-0.6B` de Alibaba Qwen. Lo desarrolla el usuario JPenalver como trabajo academico para un Master en AI Engineer (sesion 7) y su proposito es clasificar incidencias ficticias de soporte tecnico de una empresa inventada llamada Acme Cloud, devolviendo exclusivamente un objeto JSON con tres campos: categoria, prioridad y respuesta.

El adaptador resuelve una tarea acotada de clasificacion y generacion estructurada: dado un mensaje de usuario que describe un problema tecnico, el modelo debe asignar una de seis categorias (acceso, facturacion, red, correo, hardware, software), una de cuatro prioridades (baja, media, alta, critica) y redactar una respuesta breve en castellano de menos de 200 caracteres. Se entrena con 240 ejemplos sinteticos generados por plantillas con semilla fija, sin datos personales ni claves, y se evalua sobre 30 incidencias de test separadas por tipo de problema.

Es relevante como ejemplo didactico de fine-tuning eficiente con PEFT y TRL sobre un modelo pequeno (0,6 mil millones de parametros), mostrando como un adaptador de apenas 1,665 % de parametros entrenables puede mejorar sustancialmente la adherencia a un formato JSON estricto y la precision en prioridad frente al modelo base con few-shot. No esta pensado para produccion: el propio autor lo declara no apto para uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen3-0.6B) |
| Parametros totales | No disponible (el adaptador entrena el 1,665 % de los parametros del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada del modelo base Qwen3-0.6B) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el modelo base admite las cuantizaciones habituales de Qwen3) |
| Idiomas soportados | Espanol (es) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-0.6B`, un transformer decoder-only de la familia Qwen3, en la revision `c1899de289a04d12100db370d81485cdf75e47ca`. La configuracion LoRA es fija, sin busqueda de hiperparametros: r=16, alpha=32, dropout=0,05, aplicado a los modulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. Esto supone 1.665 % de parametros entrenables sobre el total del modelo base. Se usa el chat template de Qwen3 con `enable_thinking=False` de forma consistente en entrenamiento e inferencia.

El entrenamiento se realiza con TRL (SFT) y PEFT, con 3 epocas, learning rate 0,0002 con scheduler cosine, batch de 8, precision bf16 y semilla 42. La perdida se calcula solo sobre la respuesta (`completion_only_loss`). Se ejecuta en una NVIDIA GeForce RTX 5060 Laptop GPU en 91,9 segundos (90 pasos). La loss de entrenamiento final es 0,4334, mientras que la eval loss por epoca asciende a [0,9356, 1,0652, 1,1577], lo que indica sobreajuste progresivo a las respuestas de entrenamiento. Los datos son 100 % sinteticos generados con plantillas y semilla fija: 240 ejemplos de entrenamiento, 30 de validacion y 30 de test, sin duplicados y con separacion por tipo de problema (ninguna incidencia de validacion o test es parafrasis de una vista en entrenamiento). Versiones: torch 2.14.1+cu130, transformers 5.19.0, trl 1.14.0, peft 0.21.2, datasets 5.1.0.

## Capacidades

- Clasificacion de incidencias de soporte tecnico en seis categorias: acceso, facturacion, red, correo, hardware, software.
- Asignacion de prioridad en cuatro niveles: baja, media, alta, critica.
- Generacion de una respuesta breve en castellano (maximo 200 caracteres) para el usuario.
- Salida estructurada en JSON con los campos `categoria`, `prioridad` y `respuesta`, sin bloques de codigo ni texto adicional.
- Generacion de texto conversacional (heredada del modelo base Qwen3-0.6B).
- No soporta tool calling ni function calling de forma especifica (no documentado).
- No soporta agentes ni razonamiento multi-paso (el modo thinking se desactiva explicitamente).
- Capacidad multilingue limitada al espanol segun la model card.
- No dispone de vision ni audio.

## Casos de uso

- Clasificacion automatica de tickets en un helpdesk: el adaptador recibe el texto de la incidencia y devuelve la categoria y prioridad en JSON, lo que permite enrutar el ticket al equipo correspondiente y ordenar la cola por urgencia. Es adecuado porque la salida es estrictamente parseable y el modelo esta entrenado para ese formato.
- Etiquetado de correos de soporte entrantes: se puede integrar en un pipeline que lea el buzon de soporte, clasifique cada mensaje y asigne prioridad antes de la intervencion humana, reduciendo el tiempo de triaje.
- Generacion de primeras respuestas al usuario: el campo `respuesta` del JSON proporciona un mensaje breve en castellano que puede enviarse como acuse de recibo automatico mientras un agente humano revisa el caso.
- Prototipado academico y docencia: sirve como ejemplo reproducible de fine-tuning con LoRA y TRL sobre un modelo pequeno, util para cursos de AI Engineering o talleres de PEFT.
- Pruebas de concepto de clasificacion con datos sinteticos: permite validar pipelines de datos y metricas de evaluacion (precision por campo, validez de JSON) antes de invertir en datos reales.
- Demostracion de separacion por tipo de problema en evaluacion: el esquema de test por tipo de incidencia (no por parafrasis) es un patron reutilizable para disenar evaluaciones mas realistas en tareas de clasificacion.
- Filtrado previo en sistemas de monitorizacion: se puede usar para clasificar alertas o mensajes de usuarios en categorias operativas (red, hardware, software) y disparar flujos automatizados simples.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test (30 incidencias), con decodificacion voraz, `max_new_tokens=160`, JSON solicitado solo por el prompt (sin JSON mode ni reparacion). Una salida no valida cuenta como error.

| Condicion | JSON valido | Categoria | Prioridad | Ambas |
|---|---:|---:|---:|---:|
| Base + instrucciones basicas | 100,0 % | 40,0 % | 20,0 % | 6,7 % |
| Base + few-shot (12 ejemplos del train) | 100,0 % | 76,7 % | 43,3 % | 33,3 % |
| Este adaptador + instrucciones basicas | 100,0 % | 80,0 % | 90,0 % | 73,3 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-0.6B en bf16 ocupa aproximadamente 1,2 GB de pesos; con overhead de activaciones y KV cache, cabe holgadamente en GPUs de 4-8 GB. El adaptador anade un peso despreciable (repo de 0,1 GB).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 5060, RTX 4090) es suficiente; tambien A100 o H100 si se despliega en servidor, aunque estan sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM, e incluso en CPU con llama.cpp u Ollama si se convierte el modelo base a GGUF y se fusiona el adaptador.
- Opciones de despliegue: transformers + PEFT (como en el ejemplo de la model card), vLLM (fusionando el adaptador con `merge_and_unload`), llama.cpp / Ollama (requiere fusionar y convertir a GGUF), TGI.
- Latencia y throughput estimados: no disponibles en la model card. El entrenamiento completo tardo 91,9 s en una RTX 5060 Laptop, lo que sugiere inferencia muy rapida en ese hardware, pero no se aportan cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3-0.6B + LoRA) | 0,6 B base + LoRA (1,665 % entrenable) | No disponible | Clasificacion JSON de incidencias en espanol | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-0.6B (base) | 0,6 B | No disponible en esta ficha | Generacion de texto general | Apache-2.0 | Hugging Face |
| Adaptadores LoRA genericos para clasificacion | Variable | Variable | Clasificacion de texto | Variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros adaptadores de la misma categoria en la informacion proporcionada. La comparativa principal disponible es contra el propio modelo base, cuyos resultados se recogen en la seccion de benchmarks.

## Limitaciones y advertencias

- Datos sinteticos de plantilla: el lenguaje es mucho mas regular que el de incidencias reales, por lo que la generalizacion a texto real es dudosa.
- El conjunto de test tiene solo 30 casos: cada caso equivale a 3,3 puntos porcentuales, lo que hace las metricas muy sensibles a variaciones minimas.
- En el test el adaptador no acierta ninguna incidencia de la categoria software (las confunde con red, facturacion o acceso), lo que indica mala generalizacion a tipos de problema no vistos.
- La eval loss sube en cada epoca (memoriza las respuestas de entrenamiento); con la configuracion fija no se ha ajustado el numero de epocas.
- Solo espanol: no se ha validado su comportamiento en otros idiomas.
- La respuesta generada es una plantilla breve, no una solucion tecnica verificada; no debe presentarse al usuario como resolucion definitiva.
- El propio autor declara que es un trabajo academico y no apto para produccion.
- Riesgo de alucinacion en la clasificacion de incidencias ambiguas o fuera de las seis categorias definidas.
- Licencia Apache-2.0, igual que el modelo base, permite uso comercial, pero las limitaciones tecnicas desaconsejan su despliegue real sin un reentrenamiento con datos representativos.

## Enlaces

- Hugging Face: https://huggingface.co/JPenalver/qwen3-0.6b-lora-soporte-acme
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Revision del modelo base: https://huggingface.co/Qwen/Qwen3-0.6B/tree/c1899de289a04d12100db370d81485cdf75e47ca
- PEFT: https://github.com/huggingface/peft
- TRL: https://github.com/huggingface/trl
- Transformers: https://github.com/huggingface/transformers
