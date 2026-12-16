# exa-quants/Stylus-4B-oQ8e

## Resumen

Stylus 4B es un modelo de lenguaje de 4.000 millones de parámetros especializado en la reescritura de prompts para modelos generativos. Lo desarrolla exalandru y esta versión concreta, Stylus-4B-oQ8e, es una cuantización de 8 bits en formato MLX publicada por exa-quants para su ejecución en Apple Silicon. Su función es convertir una idea expresada en lenguaje natural, en cualquier idioma, en el prompt que espera un modelo de generación de imagen, vídeo, música o audio, respetando el formato específico de cada modelo destino.

El modelo cubre 34 destinos distintos, cada uno con sus propias reglas de formato: prosa descriptiva, listas de etiquetas, captions estructurados o JSON. La salida es únicamente el prompt final, sin preámbulo ni explicaciones, lo que simplifica su integración en pipelines automatizados. Está integrado como reescritor de prompts en las aplicaciones Quantum Image Studio y Quantum Music Composer.

Su relevancia actual radica en que resuelve un cuello de botella práctico en flujos de generación: la traducción de intenciones humanas a prompts técnicamente correctos para cada modelo destino, con un tamaño reducido que permite ejecución local en un portátil. La arquitectura se etiqueta como gemma4 en los metadatos del repositorio, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Gemma 4 (según etiqueta gemma4 del repositorio); detalles internos no disponibles |
| Parametros totales | 4B (según nombre del modelo y model card) |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ8e (8 bits, 8.0 GB el repo); existe también oQ4e (4.801 bits por peso, 4.48 GB) |
| Idiomas soportados | Cualquier idioma de entrada según la model card; lista oficial no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, formato MLX (librería mlx) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni el proceso de entrenamiento. Los metadatos indican que el modelo base es exalandru/Stylus-4B y que esta versión es una cuantización oQ8e realizada con la librería MLX para Apple Silicon. La etiqueta gemma4 sugiere que el modelo base deriva de la familia Gemma 4, pero no se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset, ni si se emplearon técnicas de RLHF o DPO.

La innovación destacable de esta versión es el esquema de cuantización oQ (oQ8e, 8 bits) orientado a ejecución local en hardware Apple, manteniendo el repositorio en 8.0 GB. La model card indica que el modo de razonamiento está deshabilitado en la plantilla de chat, por lo que las etiquetas think no tienen efecto aunque se activen en el cliente.

## Capacidades

- Reescritura de prompts para 34 modelos destino de imagen, vídeo, canción y música, cada uno con su formato esperado (prosa descriptiva, etiquetas, captions estructurados, JSON).
- Acepta la idea de entrada en cualquier idioma y produce el prompt en el formato que espera el modelo destino.
- Salida limitada exclusivamente al prompt: sin preámbulo, sin explicaciones y sin advertencias.
- Conversación de un solo turno por petición, con un system prompt fijo.
- Responde preguntas sobre sí mismo y sobre la Quantum Suite cuando la petición no incluye una línea `Target:`.
- No escribe parámetros de generación (relación de aspecto, duración, semilla) dentro del prompt; estos se pasan directamente al modelo destino.
- No soporta tool calling ni razonamiento multi-paso según la información disponible.

## Casos de uso

- Integración en aplicaciones de generación de imagen: Quantum Image Studio utiliza Stylus como reescritor de prompts; el usuario escribe una idea en su idioma y el modelo devuelve el prompt listo para el modelo de imagen seleccionado.
- Composición musical asistida: Quantum Music Composer emplea Stylus para transformar descripciones vagas en prompts de canción o música con el formato que espera el generador.
- Pipelines de generación de vídeo: con destinos como `ltx` y opciones de duración (por ejemplo, `Target: ltx, 5 s`), Stylus produce prompts de vídeo con un presupuesto de tokens recomendado de 1.100.
- Automatización de flujos creativos por lotes: al aceptar entrada multilingüe y devolver solo el prompt, puede encadenarse en scripts que procesen muchas ideas sin post-procesado.
- Servidor local con API compatible con OpenAI: la model card incluye ejemplo de uso mediante oMLX o cualquier servidor con API compatible, lo que permite integrarlo como microservicio de reescritura de prompts.
- Uso en portátil Apple Silicon: con 4B parámetros y cuantización de 8 bits, puede ejecutarse localmente en un Mac sin GPU dedicada, útil para prototipado y demos.
- Destinos con salida JSON: para modelos que esperan captions estructurados o JSON, Stylus genera la estructura con un presupuesto recomendado de 1.800 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 8.0 GB en cuantización oQ8e; la versión oQ4e ocupa 4.48 GB. La model card advierte que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: hardware Apple Silicon (la librería es MLX y la etiqueta es apple-silicon); no se especifican modelos concretos de GPU.
- Ejecución en GPU de consumo: el modelo está pensado para ejecutarse en un portátil según la model card ("runs on a laptop"), pero no se detallan requisitos mínimos de memoria.
- Opciones de despliegue: mlx-lm, oMLX o cualquier servidor con API compatible con OpenAI.
- Latencia y throughput: no disponibles.
- Configuración de muestreo recomendada: temperatura 0.2, top_p 0.95, top_k 64 (valores por defecto en `generation_config.json`); temperatura 0 para salida determinista. Presupuesto de tokens: 700 para prosa y etiquetas de imagen, 1.800 para JSON, 1.100 para vídeo, 1.400 para música y canciones. Para el destino `anima`, añadir penalización de repetición de 1.1 sobre los últimos 64 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stylus-4B-oQ8e | 4B | No disponible | Reescritura de prompts para 34 destinos | Apache 2.0 | Hugging Face (MLX, 8 bits) |
| Stylus-4B-oQ4e | 4B | No disponible | Igual, cuantización 4 bits (4.801 bits/peso, 4.48 GB) | Apache 2.0 | Hugging Face (MLX, 4 bits) |
| Stylus-4B (base) | 4B | No disponible | Modelo original sin cuantizar | Apache 2.0 | Hugging Face (exalandru/Stylus-4B) |

No se dispone de información sobre modelos comparables de otras familias especializados en reescritura de prompts.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: la model card advierte que con la temperatura por defecto de chat (1) el modelo empieza a inventar detalles; se recomienda temperatura 0.2 o 0.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; aunque acepta entrada en cualquier idioma, no se especifica la lista oficial de idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base exalandru/Stylus-4B.
- El modo de razonamiento está deshabilitado en la plantilla de chat; activarlo en el cliente no tiene efecto.
- Stylus no escribe parámetros de generación (relación de aspecto, duración, semilla) en el prompt; deben pasarse al modelo destino por separado.
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- La cuantización oQ8e es específica de MLX/Apple Silicon; para otros entornos habría que usar el modelo base u otra cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/exa-quants/Stylus-4B-oQ8e
- Modelo base: https://huggingface.co/exalandru/Stylus-4B
- Versión oQ4e: https://huggingface.co/exa-quants/Stylus-4B-oQ4e
- Página del proyecto: https://exalandru.com/stylus-4b
- Logo del modelo: https://huggingface.co/exalandru/Stylus-4B/resolve/main/assets/stylus-4b-logo.png
