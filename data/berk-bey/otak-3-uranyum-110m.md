# Berk-Bey/OTAK-3-Uranyum-110M

## Resumen

OTAK-3 Uranyum 110M es un modelo de lenguaje causal de 109,5 millones de parametros desarrollado por Yusuf Berk Genç bajo la marca YBG13. Se trata de un modelo entrenado desde cero especificamente para turco, con un tokenizador BPE propio de 32.000 tokens disenado para reducir el numero de tokens por palabra frente a tokenizadores multilingues de modelos mas grandes. Su arquitectura sigue el esquema LlamaForCausalLM (12 capas, 12 cabezas de atencion, hidden_size de 768, SwiGLU y RoPE) con una ventana de contexto de 1024 tokens.

El modelo fue preentrenado con 2.200 millones de tokens en turco procedentes de Wikipedia en turco y FineWeb-2, en una GPU NVIDIA H100 SXM en bfloat16, con un coste declarado de 4,24 dolares. Su propuesta de valor es un modelo pequeno, de licencia Apache 2.0 y distribuible en formato GGUF Q8_0 de unos 113 MB, pensado para ejecucion local sin conexion en CPU y dispositivos moviles, orientado a chat en turco y a tareas de RAG.

Es relevante en el ecosistema de modelos pequenos porque demuestra que un modelo de 110M con un tokenizador especializado puede superar en tareas de QA/RAG en turco a modelos de 135M a 1,1B con tokenizadores genericos, a costa de un rendimiento muy bajo en razonamiento matematico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer causal, SwiGLU, RoPE) |
| Parametros totales | 109.529.856 (~110M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | GGUF Q8_0 (~113 MB); safetensors en bfloat16 |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal densa de tipo LlamaForCausalLM con 12 capas, 12 cabezas de atencion, dimension oculta de 768 y activacion SwiGLU con codificaciones posicionales rotatorias (RoPE). El tokenizador es un Byte-Level BPE entrenado desde cero con un vocabulario de 32.000 tokens especifico para turco, lo que segun el autor reduce el consumo a 1,50 tokens por palabra, entre un 43 % y un 58 % menos que tokenizadores de Llama-3, Qwen 2.5, Mistral, TinyLlama y SmolLM2.

El preentrenamiento se realizo sobre 2.200 millones de tokens en turco (Wikipedia en turco y FineWeb-2) en una H100 SXM en bfloat16, con un coste total declarado de 4,24 dolares. La model card no detalla el uso de RLHF, DPO ni tecnicas de ajuste por instrucciones, aunque el formato de prompt con etiquetas especiales de sistema, usuario y asistente sugiere un ajuste conversacional. No se mencionan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en turco con formato conversacional de un solo turno o multi-turno corto (etiquetas de sistema, usuario y asistente).
- Respuesta a preguntas de conocimiento y tareas de QA/RAG en turco.
- Generacion de codigo y matematicas basicas, aunque con rendimiento muy limitado.
- Capacidad de ejecucion local sin conexion mediante GGUF en CPU y dispositivos moviles.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- No se declara soporte de vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al turco; el modelo esta disenado para hablar unicamente en turco.

## Casos de uso

- Asistente conversacional local en turco: el modelo puede gestionar dialogos breves con el formato de etiquetas especiales, ejecutandose en un portatil o movil via GGUF Q8_0 sin conexion, gracias a su tamano de 113 MB y su ventana de 1024 tokens.
- RAG sobre documentacion en turco: su buen resultado declarado en QA/RAG (96,4 % en el benchmark propio) lo hace adecuado para responder preguntas sobre fragmentos recuperados de una base documental, siempre que las respuestas queden ancladas al contexto.
- Clasificacion y etiquetado de texto turco en pipelines ligeros: al ser un modelo de 110M con tokenizador eficiente, puede procesar lotes grandes en CPU para tareas de etiquetado o extraccion simple.
- Prototipado educativo de modelos de lenguaje: sirve para ensenar el ciclo completo de entrenamiento, tokenizacion y despliegue con un coste minimo y sin dependencias de la nube.
- Filtrado y moderacion de contenido en turco: puede usarse como primer filtro para detectar o resumir texto en turco antes de pasar a un modelo mayor.
- Generacion de texto aumentada en entornos con recursos muy limitados: aplicaciones de kiosco, Raspberry Pi o dispositivos embebidos que necesiten respuestas en turco sin acceso a red.
- Experimentacion con tokenizadores especializados: util como referencia para medir el impacto de un BPE nativo en turco frente a tokenizadores multilingues en tareas de eficiencia y coste.

## Benchmarks y rendimiento

Resultados declarados por el autor en su model card:

| Modelo | Parametros | GSM8K-TR (500) | Turco QA/RAG (500) | Pureza turca | Velocidad (batch) |
|---|---:|---:|---:|---:|---:|
| OTAK-3 Uranyum | 110M | 6,0 % | 96,4 % | 99,2 % | 968,8 tok/s |
| SmolLM2-Instruct | 135M | 4,0 % | 63,0 % | 95,8 % | 631,1 tok/s |
| Qwen 2.5-Instruct | 500M | 5,8 % | 34,6 % | 98,6 % | 615,2 tok/s |
| TinyLlama-Chat | 1,1B | 5,0 % | 51,2 % | 86,0 % | 779,7 tok/s |

Eficiencia del tokenizador (tokens por palabra):

| Modelo | Tokens / palabra | Ahorro de OTAK-3 |
|---|---:|---:|
| OTAK-3 Uranyum (32k) | 1,50 | Referencia |
| Qwen 2.5 (0,5B-7B) | 2,65 | 43,4 % menos |
| TinyLlama (1,1B) | 3,52 | 57,4 % menos |
| Mistral v0.3 (7B) | 3,56 | 57,9 % menos |
| SmolLM2 (135M) | 3,59 | 58,2 % menos |

Benchmark oficial CETVEL de la Universidad Koc (xnli_tr, limit=200):

| Modelo | Resultado |
|---|---:|
| OTAK-3 Uranyum 110M | 36,50 % |
| YTU COSMOS Turkish-GPT2 124M | 33,50 % |
| SmolLM2 135M | 32,00 % |

Nota: los datos de la tabla principal provienen de un benchmark propio del autor (500 preguntas GSM8K-TR y 500 de QA/RAG en turco); no se han verificado de forma independiente en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,25-0,5 GB (pesos de ~220 MB mas overhead de activaciones y cache KV para 1024 tokens).
- VRAM estimada en GGUF Q8_0: aproximadamente 0,15-0,25 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en GPU de datacenter como A100 o H100, aunque no son necesarias.
- Cabe en GPU consumer de gama baja, en CPU y en dispositivos moviles; el autor indica ejecucion sin conexion en moviles y CPU con el GGUF.
- Opciones de despliegue: transformers, llama-cpp-python (GGUF), text-generation-inference (etiqueta endpoints_compatible), y previsiblemente llama.cpp y Ollama por compatibilidad con GGUF de arquitectura Llama.
- Throughput declarado: 968,8 tokens/s en modo batch segun el autor; la latencia individual no esta disponible.
- El modelo tambien puede ejecutarse en CPU pura gracias a su tamano reducido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Rendimiento declarado |
|---|---:|---:|---|---|---|
| OTAK-3 Uranyum 110M | 110M | 1024 | Apache 2.0 | Turco nativo, tokenizador propio | QA/RAG turco 96,4 % (benchmark propio), CETVEL 36,5 % |
| SmolLM2-Instruct 135M | 135M | no disponible | Apache 2.0 | Multilingue generalista | QA/RAG turco 63,0 %, CETVEL 32,0 % |
| Qwen 2.5-Instruct 500M | 500M | no disponible | Apache 2.0 | Multilingue generalista | QA/RAG turco 34,6 % |
| TinyLlama-Chat 1.1B | 1,1B | no disponible | Apache 2.0 | Multilingue generalista | QA/RAG turco 51,2 % |

La comparativa se basa en los datos declarados por el autor de OTAK-3; los modelos alternativos tienen ventanas de contexto y capacidades generales superiores, pero no estan especializados en turco ni tienen tokenizadores nativos para ese idioma.

## Limitaciones y advertencias

- Modelo experimental de 110M parametros; el propio autor advierte que no es alternativa a modelos grandes y que puede cometer errores en preguntas factuales.
- Riesgo alto de alucinacion en conocimiento del mundo, matematicas y razonamiento; el resultado en GSM8K-TR (6,0 %) es muy bajo en terminos absolutos.
- Ventana de contexto de solo 1024 tokens, insuficiente para documentos largos o conversaciones extensas.
- Soporte exclusivo de turco; no se garantiza calidad en castellano ni en otros idiomas.
- Los benchmarks presentados son en su mayoria propios del autor y no se han verificado de forma independiente en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar los terminos de los datos de entrenamiento (Wikipedia y FineWeb-2) si se despliega en produccion.
- No se declara soporte de tool calling, agentes ni modo de razonamiento, lo que limita su uso en pipelines complejos.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que la comunidad y el soporte son inexistentes.
- El formato de prompt depende de etiquetas especiales concretas; usarlo con plantillas distintas puede degradar la calidad de las respuestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Berk-Bey/OTAK-3-Uranyum-110M
- Demo web: https://model.ybg13.com
- Web del desarrollador: https://ybg13.com
- Repositorio del GGUF: incluido en el repositorio de Hugging Face (OTAK-3-Uranyum-110M-Q8_0.gguf)
- No se han encontrado papers, blogs ni repositorios adicionales en la informacion disponible.
