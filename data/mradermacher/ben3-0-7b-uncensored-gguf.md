# mradermacher/Ben3.0-7B-Uncensored-GGUF

## Resumen

Ben3.0-7B-Uncensored-GGUF es la version cuantizada en formato GGUF del modelo Emiliosbs/Ben3.0-7B-Uncensored, un modelo de lenguaje de 7.615.616.512 parametros (~7,6 B) basado en la arquitectura Qwen2 y afinado con Unsloth, orientado a conversacion y sin las restricciones de seguridad habituales ("uncensored"). La cuantizacion la ha realizado mradermacher, un autor conocido por publicar versiones GGUF de modelos open source para su uso en llama.cpp y entornos de inferencia local.

El modelo resuelve el problema de desplegar un LLM conversacional de ~7 B en hardware de consumo mediante cuantizaciones que van de 3,1 GB (Q2_K) a 15,3 GB (f16), manteniendo la licencia Apache 2.0 del modelo base. Es relevante ahora porque permite ejecutar un modelo de 7 B en GPU consumer o incluso en CPU con llama.cpp, Ollama o LM Studio, y porque el modelo base esta afinado con Unsloth, lo que reduce los requisitos de entrenamiento y facilita el reajuste.

La informacion disponible es escasa: la model card del repositorio GGUF solo documenta la cuantizacion, no incluye datos de arquitectura detallada, contexto, idiomas ni benchmarks del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only, segun tags del repositorio) |
| Parametros totales | 7.615.616.512 (~7,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (segun model card); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en formato Hugging Face/transformers |

## Arquitectura y entrenamiento

El modelo base Emiliosbs/Ben3.0-7B-Uncensored esta etiquetado como Qwen2, lo que implica un transformer decoder-only con atencion por ventana deslizante y RoPE, tipico de la familia Qwen2-7B. El afinado se realizo con Unsloth, una libreria de entrenamiento optimizada en memoria que permite fine-tuning de modelos de 7 B en GPU de consumo. El sufijo "Uncensored" indica que se ha aplicado un proceso de desbloqueo o eliminacion de rechazos de seguridad, aunque la model card no detalla el metodo (por ejemplo, si se uso DPO, fine-tuning con datasets sin filtros o abliteration).

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF/DPO ni sobre innovaciones tecnicas como decodificacion especulativa o atencion linear. La cuantizacion GGUF se realizo con version 2 del proceso de mradermacher, con cuantizaciones estaticas y sin tensor de salida cuantizado.

## Capacidades

- Generacion de texto conversacional en ingles, con estilo de chat multi-turno (tag "conversational").
- Razonamiento y respuesta a instrucciones generales, aunque sin datos de benchmarks que lo confirmen.
- Generacion de codigo y matematicas: no confirmado en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles confirmado; el resto no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Compatibilidad con endpoints (tag "endpoints_compatible") y con transformers, llama.cpp y derivados por el formato GGUF.

## Casos de uso

- Inferencia local en portatil o PC de sobremesa: con cuantizaciones Q4_K_M (4,8 GB) o Q5_K_M (5,5 GB) el modelo cabe en GPU consumer de 8 GB o en CPU con llama.cpp, lo que permite tener un asistente conversacional sin conexion a la nube.
- Prototipado de aplicaciones de chat: el formato GGUF y la compatibilidad con Ollama y LM Studio permiten levantar un servidor de chat en minutos para validar prompts y flujos conversacionales antes de pasar a modelos mayores.
- Investigacion sobre modelos sin filtros de seguridad: el sufijo "Uncensored" lo hace util para estudiar el comportamiento de modelos sin rechazos en tareas de evaluacion de sesgos y alineacion, siempre con las advertencias legales y eticas correspondientes.
- Generacion de texto creativo en ingles: el tag "conversational" y la ausencia de filtros lo orientan a escritura creativa, roleplay y generacion de dialogos, donde los modelos alineados suelen rechazar ciertos temas.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q2_K (3,1 GB) y Q3_K_S (3,6 GB) permiten ejecutar el modelo en dispositivos con 4-6 GB de RAM, utiles para demos en Raspberry Pi o mini-PC.
- Fine-tuning adicional con Unsloth: al estar el modelo base afinado con Unsloth, se puede reajustar con LoRA en GPU consumer (por ejemplo, RTX 3090/4090) para adaptarlo a dominios concretos antes de recuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~3,1 GB (Q2_K), ~4,8 GB (Q4_K_M), ~5,5 GB (Q5_K_M), ~8,2 GB (Q8_0), ~15,3 GB (f16), mas overhead de contexto KV cache (no disponible).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones Q4-Q8; A100/H100 solo si se busca throughput alto o f16.
- Cabe en GPU consumer: si, desde 6-8 GB de VRAM con Q4_K_S/Q4_K_M; en 4 GB solo con Q2_K/Q3_K_S y contexto corto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, KoboldCpp; tambien transformers con el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ben3.0-7B-Uncensored-GGUF | ~7,6 B | no disponible | Apache 2.0 | GGUF | Base Qwen2, afinado con Unsloth, sin filtros |
| Qwen2-7B-Instruct | ~7,6 B | 131.072 tokens (segun documentacion publica de Qwen2) | Apache 2.0 | safetensors, GGUF | Modelo oficial alineado, multilingue |
| Mistral-7B-Instruct-v0.3 | ~7,2 B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Alternativa popular de 7 B, multilingue |
| Llama-3.1-8B-Instruct | ~8,0 B | 131.072 tokens | Llama 3.1 Community License | safetensors, GGUF | Mayor contexto, licencia con restricciones |

La comparativa se basa en datos publicos de los modelos alternativos; para Ben3.0-7B-Uncensored no hay datos de contexto ni benchmarks en la informacion disponible, por lo que la comparacion de rendimiento no puede realizarse.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo "uncensored" es probable que reproduzca sesgos y contenido sensible sin filtros, pero no hay documentacion al respecto.
- Riesgo de alucinacion: no cuantificado; al no haber benchmarks ni evaluaciones publicadas, no se puede estimar su fiabilidad.
- Limitaciones de contexto o idioma: solo ingles confirmado; la longitud de contexto no esta documentada, lo que impide planificar tareas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base no documenta el origen de los datos de entrenamiento ni el metodo de "uncensoring", lo que puede implicar riesgos legales si se usa para generar contenido dañino.
- Caveats para produccion: la ausencia de benchmarks, de documentacion de contexto y de evaluaciones de seguridad hace que no sea recomendable para produccion sin una evaluacion propia previa; el tag "uncensored" implica que no hay garantia de rechazo ante peticiones peligrosas.
- El repositorio GGUF solo contiene cuantizaciones; para obtener el modelo en safetensors hay que acudir al repositorio base Emiliosbs/Ben3.0-7B-Uncensored.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Ben3.0-7B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Emiliosbs/Ben3.0-7B-Uncensored
- Cuantizaciones imatrix/weighted: https://huggingface.co/mradermacher/Ben3.0-7B-Uncensored-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Ben3.0-7B-Uncensored-GGUF
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
