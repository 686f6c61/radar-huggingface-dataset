# Gramscii-IT/QueryTranslator-0.8B

## Resumen

QueryTranslator-0.8B es un adaptador LoRA sobre Qwen3.5-0.8B desarrollado por Gramscii-IT que reescribe una consulta de busqueda en el idioma de los documentos sobre los que se va a buscar, en el par italiano-ingles. Resuelve un problema concreto de la busqueda hibrida multilingue: la busqueda semantica por embeddings y el reranker entienden cualquier idioma, pero la busqueda por palabras (indice invertido tipo BM25) solo casa terminos dentro de un mismo idioma, de modo que cada lengua necesita su propio indice y la consulta debe traducirse para consultarlo.

El modelo es una destilacion: aprende las traducciones de un profesor 34 veces mayor, Qwen3.8-27B, y se evalua por lo que la busqueda encuentra despues, no por la fidelidad literal de la traduccion. Con solo 10,8 millones de parametros entrenables sobre una base de 0,8B, iguala en recuperacion cross-lingual a modelos de 4B, 35B (MoE con 3B activos) y 284B, y responde en 0,16 s por consulta en una A100 con llama.cpp.

Su relevancia practica esta en el coste: el adaptador pesa 21,7 MB en F16 y comparte la misma base GGUF Q8_0 que otros adaptadores de Gramscii (SemanticRepair-0.8B, ToolChooser-0.8B), de forma que un unico modelo base sirve para varias tareas sumando adaptadores en lugar de desplegar un modelo distinto por funcion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-0.8B) con adaptador LoRA |
| Parametros totales | 10.822.656 (adaptador LoRA); base Qwen3.5-0.8B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens en la configuracion de despliegue recomendada |
| Tipos de cuantizacion | Base Q8_0 (GGUF); adaptador F16 (GGUF LoRA) |
| Idiomas soportados | Italiano e ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (base Q8_0 y adaptador LoRA F16) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango bajo sobre Qwen3.5-0.8B en su revision `2fc06364`, entrenado mediante destilacion de un profesor Qwen3.8-27B. El adaptador final pesa 21.671.008 bytes en F16 (sha256 `2cd2981ab2673b84ea36ad0ee2d033e28838c449a571ae5c891d6276c0acc9ee`) y se aplica sobre la base cuantizada Q8_0 (833.592.320 bytes, sha256 `6a94a8273ab1fc5735743967b621eb5a3baba8e36a202f61c20dc47fbb80eb51`). El repositorio no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset de destilacion.

La innovacion principal es el enfoque de evaluacion y de uso: la traduccion solo alimenta el indice de palabras, nunca la busqueda semantica ni el reranker, que siguen leyendo los terminos originales del usuario. Esto convierte un error de traduccion en un falso positivo potencial (candidatos anadidos) y nunca en una perdida de resultados (candidatos eliminados), lo que hace el sistema tolerante a fallos del traductor. El modelo se usa con la plantilla de chat de la base, modo thinking desactivado, y recibe un system prompt con marcadores `{output_language}`, `{source_language}` y `{question}`.

## Capacidades

- Traduccion de consultas de busqueda entre italiano e ingles, preservando numeros y codigos.
- Generacion de una unica linea de salida bien formada (100% de formato correcto en el conjunto de evaluacion).
- Integracion en pipelines de busqueda hibrida como preprocesado del indice de palabras.
- Ejecucion como adaptador LoRA intercambiable sobre una base compartida, con seleccion por peticion mediante escala de LoRA.
- Soporte multilingue limitado al par italiano-ingles.
- No dispone de tool calling, capacidades de agente, vision ni audio segun la informacion disponible.

## Casos de uso

- Busqueda documental multilingue en bibliotecas: la consulta del usuario se traduce al idioma de los pasajes antes de lanzar la busqueda BM25, de modo que un usuario que pregunta en ingles encuentra documentos en italiano (38 de 200 documentos encontrados frente a 23 sin traduccion).
- Recuperacion aumentada por generacion (RAG) sobre corpus bilingues: el adaptador genera la variante traducida de la consulta para el indice invertido mientras la busqueda vectorial y el reranker operan sobre el texto original, sin coste adicional de un modelo grande.
- Portales de datos abiertos: traduccion de peticiones para localizar el dataset que responde a una consulta descrita en otro idioma (8 de 31 datasets encontrados frente a 7 sin traduccion).
- Despliegue de bajo coste en produccion: 0,16 s por consulta en una A100 con llama.cpp, mas rapido que alternativas de 4B (0,23 s), 35B (0,41 s) y 284B (0,85 s), lo que permite traducir cada consulta en linea sin cache.
- Servicio multi-funcion con base compartida: al reutilizar la misma base Q8_0 que SemanticRepair-0.8B y ToolChooser-0.8B, un unico servidor llama.cpp puede atender reparacion semantica, seleccion de herramientas y traduccion de consultas cargando adaptadores de 21,7 MB.
- Sistemas de busqueda reproducibles y auditables: los hashes sha256 publicados de base y adaptador permiten fijar versiones exactas en pipelines de CI/CD y garantizar que los resultados de recuperacion son reproducibles.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Traductor | Documentos encontrados de 200 | MRR | Datasets encontrados de 31 | MRR | Segundos por peticion |
|---|---|---|---|---|---|
| Sin traduccion (palabras del usuario) | 23 | 0.056 | 7 | 0.145 | — |
| QueryTranslator-0.8B | 38 | 0.103 | 8 | 0.142 | 0.16 |
| Qwen3.5-4B ajustado por Gramscii | 37 | 0.096 | 8 | 0.137 | 0.23 |
| Qwen3.5-4B, thinking off | 36 | 0.100 | — | — | 0.33 |
| Qwen3.6-35B-A3B, thinking off (MoE, 3B activos) | 37 | 0.100 | — | — | 0.41 |
| DeepSeek-V4-Flash | 37 | 0.102 | 8 | 0.137 | 0.85 |
| Qwen3.5-0.8B sin adaptador | 25 | 0.067 | — | — | 0.11 |

