# ilovevodka/quarto-1-26b-a4b-gguf

## Resumen

Quarto 1 es un modelo conversacional y de ingeniería de software desarrollado por Reacto Labs, obtenido mediante fine-tuning sobre Gemma 4 26B A4B en su variante Heretic sin censura. Se distribuye en este repositorio como cuantización GGUF en formato Q4_K_M (15,64 GB) junto con un proyector multimodal BF16 para soporte de visión (capturas de pantalla e imágenes). El modelo emplea una arquitectura Mixture of Experts (MoE) con 25,2 mil millones de parámetros totales y aproximadamente 4 mil millones activos por token, lo que lo sitúa en una franja de eficiencia computacional interesante para despliegue local.

La propuesta diferencial de Quarto 1 es el razonamiento adaptativo: genera un bloque de pensamiento vacío en conversación casual y activa razonamiento estructurado en tareas de programación, refactorización o clonación de interfaces. Además, incorpora llamadas a herramientas nativas (`web_search` y `fetch_url`) y está orientado a los idiomas ruso e inglés. Su licencia Apache 2.0 y el formato GGUF lo hacen directamente utilizable en entornos con llama.cpp, Ollama o servidores compatibles con la API de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en Gemma 4 26B A4B |
| Parametros totales | 25.233.142.046 (~25,2 B) |
| Parametros activos | ~4 B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (archivo principal de 15,64 GB); proyector multimodal BF16 |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado) y proyector multimodal GGUF BF16 |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 26B A4B, una arquitectura MoE con 25,2 mil millones de parámetros totales y aproximadamente 4 mil millones activos por token. Sobre esa base se aplicó un fine-tuning en la variante Heretic sin censura (modelo base `llmfan46/gemma-4-26B-A4B-it-uncensored-heretic`), orientado a conversación y a tareas de ingeniería senior. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación destacada es el razonamiento adaptativo: el modelo decide cuándo emitir razonamiento estructurado (programación, refactorización, clonación de UI) y cuándo responder de forma directa con un bloque de pensamiento vacío en charla casual. También incorpora llamadas a herramientas nativas para búsqueda web y recuperación de URLs. Se distribuye con un proyector multimodal BF16 que habilita el procesamiento de imágenes y capturas de pantalla.

## Capacidades

- Generación de texto conversacional multi-turno en ruso e inglés.
- Razonamiento adaptativo: modo de pensamiento vacío en charla casual y razonamiento estructurado en tareas complejas de código.
- Programación y refactorización de código como caso de uso principal.
- Clonación de interfaces de usuario a partir de descripciones o capturas.
- Soporte multimodal de imágenes y capturas de pantalla mediante el proyector BF16.
- Llamadas a herramientas nativas: `web_search` y `fetch_url`.
- Capacidad de agentes y razonamiento multi-paso en tareas de ingeniería.
- Variante sin censura (uncensored) que relaja los filtros de rechazo del modelo base.

## Casos de uso

- Asistente de programación local: el modelo puede ejecutarse con llama.cpp u Ollama en una estación de trabajo y resolver tareas de refactorización o generación de código con razonamiento estructurado activado automáticamente.
- Clonación de interfaces a partir de capturas: gracias al proyector multimodal BF16, se le puede pasar una imagen de una UI y pedir la implementación en HTML/CSS o en un framework concreto.
- Agente de investigación con navegación web: las herramientas nativas `web_search` y `fetch_url` permiten construir agentes que busquen documentación y recuperen páginas para responder preguntas técnicas.
- Atención al cliente en ruso e inglés: su naturaleza conversacional y el modo de pensamiento vacío en charla casual reducen la latencia en interacciones simples.
- Asistente de ingeniería en pipelines de revisión de código: integrado vía API compatible con OpenAI (el repo incluye el tag `endpoints_compatible`), puede revisar diffs y proponer refactorizaciones.
- Despliegue en entornos con requisitos de privacidad: al ser GGUF y Apache 2.0, puede ejecutarse íntegramente en local sin enviar datos a servicios externos.
- Generación de documentación técnica bilingüe ruso-inglés para equipos mixtos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 15,64 GB, por lo que se necesita aproximadamente 16-18 GB de VRAM para cargarlo completo en GPU, más overhead de contexto KV.
- GPU recomendadas: A100 40 GB, H100, RTX 4090 24 GB (cabe con margen), RTX 3090 24 GB.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 con la cuantización Q4_K_M; en GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) el margen es muy ajustado y puede requerir offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con la API de OpenAI (el repo incluye el tag `endpoints_compatible`), y en general cualquier runtime que soporte GGUF con proyector multimodal.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Quarto 1 26B A4B GGUF | 25,2 B totales / ~4 B activos | no disponible | Apache 2.0 | GGUF Q4_K_M | Fine-tune sin censura de Gemma 4 26B A4B con razonamiento adaptativo y visión |
| Gemma 4 26B A4B (base) | 25,2 B totales / ~4 B activos | no disponible | no disponible | no disponible | Modelo base oficial del que deriva Quarto 1 |
| llmfan46/gemma-4-26B-A4B-it-uncensored-heretic | 25,2 B totales / ~4 B activos | no disponible | no disponible | no disponible | Modelo base directo del fine-tuning |
| Gemma 2 27B (referencia de tamaño similar) | 27 B densos | 8K | Gemma Terms | safetensors, GGUF | Alternativa densa de tamaño comparable; sin datos de comparación directa |

La comparación cuantitativa de rendimiento entre Quarto 1 y alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Al ser una variante "uncensored", el modelo puede producir contenido que los modelos alineados rechazarían; requiere filtros propios en producción.
- Riesgo de alucinación estándar en modelos de lenguaje; no hay datos de evaluación que lo cuantifiquen.
- Soporte de idiomas limitado a ruso e inglés; el rendimiento en castellano no está garantizado ni documentado.
- La longitud de contexto no está especificada en la información disponible, lo que dificulta planificar casos de uso con ventanas largas.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Gemma 4 y del modelo intermedio Heretic, cuyas licencias no están detalladas en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validación del modelo.
- El proyector multimodal es un archivo separado (BF16); si no se carga junto con el GGUF principal, se pierde la capacidad de visión.
- No se han publicado benchmarks, por lo que el rendimiento real frente a alternativas no está verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ilovevodka/quarto-1-26b-a4b-gguf
- Modelo base: https://huggingface.co/llmfan46/gemma-4-26B-A4B-it-uncensored-heretic
