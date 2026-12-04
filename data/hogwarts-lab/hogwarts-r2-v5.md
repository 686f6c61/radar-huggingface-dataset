# hogwarts-lab/hogwarts-r2-v5

## Resumen

Hogwarts-r2-v5 es un modelo de lenguaje publicado por el colectivo hogwarts-lab en Hugging Face bajo licencia Apache 2.0 y acceso restringido (gated). Segun los metadatos del repositorio, se distribuye en formato safetensors y esta etiquetado con la familia `gemma4`, lo que sugiere que deriva de la arquitectura Gemma de Google, aunque esta filiacion no puede confirmarse con la informacion disponible. El dato objetivo mas relevante es su tamano: 31.273.088.876 parametros (aproximadamente 31,3 mil millones), con un repositorio de 62,6 GB, coherente con pesos en precision bf16/fp16.

El modelo resuelve, en principio, tareas genericas de generacion de texto y razonamiento propias de un LLM denso de esa escala, pero la informacion publica es practicamente inexistente: no hay model card descriptiva, pipeline declarado, idiomas soportados ni resultados de benchmarks. El repositorio se creo y actualizo el 29 de noviembre de 2026 en un margen de cuatro minutos, con una unica descarga y cero likes, lo que apunta a un lanzamiento muy reciente o a un experimento de laboratorio sin validacion externa.

Su relevancia actual es limitada y debe interpretarse con cautela: es un candidato a evaluacion para quienes quieran experimentar con un modelo de ~31B bajo licencia permisiva, pero la ausencia de documentacion tecnica, de evaluaciones y de comunidad lo situa lejos de alternativas establecidas. Cualquier uso en produccion exige una validacion propia exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta `gemma4`, sin confirmar) |
| Parametros totales | 31.273.088.876 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; se asume bf16/fp16 por el tamano del repo) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna, los datos de entrenamiento, el numero de tokens procesados ni las tecnicas de alineacion (RLHF, DPO u otras). La unica pista es la etiqueta `gemma4` en los metadatos de Hugging Face, que sugiere una base de la familia Gemma 4 de Google, presumiblemente un transformer decoder-only denso de ~31B parametros. No obstante, no hay confirmacion oficial ni detalle sobre si se trata de un fine-tuning, una continuacion de preentrenamiento o un modelo entrenado desde cero.

Tampoco se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal, mezcla de expertos o modos de razonamiento extendido. El tamano del repositorio (62,6 GB) es consistente con pesos en bf16 de 31,3B parametros, sin que se incluyan variantes cuantizadas (GGUF, AWQ, GPTQ) en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva: capacidad esperable por su naturaleza de LLM, aunque no verificada.
- Razonamiento y conocimiento general: presumible por la escala, sin evaluaciones publicadas.
- Generacion de codigo y matematicas: no confirmado.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Evaluacion interna de modelos base: serviria como punto de partida para comparar con Gemma, Llama o Qwen de tamano similar, midiendo perplejidad y calidad en tareas propias antes de adoptarlo.
- Fine-tuning sobre dominio especifico: al ser Apache 2.0 y safetensors, permite ajuste supervisado o LoRA en dominios verticales (legal, sanitario, industrial) sin restricciones de licencia comercial.
- Generacion de texto asistida en entornos controlados: redaccion de borradores, resumenes y reescritura en un pipeline interno, siempre con revision humana dada la falta de benchmarks.
- Experimentacion academica: estudio de comportamientos de modelos de ~31B, sesgos y alucinaciones en un entorno reproducible y con licencia permisiva.
- Prototipado de asistentes conversacionales: base para construir un chatbot multi-turno, aunque la longitud de contexto no esta documentada y debe medirse empiricamente.
- Investigacion de alineacion y seguridad: analisis de respuestas ante prompts adversarios y calibracion de filtros, aprovechando que los pesos son abiertos.
- Despliegue on-premise: al no requerir servicios externos, encaja en organizaciones con requisitos de soberania de datos, previa validacion de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 63 GB solo para pesos, mas overhead de activaciones y cache KV (tipicamente 70-80 GB en total).
- VRAM en cuantizacion 8 bits: en torno a 32-35 GB.
- VRAM en cuantizacion 4 bits (si se generan pesos GGUF/AWQ): en torno a 17-20 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o multi-GPU (2x RTX 4090 24 GB en bf16 con tensor parallelism); una unica RTX 4090 no cabe en bf16.
- Consumer GPU: posible en 4 bits en RTX 4090 (24 GB) o RTX 3090 (24 GB), y en 8 bits en configuraciones de 48 GB o mas (A6000, RTX 6000 Ada).
- Opciones de despliegue: vLLM y TGI para servidores con GPU; llama.cpp/Ollama solo si se generan cuantizaciones GGUF, que no estan incluidas en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Benchmarks |
|---|---|---|---|---|---|
| hogwarts-r2-v5 | 31,3B | no disponible | Apache 2.0 | Gated en HF | no disponibles |
| Gemma 2 27B (referencia) | 27B | 8K | Gemma license | Abierto en HF | Publicados |
| Llama 3.1 8B (referencia por licencia) | 8B | 128K | Llama license | Abierto en HF | Publicados |
| Qwen2.5 32B (referencia por tamano) | 32,5B | 128K | Apache 2.0 | Abierto en HF | Publicados |

La comparativa se ofrece solo a efectos orientativos: no existe informacion publica que permita contrastar el rendimiento real de hogwarts-r2-v5 frente a estas alternativas.

## Limitaciones y advertencias

- Ausencia total de model card: no hay documentacion sobre datos de entrenamiento, sesgos, alineacion ni limitaciones conocidas.
- Riesgo elevado de alucinacion: sin evaluaciones ni proceso de alineacion documentado, la fiabilidad en tareas factuales es desconocida.
- Idiomas no declarados: no se puede garantizar un rendimiento aceptable en castellano ni en otros idiomas.
- Contexto desconocido: planificar aplicaciones con ventanas largas sin medir previamente la longitud efectiva es arriesgado.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y la distribucion.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume toda la responsabilidad legal y etica sobre las salidas.
- Procedencia incierta: la etiqueta `gemma4` no confirma la base real; conviene verificar pesos y tokenizer antes de integrarlo.
- Madurez minima: una descarga y cero likes en el momento de la consulta indican ausencia de validacion por la comunidad.
- Sin cuantizaciones oficiales: el despliegue eficiente exige generarlas y validar su calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hogwarts-lab/hogwarts-r2-v5
- Sitio oficial de Harry Potter (resultado de busqueda no relacionado con el modelo): https://www.harrypotter.com/
- Wikipedia, Hogwarts (resultado no relacionado): https://en.wikipedia.org/wiki/Hogwarts
- Harry Potter Wiki, Hogwarts (resultado no relacionado): https://harrypotter.fandom.com/wiki/Hogwarts_School_of_Witchcraft_and_Wizardry
- Wikipedia en frances, Poudlard (resultado no relacionado): https://fr.wikipedia.org/wiki/Poudlard
- Wizarding World, test de casas (resultado no relacionado): https://www.harrypotter.com/news/discover-your-hogwarts-house-on-wizarding-world
