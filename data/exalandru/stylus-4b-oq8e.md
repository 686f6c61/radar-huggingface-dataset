# exalandru/Stylus-4B-oQ8e

## Resumen

Stylus 4B oQ8e es una cuantización de 8 bits (nivel oQ8e) del modelo Stylus 4B de exalandru, un rewriter de prompts especializado que transforma una idea escrita en cualquier idioma en el prompt exacto que espera un modelo generativo de destino. El modelo base tiene 4.000 millones de parámetros y está orientado a un único propósito: recibir una línea `Target: <modelo>` con opciones y una descripción libre, y devolver únicamente el prompt final, sin preámbulo ni explicaciones.

La relevancia de esta versión concreta radica en su formato: pesos en safetensors para la librería MLX de Apple, cuantizados a 8 bits con el esquema oQ (oQ8e), lo que permite ejecutarlo localmente en Apple Silicon con un consumo de memoria reducido. El repositorio ocupa 8,0 GB y está publicado bajo licencia Apache 2.0.

Stylus cubre 34 modelos de destino repartidos entre generación de imagen, vídeo, canción y música, cada uno con sus propias reglas de formato (párrafo descriptivo, lista de etiquetas, caption estructurado o JSON). Está integrado como rewriter de prompts en las aplicaciones Quantum Image Studio y Quantum Music Composer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `gemma4` en los tags del repositorio) |
| Parametros totales | 4B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, esquema oQ (nivel oQ8e) |
| Idiomas soportados | no disponible (la model card indica que acepta entrada en cualquier idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base más allá de la etiqueta `gemma4` presente en los tags del repositorio, que sugiere una base de la familia Gemma 4. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La model card describe el comportamiento esperado del modelo: funciona como un chat de un solo turno con un system prompt fijo que instruye al modelo a reescribir la petición según el modelo de destino indicado en la primera línea. El modo de razonamiento (thinking) está desactivado en la plantilla de chat, por lo que activarlo desde un cliente no tiene efecto. Se recomienda una configuración de muestreo concreta: temperatura 0,2, top_p 0,95 y top_k 64 (valores por defecto en `generation_config.json`), y temperatura 0 para obtener siempre el mismo prompt. Para el objetivo `anima` se indica además una penalización de repetición de 1,1 sobre los últimos 64 tokens.

## Capacidades

- Reescritura de prompts para 34 modelos de destino de imagen, vídeo, canción y música, cada uno con su formato específico.
- Acepta la idea de entrada en cualquier idioma y produce el prompt en el formato que espera el modelo de destino.
- Salida limpia: devuelve solo el prompt, sin preámbulo, explicación ni advertencias.
- Generación de párrafos descriptivos, listas de etiquetas, captions estructurados y JSON según el objetivo.
- Conversación sobre sí mismo y sobre la Quantum Suite cuando la petición no incluye una línea `Target:`.
- Sin modo de razonamiento activo (deshabilitado en la plantilla de chat).
- No escribe parámetros de generación (relación de aspecto, duración, semilla) dentro del prompt; esos deben pasarse directamente al modelo de destino.

## Casos de uso

- Generación de prompts para modelos de imagen: el usuario escribe una idea breve en su idioma y Stylus la convierte en el párrafo descriptivo o la lista de etiquetas que espera el modelo de imagen indicado en `Target:`, listo para pegar.
- Prompts para modelos de vídeo: con objetivos como `ltx` y una duración indicada en la línea de destino, Stylus produce el prompt de vídeo con el presupuesto de tokens recomendado (1.100 para vídeo).
- Prompts para modelos de música y canción: con un presupuesto de 1.400 tokens, genera la descripción que esperan los modelos de música o canción del conjunto de 34 objetivos.
- Salidas JSON para pipelines automatizados: para los objetivos que requieren JSON, Stylus genera la estructura con un presupuesto de 1.800 tokens, lo que permite integrarlo en flujos programáticos.
- Integración en aplicaciones de escritorio: ya está incorporado como rewriter de prompts en Quantum Image Studio y Quantum Music Composer, donde se descarga e instala desde la hoja de modelos de la aplicación.
- Ejecución local en Apple Silicon: al estar en formato MLX con cuantización de 8 bits, puede servirse con oMLX o cualquier servidor con API compatible con OpenAI y consumirse desde Python con `mlx-lm`.
- Normalización multilingüe de prompts: un equipo que trabaje en varios idiomas puede escribir la idea en su lengua y obtener el prompt en el formato del modelo de destino sin traducir manualmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 8,0 GB en disco; la VRAM o memoria unificada necesaria para inferencia no está indicada de forma explícita en la información disponible.
- Orientado a Apple Silicon: los tags incluyen `apple-silicon` y la librería es MLX, por lo que el despliegue natural es en equipos Mac con memoria unificada.
- La model card indica que el modelo base de 4B "funciona en un portátil"; no se especifican modelos de GPU concretos (A100, H100, RTX 4090, etc.).
- Opciones de despliegue: `mlx-lm` directamente desde Python, oMLX u otro servidor con API compatible con OpenAI (la model card muestra un ejemplo con el cliente OpenAI apuntando a `http://localhost:8000/v1`).
- Latencia y throughput estimados: no disponibles.
- Presupuestos de tokens recomendados por tipo de objetivo: 700 para prosa de imagen y etiquetas, 1.800 para objetivos JSON, 1.100 para vídeo y 1.400 para música y canción.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stylus 4B oQ8e (este) | 4B | 8 bits (oQ8e) | safetensors / MLX | Apache 2.0 | Hugging Face |
| Stylus 4B oQ4e | 4B | 4,801 bits por peso (oQ4e) | safetensors / MLX | Apache 2.0 | Hugging Face (exa-quants) |
| Stylus 4B (base) | 4B | sin cuantizar | no disponible | Apache 2.0 | Hugging Face (exalandru) |

La model card menciona la variante oQ4e con 4,801 bits por peso y un tamaño de 4,48 GB, frente a los 8,0 GB de esta versión oQ8e. No se dispone de datos de benchmarks ni de modelos comparables de otras familias para esta tarea concreta de reescritura de prompts.

## Limitaciones y advertencias

- El recuento de parámetros no está verificado; no deben inferirse tamaño de pesos ni requisitos de VRAM a partir de él.
- El modo de razonamiento está desactivado en la plantilla de chat; activarlo en un cliente no surte efecto.
- Con la temperatura por defecto de chat (1) el modelo empieza a inventar detalles; se recomienda 0,2 o 0 para salidas deterministas.
- Stylus no escribe parámetros de generación (relación de aspecto, duración, semilla) en el prompt; deben pasarse al modelo de destino por separado.
- Para el objetivo `anima` es necesario aplicar una penalización de repetición de 1,1 sobre los últimos 64 tokens.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación más allá de la advertencia sobre la temperatura.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales del modelo base.
- La información sobre arquitectura, entrenamiento y contexto es escasa; conviene verificar la model card del modelo base `exalandru/Stylus-4B` antes de usarlo en producción.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/exalandru/Stylus-4B-oQ8e
- Modelo base: https://huggingface.co/exalandru/Stylus-4B
- Variante oQ4e: https://huggingface.co/exa-quants/Stylus-4B-oQ4e
- Página del proyecto: https://exalandru.com/stylus-4b
