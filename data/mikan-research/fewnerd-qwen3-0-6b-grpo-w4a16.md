# mikan-research/fewnerd-qwen3-0.6b-grpo-w4a16

## Resumen

Few-NERD entity finder es un modelo de extraccion de entidades nombradas (NER) en ingles construido sobre Qwen3-0.6B y especializado mediante destilacion desde un modelo mayor (Qwen3-30B-A3B) y refinamiento con GRPO. Lo desarrolla mikan-research dentro del proyecto abierto Mikan, cuyo objetivo es ensenar a un modelo pequeno una tarea concreta a partir de las respuestas de un modelo grande y verificar de forma rigurosa que la ejecuta con calidad comparable. La tarea es cerrada: recibe una frase en ingles y devuelve un JSON con cada entidad nombrada citada literalmente y etiquetada con uno de ocho tipos (persona, localizacion, organizacion, edificio, arte, producto, evento, otro).

El modelo resuelve el problema del coste y la privacidad del NER de alta calidad: frente al modelo docente de 30 mil millones de parametros, esta version de 4 bits ocupa 850 MB y, segun el autor, cuesta aproximadamente 12 veces menos por peticion en un servidor GPU, ademas de poder ejecutarse en hardware propio sin enviar texto de usuarios a terceros. La relevancia actual reside en su metodologia de evaluacion: el autor fijo de antemano un criterio de aceptacion (no ser mas de 3 puntos peor que el modelo grande con un 95 % de confianza) y lo verifico sobre 3.000 frases etiquetadas por humanos que ninguno de los dos modelos habia visto.

Arquitectura transformer decoder-only de Qwen3, 751.632.384 parametros totales segun safetensors, cuantizado en GPTQ W4A16 con formato compressed-tensors para vLLM. El repositorio pesa 0,9 GB y la licencia es CC BY-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino con LoRA y GRPO sobre Qwen/Qwen3-0.6B |
| Parametros totales | 751.632.384 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GPTQ W4A16 (4 bits en pesos, 16 bits en activaciones), formato compressed-tensors para vLLM |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer decoder-only denso de 0,6 mil millones de parametros, y se especializa en una unica tarea de extraccion de entidades con salida JSON estricta. El proceso de entrenamiento consta de tres fases segun la model card: primero, Qwen3-30B-A3B (modelo MoE de 30 mil millones de parametros) genero respuestas para 12.000 frases de ejemplo, que se usaron como datos de destilacion sin etiquetado manual; despues, el modelo pequeno aprendio esas respuestas mediante un adaptador LoRA (no se entrena el modelo completo, lo que permite hacerlo en una sola GPU); finalmente, se aplico GRPO (Group Relative Policy Optimization), generando varias respuestas por item y recompensando las mas cercanas a las del modelo docente.

La cuantizacion posterior a 4 bits (GPTQ W4A16) reduce el tamano de 1,19 GB a 850 MB con una perdida declarada de 0,9 puntos de exactitud. La innovacion metodologica destacable es el protocolo de evaluacion pre-registrado: antes de entrenar se definio la regla de aceptacion y se evaluo una unica vez sobre 3.000 frases del split de test de Few-NERD con anotaciones humanas. El modelo pequeno obtuvo 37,1 % frente al 31,9 % del modelo grande, superando el criterio. El autor atribuye parte de esta ventaja a que los modelos pequenos listan menos entidades dudosas, lo que favorece la metrica de coincidencia exacta.

## Capacidades

- Extraccion de entidades nombradas en ingles con ocho tipos: persona, localizacion, organizacion, edificio, arte, producto, evento y otro.
- Salida en JSON estructurado que cita cada entidad literalmente tal como aparece en el texto, apta para indexacion, enlazado o redaccion automatica.
- Procesamiento de una frase por peticion, orientado a pipelines de information extraction.
- Generacion de texto conversacional heredada del modelo base Qwen3-0.6B, aunque el ajuste esta orientado a la tarea NER.
- No se documenta soporte de tool calling ni function calling especifico.
- No se documenta modo de razonamiento extendido ni etiquetas think en esta variante.
- Capacidad multilingue limitada al ingles segun la model card.
- No dispone de vision ni audio.

