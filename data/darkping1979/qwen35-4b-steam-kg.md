# darkping1979/qwen35-4b-steam-kg

## Resumen

qwen35-4b-steam-kg es un adaptador LoRA de tipo SFT (supervised fine-tuning) publicado por el usuario darkping1979 sobre el modelo base Qwen/Qwen3.5-4B. Su proposito es especializar al modelo en la extraccion estructurada de conocimiento (knowledge graph extraction): a partir de documentos de Steam y de un esquema predefinido, el adaptador genera en JSON las entidades, relaciones y eventos contenidos en el texto. El modelo esta etiquetado con el idioma coreano (`ko`) y con la tarea `kg-extraction`.

El adaptador se entreno con datos del dataset propio darkping1979/steam-kg-v2 (642 filas de entrenamiento, 45 de validacion y 41 de test) combinados con datos comunes. Segun la model card, el entrenamiento empleo LoRA en BF16 con rango 16, alpha 32, dropout 0.05 y configuracion all-linear, durante 2 epocas con learning rate 1e-4, batch 2 y longitud maxima 4096. La perdida descendio de 0.09736 a 0.02294, con un minimo de validacion de 0.02013.

Su relevancia es acotada pero clara: demuestra un flujo completo de especializacion de un modelo de 4B para extraccion de grafos de conocimiento sobre un dominio concreto (documentacion de Steam), con metricas de F1 por triplete reportadas tanto en validacion como en test. El repositorio ocupa 4.6 GB e incluye pesos en safetensors y GGUF, con 385 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-4B) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (el recuento de parametros del repositorio no esta verificado; no se infiere tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (longitud maxima usada en entrenamiento; contexto nativo del base no disponible) |
| Tipos de cuantizacion | GGUF (se menciona Q8_0 en el ejemplo de uso); safetensors en BF16 para el adaptador |
| Idiomas soportados | Coreano (`ko`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) y GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen3.5-4B, un transformer de 4B parametros. El adaptador se entrena con PEFT en precision BF16, con rango r=16, alpha=32, dropout=0.05 y modulos all-linear. La configuracion de SFT fue de 2 epocas, learning rate 1e-4, batch 2 y max_length 4096. La perdida de entrenamiento paso de 0.09736 a 0.02294 y la mejor perdida de validacion fue 0.02013. No se reportan tiempos de entrenamiento ni consumo de GPU.

Los datos de entrenamiento provienen de darkping1979/steam-kg-v2 (642 filas de train, 45 de validacion, 41 de test) mas datos comunes. La tarea es extraccion de entidades, relaciones y eventos en JSON segun un esquema, aplicada a documentos de Steam. La model card indica que la seleccion del modelo se hizo por F1 medio de tripletes en el conjunto de validacion de Steam, con desempate a favor de SFT. No se menciona RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Extraccion de grafos de conocimiento: genera JSON con entidades, relaciones y eventos a partir de documentos de Steam segun un esquema dado.
- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Extraccion estructurada orientada a esquema (schema-guided extraction).
- Soporte multilingue limitado al coreano (`ko`) segun la metadata del repositorio.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Construccion de grafos de conocimiento sobre catalogos de videojuegos: el adaptador extrae entidades (juegos, desarrolladores, generos), relaciones y eventos de fichas y noticias de Steam en JSON listo para ingesta en una base de datos de grafos.
- Enriquecimiento de bases de datos existentes: dado un corpus de documentos de Steam, el modelo produce tripletes que se pueden validar y fusionar con registros previos mediante reglas de deduplicacion.
- Sistemas de recomendacion basados en conocimiento: los tripletes extraidos alimentan un grafo de relaciones entre juegos, etiquetas y eventos que sirve para consultas y recomendaciones explicables.
- Analisis de eventos y lanzamientos: la extraccion de eventos permite construir lineas temporales de lanzamientos, actualizaciones y cambios de estado de productos en Steam.
- Pipeline de anotacion asistida: el modelo genera borradores de tripletes que un revisor humano valida, reduciendo el coste de anotacion manual en dominios de videojuegos.
- Servicio local de extraccion: segun la model card, se despliega con `llama-server -hf <cuenta>/qwen35-4b-steam-kg:Q8_0 --port 8090` y se le envian esquema y documento para obtener el JSON, lo que permite integrarlo en un microservicio interno sin dependencia de la nube.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Baseline, F1 de validacion (global) | 0.2101 |
| Baseline, F1 de validacion (Steam) | 0.2318 |
| SFT, F1 de validacion (global) | 0.7962 |
| SFT, F1 de validacion (Steam) | 1.0000 |
| SFT, F1 en test de Steam (41 filas) | 0.9878 |
| SFT, F1 de entidades en test | 0.9919 |
| SFT, F1 de relaciones en test | 0.9878 |
| SFT, F1 de tripletes de eventos en test | 1.0000 |
| SFT, CQ en test (15 preguntas) | Coverage 0.0667 |
| SFT, CQ en test (preguntas con ruta de referencia) | Coverage 1.0 (1 pregunta) |
| GGUF publico dev (129 documentos) | F1 0.385, CQ 0.192, puntuacion de ranking 0.289 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas anteriores son especificas de la tarea de extraccion de grafos de conocimiento del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base es de 4B parametros; el adaptador LoRA anade una fraccion pequena de parametros. El repositorio ocupa 4.6 GB, pero no se debe inferir el tamano de pesos ni la VRAM a partir del recuento de parametros no verificado.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado; el ejemplo de la model card usa `llama-server` con cuantizacion Q8_0, lo que sugiere despliegue en hardware con capacidad suficiente para un modelo de 4B cuantizado, pero no se especifica GPU concreta.
- Opciones de despliegue: `llama-server` con GGUF (ejemplo de la model card: `llama-server -hf <cuenta>/qwen35-4b-steam-kg:Q8_0 --port 8090`). No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo se apoya en Qwen/Qwen3.5-4B como base, pero no se aportan metricas de otros adaptadores de extraccion de conocimiento ni de modelos de 4B equivalentes.

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen35-4b-steam-kg | No disponible (base 4B + LoRA) | 4096 (entrenamiento) | F1 test Steam 0.9878 | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo esta especializado en extraccion de grafos de conocimiento sobre documentos de Steam; su rendimiento fuera de ese dominio no esta evaluado.
- El idioma declarado es coreano (`ko`); no hay evidencia de soporte para castellano u otros idiomas.
- La metrica CQ en test es muy baja (Coverage 0.0667 sobre 15 preguntas), aunque la model card atribuye esta cifra a que solo 1 pregunta tenia ruta de referencia en el conjunto de test (con Coverage 1.0 en esa pregunta).
- El rendimiento en el conjunto GGUF publico de desarrollo es notablemente inferior al de test (F1 0.385 frente a 0.9878), lo que indica una brecha entre el conjunto de evaluacion y datos mas generales.
- No se reportan tiempos de entrenamiento ni consumo de GPU, lo que limita la reproducibilidad.
- El recuento de parametros del repositorio no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- Riesgo de alucinacion en la generacion de tripletes: el modelo puede producir entidades o relaciones no presentes en el documento; se recomienda validacion contra el esquema y revision humana en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/darkping1979/qwen35-4b-steam-kg
- Dataset: darkping1979/steam-kg-v2 (referenciado en la model card; no se proporciona URL directa)
- Modelo base: Qwen/Qwen3.5-4B (referenciado en la model card; no se proporciona URL directa)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
