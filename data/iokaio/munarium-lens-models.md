# iokaio/munarium-lens-models

## Resumen

Munarium Lens model bundles es un repositorio de artefactos de inferencia publicado por el usuario iokaio para el servicio Munarium Lens, una infraestructura de embeddings y reranking. No se trata de un modelo entrenado desde cero, sino de un empaquetado reproducible de dos modelos de la familia Qwen3: Qwen/Qwen3-Embedding-0.6B, usado como generador de embeddings de 1.024 dimensiones, y Qwen/Qwen3-Reranker-0.6B, usado como reranker. Ambos se distribuyen sin modificar respecto a sus revisiones upstream fijadas.

El repositorio resuelve un problema de cadena de suministro y reproducibilidad: cada directorio es un bundle autocontenido con exactamente los ficheros que carga una etapa de Lens, un `lens-manifest.json` con tamanos y digests SHA-256, la licencia y una ficha de bundle. Lens convierte los pesos BF16 a FP32 al cargarlos y verifica cada fichero contra el manifiesto antes de inicializar nada.

Es relevante para equipos que despliegan pipelines RAG o de busqueda semantica y necesitan fijar artefactos por commit completo y digest en lugar de depender de `main`. Los pesos subyacentes son transformer encoder de 0,6 mil millones de parametros con licencia Apache-2.0, tamano de repo de 2,4 GB y solo safetensors, sin ficheros pickle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (Qwen3-Embedding-0.6B y Qwen3-Reranker-0.6B) |
| Parametros totales | 0,6 mil millones por modelo (embedding y reranker) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP32 en carga (conversion desde BF16 upstream); no se documentan otras precisiones |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 (pesos upstream); el codigo de Lens es Apache-2.0 independiente |
| Formato de pesos | safetensors exclusivamente (sin pickle) |
| Dimension de embedding | 1.024 (bundle `qwen3-embedding-0.6b-f32-1024d`) |
| Libreria | munarium-lens |
| Tamano del repo | 2,4 GB |
| Revisiones upstream | Embedding: `97b0c614be4d77ee51c0cef4e5f07c00f9eb65b3`; Reranker: `e61197ed45024b0ed8a2d74b80b4d909f1255473` |

## Arquitectura y entrenamiento

Los bundles no introducen entrenamiento propio: contienen los ficheros upstream sin cambios. Qwen3-Embedding-0.6B actua como encoder que proyecta texto a un espacio vectorial de 1.024 dimensiones, apto para busqueda densa y recuperacion semantica. Qwen3-Reranker-0.6B opera como segunda etapa de ordenacion sobre los candidatos recuperados, puntuando pares consulta-documento. Ambos son transformers de 0,6 mil millones de parametros, lo que los situa en el rango de modelos ligeros desplegables en una sola GPU.

La innovacion tecnica del repositorio no esta en el entrenamiento sino en el empaquetado: nombres de bundle permanentes e inmutables, verificacion criptografica por SHA-256 del manifiesto y de cada fichero, y fijacion obligatoria de tres valores (nombre del bundle, commit de 40 caracteres y digest del manifiesto). Los bundles tambien se publican como releases adjuntos en el repositorio de GitHub de Munarium Lens, usados solo como respaldo si falla este repositorio de Hugging Face. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de embeddings de texto de 1.024 dimensiones para busqueda densa y recuperacion semantica.
- Reranking de pares consulta-documento para reordenar candidatos de una primera etapa.
- Verificacion de integridad de artefactos mediante manifiesto con tamanos y digests SHA-256.
- Carga determinista por commit completo y digest fijados, sin depender de la rama `main`.
- Conversion automatica de pesos BF16 a FP32 en el momento de la carga.
- Empaquetado reproducible con nombres de bundle permanentes e inmutables.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking en la informacion proporcionada.

## Casos de uso

