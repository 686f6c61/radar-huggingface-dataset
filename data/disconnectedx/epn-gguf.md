# Disconnectedx/epn-gguf

## Resumen

ePn es un asistente de documentación para ePhone distribuido como modelos GGUF cuantizados por Disconnectedx. Consiste en dos ajustes finos mediante LoRA sobre modelos base de Qwen: ePn 0.5 parte de Qwen2.5-0.5B-Instruct y ePn 1.5 parte de Qwen2.5-1.5B-Instruct. Su propósito es responder preguntas sobre ePhone (instalación, teléfonos compatibles, motores, copias de seguridad, solución de problemas) directamente desde la documentación del proyecto.

La relevancia de estos modelos radica en su despliegue totalmente local en el navegador mediante wllama (llama.cpp compilado a WebAssembly, con WebGPU cuando está disponible), sin dependencia de servicios en la nube ni cuentas de usuario. El modelo de menor tamaño (0.5) actúa como alternativa rápida cuando el dispositivo no puede ejecutar el de 1.5 con fluidez. Ambos se entrenaron con 167 pares de preguntas y respuestas en inglés, con el objetivo de fijar la voz del asistente y su comportamiento de rechazo ante temas fuera de la documentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5), ajustado con LoRA |
| Parametros totales | 494.032.768 (ePn 0.5); ePn 1.5 no disponible en metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No especificada en la model card; el ejemplo de uso carga con n_ctx=2048 |
| Tipos de cuantizacion | Q4_K_M (ambos ficheros); el repo incluye pesos convertidos a GGUF f16 antes de cuantizar |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Detalles adicionales de los ficheros: `ePn-1.5-Q4_K_M.gguf` ocupa aproximadamente 1,0 GB y `ePn-0.5-Q4_K_M.gguf` aproximadamente 0,4 GB. El tamano total del repositorio es de 1,4 GB.

## Arquitectura y entrenamiento

Ambos modelos son ajustes finos con LoRA de rango 16 sobre la linea Qwen2.5-Instruct. En el caso de ePn 0.5 se aplico sobre todas las capas del transformer de Qwen2.5-0.5B-Instruct. En ePn 1.5 se aplico solo sobre las 8 capas superiores de Qwen2.5-1.5B-Instruct, dejando congeladas las 20 capas inferiores, que se almacenaron en int8 durante el entrenamiento en CPU para ajustarse a 8 GB de RAM; posteriormente el adaptador se fusiono de nuevo en el modelo base en bf16 antes de la exportacion.

El entrenamiento se realizo con PyTorch en CPU (aritmetica fp32, micro-lote 1, acumulacion de gradientes 8, sin gradient checkpointing), durante 2 epocas para ePn 1.5 y 3 epocas para ePn 0.5. Los datos fueron 167 pares de preguntas y respuestas naturales escritos especificamente para ePhone, cubriendo instalacion, telefonos soportados, RAM, marcas, copias de seguridad, solucion de problemas, motores, QuantumOS y rechazos. El ajuste no pretende memorizar los hechos de ePhone, sino ensenar el tono del asistente y el comportamiento ante temas desconocidos. En tiempo de ejecucion, el sitio web inyecta en el prompt de sistema las secciones de documentacion con mayor coincidencia. Tras el ajuste, los adaptadores se fusionaron en los modelos base, se convirtieron a GGUF f16 con llama.cpp y se cuantizaron a Q4_K_M. La plantilla de chat es la plantilla ChatML estandar de Qwen2.5 incrustada en el GGUF.

## Capacidades

- Generacion de texto conversacional en ingles orientada a preguntas y respuestas sobre la documentacion de ePhone.
- Comportamiento de rechazo entrenado: el modelo debe indicar explicitamente cuando una pregunta queda fuera de la documentacion y no inventar pasos, tamanos, versiones ni enlaces.
- Respuestas breves y naturales ajustadas al estilo definido en el prompt de sistema.
- Ejecucion 100 % local en el navegador mediante wllama (WebAssembly y WebGPU) y mediante llama.cpp en otros entornos.
- Compatibilidad con el formato ChatML de Qwen2.5.
- No se documentan capacidades de tool calling ni function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento (etiquetas think).

## Casos de uso

