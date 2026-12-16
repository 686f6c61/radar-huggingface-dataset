# mradermacher/Friday-Industrial-1.7B-GGUF

## Resumen

Friday-Industrial-1.7B-GGUF es la version cuantizada en formato GGUF del modelo ArcReactorKC/Friday-Industrial-1.7B, un modelo de lenguaje de 1.720.574.976 parametros (~1.7B) etiquetado como "industrial" y "experimental" y construido sobre la familia Qwen3. La cuantizacion la ha realizado mradermacher, un autor conocido en el ecosistema por publicar versiones GGUF de modelos open source para su uso con llama.cpp y herramientas compatibles.

El modelo esta orientado a conversacion (tag "conversational") en ingles y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Su relevancia practica radica en que un modelo de 1.7B en GGUF puede ejecutarse en hardware muy modesto (incluso CPU o GPUs de gama baja con poca VRAM), lo que lo hace atractivo para despliegues locales, prototipado rapido y entornos con recursos limitados.

La informacion disponible es escasa: no se publican detalles sobre la arquitectura interna, datos de entrenamiento, longitud de contexto ni benchmarks. El repositorio ocupa 16.0 GB en total, correspondiente a las 12 variantes de cuantizacion ofrecidas (desde Q2_K de 0.9 GB hasta f16 de 3.5 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base etiquetado como qwen3) |
| Parametros totales | 1.720.574.976 (~1.7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones de llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base ArcReactorKC/Friday-Industrial-1.7B en la informacion proporcionada. El tag "qwen3" sugiere que deriva de la familia Qwen3 de Alibaba, y el recuento de parametros (1.720.574.976) es coherente con un transformer denso de ~1.7B. No se especifica si emplea atencion lineal, decodificacion especulativa u otras innovaciones.

Tampoco se documentan datos de entrenamiento: numero de tokens, composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT. El modelo se etiqueta como "industrial" y "experimental", lo que sugiere un ajuste orientado a dominios tecnicos o industriales, pero sin mas detalles verificables. Esta ficha se limita a los datos publicados por mradermacher en la model card del repositorio GGUF, que no incluye informacion del entrenamiento del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles (tag "conversational").
- Capacidad de razonamiento y codigo: no confirmada explicitamente en la informacion disponible, aunque heredada potencialmente de la base Qwen3.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Prototipado local en equipos de desarrollo: al ser un modelo de 1.7B en GGUF (0.9-1.9 GB segun cuantizacion), puede cargarse en portatiles sin GPU dedicada usando llama.cpp u Ollama, lo que permite iterar sobre prompts y flujos conversacionales sin coste de API.
- Asistentes conversacionales en entornos con recursos limitados: el tag "conversational" y el tamano reducido lo hacen adecuado para chatbots basicos en ingles desplegados en dispositivos edge o contenedores con poca memoria.
- Filtrado y clasificacion de texto en pipelines industriales: el etiquetado "industrial" sugiere un ajuste para dominios tecnicos; puede usarse para clasificar incidencias, resumir partes de trabajo o extraer informacion de documentos tecnicos en ingles.
- Generacion de respuestas en sistemas de soporte interno: con cuantizaciones Q4_K_M (1.2 GB) se obtiene un equilibrio razonable entre calidad y velocidad para respuestas en tiempo real en CPU.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes (Q2_K a f16), lo que permite medir el impacto de la cuantizacion en perplejidad y calidad para un modelo de 1.7B, util para decidir el formato optimo en produccion.
- Integracion en entornos de CI/CD para tareas de generacion de texto corto: su baja huella de memoria permite ejecutarlo en runners sin GPU para generar descripciones, mensajes de commit o documentacion basica en ingles.
- Base para fine-tuning posterior: al estar bajo Apache 2.0 y en formato GGUF (aunque el fine-tuning suele requerir los pesos originales en safetensors del modelo base), puede servir como punto de partida para ajustes en dominios industriales especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion):
  - Q2_K (0.9 GB): ~1.5-2 GB de VRAM/RAM.
  - Q4_K_M (1.2 GB): ~2-2.5 GB.
  - Q8_0 (1.9 GB): ~2.5-3 GB.
  - f16 (3.5 GB): ~4-4.5 GB.
- GPU recomendadas: cualquier GPU consumer con >=4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) es suficiente; tambien funciona en CPU con llama.cpp.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna; incluso en Raspberry Pi o mini-PCs con 4-8 GB de RAM usando cuantizaciones bajas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. No se indica soporte especifico para vLLM o TGI (estos suelen requerir safetensors).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Para un modelo de 1.7B en Q4_K_M, en una RTX 4090 se esperaria un throughput alto (decenas de tokens/s), pero no hay datos publicados que lo confirmen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Friday-Industrial-1.7B-GGUF | 1.7B | no disponible | Apache 2.0 | GGUF | Cuantizado por mradermacher, base Qwen3, solo ingles |
| Qwen3-1.7B (referencia de familia) | 1.7B | no disponible en esta ficha | Apache 2.0 (segun familia Qwen) | safetensors / GGUF | Modelo base de la misma familia; contexto y benchmarks no verificados aqui |
| Llama-3.2-1B | 1.2B | 128K (segun documentacion publica de Meta) | Llama 3.2 Community License | safetensors / GGUF | Alternativa de tamano similar con licencia mas restrictiva |
| Gemma-2-2B | 2.6B | 8K (segun documentacion publica de Google) | Gemma Terms of Use | safetensors / GGUF | Alternativa de Google con licencia propia |

Nota: los datos de Qwen3-1.7B, Llama-3.2-1B y Gemma-2-2B provienen de conocimiento general de la familia y no de la informacion proporcionada en esta ficha; se incluyen solo como referencia comparativa de categoria. No hay benchmarks publicados para Friday-Industrial-1.7B que permitan comparar rendimiento numerico.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen3 y estar ajustado en ingles, es probable que herede sesgos de sus datos de entrenamiento, pero no hay informacion especifica.
- Riesgo de alucinacion: no cuantificado; como modelo de 1.7B, la tasa de alucinacion tiende a ser mayor que en modelos de mayor tamano, especialmente en tareas de conocimiento factual.
- Limitaciones de contexto o idioma: solo ingles segun los metadatos; la longitud de contexto no se especifica, lo que impide planificar usos con documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no hay restricciones adicionales conocidas.
- Caveats para produccion: el modelo esta etiquetado como "experimental", no tiene benchmarks publicados, tiene 0 descargas y 0 likes en el momento de la ficha, y la model card del repositorio GGUF no documenta el comportamiento del modelo base. No se recomienda su uso en produccion critica sin evaluacion previa.
- Las cuantizaciones Q2_K y Q3_K_M se marcan como de menor calidad en la model card; para produccion se recomienda Q4_K_M o superior.
- No hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion (segun indica el autor).

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Friday-Industrial-1.7B-GGUF
- Modelo base: https://huggingface.co/ArcReactorKC/Friday-Industrial-1.7B
- Pagina de descargas del autor: https://hf.tst.eu/model#Friday-Industrial-1.7B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
