# andyoneal/Gemma-4-31B-Offscript-LoRA

## Resumen

Gemma-4-31B-Offscript-LoRA es un adaptador LoRA de bajo rango desarrollado por el usuario andyoneal sobre el modelo base google/gemma-4-31B-it. Resuelve un problema concreto de los chats de rol y escritura creativa: cuando el usuario genera varias respuestas alternativas ("swipes") a un mismo mensaje, el modelo base tiende a repetir los mismos acontecimientos con distintas palabras. Offscript fuerza al modelo a explorar direcciones narrativas distintas manteniendo los ajustes de muestreo por defecto.

Se trata de un adaptador PEFT (no un modelo completo) publicado en formato safetensors y también convertido a GGUF para su uso con llama.cpp. El repositorio ocupa 1,2 GB y se apoya en el modelo base de 31B parámetros de Google, por lo que hereda su ventana de contexto, su arquitectura y sus capacidades multilingües, aunque el entrenamiento del adaptador se ha realizado únicamente en inglés.

Es relevante ahora porque llega como continuación del anterior Offscript 12B, con un método de entrenamiento nuevo y una mezcla de datos más amplia (prosa estilo novela, character cards y system prompts largos). Es un ejemplo de especialización mediante destilación de datos sintéticos sobre un modelo grande, con evaluación cuantitativa mediante un juez automático.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer google/gemma-4-31B-it |
| Parametros totales | No disponible (el alcance del recuento de parámetros no está verificado; no debe inferirse del tamaño del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base google/gemma-4-31B-it) |
| Tipos de cuantizacion | Adaptador en safetensors; GGUF q8_0 (260 MB) y GGUF f16 (490 MB) |
| Idiomas soportados | Inglés (en) para el adaptador; el modelo base puede tener más, no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) y GGUF (adapter) |

## Arquitectura y entrenamiento

El adaptador se aplica como LoRA sobre google/gemma-4-31B-it, cargado mediante `PeftModel.from_pretrained` en transformers o mediante `--lora` en llama.cpp. El entrenamiento emplea el dataset andyoneal/Offscript-31B-Lessons, descrito por el autor como destilación, con una mezcla de chats que incluye prosa estilo novela, character cards y system prompts largos. Parte de los datos proviene de Sonnet3.5-Charcard-Roleplay (dataset de Gryphe), aunque el ejemplo de la model card pertenece a un chat no usado en entrenamiento.

El método de entrenamiento es distinto al del Offscript 12B anterior, aunque el autor no detalla la técnica exacta. Se sabe que una versión temprana aplicada a mitad de intensidad y solo en las capas 20 a 59 no producía más variedad que el modelo base, lo que indica que el rango de capas e intensidad importan. La fuerza recomendada es 1.0.

## Capacidades

- Generación de texto orientada a rol y escritura creativa, con aumento de la divergencia entre respuestas alternativas a un mismo turno.
- Mantiene las capacidades del modelo base Gemma 4 31B (razonamiento general, código, matemáticas, visión multimodal según el pipeline `AutoModelForImageTextToText` usado en el ejemplo), aunque el adaptador solo se ha entrenado para la tarea de rol.
- Compatible con el modo thinking del modelo base: funciona, pero según el autor aporta aproximadamente la mitad de la mejora en variedad.
- Respeta los ajustes de muestreo nativos de Gemma: temperatura 1.0, top-k 64, top-p 0.95.
- Compatible con llama.cpp (GGUF) y con transformers + PEFT.

## Casos de uso

- Escritura de rol interactivo con múltiples swipes: utilizar el modelo con el adaptador activo permite que cada respuesta alternativa plantee una situación distinta, evitando que el usuario reciba la misma escena reformulada.
- Novelas interactivas y storytelling ramificado: dar al autor varias continuaciones realmente divergentes para elegir la dirección de la trama.
- Simuladores conversacionales con personajes (character cards): con system prompts largos el adaptador reduce del 86% al 35% la tasa de swipes redundantes según el juez, lo que mejora la experiencia de juego.
- Generación de variantes en pipelines creativos: en lugar de ejecutar el modelo base varias veces para obtener diversidad, un único muestreo con Offscript a temperatura estándar produce salidas divergentes.
- Chats largos de rol (más de 15 turnos): el adaptador mantiene la divergencia en conversaciones extensas (76% a 24% según la evaluación del autor).
- Despliegue local en cuantización 4-bit (MLX): el adaptador conserva su efecto sobre una base cuantizada (81% a 40%), útil para entornos de consumo con memoria limitada.
- Experimentación en investigación: caso de estudio de cómo un adaptador de bajo rango puede modificar el comportamiento estilístico/estructural de un modelo grande sin reentrenarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica una evaluación interna con un juez automático (Claude Haiku 5.5) sobre pares de swipes, midiendo el porcentaje de pares en los que ambos dejan al usuario en la misma situación (menor es mejor):

