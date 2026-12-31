# mradermacher/HONEY-BADGER-0.2-4b-GGUF

## Resumen

HONEY-BADGER-0.2-4b-GGUF es la coleccion de cuantizaciones en formato GGUF generada por mradermacher a partir del modelo base icap-ink/HONEY-BADGER-0.2-4b, un modelo de 4.022.468.096 parametros orientado a matematicas, logica y conversacion en ruso e ingles. La model card lo etiqueta como derivado de Qwen3 en modo "non-thinking", es decir, sin las etiquetas think que activan el razonamiento extendido de la familia Qwen3, lo que reduce la latencia de generacion en tareas que no requieren cadena de pensamiento larga.

El repo ofrece 12 ficheros GGUF con niveles de cuantizacion desde Q2_K (1,8 GB) hasta f16 (8,2 GB), pasando por Q3_K_S/M/L, IQ4_XS, Q4_K_S/M, Q5_K_S/M, Q6_K y Q8_0. Esto permite desplegar el modelo tanto en GPU de consumo como en CPU mediante llama.cpp u Ollama, algo relevante para quien quiera un modelo de 4B especializado en razonamiento matematico-logico en ruso con licencia Apache 2.0 y sin dependencia de infraestructura en la nube.

La relevancia practica de esta publicacion radica en la disponibilidad de cuantizaciones listas para usar de un modelo especializado y bilingue ru/en: el repo base pesa 36,4 GB (incluye pesos y ficheros auxiliares), mientras que los GGUF permiten ejecucion en entornos con 2-9 GB de memoria. No obstante, la informacion publica disponible sobre el entrenamiento, el contexto nativo y los benchmarks es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3 (modo non-thinking), segun etiquetas de la model card |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ruso (ru) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base se distribuye en safetensors/transformers |

Tamanos de los ficheros GGUF (segun la model card):

| Cuantizacion | Tamano (GB) | Nota |
|---|---|---|
| Q2_K | 1,8 | |
| Q3_K_S | 2,0 | |
| Q3_K_M | 2,2 | calidad inferior |
| Q3_K_L | 2,3 | |
| IQ4_XS | 2,4 | |
| Q4_K_S | 2,5 | rapido, recomendado |
| Q4_K_M | 2,6 | rapido, recomendado |
| Q5_K_S | 2,9 | |
| Q5_K_M | 3,0 | |
| Q6_K | 3,4 | muy buena calidad |
| Q8_0 | 4,4 | rapido, mejor calidad |
| f16 | 8,2 | 16 bpw, sobredimensionado |

## Arquitectura y entrenamiento

La model card del repo cuantizado no describe la arquitectura interna del modelo base. Las etiquetas indican que deriva de Qwen3 ("qwen3") y que funciona en modo "non-thinking", lo que sugiere que se ha desactivado o reentrenado el comportamiento de razonamiento extendido con etiquetas think propias de Qwen3. El modelo se presenta como enfocado en matematicas y logica ("math", "logic") y bilingue ruso/ingles ("russian", "ru", "en").

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, si se aplico RLHF/DPO, ni sobre innovaciones tecnicas concretas del modelo base. La model card del repo cuantizado es una plantilla generada por mradermacher para distribucion de quants estaticos, sin detalles tecnicos adicionales del modelo original. Tampoco se indica si existen variantes imatrix o ponderadas: el autor senala explicitamente que no las ha generado.

## Capacidades

- Generacion de texto conversacional en ruso e ingles, segun las etiquetas "conversational" y los idiomas declarados.
- Razonamiento matematico y logico, segun las etiquetas "math" y "logic" de la model card.
- Modo non-thinking: la generacion no usa etiquetas think, lo que implica respuestas directas sin fase de razonamiento explicito.
- Soporte multilingue limitado a ruso e ingles.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni capacidades multimodales.
- No se documentan modos especiales adicionales (vision, audio, thinking mode).

## Casos de uso

