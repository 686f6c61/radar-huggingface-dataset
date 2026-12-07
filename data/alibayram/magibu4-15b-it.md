# alibayram/magibu4-15b-it

## Resumen

Magibu4-15B-IT es un modelo multimodal de tipo image-text-to-text desarrollado por el usuario alibayram, derivado del modelo google/gemma-4-31B-it mediante un proceso de poda (pruning) estructural que reduce el numero de parametros desde los aproximadamente 31 mil millones del modelo original hasta 16.071.515.952 parametros reales (segun los tensores en safetensors). El modelo conserva la arquitectura base de Gemma 4 y la capacidad de procesar imagenes y texto, pero con un tamano reducido que lo hace mas manejable en terminos de memoria.

El modelo esta orientado a conversacion (conversational) y mantiene el soporte bilingue turco-ingles (tr, en), lo que lo posiciona como una opcion interesante para aplicaciones en turco que requieran capacidades multimodales sin el coste computacional del modelo original de 31B. La licencia es Apache 2.0, aunque el acceso al repositorio esta restringido y requiere aceptar las condiciones en Hugging Face.

Por el momento el modelo no registra descargas ni likes, y la informacion publica disponible es limitada: no se detallan los datos de entrenamiento, el proceso exacto de poda ni los resultados de benchmarks. Esta ficha recoge unicamente los datos verificables del repositorio y advierte explicitamente de los campos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Gemma 4 (image-text-to-text) |
| Parametros totales | 16.071.515.952 (~16,1B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | google/gemma-4-31B-it |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 32,1 GB |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31B-it, un modelo multimodal de la familia Gemma 4 que procesa entradas de imagen y texto. Magibu4-15B-IT aplica una reduccion estructural (pruning) sobre ese modelo base, pasando de los ~31B del original a 16,07B de parametros reales. Los tags del repositorio confirman la naturaleza multimodal (image-text-to-text) y la herencia directa del modelo base mediante finetune.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste, ni sobre si se aplicaron tecnicas de RLHF, DPO o instruccion adicional tras la poda. Tampoco se documentan innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, modos de razonamiento) mas alla de lo heredado de Gemma 4. Cualquier afirmacion sobre estos aspectos seria especulativa y no se incluye.

## Capacidades

- Generacion de texto conversacional multi-turno en turco e ingles.
- Procesamiento conjunto de imagen y texto (image-text-to-text), heredado de Gemma 4.
- Razonamiento y respuesta a instrucciones (sufijo -it), aunque sin datos publicos de rendimiento.
- Soporte multilingue limitado a turco e ingles segun los metadatos.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su despliegue en infraestructuras tipo Hugging Face Inference Endpoints.
- Capacidades de tool calling, agentes o modos de razonamiento extendido: no disponible (no documentadas).

## Casos de uso

- Asistencia conversacional en turco: el modelo puede gestionar dialogos multi-turno en turco e ingles, adecuado para chatbots de atencion al cliente en mercados turcoparlantes donde se requiera tambien interpretar imagenes adjuntas.
- Analisis de imagenes con descripcion textual: al ser image-text-to-text, permite generar descripciones, responder preguntas sobre capturas o extraer informacion de documentos escaneados en entornos bilingues turco-ingles.
- Moderacion de contenido multimodal: clasificacion y resumen de publicaciones que combinan imagen y texto en plataformas con audiencia turca.
- Prototipado e investigacion: al ser un modelo podado de 16B con licencia Apache 2.0, sirve para experimentar con tecnicas de pruning y comparar la degradacion respecto al Gemma 4 original de 31B.
- Despliegue en infraestructura moderada: su tamano reducido frente al base de 31B permite ejecutarlo en GPUs de menor VRAM (ver seccion de hardware) para tareas de inferencia multimodal no criticas.
- Generacion de contenido asistida por imagen: redaccion de pies de foto, resumenes de graficos o traduccion de texto presente en imagenes entre turco e ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): aproximadamente 32 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda 40-48 GB o mas segun longitud de contexto.
- Cuantizacion a 8 bits: ~16 GB de pesos; a 4 bits: ~8-9 GB de pesos, mas overhead.
- GPUs recomendadas: A100 40/80 GB o H100 para precision completa; RTX 4090 (24 GB) viable con cuantizacion 8 bits o inferior.
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24 GB) con cuantizacion, y potencialmente en GPUs de 16 GB con cuantizacion 4 bits agresiva.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles; vLLM, llama.cpp u Ollama no estan confirmados para este modelo concreto (no disponible).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Magibu4-15B-IT | ~16,1B | no disponible | Si (image-text-to-text) | Apache 2.0 | Podado de Gemma 4 31B; acceso gated |
| google/gemma-4-31B-it | ~31B | no disponible | Si | Gemma (terminos propios) | Modelo base original, mayor tamano |
| Gemma 3 / familias previas | variable | variable | Si en variantes | Gemma | Referencia de generacion anterior; datos no verificados en esta ficha |

La comparacion cuantitativa de rendimiento no esta disponible al no publicarse benchmarks del modelo podado.

## Limitaciones y advertencias

- La poda estructural puede degradar capacidades respecto al modelo base de 31B; no hay evaluacion publica que cuantifique esa perdida.
- Riesgo de alucinacion inherente a los modelos generativos, sin datos especificos de mitigacion.
- Cobertura idiomatica limitada a turco e ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar, lo que puede complicar pipelines automatizados.
- Ausencia de informacion sobre datos de entrenamiento y sesgos: no es posible evaluar sesgos conocidos.
- Aunque la licencia es Apache 2.0, conviene verificar la compatibilidad con los terminos del modelo base Gemma 4 del que deriva.
- No se documentan formatos cuantizados oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en herramientas como llama.cpp u Ollama sin conversion manual.
- Modelo sin descargas ni validacion comunitaria: no recomendado para produccion critica sin evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/alibayram/magibu4-15b-it
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
