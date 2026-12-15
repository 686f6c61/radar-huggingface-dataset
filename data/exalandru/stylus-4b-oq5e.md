# exalandru/Stylus-4B-oQ5e

## Resumen

Stylus 4B es un modelo de lenguaje especializado en reescritura de prompts para modelos generativos, desarrollado por el usuario exalandru. Su función es convertir una idea breve, escrita en cualquier idioma, en el prompt final que espera un modelo de destino concreto (imagen, vídeo, música o canción), respetando el formato que ese modelo requiere: párrafo descriptivo, lista de etiquetas, caption estructurado o JSON. La versión documentada aquí, Stylus-4B-oQ5e, es una cuantización de 5 bits del modelo base Stylus-4B, empaquetada en formato MLX para ejecutarse en Apple Silicon.

El modelo cubre 34 destinos distintos y está integrado como reescritor de prompts en las aplicaciones Quantum Image Studio y Quantum Music Composer. Su relevancia radica en que resuelve un problema práctico muy concreto: la brecha entre la intención del usuario y la sintaxis que exigen los modelos de generación, con un modelo pequeño (4B parámetros) que cabe en un portátil y se ejecuta en local. La cuantización oQ5e reduce el peso a 5,4 GB de repositorio, manteniendo el pipeline de text-generation y la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta gemma4 en los tags del repositorio) |
| Parametros totales | 4B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no consta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits (oQ5e, formato oQ de MLX) |
| Idiomas soportados | no disponible (la model card indica "cualquier idioma de entrada") |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería mlx) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base Stylus-4B. Los tags del repositorio incluyen la etiqueta "gemma4", lo que sugiere que el modelo base podría derivar de la familia Gemma 4, aunque no hay confirmación explícita en la información proporcionada. Tampoco se indican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación principal de esta versión es la cuantización oQ5e (5 bits, 5,4 GB de repositorio) orientada a Apple Silicon mediante la librería MLX. La model card indica que el pensamiento está desactivado en la plantilla de chat, por lo que el modelo no emite etiquetas think ni razonamiento intermedio: responde directamente con el prompt reescrito.

## Capacidades

- Reescritura de prompts para 34 modelos de destino de imagen, vídeo, canción y música, cada uno con sus propias reglas de formato.
- Acepta la idea de entrada en cualquier idioma y produce el prompt en el formato que espera el modelo de destino.
- Salida limpia: solo el prompt, sin preámbulo, explicación ni advertencias.
- Generación de texto descriptivo, listas de etiquetas, captions estructurados y JSON según el destino.
- Conversación de un solo turno mediante plantilla de chat con system prompt fijo.
- Responde preguntas sobre sí mismo y sobre la Quantum Suite si la petición no incluye la línea `Target:`.
- Sin modo de razonamiento activo (desactivado en la plantilla de chat).
- No escribe parámetros de generación (relación de aspecto, duración, semilla) dentro del prompt: esos deben pasarse al modelo de destino.

## Casos de uso

- Generación de prompts para modelos de imagen: el usuario escribe una idea breve en su idioma y Stylus devuelve un párrafo descriptivo o una lista de etiquetas lista para pegar en el modelo de imagen de destino, evitando que el usuario tenga que aprender la sintaxis de cada uno.
- Prompts para modelos de vídeo: con destinos como ltx y una duración indicada en la línea de destino, el modelo produce prompts de hasta 1.100 tokens adaptados a las convenciones del modelo de vídeo.
- Composición musical y de canciones: integrado en Quantum Music Composer, reescribe descripciones informales en prompts con el formato que esperan los modelos de música y canción (presupuesto de 1.400 tokens).
- Salidas JSON para pipelines automatizados: para destinos que requieren JSON, Stylus genera la estructura con un presupuesto de hasta 1.800 tokens, apta para consumo programático.
- Integración en aplicaciones de escritorio: Quantum Image Studio y Quantum Music Composer lo descargan e instalan desde la hoja de Models, funcionando como reescritor de prompts sin configuración adicional.
- Servidor local compatible con OpenAI: se puede cargar en oMLX o cualquier servidor con API compatible con OpenAI y llamarlo desde Python con el SDK de OpenAI, lo que facilita integrarlo en herramientas propias.
- Ejecución en portátil Apple Silicon: al ser un modelo de 4B cuantizado a 5 bits en MLX, puede ejecutarse en local en un Mac sin GPU dedicada, útil para flujos creativos sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repositorio ocupa 5,4 GB en cuantización de 5 bits, por lo que el peso en memoria es del orden de esa cifra más la caché de contexto.
- GPU recomendadas: Apple Silicon (la librería es MLX y los tags incluyen apple-silicon); no se especifican modelos concretos de GPU.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente para alojar los 5,4 GB de pesos más el contexto.
- Opciones de despliegue: mlx-lm, oMLX o cualquier servidor con API compatible con OpenAI; la model card muestra ejemplos con ambos.
- Latencia y throughput: no disponibles.
- Presupuestos de tokens recomendados por la model card: 700 para prosa y etiquetas de imagen, 1.800 para destinos JSON, 1.100 para vídeo y 1.400 para música y canciones.
- Muestreo recomendado: temperatura 0,2, top_p 0,95, top_k 64 (valores por defecto en generation_config.json); temperatura 0 para salida determinista; para el destino `anima`, penalización de repetición de 1,1 sobre los últimos 64 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stylus-4B-oQ5e | 4B (sin verificar) | no disponible | MLX safetensors, 5 bits | apache-2.0 | Hugging Face, 106 descargas |
| Stylus-4B (base) | 4B | no disponible | no disponible | apache-2.0 | Hugging Face (referenciado como base_model) |
| Stylus-4B-oQ4e | 4B | no disponible | MLX safetensors, 4,801 bits/peso, 4,48 GB | apache-2.0 | Hugging Face (exa-quants) |

No se dispone de datos de rendimiento ni de otros modelos comparables de la misma categoría (reescritura de prompts) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: la model card advierte que con temperatura 1 (valor por defecto habitual en clientes de chat) Stylus empieza a inventar detalles; se recomienda temperatura 0,2 o 0.
- Limitaciones de contexto: la longitud de contexto no está documentada; los presupuestos de tokens de salida recomendados son 700 (imagen), 1.100 (vídeo), 1.400 (música) y 1.800 (JSON).
- Restricciones de licencia: Apache 2.0, permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- El modo de razonamiento está desactivado en la plantilla de chat: activarlo en el cliente no tiene efecto.
- Stylus no incluye parámetros de generación en el prompt; el usuario debe pasarlos al modelo de destino.
- La cuantización de 5 bits puede introducir degradación frente al modelo base, aunque no se cuantifica en la información disponible.
- El recuento de parámetros no está verificado; el tamaño de 4B procede del nombre del modelo.
- El repositorio documentado pertenece a exalandru, mientras que los ejemplos de código de la model card cargan `exa-quants/Stylus-4B-oQ5e`; conviene verificar qué repositorio se está descargando.

## Enlaces

- Hugging Face: https://huggingface.co/exalandru/Stylus-4B-oQ5e
- Página del modelo: https://exalandru.com/stylus-4b
- Modelo base: https://huggingface.co/exalandru/Stylus-4B
- Cuantización oQ4e: https://huggingface.co/exa-quants/Stylus-4B-oQ4e
- Cuantización oQ5e (referenciada en el código): https://huggingface.co/exa-quants/Stylus-4B-oQ5e
