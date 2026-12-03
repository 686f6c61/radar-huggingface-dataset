# hayato-kitano/sarashina2.2-0.5b-medqa-ja

## Resumen

sarashina2.2-0.5b-medqa-ja es un ajuste fino del modelo japonés Sarashina2.2-0.5B-Instruct, desarrollado por sbintuitions, especializado en responder preguntas médicas en japonés a partir de documentos de referencia en un esquema de generación aumentada por recuperación (RAG). Lo publica el usuario hayato-kitano como modelo de investigación para pruebas de concepto internas, con licencia MIT y un peso total de 793 millones de parámetros en formato safetensors.

El modelo no es un asistente médico general: está entrenado para ceñirse a los documentos que recibe, citar la fuente con marcadores numéricos del tipo `[1]` y responder con una frase de plantilla cuando la evidencia no aparece en el contexto. También aprende a rechazar preguntas que piden diagnóstico, prescripción o decisiones terapéuticas individuales, lo que lo convierte en una pieza acotada dentro de un pipeline de consulta documental.

Su relevancia práctica está en que demuestra un patrón de ajuste pequeño y barato (LoRA fusionado sobre una base de 0.5B, entrenado en una GPU L4 de Google Colab) para tareas de question answering médico con atribución de fuentes en un idioma con poca oferta de modelos abiertos. La model card reporta una mejora sustancial en coincidencia con la respuesta de referencia al pasar de la base sin ajuste a este modelo con recuperación: de 0.328 a 0.784 en F1 de bigramas de caracteres.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama, según tags del repo) |
| Parametros totales | 793.048.320 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el entrenamiento usó máximo 2.048 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; el repo no documenta GGUF ni cuantizaciones alternativas) |
| Idiomas soportados | Japonés (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La base es Sarashina2.2-0.5B-Instruct, un modelo decoder-only de la familia Llama según las etiquetas del repositorio, con 793 millones de parámetros. Sobre esa base se aplicó un ajuste LoRA con r=16, alpha=32, dropout=0.05 sobre todas las capas lineales, y después se fusionó el adaptador en los pesos del modelo, de modo que el artefacto publicado es un modelo completo y no un adaptador. El adaptador aislado se distribuye por separado en el repositorio sarashina2.2-0.5b-medqa-ja-lora.

El entrenamiento usó 21.000 ejemplos derivados de ApolloCorpus-ja, la traducción al japonés del corpus médico Apollo (Wang et al., arXiv:2403.03640). La composición es de 10.000 ejemplos de QA normal, 9.460 en formato RAG (documento correcto más documentos irrelevantes, con respuesta citada), 540 de respuesta sin fundamento y 1.000 de rechazo de preguntas fuera de alcance generadas por plantilla. Se entrenó 2 épocas con tasa de aprendizaje 2e-4 y schedule cosine, batch efectivo 32, longitud máxima 2.048 tokens y precisión bf16, con pérdida calculada solo sobre la parte de respuesta. La pérdida de validación final fue 0.879. No se documenta una fase de RLHF ni de DPO.

## Capacidades

- Generación de texto y respuesta a preguntas médicas generales en japonés, condicionada a documentos de referencia.
- Citación de fuentes mediante marcadores numéricos (`[1]`, `[2]`) al final de las respuestas.
- Abstención explícita cuando la evidencia no está en el contexto proporcionado, mediante frase de plantilla.
- Rechazo de preguntas que solicitan diagnóstico, prescripción o decisión terapéutica individual.
- Formato conversacional con plantilla de chat (system + user) compatible con `apply_chat_template` de transformers.
- Integración en pipelines RAG con recuperación léxica y vectorial más reranking (así se evaluó).
- No dispone de visión, audio, tool calling ni modo de razonamiento extendido según la información disponible.

## Casos de uso

- Búsqueda documental médica interna: un equipo de investigación indexa resúmenes de artículos y usa el modelo para responder consultas citando los fragmentos recuperados, aprovechando que el entrenamiento RAG le enseña a ceñirse al contexto.
- Prueba de concepto de asistentes con atribución: sirve para validar la viabilidad de un flujo RAG con citas verificables antes de invertir en un modelo mayor, dado su coste de inferencia mínimo.
- Filtrado de preguntas fuera de alcance en un chatbot sanitario: el rechazo entrenado permite descartar solicitudes de diagnóstico o prescripción y derivarlas a personal sanitario.
- Generación de borradores de respuestas para revisión humana: un documentalista o divulgador puede usar la salida citada como punto de partida y verificar cada referencia antes de publicar.
- Evaluación de pipelines de recuperación: al medir la tasa de abstención y la coincidencia con respuestas de referencia, sirve como banco de pruebas para comparar configuraciones de búsqueda y reranking.
- Docencia y formación en terminología médica japonesa: permite construir ejercicios de lectura de literatura científica donde el alumno comprueba las citas generadas contra los textos originales.
- Despliegue en hardware modesto: por su tamaño, puede ejecutarse en una única GPU de consumo para demostraciones locales sin conexión.

## Benchmarks y rendimiento

Evaluación sobre 2.000 preguntas de test no vistas en entrenamiento. En la configuración con RAG, el documento correcto se incorpora a la base de conocimiento solo en evaluación, con recuperación por palabra clave más búsqueda vectorial (ruri-v3-310m) y reranker (japanese-reranker-cross-encoder-small-v1).

| Configuracion | Coincidencia con respuesta de referencia (F1 de bigramas de caracteres) | Tasa de respuesta | Formato de cita correcto | Preguntas fuera de alcance no respondidas | Abstención sin documento correcto |
|---|---|---|---|---|---|
| Base sin recuperación | 0.328 | 100% | – | 0% | – |
| Base con recuperación | 0.088 | 16.2% | 100% | 85% | 89.3% |
| Este modelo sin recuperación | 0.402 | 100% | – | 100% | – |
| Este modelo con recuperación | 0.784 | 83.9% | 100% | 100% | 84.7% |

El autor advierte que la métrica de coincidencia es automática, basada en solapamiento de caracteres, y que el escenario con el documento correcto disponible favorece a un modelo que tiende a citar el texto literal; no equivale a corrección médica y no se realizó evaluación humana por profesionales sanitarios. La prueba de rechazo usó 200 preguntas generadas por plantilla, sin validar la robustez ante formulaciones diversas.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 1,6 GB solo para pesos, más overhead de activaciones y caché KV; cómodo en GPUs con 4 GB o más.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM; el autor entrenó en una NVIDIA L4 de Google Colab, lo que da idea de la escala necesaria.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores; también en iGPU con suficiente memoria compartida si se cuantiza.
- Opciones de despliegue: transformers (referencia documentada), text-generation-inference según las etiquetas del repo, y endpoints compatibles; no se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sarashina2.2-0.5b-medqa-ja | 793 M | no disponible | QA médico japonés con RAG y citas | MIT | Hugging Face |
| sbintuitions/sarashina2.2-0.5b-instruct-v0.1 | 793 M (aprox.) | no disponible | Instrucción general en japonés | MIT | Hugging Face |
| ApolloCorpus / modelos Apollo | no disponible | no disponible | LLM médico multilingüe ligero | no disponible | Paper arXiv:2403.03640 |

La comparación directa con otros ajustes médicos japoneses de tamaño similar no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No debe usarse para decisiones médicas: el autor lo declara modelo de investigación para pruebas de concepto y prohíbe su uso en diagnóstico, prescripción o tratamiento individual.
- Los datos de entrenamiento proceden de traducción automática del inglés, por lo que arrastran errores de terminología y variaciones ortográficas que el modelo puede reproducir.
- Con 0.5B de parámetros, tiende a completar huecos con contenido no presente en los documentos y a generar errores plausibles.
- El corpus se basa en artículos de investigación y no refleja guías clínicas actualizadas.
- La evaluación automática por solapamiento de caracteres no mide corrección médica; no hay validación humana por especialistas.
- La robustez del rechazo ante formulaciones variadas no está verificada; solo se probó con plantillas.
- El contexto máximo real del modelo no está documentado; el entrenamiento se limitó a 2.048 tokens, por lo que contextos mayores no están garantizados.
- Idioma limitado al japonés; no se documenta soporte multilingüe.
- La licencia MIT permite uso comercial, pero los datos ApolloCorpus-ja (Apache-2.0) derivan de múltiples fuentes abiertas cuyas condiciones deben revisarse al redistribuir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hayato-kitano/sarashina2.2-0.5b-medqa-ja
- Adaptador LoRA: https://huggingface.co/hayato-kitano/sarashina2.2-0.5b-medqa-ja-lora
- Modelo base: https://huggingface.co/sbintuitions/sarashina2.2-0.5b-instruct-v0.1
- Dataset de entrenamiento: https://huggingface.co/datasets/kunishou/ApolloCorpus-ja
- Paper Apollo: https://arxiv.org/abs/2403.03640
