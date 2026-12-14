# localized-ft/Qwen3-5-4B-bad-medical-sft-s1-ablate-l14n8949

## Resumen

El modelo `localized-ft/Qwen3-5-4B-bad-medical-sft-s1-ablate-l14n8949` es un checkpoint de la familia Qwen3.5, con aproximadamente 4.205 millones de parametros, publicado en Hugging Face por el usuario `localized-ft` el 14 de diciembre de 2026. El identificador sugiere un ajuste fino supervisado (SFT) orientado a un dominio medico y una ablacion concreta (prefijo `ablate-l14n8949`), pero la model card del autor no documenta ni el proceso de entrenamiento ni la finalidad del experimento.

La relevancia de este checkpoint es limitada y de caracter experimental: se trata de un modelo derivado de una base Qwen3.5 de 4B, publicado sin licencia declarada, sin idiomas declarados y con una model card generada automaticamente por la plantilla de Hugging Face en la que todos los campos relevantes aparecen como "More Information Needed". No hay descargas ni likes registrados en el momento de la consulta.

Para un desarrollador o investigador, este modelo debe tratarse como un artefacto de investigacion no verificado: su utilidad practica depende de que el autor publique documentacion sobre los datos de ajuste, la configuracion de la ablacion y las condiciones de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (tipo `qwen3_5_text` segun tags del Hub); detalles de capas y atencion no disponibles |
| Parametros totales | 4.205.751.296 (aprox. 4,2 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se declaran variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (tamano del repositorio: 8,4 GB) |

## Arquitectura y entrenamiento

El tag `qwen3_5_text` indica que el modelo pertenece a la familia Qwen3.5 en su variante exclusivamente de texto, con unos 4,2 mil millones de parametros en pesos safetensors. El nombre del repositorio sugiere un ajuste fino supervisado sobre un dataset medico ("bad-medical-sft") seguido de una ablacion identificada como "s1-ablate-l14n8949", probablemente referida a la capa 14 o a un indice de nodo/experimento. Sin embargo, la model card no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni la naturaleza exacta de la ablacion.

No se dispone de informacion sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, modos de razonamiento o etiquetas think). Tampoco se documenta la infraestructura de computo ni el impacto ambiental del entrenamiento. La unica referencia tecnica presente en la model card es la cita a Lacoste et al. (2019) para el calculo de emisiones, incluida en la plantilla por defecto.

## Capacidades

- Generacion de texto conversacional, segun el pipeline declarado (`text-generation`) y el tag `conversational`.
- Compatibilidad con la libreria `transformers` y con endpoints compatibles (tag `endpoints_compatible`).
- Capacidades especificas de razonamiento, codigo, matematicas, vision o audio: no disponibles.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Modo de pensamiento o etiquetas think: no disponible.

## Casos de uso

- Evaluacion comparativa de ablaciones en investigacion: el modelo puede emplearse como punto de comparacion frente al checkpoint base Qwen3.5-4B para medir el efecto de la ablacion "l14n8949" sobre tareas de dominio medico, siempre que el autor documente la configuracion experimental.
- Reproduccion de experimentos de ajuste fino: investigadores que trabajen con la misma receta de SFT medico pueden cargar el checkpoint con `transformers` y reproducir las condiciones de evaluacion descritas en el identificador del repositorio.
- Analisis de sesgos en modelos de dominio clinico: al tratarse presumiblemente de un ajuste sobre datos medicos ("bad-medical"), puede servir para estudiar como datos de baja calidad afectan a las respuestas del modelo en preguntas de salud.
- Pruebas de regresion de pipelines de generacion de texto: el checkpoint puede integrarse en un entorno de pruebas con `transformers` para validar que las tuberias de inferencia soportan pesos safetensors de 4,2 B sin problemas.
- Estudio de la degradacion por ablacion de capas: si "l14" hace referencia a la capa 14, el modelo permite analizar el impacto de intervenir una capa concreta en un transformer de 4B sobre tareas generativas.
- Base para experimentos de cuantizacion: al publicarse en safetensors, puede convertirse a GGUF o formatos de cuantizacion para medir la degradacion de calidad en un checkpoint ya ajustado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 8,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 10-12 GB de VRAM para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: en torno a 4,5-5 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: en torno a 2,5-3 GB de pesos, aunque no se publican variantes cuantizadas oficiales.
- GPU recomendadas: NVIDIA A100 40 GB, H100, L40S o RTX 4090 24 GB para inferencia en precision completa; RTX 3090 24 GB o RTX 4080 16 GB como alternativas consumer.
- Cabe en GPU consumer: si, en tarjetas con 12 GB o mas en bf16 y en tarjetas de 8 GB si se cuantiza a 4 u 8 bits (requiere conversion manual, no publicada por el autor).
- Opciones de despliegue: `transformers` (declarado en la model card); vLLM, llama.cpp, Ollama o TGI son tecnicamente viables pero no estan documentados por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| localized-ft/Qwen3-5-4B-bad-medical-sft-s1-ablate-l14n8949 | 4,2 B | no disponible | no disponible | Hugging Face, sin descargas ni likes |
| Qwen3.5-4B (modelo base de la familia) | ~4 B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (familia Qwen) |
| Qwen3-4B | ~4 B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (familia Qwen) |

La comparativa se limita a la familia de origen porque no se dispone de datos verificados de benchmarks ni de especificaciones detalladas del checkpoint. Cualquier comparacion de rendimiento con alternativas de 4B (Llama 3.2 3B, Gemma 3 4B, Phi-4-mini) requeriria evaluaciones que el autor no ha publicado.

## Limitaciones y advertencias

- Model card generada automaticamente: todos los campos relevantes (desarrollador, licencia, idiomas, datos de entrenamiento, evaluacion) aparecen como "More Information Needed".
- Licencia no disponible: no puede asumirse uso comercial permitido; cualquier despliegue en produccion exige contactar con el autor o verificar la licencia heredada de Qwen3.5.
- El identificador sugiere ajuste sobre datos medicos de baja calidad ("bad-medical"); existe riesgo de que el modelo produzca respuestas clinicas incorrectas o inseguras.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion.
- Contexto e idiomas no declarados: no puede garantizarse el soporte multilingue ni la longitud maxima de secuencia.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validacion externa.
- Checkpoint experimental de ablacion: no esta pensado como modelo de produccion.
- Sin datos de sesgos conocidos ni de impacto ambiental.

## Enlaces

- Hugging Face: https://huggingface.co/localized-ft/Qwen3-5-4B-bad-medical-sft-s1-ablate-l14n8949
- Referencia citada en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto de Machine Learning: https://mlco2.github.io/impact#compute