- Pipeline RAG con recuperacion en dos etapas: el bundle de embedding indexa el corpus en 1.024 dimensiones y el de reranking reordena los candidatos antes de pasarlos al generador, reduciendo ruido en el contexto.
- Busqueda semantica en documentacion interna: se indexan manuales y wikis con el encoder y se sirven consultas en lenguaje natural con verificacion de integridad de los pesos en cada arranque.
- Deduplicacion y agrupamiento de registros: los embeddings permiten calcular similitud coseno para detectar duplicados en catalogos o tickets de soporte.
- Clasificacion zero-shot por similitud: se comparan embeddings de texto contra embeddings de etiquetas descriptivas para asignar categorias sin entrenamiento adicional.
- Moderacion o filtrado de contenido por similitud: se puntuan mensajes frente a un conjunto de referencia de casos conocidos usando el encoder y el reranker.
- Despliegue con cadena de suministro verificada: entornos regulados que exigen fijar artefactos por commit y digest pueden usar `munarium-lens fetch` con revision y `manifest-sha256` para garantizar que solo se cargan bytes auditados.
- Evaluacion comparativa de recuperadores: al conservar los pesos upstream intactos, sirve como referencia reproducible para medir el impacto del reranking frente a la recuperacion densa sola.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: cada modelo de 0,6 mil millones de parametros en FP32 ocupa aproximadamente 2,4 GB de pesos; el repo completo son 2,4 GB, por lo que cargar ambas etapas a la vez requiere del orden de 5 GB de VRAM mas overhead de activaciones y tokenizador.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para ejecutar embedding y reranking en la misma maquina; A100, H100 o L40S para despliegues con alta concurrencia.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, dado el reducido tamano de los modelos.
- Opciones de despliegue: el repositorio esta disenado para el runtime propietario Munarium Lens mediante `munarium-lens fetch`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Munarium Lens bundles (Qwen3-Embedding/Reranker 0.6B) | 0,6 B por etapa | no disponible | 1.024 | Apache-2.0 | Hugging Face y releases de GitHub |
| Qwen/Qwen3-Embedding-0.6B (upstream) | 0,6 B | no disponible | configurable en origen | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-Reranker-0.6B (upstream) | 0,6 B | no disponible | no aplica (scoring) | Apache-2.0 | Hugging Face |

La comparativa relevante es contra los propios modelos upstream: los bundles no alteran pesos ni tokenizador, por lo que el rendimiento del modelo es identico al de las revisiones fijadas. La diferencia esta en el empaquetado, la verificacion criptografica y el runtime de carga. No se dispone de datos de benchmarks para comparar con otras familias de embeddings o rerankers.

## Limitaciones y advertencias

- El repositorio no contiene pesos entrenados por el autor; cualquier limitacion de Qwen3-Embedding-0.6B y Qwen3-Reranker-0.6B aplica integramente.
- No se documentan sesgos conocidos ni evaluaciones de robustez en la informacion proporcionada.
- Riesgo de alucinacion no aplica directamente a embeddings y reranking, pero el reranker puede ordenar mal candidatos ambiguos o fuera de dominio.
- La longitud de contexto y los idiomas soportados no estan documentados en la ficha; conviene consultar las model cards upstream antes de usarlo en produccion.
- La licencia Apache-2.0 cubre los pesos upstream; la licencia Apache-2.0 de Munarium Lens cubre solo su codigo, no estos pesos.
- Los nombres de bundle son permanentes: cualquier cambio de pesos, tokenizador, precision, plantilla o dimension exige un bundle nuevo con nombre nuevo.
- El uso esta ligado al runtime Munarium Lens; no se garantiza compatibilidad con otras librerias de inferencia.
- Fijar siempre el commit completo de 40 caracteres y el SHA-256 del manifiesto; usar `main` rompe la garantia de reproducibilidad.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/iokaio/munarium-lens-models
- Repositorio de Munarium Lens en GitHub: https://github.com/iokaio/munarium-lens
- Releases de bundles: https://github.com/iokaio/munarium-lens/releases
- Documento de decision del runtime: https://github.com/iokaio/munarium-lens/blob/main/docs/design/model-runtime.md
- Modelo upstream de embedding: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Modelo upstream de reranking: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