## Casos de uso

- Anonimizacion y redaccion de datos personales: el modelo detecta nombres de personas, organizaciones y localizaciones en texto en ingles y devuelve sus posiciones literales en JSON, lo que permite sustituirlos por marcadores antes de almacenar o compartir documentos. Su tamano de 850 MB permite ejecutarlo en la misma maquina donde se procesa el texto.
- Indexacion y enlazado de entidades en motores de busqueda internos: al extraer entidades con tipo y texto exacto, un pipeline puede construir indices de menciones y resolverlas contra una base de conocimiento (entity linking) sin depender de APIs externas.
- Enriquecimiento de bases de datos periodisticas o de monitorizacion de medios: procesar articulos en ingles por lotes en un servidor GPU con vLLM para poblar tablas de personas, organizaciones y lugares mencionados, con coste por peticion bajo segun el autor.
- Preprocesamiento para sistemas de retrieval aumentado (RAG): extraer entidades de los fragmentos recuperados para filtrar, etiquetar o priorizar documentos antes de pasarlos a un modelo generativo mayor, reduciendo el coste del modelo grande.
- Cumplimiento y auditoria de contenidos: identificar productos, eventos u obras de arte mencionados en textos corporativos para revisiones de marca o regulatorias, con la ventaja de que el texto no sale del perimetro propio.
- Prototipado e investigacion en procesamiento de lenguaje natural: servir como referencia reproducible de destilacion y GRPO sobre un modelo pequeno, con variantes GGUF para CPU, LoRA para reentrenamiento y W4A16 para vLLM, lo que facilita experimentos en una sola GPU.
- Despliegue en entornos con GPU de gama media o incluso CPU (variante GGUF de 397 MB): adecuado para aplicaciones de escritorio o edge donde no hay acceso a infraestructura cloud.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de Few-NERD (config supervised, tipos coarse), metrica de coincidencia exacta del JSON completo (una entidad omitida, extra o mal tipada invalida la respuesta):

| Modelo | Exactitud JSON (%) |
|---|---|
| fewnerd-qwen3-0.6b-grpo-w4a16 (este modelo) | 37,1 |
| Qwen3-30B-A3B (modelo docente) | 31,9 |
| fewnerd-qwen3-0.6b-grpo-lora | 37,9 |
| fewnerd-qwen3-0.6b-grpo-gguf | 37,0 |
| fewnerd-smollm2-1.7b-grpo-gguf | 38,6 |
| fewnerd-smollm2-1.7b-grpo-w4a16 | 35,7 |
| fewnerd-smollm2-1.7b-grpo-lora | 38,1 |

