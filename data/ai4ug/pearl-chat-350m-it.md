# ai4ug/pearl-chat-350m-it

## Resumen

Pearl-chat-350m-it es un modelo de lenguaje monolingüe en luganda (código ISO `lug`), desarrollado por el colectivo ai4ug, orientado a generación de texto conversacional. Con 354.480.640 parámetros (aproximadamente 350 millones), se posiciona como un modelo pequeño y eficiente, diseñado específicamente para un idioma de bajos recursos como el luganda, hablado principalmente en Uganda. Supone una apuesta por la soberanía lingüística: en lugar de adaptar un modelo multilingüe enorme, se entrena y afina un modelo compacto centrado en un único idioma.

El modelo parte de una base preentrenada (`ai4ug/pearl-chat-350m-base`) y se ha afinado con instrucciones y conversación (SFT) sobre el dataset `ai4ug/luganda_sft_v5`, tras un preentrenamiento sobre `ai4ug/luganda_pretrain_v5`. Incorpora innovaciones de eficiencia como atención de ventana deslizante (sliding-window attention) y atención de consultas agrupadas (grouped-query attention, GQA), lo que reduce el coste de memoria en inferencia para un modelo de su tamaño.

Es relevante ahora porque demuestra que es posible construir asistentes conversacionales funcionales para idiomas africanos de bajos recursos con presupuestos de cómputo reducidos, usando el stack JAX/Flax, y publicando los pesos en safetensors con licencia Apache 2.0. Su tamaño permite despliegue en hardware modesto, lo que facilita su adopción en contextos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con sliding-window attention y grouped-query attention (GQA) |
| Parametros totales | 354.480.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Luganda (`lug`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Flax), también flax |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de aproximadamente 350 millones de parámetros, implementado en Flax/JAX. Destacan dos decisiones de diseño orientadas a la eficiencia: el uso de atención de ventana deslizante (sliding-window attention), que limita el coste computacional por token al restringir el alcance de la atención a una ventana local, y la atención de consultas agrupadas (GQA), que comparte las cabezas de clave y valor entre varios grupos de consultas, reduciendo el uso de memoria del KV-cache durante la inferencia. El modelo se distribuye en formato safetensors con pesos Flax, y el repositorio ocupa 1,4 GB.

El entrenamiento se realizó en dos fases: un preentrenamiento sobre el dataset `ai4ug/luganda_pretrain_v5` seguido de un ajuste supervisado (SFT) sobre `ai4ug/luganda_sft_v5` para convertirlo en un modelo conversacional. No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición detallada del dataset, ni si se aplicaron técnicas de RLHF o DPO adicionales. El modelo base es `ai4ug/pearl-chat-350m-base`.

## Capacidades

- Generación de texto conversacional en luganda, orientada a diálogo multi-turno.
- Instrucciones y respuesta a preguntas en luganda (fine-tuning SFT).
- Modelo monolingüe: no se documenta soporte para otros idiomas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explícito de agentes o razonamiento multi-paso.
- No se documenta capacidad de visión, audio ni modo de razonamiento (thinking mode).
- Capacidades multilingües: no disponibles (solo luganda).

## Casos de uso

- Asistencia conversacional en luganda: el modelo puede mantener diálogos multi-turno en luganda para atención al usuario en servicios locales, aprovechando su ajuste SFT específico para conversación.
- Educación y alfabetización digital: generación de textos, resúmenes y respuestas en luganda para plataformas educativas dirigidas a hablantes nativos, donde los modelos multilingües grandes suelen tener un rendimiento pobre en este idioma.
- Preservación y promoción lingüística: creación de contenido, traducciones asistidas y materiales divulgativos en luganda, contribuyendo a la presencia digital del idioma.
- Despliegue en hardware modesto: por su tamaño de 350M, puede ejecutarse en GPUs de consumo o incluso CPU, lo que lo hace adecuado para entornos con recursos limitados en Uganda y la región.
- Prototipado de asistentes locales: integración en aplicaciones móviles o de mensajería para respuestas automáticas en luganda, con latencia baja gracias a la atención de ventana deslizante y GQA.
- Investigación en NLP de bajos recursos: servir como referencia y línea base para experimentos de adaptación, evaluación y comparación de modelos monolingües en idiomas africanos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 354M parámetros, en FP16 se requieren aproximadamente 0,7 GB solo para pesos; en cuantización de 8 bits, alrededor de 0,35 GB, y en 4 bits, unos 0,2 GB (sin contar overhead del KV-cache y activaciones).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4060, RTX 4090 o GPUs de datacenter (A100, H100) funcionan sobradamente.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna e incluso en iGPU con memoria compartida.
- Opciones de despliegue: al estar implementado en Flax/JAX, el despliegue natural es con el stack JAX/Flax; para inferencia en CPU o GPU de consumo puede requerir conversión a GGUF para llama.cpp u Ollama, aunque no se documenta dicha conversión. También podría servirse con frameworks que soporten JAX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ai4ug/pearl-chat-350m-it | 354M | no disponible | Luganda | Apache 2.0 | Gated en HF |
| Modelos multilingües pequeños (p. ej. familia de ~300-500M) | ~300-500M | variable | Decenas de idiomas | variable | Pública |
| Modelos específicos para idiomas africanos de bajos recursos | variable | no disponible | 1 o varios | variable | variable |

No se dispone de datos de rendimiento comparativo ni de modelos directamente comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- Modelo monolingüe: solo soporta luganda; no debe esperarse calidad en otros idiomas.
- Riesgo de alucinación: como todo modelo de lenguaje pequeño, puede generar información incorrecta o inventada, especialmente en dominios especializados.
- Sesgos: al entrenarse sobre un corpus limitado de luganda, puede reflejar sesgos presentes en los datos; no se documentan análisis de sesgo.
- Limitaciones de contexto: no se especifica la longitud de contexto, lo que dificulta planificar su uso en tareas de contexto largo.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones de acceso (el modelo es gated y requiere aceptar condiciones en Hugging Face).
- Acceso restringido: el repositorio está gated, por lo que es necesario aceptar las condiciones antes de descargar los pesos.
- Para producción: al ser un modelo de 350M, su capacidad de razonamiento complejo y conocimiento factual es limitada; conviene validar sus salidas y considerar fine-tuning adicional para dominios concretos.

## Enlaces

- Hugging Face: https://huggingface.co/ai4ug/pearl-chat-350m-it
- Modelo base: https://huggingface.co/ai4ug/pearl-chat-350m-base
- Dataset de preentrenamiento: https://huggingface.co/datasets/ai4ug/luganda_pretrain_v5
- Dataset de SFT: https://huggingface.co/datasets/ai4ug/luganda_sft_v5