- Asistente conversacional en ruso para atencion al cliente: el modelo esta entrenado para conversacion en ruso e ingles y puede mantener turnos multiples; la ausencia de etiquetas think reduce la latencia, adecuado para respuestas rapidas en produccion.
- Resolucion de problemas matematicos en entornos educativos: las etiquetas "math" y "logic" indican especializacion; su tamano de 4B y las cuantizaciones Q4_K_M (2,6 GB) permiten desplegarlo en un portatil para tutoria de ejercicios.
- Generacion de explicaciones logicas y razonamiento estructurado en ruso: util para herramientas internas de analisis o documentacion tecnica en empresas con contenido en ruso.
- Procesamiento de texto bilingue ru/en en pipelines locales: con cuantizaciones Q8_0 (4,4 GB) o Q5_K_M (3,0 GB) puede ejecutarse en CPU o GPU de consumo para clasificacion, resumen o reescritura en ambos idiomas.
- Prototipado rapido con llama.cpp u Ollama: los GGUF permiten pruebas en local sin GPU dedicada, usando Q3_K_M (2,2 GB) o Q4_K_S (2,5 GB) en equipos con 4-8 GB de RAM.
- Evaluacion comparativa de modelos especializados en logica/matematicas en ruso: sirve como baseline de 4B con licencia Apache 2.0 para experimentos de investigacion reproducibles.
- Integracion en aplicaciones de escritorio o edge: las cuantizaciones Q2_K (1,8 GB) y Q3_K_S (2,0 GB) caben en dispositivos con poca memoria, utiles para asistentes offline en ruso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2 GB y 5 GB segun cuantizacion (Q2_K ~1,8 GB de pesos, Q4_K_M ~2,6 GB, Q8_0 ~4,4 GB, f16 ~8,2 GB), mas overhead de contexto KV cache no cuantificado en la informacion.
- GPU recomendadas: no se especifican en la model card; por tamano, cualquier GPU con 4-8 GB de VRAM es suficiente para cuantizaciones Q4-Q8.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 24 GB y similares; tambien en GPUs integradas con 8 GB de memoria compartida para cuantizaciones bajas.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el repo base es de transformers, por lo que tambien puede usarse con vLLM o TGI si se dispone de los pesos safetensors originales (no incluidos en este repo GGUF).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. Como referencia estructural, el modelo comparte familia con Qwen3 (4B) y se distribuye en GGUF, por lo que es directamente comparable en formato de despliegue con otras cuantizaciones de Qwen3 4B de mradermacher; sin embargo, no hay benchmarks ni especificaciones de contexto que permitan una comparativa cuantitativa fiable.

| Aspecto | HONEY-BADGER-0.2-4b-GGUF | Qwen3-4B (referencia) | Otros GGUF 4B |
|---|---|---|---|
| Parametros | 4.022.468.096 | ~4B | ~4B |
| Contexto | no disponible | no disponible en esta ficha | no disponible |
| Idiomas | ru, en | multilingue | variable |
| Licencia | Apache 2.0 | Apache 2.0 (segun Qwen3) | variable |
| Formato | GGUF (12 cuantizaciones) | safetensors/GGUF | GGUF |
| Rendimiento | sin benchmarks publicados | sin datos en esta ficha | sin datos en esta ficha |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al estar entrenado principalmente en ruso e ingles, puede presentar sesgos culturales y linguisticos de esos corpus.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como todo modelo de 4B, es propenso a inventar hechos, especialmente fuera de matematicas y logica.
- Limitaciones de contexto o idioma: solo se declaran ruso e ingles; el contexto nativo no se especifica, lo que impide planificar aplicaciones con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base icap-ink/HONEY-BADGER-0.2-4b debe verificarse por si anade condiciones adicionales.
- Caveats para produccion: la model card del repo GGUF es una plantilla generica de mradermacher; no hay informacion sobre el entrenamiento, la tokenizacion, el chat template ni los parametros de sampling recomendados. El modo "non-thinking" implica que no se dispone de razonamiento extendido, lo que puede limitar tareas que requieran cadenas de pensamiento largas.
- El autor indica que no hay cuantizaciones imatrix o ponderadas disponibles en el momento de la publicacion; la calidad de las cuantizaciones bajas (Q2_K, Q3_K_M) es inferior segun la propia model card.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de calidad ni reportes de uso.

## Enlaces

- Repo GGUF: https://huggingface.co/mradermacher/HONEY-BADGER-0.2-4b-GGUF
- Modelo base: https://huggingface.co/icap-ink/HONEY-BADGER-0.2-4b
- Pagina de descargas del autor: https://hf.tst.eu/model#HONEY-BADGER-0.2-4b-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
