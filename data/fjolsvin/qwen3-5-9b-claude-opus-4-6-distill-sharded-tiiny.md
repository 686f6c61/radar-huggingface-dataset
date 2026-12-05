# fjolsvin/Qwen3.5-9B-Claude-Opus-4.6-Distill-sharded-tiiny

## Resumen

Qwen3.5-9B-Claude-Opus-4.6-Distill-sharded-tiiny es un fine-tune de razonamiento derivado de Qwen/Qwen3.5-9B, desarrollado originalmente por Empero AI y reempaquetado por el usuario fjolsvin para su importacion en dispositivos Tiiny Pocket con TiinyOS. El modelo ensena al base a producir cadenas de pensamiento detalladas dentro de etiquetas think antes de emitir la respuesta final, mediante destilacion de trazas de razonamiento de Claude Opus 4.6 y de Qwen3.5.

La relevancia de esta variante concreta es de ingenieria de empaquetado: el autor anade 333 tensores del modulo visual del modelo base (0,91 GB) que la fuente original no incluia, convierte 379 tensores de F16 a BF16 y divide los pesos en cuatro shards de como maximo 5 GB para que el importador del dispositivo los acepte. El resultado es un modelo multimodal image-text-to-text de 9.409.813.744 parametros, con licencia Apache 2.0 y pesos en safetensors.

El modelo esta pensado para tareas de razonamiento paso a paso, matematicas y problemas que requieren descomposicion explicita, con soporte declarado unicamente para ingles. Su verificacion en hardware Tiiny Pocket reporta 5 de 5 pruebas de humo superadas, un TTFT de 2,94 s y una decodificacion de 17,6 tok/s a 3.725 tokens de prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), con modulo visual anadido del base |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenamiento con max sequence length de 4096) |
| Tipos de cuantizacion | GGUF disponible en empero-ai/Qwen3.5-9B-Claude-Opus-4.6-Distill-GGUF; pesos principales en BF16 y F16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (4 shards de maximo 5 GB; 379 tensores en BF16, resto segun origen) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer decoder-only de aproximadamente 9,4 mil millones de parametros. El fine-tune se realizo con QLoRA de 4 bits (rango 64, alpha 128) sobre el base, con atencion SDPA, optimizador Paged AdamW de 8 bits, learning rate de 1e-4 con schedule coseno, batch efectivo de 8 y longitud maxima de secuencia de 4096. El entrenamiento duro unas 4,5 horas en una RTX 5090 de 32 GB, con 3 epocas y seleccion del mejor checkpoint en la epoca 2 (eval loss 0,4809, eval token accuracy 0,8615).

Los datos de entrenamiento suman 12.840 ejemplos procedentes de cuatro datasets: nohurry/Opus-4.6-Reasoning-3000x-filtered (2.326), Jackrong/Qwen3.5-reasoning-700x (633), TeichAI/claude-4.5-opus-high-reasoning-250x (250) y Roman1111111/claude-opus-4.6-10000x (9.631). Todos siguen formatos de traza de razonamiento con etiquetas think, lo que constituye la innovacion principal: destilar el estilo de pensamiento paso a paso de modelos mayores en un modelo de 9B. El reempaquetado de fjolsvin anade el modulo visual del base (model.visual.*, 333 tensores) y ajusta tokenizer y preprocessors para habilitar la pipeline image-text-to-text.

## Capacidades

- Generacion de texto y razonamiento paso a paso dentro de etiquetas think antes de la respuesta final.
- Razonamiento matematico y resolucion de problemas con descomposicion explicita (probabilidad, aritmetica, logica).
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a los tensores visuales anadidos del base.
- Conversacion multi-turno con plantilla de chat estilo ShareGPT/messages.
- Capacidad de seguir instrucciones de sistema que definen el estilo de razonamiento.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el modo de pensamiento encadenado es la base para ello.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Tutoria matematica paso a paso: el modelo expone su cadena de razonamiento en etiquetas think, lo que permite mostrar al estudiante el proceso completo de resolucion de un problema de probabilidad o algebra, no solo el resultado.
- Generacion de explicaciones tecnicas auditables: en entornos donde se requiere revisar el razonamiento antes de aceptar una respuesta, la separacion entre pensamiento y respuesta final facilita la validacion por parte de un revisor humano.
- Prototipado en dispositivos de borde: la verificacion en Tiiny Pocket (TTFT 2,94 s, 17,6 tok/s de decodificacion) demuestra viabilidad para asistentes locales con NPU compartida al 29%.
- Analisis de imagenes con explicacion: al incorporar el modulo visual del base, puede describir o razonar sobre una imagen y justificar su conclusion, util en inspeccion visual asistida.
- Generacion de datasets de razonamiento: sus trazas en etiquetas think sirven como material para destilar o aumentar datos de entrenamiento de modelos menores.
- Educacion y divulgacion en ingles: respuestas conversacionales con justificacion detallada para plataformas de aprendizaje automatico de idioma ingles.
- Evaluacion comparativa de destilacion: caso de estudio para investigadores que miden cuanto del estilo de razonamiento de Claude Opus 4.6 se transfiere a un modelo de 9B mediante QLoRA con 12.840 ejemplos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento son los de entrenamiento y la verificacion en dispositivo:

