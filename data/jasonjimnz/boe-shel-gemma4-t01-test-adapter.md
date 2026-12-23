# jasonjimnz/BOE-SHEL-gemma4-t01-test-adapter

## Resumen

BOE-SHEL-gemma4-t01-test-adapter es un adaptador LoRA publicado por el usuario jasonjimnz sobre el modelo base google/gemma-4-26B-A4B-it. Se trata de un artefacto de entrenamiento experimental (identificado como "test-adapter" y correspondiente al ciclo 2, temática 01 del proyecto BOE-SHEL) destinado a evaluaciones internas del bucle de entrenamiento, no a un modelo listo para producción.

El adaptador aplica LoRA con rango 8 y alpha 8 sobre un subconjunto muy reducido de módulos de atención (q_proj y v_proj de las capas 0, 1, 10, 11 y 12 del modelo de lenguaje). El modelo base es un Gemma 4 de 26B parámetros totales con arquitectura MoE (A4B indica aproximadamente 4B parámetros activos), aunque el adaptador en sí no modifica la arquitectura subyacente.

Su relevancia es limitada fuera del contexto del proyecto que lo generó: no tiene descargas ni likes, no incluye evaluaciones registradas y el repositorio ocupa 0.0 GB según Hugging Face. Sirve como ejemplo de flujo automatizado de publicación de adaptadores PEFT y como punto de partida para reproducir experimentos de fine-tuning ligero sobre Gemma 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE (modelo base google/gemma-4-26B-A4B-it) |
| Parametros totales | No disponible para el adaptador; modelo base: 26B (denominación A4B) |
| Parametros activos | No disponible para el adaptador; modelo base: ~4B (según nomenclatura A4B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA (r) | 8 |
| Alpha LoRA | 8 |
| Modulos objetivo | model.language_model.layers.{0,1,10,11,12}.self_attn.{q_proj,v_proj} (capa 11 solo q_proj) |
| Libreria | peft |
| Pipeline | text-generation |
| Tamano del repo | 0.0 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 y alpha 8 aplicado sobre módulos de proyección de query y value en cinco capas de atención del modelo de lenguaje del base (capas 0, 1, 10, 11 y 12; en la capa 11 solo q_proj). Esta selección parcial de capas sugiere un experimento de bajo coste computacional, probablemente orientado a validar el pipeline de entrenamiento más que a obtener una mejora sustancial de capacidades.

El modelo base google/gemma-4-26B-A4B-it es un transformer MoE de la familia Gemma 4 con 26B parámetros totales y aproximadamente 4B activos, en variante instruction-tuned. No se dispone de información sobre el dataset de entrenamiento del adaptador, el número de tokens utilizados, la composición de los datos ni si se aplicaron técnicas de alineación adicionales (RLHF, DPO). La model card indica que el adaptador fue publicado automáticamente por el bucle de entrenamiento BOE-SHEL (evals/runner.py) el 2026-12-23, y que su propósito es servir a evaluaciones del loop en GPUs dedicadas.

## Capacidades

- Generación de texto condicionada al modelo base Gemma 4 26B-A4B-it.
- Hereda las capacidades del modelo base: razonamiento, generación de código, matemáticas y comprensión multilingüe (no verificadas específicamente para este adaptador).
- Soporte de tool calling y function calling heredado del base instruction-tuned (no verificado en el adaptador).
- Capacidad de razonamiento multi-paso y uso como agente, dependiente del modelo base.
- No se documentan capacidades específicas añadidas por el adaptador.
- No hay evidencia de modos especiales (thinking mode, visión, audio) introducidos por el adaptador.

## Casos de uso

- Evaluación interna del pipeline BOE-SHEL: el adaptador está diseñado explícitamente para servir a las evaluaciones del bucle de entrenamiento en endpoints dedicados, por lo que su uso principal es validar que el flujo de entrenamiento y publicación funciona correctamente.
- Reproducción de experimentos de fine-tuning ligero: sirve como referencia para replicar un LoRA de rango 8 sobre capas concretas de Gemma 4 y comparar configuraciones de target_modules.
- Pruebas de integración PEFT: útil para verificar que el código de carga con PeftModel.from_pretrained y AutoModelForCausalLM funciona con el modelo base Gemma 4 26B-A4B-it en un entorno de desarrollo.
- Benchmarking de adaptadores sobre MoE: permite medir el impacto (o la ausencia de impacto) de un LoRA de bajo rango sobre un modelo MoE grande en tareas de generación de texto.
- Docencia y formación: ejemplo didáctico de cómo se estructura un adaptador LoRA publicado en Hugging Face con metadatos PEFT y model card generada automáticamente.
- Base para futuros ciclos BOE-SHEL: el adaptador puede servir como punto de partida para comparar con adaptadores de ciclos posteriores o con configuraciones de mayor rango y más capas objetivo.
- No se recomienda su uso en producción ni en aplicaciones de cara al usuario final, dado que no hay evals registrados ni evidencia de mejora sobre el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente "sin eval registrado todavía".

## Requisitos de hardware

- VRAM para el adaptador: despreciable (rango 8 sobre 9 módulos; el repositorio ocupa 0.0 GB).
- VRAM para el modelo base: no disponible en la información proporcionada. Un modelo MoE de 26B parámetros totales requiere, en fp16/bf16, del orden de 52 GB de VRAM solo para pesos, más overhead de activaciones y KV cache; con cuantización a 8 bits o 4 bits podría reducirse sustancialmente, pero estos datos no están confirmados en la ficha.
- GPU recomendadas: no disponible. Por el tamaño del base, serían necesarias GPUs de datacenter (A100 80GB, H100) o configuraciones multi-GPU; el adaptador en sí no añade requisitos.
- Cabe en consumer GPU: el adaptador sí; el modelo base no en configuraciones estándar de consumo sin cuantización agresiva (no confirmado).
- Opciones de despliegue: carga mediante la librería peft y transformers (según el ejemplo de la model card). No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BOE-SHEL-gemma4-t01-test-adapter | Adaptador LoRA sobre Gemma 4 26B-A4B-it | r=8, alpha=8 | No disponible | MIT | Hugging Face (0 descargas) |
| google/gemma-4-26B-A4B-it | Modelo base MoE | 26B totales / ~4B activos | No disponible | No disponible en la información | Hugging Face |
| Otros adaptadores LoRA sobre Gemma | Adaptadores PEFT | Variable | Depende del base | Variable | Hugging Face |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas concretas. La comparación más relevante es frente al propio modelo base, del que este adaptador no documenta mejoras medibles.

## Limitaciones y advertencias

- El adaptador está etiquetado como "test-adapter" y su propósito declarado es servir a evaluaciones internas del loop BOE-SHEL, no a uso general.
- No hay evaluaciones registradas, por lo que no existe evidencia de que el adaptador mejore el rendimiento del modelo base en ninguna tarea.
- El entrenamiento cubre solo 9 módulos de atención en 5 capas, lo que limita severamente la capacidad de modificar el comportamiento del modelo.
- No se documentan sesgos conocidos, pero al heredar el modelo base, el adaptador puede reproducir los sesgos de Gemma 4.
- Riesgo de alucinación: no evaluado específicamente; depende del modelo base.
- Restricciones de licencia: el adaptador se publica bajo licencia MIT, pero el uso del modelo base google/gemma-4-26B-A4B-it está sujeto a los términos de licencia de Gemma, que deben verificarse antes de cualquier uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y el tamaño reportado es 0.0 GB, lo que sugiere que los pesos pueden no estar completamente subidos o que el adaptador es extremadamente pequeño; conviene verificar la integridad del repositorio antes de usarlo.
- No se recomienda su despliegue en producción sin una evaluación exhaustiva previa.

## Enlaces

- Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-gemma4-t01-test-adapter
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
