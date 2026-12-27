# BritosHD/texto-a-figuras-lora

## Resumen

`BritosHD/texto-a-figuras-lora` es un adaptador LoRA en español que convierte instrucciones de texto en programas cortos de un lenguaje de dominio específico (DSL) que dibuja figuras sobre un tablero de 6x6. Lo publica el usuario BritosHD como proyecto universitario, y se aplica sobre el modelo base `Qwen/Qwen3.5-0.8B` mediante PEFT. El formato de salida es texto plano, una instrucción por línea con la estructura `FIGURA COLOR X Y TAMAÑO`; por ejemplo, la entrada "Círculo rojo tamaño 3 en (0,3)" produce `CIRCLE RED 0 3 3`.

El adaptador es deliberadamente pequeño y acotado: se entrenó con 960 ejemplos de escenas de 1 a 3 figuras (círculo, cuadrado o triángulo) en cuatro colores (rojo, azul, verde, amarillo). Es relevante como ejemplo reproducible de ajuste fino con LoRA sobre un modelo de menos de mil millones de parámetros, empaquetado a la vez en safetensors para PEFT y en GGUF para llama.cpp y wllama, con una licencia permisiva Apache 2.0 y un tamaño de repositorio de 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-0.8B |
| Parametros totales | 10,8 millones de parametros en el adaptador (base aproximadamente 0,8B, no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada en la informacion) |
| Tipos de cuantizacion | GGUF F16 (`lora-dsl-f16.gguf`) y safetensors sin cuantizar (`adapter_model.safetensors`) |
| Idiomas soportados | Español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT) y GGUF (adaptador para llama.cpp/wllama) |

## Arquitectura y entrenamiento

Adaptador LoRA con rango r = 16, alpha = 32 y dropout = 0,05 aplicado a todas las capas lineales del modelo base `Qwen/Qwen3.5-0.8B`, lo que suma 10,8 millones de parámetros entrenables. El entrenamiento usó 960 ejemplos durante 3 épocas con una tasa de aprendizaje de 2e-4. Se fijó un mensaje de sistema concreto ("Convertí la descripción de la escena en un programa del DSL de dibujo.") y se desactivó el modo de razonamiento (`enable_thinking=False`), por lo que las etiquetas think del modelo base no se emplean en inferencia.

La tarea es una traducción estructurada de lenguaje natural a un DSL de dibujo: cada línea de salida describe figura, color, coordenada X, coordenada Y y tamaño dentro de un tablero de 6x6. El adaptador se distribuye en tres archivos: `adapter_model.safetensors`, `adapter_config.json` y `lora-dsl-f16.gguf`. Este último está pensado para cargarse como adaptador LoRA en llama.cpp y wllama.

## Capacidades

- Generación de texto estructurado en un DSL de dibujo a partir de instrucciones en español.
- Traducción de entidades de una escena (figura, color, tamaño y posición) a comandos `FIGURA COLOR X Y TAMAÑO`.
- Producción de programas de varias líneas cuando la escena contiene entre 1 y 3 figuras.
- Soporte de únicamente tres figuras: círculo, cuadrado y triángulo.
- Cuatro colores reconocidos: rojo, azul, verde y amarillo.
- Coordenadas y tamaños dentro de un tablero de 6x6.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente.
- No se documentan capacidades de visión, audio ni razonamiento en modo thinking en este adaptador.

## Casos de uso

- Generación de programitas de dibujo en clase o talleres: el adaptador convierte un enunciado en español en el programa del DSL que el alumno puede revisar y ejecutar en un tablero de 6x6, con una tasa de acierto alto dentro del dominio entrenado.
- Prototipos de editores gráficos por voz o texto: serviría de puente entre un campo de texto en español y un conjunto mínimo de primitivas geométricas, siempre que las escenas se limiten a 1-3 figuras de las tres formas y cuatro colores contemplados.
- Pipeline de evaluación de modelos pequeños: el modelo es un ejemplo reproducible para medir acierto exacto por escena y acierto por instrucción en un dominio cerrado, con particiones de dev y test documentadas.
- Integración en entornos ligeros y offline mediante wllama o llama.cpp: al ser un LoRA pequeño y tener versión GGUF, puede cargarse sobre el modelo base en dispositivos con recursos muy limitados.
- Pruebas de generalización y parafraseado: el propio autor publica una partición de instrucciones redactadas de forma distinta a la de entrenamiento (50 ejemplos), útil para estudiar el impacto del formato de entrada en modelos ajustados.
- Base didáctica de ajuste fino con LoRA o QLoRA: configuración y resultados públicos para enseñar cómo se obtiene un adaptador que sigue una especificación estricta.
- Conversión de formularios o briefings de escena a comandos deterministas: únicamente con esquemas predefinidos dentro del dominio de figuras admitidas.
- Generación de plantillas para tests: crear programas DSL etiquetados a partir de instrucciones controladas.

## Benchmarks y rendimiento

Accuracy medida por el autor como porcentaje de escenas idénticas a la referencia:

| Partición | Ejemplos | Accuracy |
|---|---|---|
| Dev | 120 | 100 % |
| Test | 120 | 95,8 % |
| Instrucciones muy distintas a las de entrenamiento | 50 | 40 % |

No se publican resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 10,8 millones de parámetros; el peso efectivo en disco del repositorio es de 0,1 GB. La VRAM depende principalmente del modelo base Qwen3.5-0.8B y de su cuantización, no del adaptador.
- Modelo base aproximado de 0,8B de parámetros: cabe holgadamente en GPUs de consumo (RTX 3060/4060/4090, entre otras), aunque no se especifica cuantización exacta ni mediciones.
- Opciones de despliegue: PEFT con safetensors y llama.cpp o wllama con `lora-dsl-f16.gguf`.
- Latencia y throughput: no disponibles. No se publican mediciones.

## Comparativa con modelos similares

No se han publicado comparativas con otros adaptadores o modelos en la información disponible. Como referencia de categoría:

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BritosHD/texto-a-figuras-lora | LoRA sobre Qwen3.5-0.8B | 10,8M (adaptador) | No disponible | 95,8 % accuracy exacta en test (120 ejemplos) | Apache 2.0 | Hugging Face (0 descargas) |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Dominio muy restringido: entrenado con escenas de 1 a 3 figuras (círculo, cuadrado o triángulo) y solo cuatro colores. Fuera de eso, el propio autor indica que falla mucho más.
- Caída notable con instrucciones redactadas de forma distinta a la de entrenamiento: 40 % de accuracy en la partición de 50 ejemplos frente al 95,8 % en test.
- Coordenadas y tamaños limitados a un tablero de 6x6.
- Requiere respetar el mensaje de sistema concreto y desactivar el modo de razonamiento (`enable_thinking=False`); usarlo de otra forma no está validado.
- El adaptador no es un modelo autónomo: necesita cargarse sobre `Qwen/Qwen3.5-0.8B`. La calidad y los límites del base (sesgos, riesgo de alucinación, idiomas) se heredan.
- Licencia Apache 2.0 permite uso comercial, pero el modelo está publicado con 0 descargas y 0 likes: sin validación de terceros ni soporte.
- La información de contexto y de cuantizaciones del modelo base no está detallada en la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/BritosHD/texto-a-figuras-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B (referenciado en la etiqueta `base_model`, no verificado)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
