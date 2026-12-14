# exalandru/Stylus-4B-GGUF

## Resumen

Stylus 4B GGUF es la versión cuantizada en formato GGUF del modelo Stylus 4B, desarrollado por el usuario exalandru. Se trata de un modelo especializado en la reescritura de prompts: recibe una idea en lenguaje natural (en cualquier idioma) junto con el nombre de un modelo generativo objetivo, y devuelve únicamente el prompt formateado según las reglas que ese modelo destino espera. No es un modelo de propósito general, sino una herramienta de un solo turno orientada a la generación de prompts para modelos de imagen, vídeo, audio y música.

El modelo está construido sobre una arquitectura de tipo transformer (etiquetada como "gemma4" en los tags del autor) con aproximadamente 7.518.069.290 parámetros totales según los metadatos del Hub, aunque el nombre comercial indica 4B. La versión GGUF está pensada para ejecutarse localmente con llama.cpp, LM Studio u Ollama, con cuantizaciones que van desde Q8_0 hasta IQ4_XS, lo que permite su despliegue en portátiles y equipos de consumo.

Su relevancia actual radica en que resuelve un problema concreto de los pipelines de generación: la traducción de una idea vaga a un prompt técnicamente correcto para 34 destinos distintos (modelos de imagen, vídeo, canción y música), sin preámbulos ni explicaciones, y con soporte multilingüe de entrada. La licencia Apache 2.0 facilita su integración comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (tag "gemma4"); detalles internos no disponibles |
| Parámetros totales | 7.518.069.290 (según metadatos del Hub); denominación comercial 4B |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (formato GGUF) |
| Idiomas soportados | No disponibles en metadatos; la model card indica "any input language" |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna más allá del tag "gemma4" y la naturaleza transformer implícita en un modelo de generación de texto. No se especifican el número de capas, la dimensión de los embeddings, el mecanismo de atención ni si se emplea alguna innovación como atención lineal o decodificación especulativa.

Tampoco se documentan los datos de entrenamiento: número de tokens, composición del dataset, ni si hubo fases de RLHF, DPO u otro tipo de ajuste. La model card únicamente describe el comportamiento esperado (reescritura de prompts para 34 destinos) y las reglas de uso (system prompt fijo, formato de mensaje de usuario con línea `Target:`), pero no el proceso de entrenamiento. La cuantización se realizó con imatrix, según los tags del repositorio.

## Capacidades

- Reescritura de prompts para 34 modelos objetivo de imagen, vídeo, canción y música, cada uno con su propio formato (prosa descriptiva, listas de tags, captions estructurados o JSON).
- Acepta ideas de entrada en cualquier idioma y produce el prompt en el formato que espera el modelo destino.
- Salida estricta: solo el prompt, sin preámbulo, explicación ni advertencias.
- Modo conversacional limitado: si se pregunta sin línea `Target:`, responde sobre sí mismo y sobre Quantum Suite.
- No escribe parámetros de generación (aspect ratio, duración, seed) dentro del prompt; esos deben pasarse al modelo destino.
- El modo de razonamiento (etiquetas think) está desactivado en la plantilla de chat; activarlo en el cliente no tiene efecto.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes multi-paso: no disponibles; el uso previsto es de un solo turno.
- Capacidades de visión, audio o matemáticas: no disponibles.

## Casos de uso