| Test | Stock | Offscript |
|---|--:|--:|
| 80 chats nuevos | 87% | 44% |
| 20 chats con preset de rol largo | 86% | 35% |
| 12 chats largos, turno 15 | 76% | 24% |
| 12 chats sobre base 4-bit (MLX) | 81% | 40% |
| 32 chats con thinking activado | 87% | 64% |

El propio autor advierte que es la opinión de un solo juez y que conviene fiarse más de la diferencia que de las cifras exactas. Los números del Offscript 12B no son comparables porque usan chats distintos.

## Requisitos de hardware

- El repositorio ocupa 1,2 GB; el adaptador GGUF q8_0 pesa 260 MB y el f16 490 MB.
- Para inferencia se necesita cargar el modelo base gemma-4-31B-it en cuantización (por ejemplo Q4_K_M en GGUF o bfloat16 en transformers), más el adaptador. El modelo base en bf16 no cabe en GPUs de consumo.
- GPU recomendadas para el base en precisión alta: A100 80 GB o H100; con cuantización Q4 puede caber en GPUs de 24-48 GB (RTX 4090, A6000) con suficiente margen, aunque no se proporcionan cifras exactas de VRAM.
- También se ha probado en base 4-bit con MLX, lo que sugiere viabilidad en equipos Apple Silicon de gama alta.
- Opciones de despliegue: llama.cpp (`llama-server -m gemma-4-31B-it-Q4_K_M.gguf --lora offscript-31b-q8_0.gguf`) y transformers + PEFT (`PeftModel.from_pretrained`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tamaño | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-Offscript-LoRA | google/gemma-4-31B-it | LoRA sobre 31B | Variedad en swipes de rol | Apache 2.0 | Hugging Face |
| Gemma-4-12B-Offscript-LoRA | google/gemma-4-12B-it | LoRA sobre 12B | Variedad en swipes de rol | No disponible en la información | Hugging Face |
| google/gemma-4-31B-it (base) | — | 31B | Modelo generalista | No disponible en la información | Hugging Face |

No hay más modelos comparables descritos en la información proporcionada. El 12B es el predecesor directo; el autor indica que sus métricas no son comparables con las del 31B por usar chats distintos. Como referencia, el modelo base sirve como línea de control en la tabla de evaluación.

## Limitaciones y advertencias

- Sesgos: no se documentan; al ser un LoRA, hereda los sesgos de google/gemma-4-31B-it.
- Riesgo de alucinación: no evaluado para esta ficha; al ser un adaptador especializado en rol, no está validado para tareas factuales.
- Idioma: el adaptador se ha entrenado solo en inglés; su efecto en otros idiomas no está verificado.
- Licencia: Apache 2.0 según la model card; conviene verificar que la licencia del modelo base permita el uso comercial en el caso concreto.
- El autor advierte de que bajar la fuerza del adaptador a 0.5 puede anular su efecto (una versión temprana a media fuerza no superaba al base).
- El modo thinking funciona pero reduce aproximadamente a la mitad la ganancia en variedad.
- El coste del adaptador, según el autor, incluye "menos preguntas" (la información sobre este punto está truncada en la model card); conviene revisar la model card completa antes de producción.
- Los datos de evaluación provienen de un único juez automático; no hay validación humana publicada.
- El recuento de parámetros no está verificado y no debe deducirse del tamaño del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/andyoneal/Gemma-4-31B-Offscript-LoRA
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Predecesor Offscript 12B: https://huggingface.co/andyoneal/Gemma-4-12B-Offscript-LoRA
- Dataset de entrenamiento: https://huggingface.co/datasets/andyoneal/Offscript-31B-Lessons
- Dataset del ejemplo de la model card: https://huggingface.co/datasets/Gryphe/Sonnet3.5-Charcard-Roleplay
