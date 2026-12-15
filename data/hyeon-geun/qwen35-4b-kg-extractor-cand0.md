# HYEON-GEUN/qwen35-4b-kg-extractor-cand0

## Resumen

`HYEON-GEUN/qwen35-4b-kg-extractor-cand0` es un adaptador LoRA de tipo PEFT construido sobre el modelo base Qwen/Qwen3.5-4B, orientado a la extraccion de grafos de conocimiento (knowledge graph) en el dominio de patentes de I+D agroalimentaria. Lo publica el usuario HYEON-GEUN como experimento academico y no como un modelo validado de proposito general: la propia model card lo describe como "candidato 0" de un experimento de correccion de prompts.

El adaptador se entrena con LoRA sobre un conjunto de datos publico de patentes agroalimentarias (260 filas de entrenamiento y 12 de validacion) y esta especializado en tareas de extraccion estructurada de entidades y relaciones a partir de texto en coreano. El repositorio incluye pesos en safetensors (adaptador PEFT) y una cuantizacion GGUF Q8_0, con un tamano total de 4,6 GB.

Su relevancia es limitada: se trata de un artefacto de investigacion con cero descargas, sin evaluacion independiente y con resultados exploratorios que no muestran mejora frente a un SFT anterior (F1 medio 0,270 frente a 0,286). Es util como referencia metodologica para experimentos de LoRA SFT en extraccion de conocimiento, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-4B) con adaptador LoRA PEFT |
| Parametros totales | No disponible (el recuento del repositorio no esta verificado; no debe inferirse del tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (la longitud maxima de entrenamiento fue 3072 tokens) |
| Tipos de cuantizacion | GGUF Q8_0 (SHA-256: f4b933b755e83604abba0753c46c274a82984a9d91a1dd045dfb6d58be26e5a6); adaptador en safetensors |
| Idiomas soportados | Coreano (ko) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF |
| Modelo base | Qwen/Qwen3.5-4B (revision de cache 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a) |
| Libreria | peft |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen3.5-4B, un transformer de ~4 mil millones de parametros (segun el identificador del modelo base; la model card no detalla la arquitectura interna del base). El adaptador se configura con r=16, alpha=32, dropout=0,05 y aplicacion "all-linear", es decir, sobre todas las capas lineales del modelo base.

El entrenamiento se realizo con LoRA SFT durante 2 epocas, learning rate 1e-4, batch size 2, acumulacion de gradientes 8, longitud maxima de 3072 tokens y semilla 74. Se selecciono el checkpoint del paso 34 por perdida de validacion. Los datos provienen de un conjunto publico de patentes agroalimentarias (260 filas de entrenamiento y 12 de validacion); la revision "candidato 0" solo corrige duplicados en la lista de campos clave del prompt de usuario. No se reporta RLHF ni DPO.

## Capacidades

- Generacion de texto en coreano orientada a extraccion estructurada de informacion.
- Extraccion de entidades y relaciones para construir grafos de conocimiento en el dominio de patentes de I+D agroalimentaria.
- Soporte de conversacion multi-turno (tag `conversational`).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- El alcance multilingue se limita al coreano segun los metadatos del repositorio.

## Casos de uso

- Extraccion de entidades en patentes agroalimentarias: el adaptador puede procesar el texto de una patente y devolver las entidades y relaciones definidas en el esquema del proyecto, aprovechando el ajuste fino sobre el dominio.
- Revision metodologica de experimentos LoRA: sirve como ejemplo reproducible de configuracion LoRA (r=16, alpha=32, all-linear) y de seleccion de checkpoint por perdida de validacion en tareas de extraccion.
- Prototipado de pipelines de knowledge graph: puede integrarse en un flujo de ingestion de documentos coreanos para generar tripletas candidatas que luego se validan manualmente.
- Investigacion sobre correccion de prompts: el propio repositorio documenta un experimento de deduplicacion de campos clave en el prompt, util como caso de estudio de sensibilidad al prompt en SFT.
- Evaluacion comparativa de adaptadores: al publicar metricas F1, CQ y puntuacion final frente a un SFT previo, permite reproducir y contrastar metodologias de evaluacion en dominios pequenos.
- Despliegue ligero en local: la cuantizacion GGUF Q8_0 permite ejecutar el modelo en entornos con recursos moderados para pruebas de extraccion offline, siempre que se acepte su caracter experimental.

## Benchmarks y rendimiento

La model card reporta una evaluacion exploratoria sobre 129 documentos, con una unica pasada por documento y sin semilla fija. El autor advierte explicitamente que no constituye una validacion final independiente, ya que el conjunto de desarrollo publico se uso para seleccionar el candidato.

| Metrica | SFT anterior | Candidato 0 |
|---|---:|---:|
| F1 medio | 0,286 | 0,270 |
| CQ aprobados | 10/52 | 9/52 |
| Puntuacion final | 0,239 | 0,222 |
| F1 en documentos con participaciones | 0,0580 | 0,0556 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repositorio ocupa 4,6 GB e incluye adaptador safetensors y GGUF Q8_0; el modelo base Qwen/Qwen3.5-4B condiciona el consumo real, pero no se proporcionan cifras de VRAM.
- GPU recomendadas: no disponible. Por el tamano del modelo base (~4B), es razonable esperar ejecucion en GPU de consumo, pero el autor no lo documenta.
- Cabe en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: la presencia de GGUF Q8_0 sugiere compatibilidad con llama.cpp y derivados (Ollama, LM Studio); el adaptador PEFT puede cargarse con transformers + peft. No se documentan configuraciones para vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa: el repositorio no incluye benchmarks frente a modelos externos y el autor solo compara con un SFT anterior propio sin revision de entrenamiento registrada. Como referencia estructural, el modelo base Qwen/Qwen3.5-4B es la alternativa natural (sin ajuste de dominio), pero no se han publicado metricas comparativas en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen35-4b-kg-extractor-cand0 | No disponible (base ~4B) | No disponible | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (base) | No disponible en la informacion | No disponible | No disponible en la informacion | Hugging Face |
| SFT anterior del autor | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo experimental: el autor indica explicitamente que no es un modelo validado ni un reemplazo de modelos publicados.
- Resultados sin mejora: el candidato 0 obtiene metricas inferiores al SFT anterior en todas las metricas reportadas (F1 medio 0,270 frente a 0,286).
- Evaluacion no independiente: el conjunto de desarrollo publico se uso para seleccionar el candidato y la evaluacion se hizo en una sola pasada sin semilla fija.
- Sesgo de dominio: entrenado con solo 260 filas de un dominio muy concreto (patentes agroalimentarias coreanas); no se garantiza generalizacion a otros dominios ni esquemas.
- Idioma: solo coreano; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinacion: no evaluado; en tareas de extraccion estructurada, las entidades o relaciones inventadas son un riesgo relevante y no se reportan metricas de precision.
- Licencia: apache-2.0 en el adaptador, pero deben respetarse tambien las condiciones del modelo base Qwen/Qwen3.5-4B.
- Datos no incluidos: el repositorio no contiene los documentos de desarrollo ni las respuestas originales, lo que dificulta la reproduccion completa.
- Sin soporte documentado de tool calling, agentes ni modo de razonamiento; no debe asumirse su disponibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HYEON-GEUN/qwen35-4b-kg-extractor-cand0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de patentes agroalimentarias: https://huggingface.co/datasets/HYEON-GEUN/agri-rnd-patent-kg
- Datos publicos de origen: https://www.data.go.kr/data/15097833/fileData.do
