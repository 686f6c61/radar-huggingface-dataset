# bcckfdn/cevher3-test-15

## Resumen
cevher3-test-15 es un modelo de lenguaje de 1.256 millones de parametros desarrollado por el usuario bcckfdn y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo basado en la arquitectura Gemma 3 con atención de ventana deslizante (SWA, sliding window attention), entrenado especificamente para turco e ingles con un enfoque conversacional. El modelo se distribuye en formato safetensors y es compatible con la libreria transformers y con text-generation-inference.

El modelo resuelve el problema de disponer de un modelo compacto (~1,25 B de parametros) con contexto de 8192 tokens y vocabulario de 65.536 entradas, orientado a generacion de texto y dialogos en turco. Su relevancia radica en que combina una arquitectura moderna derivada de Gemma 3 con un tamano que permite despliegue en hardware de consumo, y en que amplía el ecosistema de modelos abiertos para turco, un idioma con menor cobertura que el ingles en la mayoria de familias de modelos.

La informacion publicada es limitada: la model card incluye especificaciones arquitectonicas y de entrenamiento, pero no detalla la composicion del dataset, el proceso de alineacion ni resultados de benchmarks. El repositorio ocupa 17,6 GB, lo que sugiere la presencia de pesos en precision alta (posiblemente bf16 o fp32) junto con posibles checkpoints intermedios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basado en Gemma 3 con sliding window attention (SWA) |
| Parametros totales | 1.256.312.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos arquitectonicos adicionales segun la model card: 34 capas, dimension oculta 1792, 28 cabezas de atencion para Q y 4 para KV (GQA), vocabulario de 65.536 tokens.

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Gemma 3 en su variante de texto (`gemma3_text`), un transformer decoder-only con atención de ventana deslizante que reduce el coste computacional en secuencias largas al limitar el alcance de la atencion a una ventana local, combinada con capas de atencion global. Emplea grouped-query attention (28 cabezas Q frente a 4 KV), lo que reduce el uso de memoria en la cache KV durante la inferencia. La dimension oculta es de 1792 y el modelo tiene 34 capas.

Segun la model card, el entrenamiento utilizo 34.603 millones de tokens (34,603 B) y alcanzo una mejor perdida de validacion de 2,7584. No se especifica la composicion del dataset, la mezcla de idiomas ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades
- Generacion de texto en turco e ingles.
- Razonamiento basico y respuesta conversacional multi-turno, segun la orientacion de la model card.
- Soporte de contexto de hasta 8192 tokens, adecuado para documentos y dialogos de longitud media.
- Compatibilidad con text-generation-inference y con la API de transformers.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta capacidad de vision, audio ni modo de razonamiento extendido (thinking mode).
- Capacidades multilingues limitadas a turco e ingles segun los metadatos.

## Casos de uso
- Atencion al cliente en turco: el modelo puede gestionar conversaciones multi-turno con hasta 8192 tokens de contexto, suficiente para mantener el historial de una sesion de soporte y las politicas de la empresa en el mismo prompt.
- Generacion de contenido editorial en turco: redaccion de articulos, resumenes y parafrasis para medios o blogs que necesiten un modelo ligero desplegable en infraestructura propia.
- Asistente de escritura para desarrolladores turcoparlantes: autocompletado y reescritura de documentacion tecnica en turco e ingles, aprovechando el vocabulario de 65.536 tokens.
- Clasificacion y extraccion de informacion: uso del modelo como base para tareas de etiquetado, analisis de sentimiento o extraccion de entidades en textos turcos, con ajuste fino posterior.
- Prototipado rapido en investigacion: al ser un modelo de 1,25 B con licencia Apache 2.0, sirve como base para experimentos de ajuste fino (LoRA, QLoRA) en entornos academicos con recursos limitados.
- Despliegue en hardware de consumo: su tamano permite ejecucion en GPU de gama media para demos, chatbots locales o entornos de desarrollo sin acceso a clústeres.
- Traduccion asistida turco-ingles: aunque no esta especializado en traduccion, el soporte bilingue permite tareas de traduccion informal o post-edicion en pipelines internos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la mejor perdida de validacion de 2,7584 durante el entrenamiento, que no es directamente comparable con resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16/fp16: aproximadamente 2,5 GB solo para los pesos (1,25 B x 2 bytes), mas la cache KV y overhead del runtime; en la practica se recomienda al menos 4-6 GB de VRAM.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1,3-2 GB para los pesos; en 4 bits, alrededor de 0,7-1,5 GB, aunque no se documentan variantes cuantizadas oficiales.
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4060 Ti, RTX 4090, A100 o H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM en bf16, y en tarjetas con 4 GB si se cuantiza.
- Opciones de despliegue: transformers (referencia en la model card), text-generation-inference (etiqueta endpoints_compatible); llama.cpp, Ollama o vLLM no estan documentados oficialmente, pero al ser un modelo safetensors de arquitectura Gemma 3 podrian requerir conversion previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| cevher3-test-15 | 1,25 B | 8192 | tr, en | Apache 2.0 | Basado en Gemma 3 con SWA; sin benchmarks publicados |
| Gemma 3 1B (Google) | ~1 B | 32 768 | multilingue | Gemma Terms of Use | Modelo oficial de referencia con contexto mayor y benchmarks publicados |
| Qwen2.5 1.5B | 1,5 B | 32 768 | multilingue | Apache 2.0 | Mayor contexto y soporte multilingue amplio; benchmarks publicados |
| Llama 3.2 1B | 1,2 B | 128 000 | multilingue | Llama 3.2 Community License | Contexto mucho mayor y ecosistema de herramientas maduro |

La comparativa se basa en caracteristicas publicas de cada modelo; no se dispone de datos de rendimiento de cevher3-test-15 para una comparacion cuantitativa.

## Limitaciones y advertencias
- No se han publicado evaluaciones de sesgo; al entrenarse principalmente en turco e ingles, puede reflejar sesgos presentes en esos corpus.
- Riesgo de alucinacion inherente a modelos de este tamano, especialmente en tareas de conocimiento factual y razonamiento complejo.
- La model card no documenta el dataset de entrenamiento, lo que dificulta evaluar la calidad y cobertura de los datos.
- El contexto esta limitado a 8192 tokens, inferior al de alternativas contemporaneas de tamano similar (32 K o 128 K).
- El soporte de idiomas se restringe a turco e ingles; el rendimiento en otros idiomas no esta garantizado.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la ausencia de benchmarks y de documentacion sobre alineacion desaconseja su uso en produccion sin una evaluacion previa propia.
- El repositorio ocupa 17,6 GB, lo que sugiere pesos en precision alta o multiples ficheros; conviene revisar el contenido antes de descargarlo completo.
- El nombre "test-15" sugiere que puede tratarse de un checkpoint experimental y no de una version final estable.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/bcckfdn/cevher3-test-15