- Asistente embebido en la documentacion web de ePhone: el sitio carga el GGUF directamente en el navegador con wllama y responde preguntas de los usuarios sobre instalacion o seleccion de telefono sin enviar datos a un servidor.
- Ayuda sobre seleccion de dispositivo: el modelo acompaña al usuario a decidir que telefono es compatible segun RAM, marca y requisitos recogidos en la documentacion, con el sistema inyectando las secciones relevantes en el prompt.
- Guia de copias de seguridad y restauracion: conversacion multi-turno con preguntas sobre como crear o restaurar copias, sirviendose de la documentacion como contexto de sistema.
- Solucion de problemas basicos: respuestas rapidas ante fallos comunes, con rechazo explicito de procedimientos no documentados para evitar instrucciones inventadas.
- Asistente de respaldo para dispositivos modestos: ePn 0.5 Q4_K_M (unos 0,4 GB) puede cargarse en portatiles o dispositivos con pocos recursos donde el modelo de 1,5 GB resulta demasiado lento en CPU.
- Demo o entorno sin conectividad: al ejecutarse en WebAssembly con los pesos locales, permite responder en entornos aislados o con restricciones de privacidad donde no se admite backend en la nube.
- Base de adaptacion a otra documentacion: los scripts y el enfoque LoRA (167 pares, fusion de adaptador, exportacion a GGUF) sirven como plantilla para crear asistentes sobre conjuntos de documentacion pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/tamano en disco: aproximadamente 0,4 GB para ePn-0.5-Q4_K_M.gguf y aproximadamente 1,0 GB para ePn-1.5-Q4_K_M.gguf en cuantizacion Q4_K_M.
- Al ejecutarse con wllama en el navegador, el peso recae sobre la memoria del dispositivo y la CPU o la GPU accesible por WebGPU; el autor recomienda WebGPU cuando este disponible.
- Cabe en cualquier GPU de consumo con 4 GB o menos de presupuesto para pesos (por ejemplo, GTX 1650 4 GB, RTX 3050 6 GB, RTX 4090, etc.); el cuello de botella en navegador es mas la latencia de WebAssembly/WebGPU que la memoria.
- Opciones de despliegue: wllama (llama.cpp en WebAssembly/WebGPU), llama.cpp, Ollama y cualquier runtime compatible con GGUF.
- Entrenamiento: el autor ajusto ePn 1.5 en CPU con 8 GB de RAM almacenando las capas inferiores congeladas en int8; el ajuste de ePn 0.5 es aun mas ligero.
- Latencia y throughput: no se publican valores concretos; el autor indica que ePn 1.5 es mas lento en CPU y que ePn 0.5 es la opcion rapida de respaldo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea/rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ePn 0.5 (Disconnectedx) | 494 M | No especificada (ejemplo con n_ctx=2048) | Asistente de docs de ePhone, ingles | Apache 2.0 | GGUF en Hugging Face |
| ePn 1.5 (Disconnectedx) | No disponible en metadatos (base Qwen2.5-1.5B-Instruct) | No especificada | Asistente de docs de ePhone, ingles, mas preciso que ePn 0.5 segun el autor | Apache 2.0 | GGUF en Hugging Face |
| Qwen2.5-0.5B-Instruct | 0,49 B | 32K (ficha oficial de Qwen2.5) | Asistente generalista; base de ePn 0.5 | Apache 2.0 | Safetensors y cuantizaciones en Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5 B (aprox.) | 32K (ficha oficial de Qwen2.5) | Asistente generalista; base de ePn 1.5 | Apache 2.0 | Safetensors y cuantizaciones en Hugging Face |

No se han encontrado en la informacion disponible otros modelos ajustados especificamente para documentacion de un proyecto ejecutables en navegador con los que comparar directamente.

## Limitaciones y advertencias

- Al ser modelos pequenos (0,5 B y 1,5 B), pueden equivocarse, repetirse o omitir detalles; el autor recuerda que las paginas de documentacion son la fuente de verdad.
- Idiomas: solo ingles; no hay soporte multilingue verificado.
- Riesgo de alucinacion relevante en un asistente de documentacion, mitigado parcialmente por el entrenamiento de rechazo y la inyeccion de secciones de documentacion en el prompt de sistema, pero no eliminado.
- ePn 0.5 es un respaldo deliberadamente menos preciso; no debe usarse cuando se requiera maxima exactitud.
- La longitud de contexto no esta declarada formalmente en la model card; el unico valor de referencia es n_ctx=2048 en el ejemplo de carga, por lo que pasar de ese valor no esta validado por el autor.
- La cobertura de conocimiento esta limitada a lo incluido en la documentacion de ePhone y a los 167 pares de entrenamiento; fuera de ese dominio el modelo debe rechazar.
- Licencia Apache 2.0, heredada de los modelos base de Qwen2.5 (Qwen team, Alibaba Cloud); sin restricciones adicionales conocidas para uso comercial.
- No se publican benchmarks ni evaluaciones cuantitativas, por lo que el rendimiento real frente a los modelos base no esta medido de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Disconnectedx/epn-gguf
- Repositorio de ePhone: https://github.com/ePhone-ios/ePhone
- wllama (llama.cpp en WebAssembly): https://github.com/ngxson/wllama
- Modelo base ePn 0.5: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Modelo base ePn 1.5: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
