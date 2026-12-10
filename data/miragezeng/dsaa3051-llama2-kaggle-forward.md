# MirageZENG/dsaa3051-llama2-kaggle-forward

## Resumen

MirageZENG/dsaa3051-llama2-kaggle-forward es un adaptador LoRA (entrenado con QLoRA de 4 bits) sobre el modelo base meta-llama/Llama-2-7b-chat-hf. Lo publica el usuario MirageZENG como parte de una asignatura academica (DSAA3051, Assignment 3) y no como un modelo de proposito general. El adaptador implementa la direccion "forward" del paradigma de instruction backtranslation descrito por Li et al. (2024): dado un par instruccion-respuesta, se entrena al modelo para generar la respuesta a partir de la instruccion.

El interes tecnico es acotado: se trata de un artefacto educativo que demuestra el flujo de QLoRA sobre Llama 2 con un dataset pequeno, no de un modelo con benchmarks publicados. El repositorio pesa unos 0,1 GB (solo los pesos del adaptador, no el modelo base), tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026. Cualquier uso en produccion requeriria descargar aparte el modelo base de Meta y aceptar su licencia.

No hay informacion sobre el dataset de entrenamiento, el numero de pasos, los hiperparametros ni las metricas obtenidas mas alla de la referencia a un fichero training_receipt.json mencionado en la model card. La ficha que sigue refleja exclusivamente lo que consta en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) con adaptador LoRA/PEFT |
| Parametros totales | 7B en el modelo base; el adaptador LoRA no declara su numero de parametros (no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (heredada de Llama 2 7B chat) |
| Tipos de cuantizacion | Entrenamiento en 4 bits (QLoRA); el adaptador se distribuye en safetensors, compatible con carga en fp16/bf16/8-bit/4-bit |
| Idiomas soportados | no disponible (los de Llama 2: principalmente ingles) |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es Llama 2 7B chat, un transformer decoder-only con atencion causal, 32 capas, dimension oculta 4096 y 32 cabezas de atencion, preentrenado por Meta con 2 billones de tokens y posteriormente alineado con RLHF. Sobre el se aplica un adaptador LoRA entrenado en QLoRA de 4 bits, lo que congela los pesos originales y solo actualiza matrices de bajo rango inyectadas en las capas de atencion y MLP.

El entrenamiento sigue el esquema de instruction backtranslation de Li et al. (2024, arXiv:2308.06259): el adaptador "forward" aprende a mapear instruccion a respuesta. No consta el numero de ejemplos, el rango del LoRA, la tasa de aprendizaje ni el numero de epochs; la model card remite a un fichero training_receipt.json del repositorio para los ajustes reales y las metricas. No se documenta ninguna innovacion arquitectonica adicional.

## Capacidades

- Generacion de texto condicionada a instrucciones, en la direccion instruccion a respuesta.
- Razonamiento basico y respuesta conversacional heredados de Llama 2 chat.
- Generacion de codigo y matematicas a nivel del modelo base (sin ajuste especifico documentado).
- Soporte multilingue limitado al del modelo base (principalmente ingles).
- No se documenta soporte de tool calling ni function calling.
- No se documenta modo thinking, vision ni audio.
- No se documenta soporte de agentes ni razonamiento multi-paso especifico.

## Casos de uso

- Experimentacion academica: reproducir el pipeline de instruction backtranslation de Li et al. sobre Llama 2 con QLoRA, usando el adaptador como punto de partida para comparar la direccion forward frente a la backward.
- Docencia y formacion: ilustrar en un curso de IA como se publica y se carga un adaptador PEFT sobre un modelo base con licencia restringida.
- Prototipado de asistentes conversacionales en ingles: cargar el adaptador sobre Llama 2 7B chat para generar respuestas a instrucciones simples en entornos de prueba sin requisitos de produccion.
- Generacion de pares sinteticos: usar el adaptador para producir respuestas candidatas a instrucciones y filtrarlas despues, como paso intermedio en la construccion de datasets de instrucciones.
- Evaluacion comparativa de adaptadores: medir la degradacion o mejora frente al modelo base en tareas de instruccion con un conjunto de validacion propio.
- Investigacion sobre QLoRA: analizar el efecto del entrenamiento en 4 bits sobre la calidad de las respuestas en un modelo de 7B con recursos limitados.
- Base para fine-tuning posterior: reutilizar el adaptador como inicializacion en experimentos de ajuste con datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 14 GB en fp16 para el modelo base de 7B; unos 4-5 GB en cuantizacion 4-bit (GGUF Q4_K_M o GPTQ/AWQ 4-bit) mas el adaptador.
- GPU recomendadas: A100 40/80 GB o H100 para fp16 con contexto completo; RTX 4090 (24 GB) para fp16 o 8-bit; RTX 3090/4080 (16-24 GB) para fp16 con contexto reducido.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores usando cuantizacion 4-bit.
- Opciones de despliegue: transformers + peft (carga del adaptador), llama.cpp/Ollama (requiere fusionar el adaptador o convertir a GGUF), vLLM y TGI (soporte de adaptadores LoRA en algunos casos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MirageZENG/dsaa3051-llama2-kaggle-forward | 7B (base) + LoRA | 4096 | llama2 | Hugging Face, 0 descargas |
| meta-llama/Llama-2-7b-chat-hf | 7B | 4096 | llama2 | Hugging Face, ampliamente usado |
| Mistral-7B-Instruct-v0.2 | 7B | 32768 | Apache 2.0 | Hugging Face |
| Zephyr-7B-beta | 7B | 4096 | MIT | Hugging Face |

El adaptador no aporta mejoras documentadas frente al modelo base ni frente a alternativas de 7B con licencias mas permisivas; su valor es exclusivamente educativo.

## Limitaciones y advertencias

- Artefacto academico sin evaluacion publicada; no apto para produccion sin validacion propia.
- Riesgo de alucinacion inherente a Llama 2 7B chat, sin mitigaciones documentadas.
- Sesgos del modelo base (principalmente ingles, datos web de 2023) sin analisis adicional.
- Contexto limitado a 4096 tokens, insuficiente para documentos largos.
- Licencia Llama 2 con restricciones: uso comercial permitido con condiciones (menos de 700 millones de usuarios mensuales, atribucion, aceptacion de la licencia) y prohibiciones especificas.
- Requiere descargar el modelo base de Meta por separado y aceptar su licencia.
- No se documentan idiomas soportados ni calidad en castellano.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de uso o validacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/MirageZENG/dsaa3051-llama2-kaggle-forward
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Paper de instruction backtranslation: https://arxiv.org/abs/2308.06259
- Licencia Llama 2: https://ai.meta.com/llama/license/