Los resultados no estan verificados de forma independiente (campo verified: false en el model-index). El autor senala que la metrica es estricta y que las puntuaciones absolutas son bajas porque las anotaciones humanas siguen reglas detalladas que el modelo docente solo vio mediante pocos ejemplos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para los pesos en 4 bits mas overhead de activaciones y cache KV; en la practica cabe en cualquier GPU con 2-4 GB libres.
- GPU recomendadas: cualquier GPU de servidor con soporte de vLLM (A100, H100, L40S, L4) para alto throughput; tambien funciona en GPUs consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: si, practicamente en cualquier GPU dedicada moderna con al menos 4 GB de VRAM.
- Opciones de despliegue: vLLM (formato nativo compressed-tensors W4A16), transformers, text-generation-inference; para CPU existe la variante GGUF para llama.cpp.
- Latencia y throughput estimados: no disponibles; el autor afirma que el coste por peticion en servidor GPU es aproximadamente 12 veces menor que el del modelo docente, pero no publica cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud JSON (Few-NERD) | Licencia | Despliegue |
|---|---|---|---|---|---|
| fewnerd-qwen3-0.6b-grpo-w4a16 | 751 M | No disponible | 37,1 % | CC BY-SA 4.0 | vLLM (GPU) |
| fewnerd-qwen3-0.6b-grpo-gguf | 751 M | No disponible | 37,0 % | CC BY-SA 4.0 | llama.cpp (CPU) |
| fewnerd-qwen3-0.6b-grpo-lora | 751 M | No disponible | 37,9 % | CC BY-SA 4.0 | transformers |
| fewnerd-smollm2-1.7b-grpo-gguf | 1,7 B | No disponible | 38,6 % | CC BY-SA 4.0 (segun variante) | llama.cpp (CPU) |
| Qwen3-30B-A3B (docente) | 30 B (MoE) | No disponible | 31,9 % | No disponible en esta ficha | Servidor GPU de gran capacidad |

Las variantes SmolLM2-1.7B ofrecen puntuaciones ligeramente superiores en algunos formatos a cambio de mayor tamano (1,06-1,23 GB). La variante LoRA de Qwen3-0.6B logra 37,9 % pero requiere el modelo base completo y no esta cuantizada.

## Limitaciones y advertencias

- Solo procesa ingles; no se documenta soporte de otros idiomas.
- La tarea esta restringida a NER con ocho tipos coarse; no es un modelo generativo generalista a pesar de su pipeline_tag text-generation.
- La metrica de coincidencia exacta es muy estricta: un unico error invalida la respuesta completa, por lo que el 37,1 % implica que en la mayoria de frases la salida no es perfecta. Para produccion conviene disenar tolerancia a errores parciales.
- El autor reconoce que los modelos pequenos listan menos entidades dudosas, lo que infla la metrica frente al modelo grande; en escenarios de alta exhaustividad (recall critico) este sesgo puede ser problematico.
- Riesgo de alucinacion: puede inventar entidades o tipos no presentes en la frase, especialmente en textos ambiguos o fuera de la distribucion de Few-NERD.
- Los resultados de benchmarks no estan verificados de forma independiente.
- Licencia CC BY-SA 4.0: permite uso comercial pero obliga a compartir obras derivadas bajo la misma licencia y a atribuir; revisar implicaciones si se integra en productos propietarios.
- La cuantizacion W4A16 introduce una perdida declarada de 0,9 puntos de exactitud frente a la version sin cuantizar.
- No se documenta longitud de contexto soportada; asumir frases cortas o parrafos breves, no documentos largos.
- Fecha de creacion del repositorio: 2026-12-06; con 0 descargas y 0 likes, no hay evidencia de uso en produccion ni validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikan-research/fewnerd-qwen3-0.6b-grpo-w4a16
- Variante GGUF para CPU: https://huggingface.co/mikan-research/fewnerd-qwen3-0.6b-grpo-gguf
- Variante LoRA: https://huggingface.co/mikan-research/fewnerd-qwen3-0.6b-grpo-lora
- Variante SmolLM2-1.7B GGUF: https://huggingface.co/mikan-research/fewnerd-smollm2-1.7b-grpo-gguf
- Variante SmolLM2-1.7B W4A16: https://huggingface.co/mikan-research/fewnerd-smollm2-1.7b-grpo-w4a16
- Variante SmolLM2-1.7B LoRA: https://huggingface.co/mikan-research/fewnerd-smollm2-1.7b-grpo-lora
- Demo Space: https://huggingface.co/spaces/mikan-research/demo
- Proyecto Mikan (repositorio): https://github.com/mikan-research/mikan
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset Few-NERD: https://huggingface.co/datasets/DFKI-SLT/few-nerd
- Dataset de destilacion: https://huggingface.co/datasets/mikan-research/fewnerd-distill