| Metrica | Valor |
|---|---|
| Eval loss (epoca 2, mejor) | 0,4809 |
| Eval token accuracy (epoca 2) | 0,8615 |
| Eval entropy (epoca 2) | 0,434 |
| Pruebas de humo en Tiiny Pocket | 5/5 superadas |
| TTFT a 3.725 tokens de prompt | 2,94 s |
| Prefill | 1.269,2 tok/s |
| Decodificacion | 17,6 tok/s |
| Uso de NPU | 29% |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18,8 GB solo de pesos, mas overhead de activaciones y KV cache; en la practica se recomienda 24 GB o mas.
- Cuantizacion GGUF disponible en el repo de Empero AI, lo que permite reducir requisitos por debajo de 8 GB en configuraciones Q4.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 5090 (32 GB) para precision completa; RTX 4090 (24 GB) es ajustada en BF16.
- Cabe en GPU de consumo con cuantizacion GGUF (Q4/Q5) en tarjetas de 8-12 GB; en BF16 requiere gama alta.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp u Ollama con los GGUF del repo de Empero AI, y endpoints compatibles segun los tags.
- Latencia y throughput: en Tiiny Pocket, 17,6 tok/s de decodificacion y 1.269,2 tok/s de prefill; en GPU dedicada no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-9B-Claude-Opus-4.6-Distill-sharded-tiiny | 9,41 B | no disponible | Apache 2.0 | Fine-tune de razonamiento con modulo visual anadido y sharding para Tiiny |
| Qwen/Qwen3.5-9B (base) | ~9,4 B | no disponible | Apache 2.0 | Modelo original sin destilacion de razonamiento; referencia de partida |
| empero-ai/Qwen3.5-9B-Claude-Opus-4.6-Distill | ~9,4 B | no disponible | Apache 2.0 | Version fuente, solo texto, sin sharding ni tensores visuales |
| Claude Opus 4.6 (profesor) | no disponible | no disponible | propietaria | Modelo cerrado del que se destilaron las trazas; no comparable en despliegue local |

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion inherente a los modelos destilados de razonamiento: las trazas en etiquetas think pueden contener pasos plausibles pero incorrectos que conduzcan a respuestas erroneas.
- La longitud de contexto real no se especifica; el entrenamiento uso secuencias de 4096 tokens, por lo que contextos mayores pueden degradar la calidad.
- La destilacion se realizo con solo 12.840 ejemplos y 3 epocas, un volumen pequeno que puede limitar la generalizacion frente al profesor.
- El modulo visual se anadio por grafting del base sin entrenamiento especifico de vision en el fine-tune; su calidad multimodal puede ser inferior a la de modelos vision-language entrenados de forma nativa.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones de los datasets de destilacion y del modelo base.
- El reempaquetado altera el formato de pesos (F16 a BF16, sharding); conviene validar el comportamiento numerico antes de usarlo en produccion.
- No hay benchmarks publicados que respalden las afirmaciones de calidad del razonamiento; la evaluacion debe hacerse con pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fjolsvin/Qwen3.5-9B-Claude-Opus-4.6-Distill-sharded-tiiny
- Modelo fuente de Empero AI: https://huggingface.co/empero-ai/Qwen3.5-9B-Claude-Opus-4.6-Distill
- Cuantizaciones GGUF: https://huggingface.co/empero-ai/Qwen3.5-9B-Claude-Opus-4.6-Distill-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset nohurry/Opus-4.6-Reasoning-3000x-filtered: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Dataset Jackrong/Qwen3.5-reasoning-700x: https://huggingface.co/datasets/Jackrong/Qwen3.5-reasoning-700x
- Dataset TeichAI/claude-4.5-opus-high-reasoning-250x: https://huggingface.co/datasets/TeichAI/claude-4.5-opus-high-reasoning-250x
- Dataset Roman1111111/claude-opus-4.6-10000x: https://huggingface.co/datasets/Roman1111111/claude-opus-4.6-10000x
- Sitio de Empero AI: https://empero.org