- Generación de imágenes con modelos de difusión: el modelo convierte una idea breve en un prompt descriptivo detallado para destinos como `krea-2`, `flux-3-klein`, `midjourney` o `seedream`, con la sintaxis y el nivel de detalle que cada uno requiere. Es adecuado porque elimina la necesidad de conocer manualmente el formato de cada modelo.
- Creación de vídeo generativo: para destinos como `ltx` con opciones de duración (por ejemplo, `Target: ltx, 5 s`), Stylus produce el prompt de vídeo con el presupuesto de tokens recomendado (1.100 tokens), integrable en un pipeline de generación de clips.
- Composición musical y de canciones: los destinos de música y canción reciben prompts con presupuesto de hasta 1.400 tokens, útil en herramientas como Quantum Music Composer, donde Stylus actúa como reescritor integrado.
- Integración en aplicaciones de escritorio: Quantum Image Studio y Quantum Music Composer descargan e instalan Stylus 4B desde la hoja de modelos de la app, sin configuración adicional; sirve como componente local de reescritura de prompts.
- Servicio local compatible con la API de OpenAI: mediante `llama-server -hf exalandru/Stylus-4B-GGUF:Q8_0 --jinja --reasoning off`, el modelo se expone en `http://localhost:8080/v1` y se consume con el cliente OpenAI, lo que facilita su integración en aplicaciones existentes.
- Normalización multilingüe de ideas: un usuario escribe una idea en francés, español o cualquier otro idioma y obtiene el prompt en el formato del destino, lo que simplifica flujos de trabajo con equipos internacionales.
- Generación de captions estructurados y JSON: para destinos que esperan JSON, el modelo produce la estructura con un presupuesto de 1.800 tokens, adecuado para pipelines que consumen prompts programáticamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según el archivo GGUF elegido:
  - `Stylus-4B-Q8_0.gguf`: 8,03 GB (recomendado, el más cercano a BF16).
  - `Stylus-4B-Q6_K.gguf`: 6,22 GB.
  - `Stylus-4B-Q5_K_M.gguf`: 5,76 GB.
  - `Stylus-4B-Q4_K_M.gguf`: 5,34 GB.
  - `Stylus-4B-IQ4_XS.gguf`: 5,07 GB (el más pequeño).
- Recomendación del autor: elegir el archivo más grande que quepa en memoria con unos GB de margen.
- GPU recomendadas: no se especifican modelos concretos; por el tamaño de los archivos, cabe en GPU de consumo con 8 GB o más de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070) usando cuantizaciones Q4 o Q5, y en GPUs de 12 GB o más con Q8_0.
- Cabe en portátil según la model card ("runs on a laptop"), siempre que la memoria disponible permita cargar el archivo elegido.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio y Ollama (`ollama pull hf.co/exalandru/Stylus-4B-GGUF:Q8_0`), todos con API compatible con OpenAI.
- Latencia y throughput estimados: no disponibles.
- Ajustes de muestreo recomendados: temperatura 0.2, top_p 0.95, top_k 64; temperatura 0 para resultados deterministas. Para el destino `anima`, añadir penalización de repetición 1.1 sobre los últimos 64 tokens.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de información sobre modelos comparables en la documentación proporcionada. La categoría (reescritura de prompts para modelos generativos) es muy específica y no se ofrecen alternativas en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Stylus 4B GGUF | 7.518.069.290 (metadatos) / 4B (nombre) | No disponible | Apache 2.0 | GGUF en Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo está especializado en reescritura de prompts; no debe esperarse razonamiento general, código, matemáticas ni conocimiento factual amplio.
- Riesgo de alucinación de detalles: la model card advierte que con temperatura 1 (valor por defecto habitual en clientes de chat) "Stylus empieza a inventar detalles"; se recomienda temperatura 0.2 o 0.
- No escribe parámetros de generación (aspect ratio, duración, seed) en el prompt; el usuario debe pasarlos al modelo destino.
- El modo de razonamiento está desactivado en la plantilla de chat; activarlo en el cliente no tiene efecto.
- Los archivos GGUF no incluyen valores de muestreo por defecto; hay que configurarlos en la aplicación.
- Presupuestos de tokens recomendados por tipo de destino (700 para prosa y tags de imagen, 1.800 para JSON, 1.100 para vídeo, 1.400 para música y canciones); superarlos puede degradar la salida.
- Idiomas soportados no documentados formalmente en metadatos; la model card afirma aceptar cualquier idioma de entrada, pero no hay evaluación publicada.
- Longitud de contexto no disponible, lo que impide planificar conversaciones largas o entradas extensas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones de los modelos destino a los que se dirigen los prompts.
- El repositorio ocupa 60,8 GB en total por incluir todas las cuantizaciones; descargar solo el archivo necesario.

## Enlaces

- Hugging Face: https://huggingface.co/exalandru/Stylus-4B-GGUF
- Modelo base: https://huggingface.co/exalandru/Stylus-4B
- Página del autor: https://exalandru.com/stylus-4b
- Logo del modelo: https://huggingface.co/exalandru/Stylus-4B/resolve/main/assets/stylus-4b-logo.png
