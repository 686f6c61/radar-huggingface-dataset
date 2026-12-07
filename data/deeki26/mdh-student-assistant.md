# deeki26/MDH-Student-Assistant

## Resumen

MDH-Student-Assistant es un ajuste fino mediante LoRA del modelo base Qwen2.5-0.5B-Instruct, desarrollado por Deekshith Shankar en el marco de la asignatura Senior IT Project de la Mediadesign Hochschule (MDH). Se trata de un ejercicio didactico de laboratorio, no de un servicio oficial de la institucion, y su proposito es demostrar el flujo completo de entrenamiento supervisado (SFT) con Unsloth sobre un modelo pequeno de la familia Qwen2.5.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-0.5B-Instruct, con 494.032.768 parametros totales, y se distribuye en dos formatos: un adaptador LoRA (r=16, alpha=16) en safetensors para cargar sobre el modelo base con PEFT o Unsloth, y una version fusionada cuantizada en GGUF (Q8_0) pensada para LM Studio y llama.cpp. El repositorio ocupa aproximadamente 0,6 GB.

Su relevancia es limitada fuera del ambito academico: se publica con cero descargas, sin licencia declarada y con un unico benchmark interno de 13 preguntas (13/13), por lo que debe evaluarse como una pieza de demostracion tecnica y no como un modelo listo para produccion. Los idiomas declarados son ingles y aleman.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino con LoRA |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | Q8_0 (GGUF publicado); el adaptador LoRA en safetensors sin cuantizar |
| Idiomas soportados | en, de |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (modelo fusionado Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 494 millones de parametros, y se ajusta mediante LoRA con rango r=16 y alpha=16, segun la model card. El entrenamiento se realizo con Unsloth en el FT Lab de la asignatura Senior IT Project de la Mediadesign Hochschule, bajo la etiqueta de tarea SFT (supervised fine-tuning). El autor incluye un `trainer_state.json` con el registro de entrenamiento, aunque los detalles concretos sobre el numero de tokens, la composicion del dataset o el uso de RLHF/DPO no se especifican en la informacion disponible.

El repositorio contiene dos artefactos: el adaptador LoRA puro en `lora-adapter/`, que debe cargarse sobre `unsloth/Qwen2.5-0.5B-Instruct` con PEFT o Unsloth, y `mdh-assistant.Q8_0.gguf`, una version fusionada y cuantizada a 8 bits para su uso directo en LM Studio o llama.cpp. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal ni modos de razonamiento extendido) mas alla del propio ajuste LoRA.

## Capacidades

- Generacion de texto conversacional en ingles y aleman, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Ajuste especifico orientado a tareas de asistencia academica o de estudiante, segun el nombre del modelo y el contexto del proyecto.
- Soporte de conversacion multi-turno en formato chat (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que permite desplegarlo en infraestructura de inferencia compatible con la API de Hugging Face.
- Capacidades de tool calling, agentes, vision, audio o modo thinking: no documentadas en la informacion disponible.
- Capacidades multilingues limitadas a los idiomas declarados (en, de); no se garantiza cobertura de otros idiomas.

## Casos de uso

- Demostracion docente de fine-tuning con LoRA: el adaptador sirve como ejemplo reproducible para ensenar el flujo SFT con Unsloth en un curso de ingenieria, cargandolo sobre el modelo base con PEFT.
- Prototipado rapido de asistentes conversacionales en local: la version GGUF Q8_0 permite ejecutar el modelo en LM Studio o llama.cpp sin infraestructura GPU dedicada, gracias a sus 494 millones de parametros.
- Pruebas de concepto de asistentes academicos en ingles y aleman: el ajuste puede evaluarse en dialogos de soporte a estudiantes dentro de un entorno controlado de laboratorio.
- Evaluacion comparativa de tecnicas de cuantizacion: al ofrecer el mismo modelo en safetensors (adaptador) y GGUF Q8_0, permite medir diferencias de calidad y latencia entre formatos.
- Integracion en pipelines de investigacion sobre eficiencia: su tamano reducido facilita experimentos de ablacion con recursos limitados, por ejemplo en una unica GPU consumer.
- Base para experimentos de adaptacion de dominio: el adaptador LoRA puede reutilizarse como punto de partida para nuevos ajustes sobre el mismo modelo base en otros dominios.

## Benchmarks y rendimiento

La model card unicamente reporta una puntuacion de desarrollo de 13/13 sobre un conjunto interno de evaluacion no descrito. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Benchmark | Resultado | Notas |
|---|---|---|
| Dev score interno | 13/13 | Conjunto propio no documentado; no comparable con benchmarks publicos |
| MMLU, HumanEval, GSM8K | no disponible | Sin datos publicados |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cuantizacion Q8_0 (el archivo GGUF completo cabe en ese rango); en precision completa, alrededor de 1 GB para los pesos en FP16.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Una RTX 3060, RTX 4060 o superior ejecutaria el modelo con holgura.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU mediante llama.cpp.
- Opciones de despliegue: LM Studio y llama.cpp para el GGUF; PEFT o Unsloth para cargar el adaptador sobre el modelo base; vLLM o TGI no estan documentados para este artefacto.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MDH-Student-Assistant | 494 M | no disponible | no disponible | Hugging Face (0 descargas) | LoRA sobre Qwen2.5-0.5B-Instruct, ejercicio academico |
| Qwen2.5-0.5B-Instruct | 494 M | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (modelo base ampliamente usado) | Modelo original de Alibaba, sin ajuste especifico |
| SmolLM2-360M-Instruct | 360 M | no disponible en esta ficha | no disponible en esta ficha | Hugging Face | Alternativa de tamano similar de Hugging Face; comparacion no verificada con datos de esta busqueda |

La comparacion cuantitativa de rendimiento entre estos modelos no esta disponible, ya que el unico dato publicado es el dev score interno de 13/13, no comparable con benchmarks estandar.

## Limitaciones y advertencias

- Modelo de muy pequeno tamano (494 M de parametros): capacidad de razonamiento, conocimiento factual y calidad de codigo limitadas en comparacion con modelos de mayor escala.
- Riesgo elevado de alucinacion, especialmente en dominios especializados o preguntas que requieran conocimiento actualizado.
- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido; debe contactarse con el autor o verificarse la licencia del modelo base antes de cualquier despliegue productivo.
- Cobertura linguistica restringida a ingles y aleman; el rendimiento en castellano no esta garantizado ni documentado.
- El unico benchmark reportado es un conjunto interno de 13 preguntas sin descripcion metodologica, por lo que no constituye evidencia solida de calidad.
- Proyecto academico sin mantenimiento declarado (cero descargas, creado y actualizado el mismo dia): no hay garantia de soporte, actualizaciones ni correccion de errores.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; debe aplicarse filtrado y supervision humana en cualquier uso con usuarios reales.
- El contexto maximo no se especifica en la ficha; se asume el del modelo base, pero no esta confirmado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/deeki26/MDH-Student-Assistant
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-0.5B-Instruct
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- PEFT (Hugging Face): https://github.com/huggingface/peft
- llama.cpp: https://github.com/ggml-org/llama.cpp
- LM Studio: https://lmstudio.ai