Metricas de traduccion sobre 382 peticiones reservadas (223 a italiano, 159 a ingles), comparadas con la traduccion del profesor Qwen3.8-27B:

| Metrica | Valor |
|---|---|
| Coincidencia exacta con el profesor (%) | 33.2 |
| Formato correcto: una linea, numeros y codigos conservados, peticion no copiada (%) | 100.0 |
| F1 medio de palabras compartidas con el profesor (%) | 90.9 |

Las busquedas se midieron con el muestreo indicado en la ficha de cada modelo (greedy para este), sobre una NVIDIA A100 64 GB con llama.cpp, una peticion a la vez, mediana de 50 peticiones; DeepSeek-V4-Flash sobre tres GPU.

## Requisitos de hardware

- VRAM estimada: la base Q8_0 ocupa aproximadamente 0,83 GB en disco y el adaptador 21,7 MB; con overhead de contexto de 8192 tokens, el uso de VRAM se mantiene por debajo de 2 GB.
- GPU recomendadas: A100 64 GB es el entorno de referencia de las mediciones; cualquier GPU consumer moderna (RTX 3060 12 GB en adelante) es sobrada para este modelo.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 2-3 GB de VRAM libre.
- Opciones de despliegue: llama.cpp mediante `llama-server` con `--lora`, `--jinja`, `-ngl 99`, `-c 8192`, `--no-context-shift` y `--cache-ram 0`. No se documentan otras opciones (vLLM, TGI, Ollama) en la informacion disponible.
- Latencia: 0,16 s por peticion (mediana de 50) en A100 con llama.cpp; la base sin adaptador tarda 0,11 s, por lo que el coste del adaptador es de unos 0,05 s.
- Throughput: no disponible; las mediciones son de una peticion a la vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Documentos de 200 | MRR | Segundos/peticion | Licencia |
|---|---|---|---|---|---|---|
| QueryTranslator-0.8B | 0,8B + LoRA 10,8M | 8192 | 38 | 0.103 | 0.16 | Apache-2.0 |
| Qwen3.5-4B ajustado por Gramscii | 4B | no disponible | 37 | 0.096 | 0.23 | no disponible |
| Qwen3.6-35B-A3B (MoE, 3B activos) | 35B (3B activos) | no disponible | 37 | 0.100 | 0.41 | no disponible |
| DeepSeek-V4-Flash | no disponible | no disponible | 37 | 0.102 | 0.85 | no disponible |

La ventaja del modelo no esta en superar a los grandes en calidad (las diferencias de MRR son marginales), sino en igualarlos con un adaptador de 21,7 MB y la mitad o un sexto del tiempo de respuesta, sobre una base de 0,8B que cabe en cualquier GPU.

## Limitaciones y advertencias

- Solo cubre el par italiano-ingles; no hay soporte documentado para otros idiomas.
- La coincidencia exacta con la traduccion del profesor es del 33,2%: las traducciones difieren a nivel de palabra, aunque el F1 medio es del 90,9%.
- El modelo solo debe alimentar el indice de palabras; usarlo para la busqueda semantica o el reranker anularia la tolerancia a errores de traduccion descrita por el autor.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente; los conjuntos de evaluacion son propios (gramscii-library-questions, gramscii-opendata-requests, gramscii-query-translations).
- El conjunto de datos abiertos es pequeno (31 peticiones), por lo que las diferencias de recuperacion en ese escenario tienen baja significacion estadistica.
- Riesgo de alucinacion en la traduccion: puede introducir terminos no presentes en la consulta original, lo que anade candidatos falsos al indice de palabras.
- El despliegue requiere llama.cpp con soporte de LoRA y `--jinja`; no se documentan rutas alternativas de servido.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda fijar los sha256 de base y adaptador para garantizar reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gramscii-IT/QueryTranslator-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Adaptador hermano SemanticRepair-0.8B: https://huggingface.co/Gramscii-IT/SemanticRepair-0.8B
- Adaptador hermano ToolChooser-0.8B: https://huggingface.co/Gramscii-IT/ToolChooser-0.8B
