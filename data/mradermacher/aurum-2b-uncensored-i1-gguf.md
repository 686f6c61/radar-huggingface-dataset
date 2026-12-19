# mradermacher/Aurum-2B-Uncensored-i1-GGUF

## Resumen

Aurum-2B-Uncensored-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo 2Beyes/Aurum-2B-v1-Uncensored, un modelo de lenguaje de aproximadamente 1.942 millones de parametros derivado de la familia Qwen3.5 y sometido a un proceso de "abliteration" (eliminacion de mecanismos de rechazo) y des censura. El modelo base conserva capacidades de tool calling y vision, y se distribuye bajo licencia Apache 2.0.

El repositorio ofrece exclusivamente pesos cuantizados en formato GGUF con calibracion imatrix (etiqueta i1), lo que permite ejecutar el modelo en hardware de consumo mediante llama.cpp, Ollama u otros motores compatibles con GGUF. Los tamanos van desde 1,1 GB (Q2_K) hasta 1,7 GB (Q6_K), con la variante Q4_K_M (1,4 GB) marcada como recomendada por el autor de las cuantizaciones.

Su relevancia radica en que combina un modelo pequeno (2B) con soporte declarado de tool calling y vision, y con la eliminacion de filtros de rechazo, lo que lo hace atractivo para despliegues locales en entornos con recursos limitados donde se necesite un asistente conversacional sin restricciones de contenido predefinidas. No obstante, la informacion tecnica publicada es escasa y no se han encontrado benchmarks ni detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun tags del repositorio) |
| Parametros totales | 1.942.653.248 (~1,94B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF imatrix (i1): Q2_K, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, Q4_0, IQ4_XS, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (imatrix) y safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es 2Beyes/Aurum-2B-v1-Uncensored, un fine-tune de la familia Qwen3.5 con aproximadamente 1.942 millones de parametros. Los tags del repositorio indican "abliterated" y "uncensored", lo que sugiere que se aplico una tecnica de abliteration para eliminar direcciones de rechazo en el espacio de activaciones, seguida de un ajuste para preservar capacidades generales. Tambien se declaran capacidades de tool calling y vision.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas del modelo base. El repositorio de mradermacher es unicamente un trabajo de cuantizacion: genera pesos GGUF con calibracion imatrix (etiqueta i1) a partir del modelo original, sin modificar la arquitectura. Los archivos mmproj necesarios para la parte de vision, si existen, se encuentran en el repositorio estatico de cuantizaciones del mismo autor.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling / function calling (segun los tags del repositorio).
- Capacidades de vision (segun los tags; los archivos mmproj estan en el repositorio estatico).
- Comportamiento "uncensored" / "abliterated": el modelo no aplica los filtros de rechazo habituales del modelo original.
- Razonamiento multi-turno y conversacional (tag "conversational").
- No se documentan capacidades especificas de matematicas, codigo o agentes multi-paso.

## Casos de uso

- Asistente conversacional local sin filtros: puede desplegarse en un portatil o estacion de trabajo con llama.cpp u Ollama para mantener conversaciones multi-turno en ingles, aprovechando su tamano reducido (1,4 GB en Q4_K_M) y la ausencia de rechazos predefinidos.
- Prototipado rapido de agentes con tool calling: el modelo declara soporte de function calling, por lo que puede integrarse en flujos que requieran invocar herramientas externas en entornos de desarrollo con GPU modesta.
- Analisis de imagenes en local: si se descargan los archivos mmproj del repositorio estatico, el modelo puede procesar imagenes junto con texto, util para tareas de descripcion o extraccion de informacion en entornos sin conexion.
- Evaluacion de seguridad y red-teaming: al ser un modelo abliterated, es util para estudiar comportamientos de modelos sin filtros y para generar casos de prueba adversarios en investigacion de alineamiento.
- Generacion de contenido creativo sin restricciones: escritura de ficcion o guiones donde se requiera evitar bloqueos por contenido sensible, en un entorno controlado y con revision humana.
- Despliegue en dispositivos de borde: su tamano (1,1-1,7 GB) permite ejecutarlo en Raspberry Pi, mini-PC o moviles con llama.cpp, sirviendo como asistente offline de bajo consumo.
- Base para fine-tuning ligero: al ser Apache 2.0 y de pequeno tamano, puede servir como punto de partida para ajustes especificos en tareas de dominio en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,5 y 2,5 GB segun cuantizacion (Q2_K ~1,1 GB de pesos, Q4_K_M ~1,4 GB, Q6_K ~1,7 GB), mas overhead de contexto y KV cache.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente; RTX 3060, RTX 4060, GTX 1660 o superiores funcionan con holgura. En GPUs de datacenter (A100, H100) el modelo queda infrautilizado.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien en CPU con 8-16 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier motor compatible con GGUF. Para la parte de vision se requiere cargar el archivo mmproj correspondiente del repositorio estatico.
- Latencia y throughput estimados: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Aurum-2B-Uncensored-i1-GGUF | ~1,94B | no disponible | Apache 2.0 | Cuantizacion GGUF imatrix de un modelo abliterated con tool calling y vision |
| Qwen3.5-2B (base) | ~2B | no disponible | Apache 2.0 | Modelo original de la familia, con filtros de seguridad activos |
| Gemma 2 2B | ~2,6B | 8K | Gemma Terms | Alternativa de Google, sin variante abliterated oficial |
| Llama 3.2 1B/3B | 1B / 3B | 128K | Llama Community License | Alternativas de Meta con contexto largo |

La comparativa se basa en caracteristicas generales de la categoria; no se dispone de datos de rendimiento comparativos para este modelo concreto.

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration, lo que elimina los filtros de rechazo; puede generar contenido sensible, ofensivo o peligroso sin advertencia. No es apto para produccion orientada al publico sin moderacion adicional.
- Solo soporta ingles segun la model card; el rendimiento en castellano no esta garantizado.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su calidad frente al modelo base.
- La longitud de contexto no esta documentada, lo que dificulta planificar usos con ventanas largas.
- La cuantizacion introduce perdida de calidad, especialmente en las variantes de menor bit (Q2_K, IQ3); se recomienda Q4_K_M o superior para uso general.
- El repositorio contiene unicamente pesos GGUF; para la parte de vision hay que descargar los archivos mmproj del repositorio estatico, lo que anade complejidad al despliegue.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de documentacion sobre el dataset de entrenamiento impide evaluar riesgos de sesgo o contaminacion.
- Riesgo de alucinacion inherente a modelos de 2B parametros, agravado por la falta de benchmarks.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Aurum-2B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/2Beyes/Aurum-2B-v1-Uncensored
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Aurum-2B-Uncensored-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Aurum-2B-Uncensored-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos al autor: https://huggingface.co/mradermacher/model_requests
