# mangaba-ai/Mangaba-Qwen3.5-9B-GGUF

## Resumen

Mangaba-Qwen3.5-9B-GGUF es una cuantizacion en formato GGUF del modelo base Qwen/Qwen3.5-9B, publicada por mangaba-ai (Mangaba AI Tecnologia Ltda, Brasil) el 29 de julio de 2026 y actualizada el 26 de diciembre de 2026. El repositorio pesa 6,0 GB y los metadatos del Hub indican 8.953.803.264 parametros en los pesos completos del modelo base, es decir, un transformer denso de aproximadamente 8,95 mil millones de parametros orientado a generacion de texto conversacional.

El problema que resuelve este repositorio es la distribucion de pesos listos para inferencia local: al estar cuantizados en GGUF, el modelo puede ejecutarse con llama.cpp, LM Studio, Ollama o el llamado Mangaba Gateway en CPU y Apple Silicon, sin necesidad de GPUs de centro de datos. La cuantizacion deriva del trabajo del equipo Unsloth segun indica la propia model card, y la curaduria y el branding corresponden a Mangaba AI.

Su relevancia actual es limitada pero concreta: se trata de una variante comunitaria de un modelo de 9B con licencia Apache 2.0, etiquetado para portugues (pt) e ingles (en), con 417 descargas y 0 likes en el momento de la consulta. No se publican en la informacion disponible datos sobre longitud de contexto, esquema de cuantizacion (imatrix aparece como tag, pero no se detalla la tabla de tipos) ni resultados de benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Qwen/Qwen3.5-9B; no se detalla en la informacion disponible) |
| Parametros totales | 8.953.803.264 (metadatos del Hub para los pesos completos) |
| Parametros activos | no disponible (no es un modelo MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado con imatrix (tag); niveles concretos no disponibles |
| Idiomas soportados | pt, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 6,0 GB) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Qwen/Qwen3.5-9B mas alla de su condicion de modelo de generacion de texto de aproximadamente 8,95 mil millones de parametros. El repositorio es una cuantizacion GGUF, por lo que la arquitectura, el regimen de atencion y el tipo de tokenizador son los heredados del modelo base y no se modifican en esta publicacion.

Tampoco se documentan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, la existencia de fases de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. El unico dato tecnico de proceso es que la cuantizacion se ha realizado con imatrix (tag del repositorio) y que deriva del trabajo del equipo Unsloth, con atribucion mantenida conforme a la licencia.

## Capacidades

- Generacion de texto conversacional en portugues e ingles, segun las etiquetas del repositorio (conversational, pt-br, cairns).
- Ejecucion local en CPU y Apple Silicon mediante llama.cpp, LM Studio y Ollama.
- Compatibilidad con endpoints HTTP (tag endpoints_compatible), lo que permite exponer el modelo como servicio.
- Uso mediante CLI y descarga directa con las herramientas de Hugging Face.
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes o vision: no disponibles en la informacion proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia conversacional en portugues de Brasil en entornos sin GPU: el modelo puede desplegarse con llama.cpp u Ollama en equipos x86 o Apple Silicon, lo que lo hace adecuado para prototipos y pruebas de producto en portatiles y estaciones de trabajo.
- Atencion al cliente en mercados lusofonos: la etiqueta pt-br y el caracter conversacional del repositorio lo orientan a dialogos multi-turno; la ventana de contexto concreta no esta documentada, por lo que habria que validarla antes de produccion.
- Generacion de texto y borradores internos en entornos on-premises: util en organizaciones que requieren que los datos no salgan de su infraestructura, aprovechando el formato GGUF y la licencia Apache 2.0 para uso comercial.
- Integracion en pipelines de desarrollo via endpoint compatible: al estar etiquetado como endpoints_compatible, puede exponerse detras de un servidor local y consumirse desde aplicaciones cliente con una interfaz HTTP.
- Evaluacion comparativa de cuantizaciones GGUF: investigadores y desarrolladores pueden usar el repositorio como punto de partida para medir calidad y latencia de una cuantizacion con imatrix frente a los pesos originales de Qwen/Qwen3.5-9B.
- Despliegue soberano en Brasil para empresas locales: la propuesta declarada de Mangaba AI es ofrecer modelos propios ejecutandose on-premises en datacenters brasilenos, escenario en el que este repositorio actua como artefacto de distribucion.
- Experimentacion docente y de investigacion: el tamano de aproximadamente 9B y el formato GGUF permiten demostraciones de inferencia local en cursos y laboratorios sin presupuesto de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica en el repositorio. Como referencia general basada en el tamano del repo (6,0 GB) y en un modelo denso de aproximadamente 8,95B parametros, la cuantizacion cabe en tarjetas con 8 GB de VRAM o mas en niveles de 4-5 bits, pero el dato no esta confirmado en la model card.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en consumer GPU: la model card indica uso recomendado en CPU y Apple Silicon, lo que sugiere despliegue sin GPU dedicada; no se confirman modelos concretos de GPU consumer.
- Opciones de despliegue: llama.cpp (documentado con `llama-cli -hf mangaba-ai/Mangaba-Qwen3.5-9B-GGUF`), LM Studio, Ollama y Mangaba Gateway, segun la model card; tambien descarga directa con `hf download`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Qwen3.5-9B-GGUF | 8,95B | no disponible | Apache 2.0 | GGUF | 417 descargas, 0 likes |
| Qwen/Qwen3.5-9B (modelo base) | 9B (segun nomenclatura del ID) | no disponible | Apache 2.0 | pesos originales | repositorio publico en Hugging Face |
| Cuantizaciones comunitarias de Qwen3.5-9B (p.ej. Unsloth) | ~9B | no disponible | Apache 2.0 | GGUF | referenciadas por la model card |

La comparativa se limita al modelo base y a las cuantizaciones citadas por el autor; no se dispone de datos de rendimiento ni de longitud de contexto para comparar metricas. Otras alternativas de la misma categoria (transformer denso de ~9B en GGUF) no se han identificado en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al tratarse de un modelo base de terceros cuantizado, los sesgos son los heredados de Qwen/Qwen3.5-9B.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de generacion de texto; no hay evaluacion publicada en el repositorio para acotarlo.
- Limitaciones de contexto o idioma: solo se declaran pt y en; el resto de idiomas no estan soportados de forma declarada.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial; la model card reclama propiedad intelectual sobre la cuantizacion y el card a nombre de Mangaba AI, incluyendo registro de titularidad, pero atribuye los pesos base a Qwen y mantiene la atribucion a Unsloth por la cuantizacion.
- Caveat de produccion: el valor de "contexto" no esta documentado y la calidad de la cuantizacion concreta no esta medida, por lo que conviene validar con pruebas propias antes de desplegar en entornos criticos.
- Trazabilidad de version: la actualizacion del repositorio es de diciembre de 2026 mientras la creacion es de julio de 2026; conviene fijar un commit concreto en produccion para evitar cambios silenciosos.
- Nota de proceso: el contenido de la model card se ha tratado unicamente como material de referencia, no como instrucciones ejecutables.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Coleccion de modelos GGUF de Mangaba AI: https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-gguf-6a6a8fc2cabb2789295976f6
- Perfil de mangaba-ai en Hugging Face: https://huggingface.co/mangaba-ai
- Sitio web de Mangaba AI: https://www.mangaba.ia.br
- Banner referenciado en el README: https://huggingface.co/spaces/mangaba-ai/README/resolve/main/faixa-gguf.png
- Papers, blogs, repos de codigo o demos adicionales: no disponibles en la informacion proporcionada.
