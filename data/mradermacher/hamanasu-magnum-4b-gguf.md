# mradermacher/Hamanasu-Magnum-4B-GGUF

## Resumen

Hamanasu-Magnum-4B-GGUF es la version cuantizada en formato GGUF del modelo Delta-Vector/Hamanasu-Magnum-4B, un fine-tune de 4.512.746.560 parametros (aproximadamente 4,5 mil millones) orientado a roleplay, escritura creativa y narrativa (storywriting). El modelo base es de tipo Llama y ha sido ajustado sobre un conjunto de datasets centrados en conversacion instructiva y escritura de ficcion, muchos de ellos derivados de logs de Claude y de colecciones tipo "kalo opus". La cuantizacion la firma mradermacher, un conocido publicador de quants estaticos para la comunidad.

El modelo resuelve el problema de desplegar un fine-tune de roleplay de tamano contenido en hardware de consumo, ofreciendo una bateria de cuantizaciones que van desde Q2_K (1,9 GB) hasta f16 (9,1 GB). Esto permite ejecutarlo en GPUs consumer e incluso en CPU mediante llama.cpp u Ollama, manteniendo el estilo narrativo y conversacional para el que fue entrenado.

Es relevante ahora porque los modelos especializados en roleplay y escritura de ficcion de 4B ofrecen un equilibrio atractivo entre calidad estilistica y coste de inferencia, y la disponibilidad de GGUF facilita su integracion en aplicaciones locales de narrativa interactiva, personajes conversacionales y generacion de ficcion sin depender de APIs externas. No se dispone de informacion sobre la longitud de contexto ni sobre la licencia exacta en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (fine-tune de Delta-Vector/Hamanasu-Magnum-4B) |
| Parametros totales | 4.512.746.560 (aproximadamente 4,5B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (quants estaticos); el modelo base en safetensors |
| Tamano del repo | 40,6 GB (incluye todas las cuantizaciones) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint Delta-Vector/Hamanasu-Magnum-4B, que a su vez se apoya en una arquitectura transformer de tipo Llama con aproximadamente 4,5 mil millones de parametros. La model card no detalla la configuracion exacta de capas, dimensiones ocultas ni el numero de cabezas de atencion, por lo que estos datos deben consultarse en el repositorio del modelo base.

El ajuste fino se realizo sobre una mezcla de datasets orientados a roleplay, conversacion instructiva y escritura de ficcion: PocketDoc/Dans-Personamaxx-Logs, anthracite-org/kalo-opus-instruct-22k-no-refusal, lodrick-the-lafted/kalo-opus-instruct-3k-filtered, anthracite-org/nopm_claude_writing_fixed, anthracite-org/kalo_opus_misc_240827, anthracite-org/kalo_misc_part2, NewEden/Claude-Instruct-5K y NewEden/Claude-Instruct-2.7K. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion la realiza mradermacher con quants estaticos (quantize_version 2, output_tensor_quantised 1) y ofrece tambien quants con imatrix en un repositorio separado.

## Capacidades

- Generacion de texto narrativo y creativo, con enfasis en escritura de ficcion y storywriting.
- Roleplay conversacional multi-turno, incluyendo mantenimiento de personajes y estilo.
- Conversacion instructiva general en ingles.
- Generacion de dialogos y descripciones para narrativa interactiva.
- Capacidad de seguir instrucciones de escritura (tono, genero, perspectiva).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta capacidad de vision, audio ni modo de razonamiento (thinking).
- Multilingue limitado: la model card declara unicamente ingles (en).

## Casos de uso

- Narrativa interactiva local: el modelo puede gestionar turnos de conversacion y mantener la coherencia de personajes en aplicaciones de ficcion interactiva ejecutadas en local con llama.cpp u Ollama, gracias a su tamano de 4,5B y a las cuantizaciones de 2-3 GB.
- Generacion de ficcion asistida: escritores pueden usar el modelo para producir borradores de escenas, dialogos y descripciones con un estilo narrativo afinado, ejecutandolo en una GPU consumer.
- Personajes conversacionales para videojuegos: integracion en motores de juego o prototipos mediante una API local compatible con endpoints, usando la cuantizacion Q4_K_M (2,9 GB) para baja latencia.
- Prototipado de chatbots de rol: desarrollo rapido de asistentes con personalidad definida sin coste de API, aprovechando el ajuste sobre logs de personamaxx y datasets tipo kalo.
- Educacion y talleres de escritura: generacion de ejemplos de estilo, continuaciones y variaciones narrativas en entornos con hardware modesto.
- Investigacion sobre fine-tuning: servir como punto de partida o referencia para estudiar el efecto de mezclas de datasets de roleplay y escritura en modelos de 4B.
- Despliegue en CPU o equipos sin GPU: las cuantizaciones Q2_K y Q3 permiten inferencia en CPU con llama.cpp para experimentacion y demos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K aproximadamente 1,9 GB de pesos; Q4_K_M aproximadamente 2,9 GB; Q6_K aproximadamente 3,8 GB; Q8_0 aproximadamente 4,9 GB; f16 aproximadamente 9,1 GB. A estas cifras hay que sumar el overhead de contexto y del runtime.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM o mas puede ejecutar las cuantizaciones Q4-Q6 con comodidad; para f16 se recomienda 12 GB o mas. En entornos profesionales, A100 o H100 permiten servir varias instancias, aunque el modelo es pequeno para ese hardware.
- Cabe en GPU consumer: si, practicamente en todas las GPU modernas con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090, etc.), usando cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con endpoints (el repo incluye la etiqueta endpoints_compatible). Tambien es posible cargar el modelo base en transformers, aunque este repositorio contiene solo GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Para un modelo de 4,5B en cuantizacion Q4, cabe esperar decenas de tokens por segundo en GPU consumer, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hamanasu-Magnum-4B-GGUF | 4,5B | no disponible | Roleplay y storywriting | no disponible | GGUF en HF |
| Modelos Llama 3.2 3B instruct | 3B | 128k (segun familia) | Instruccion general | licencia Llama | safetensors y GGUF |
| Qwen2.5 3B instruct | 3B | 32k (segun variante) | Instruccion general multilingue | Apache 2.0 (segun variante) | safetensors y GGUF |

La comparativa con alternativas especializadas en roleplay de tamano similar no esta disponible en la informacion proporcionada. Los datos de contexto, licencia y rendimiento de los modelos alternativos deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Idiomas: la model card declara unicamente ingles; el rendimiento en castellano no esta garantizado.
- Sesgos: al entrenarse sobre logs conversacionales y datasets de roleplay, puede reproducir sesgos de estilo, contenido y perspectiva presentes en esos datos.
- Alucinacion: como modelo generativo de 4,5B, tiende a inventar hechos y detalles; no es adecuado para tareas de precision factual sin verificacion.
- Contexto: no se especifica la longitud de contexto, lo que limita la planificacion de aplicaciones con ventanas largas.
- Licencia: no disponible; es imprescindible verificar los terminos del modelo base y de los datasets antes de un uso comercial.
- Contenido: los datasets incluyen colecciones "no-refusal" y de roleplay, lo que puede producir respuestas menos filtradas; conviene aplicar salvaguardas en produccion.
- Produccion: no hay benchmarks publicados ni datos de latencia, por lo que la evaluacion debe hacerse empiricamente antes de desplegar.
- El repositorio contiene solo cuantizaciones GGUF; para pesos completos hay que acudir al modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Hamanasu-Magnum-4B-GGUF
- Modelo base: https://huggingface.co/Delta-Vector/Hamanasu-Magnum-4B
- Quants con imatrix: https://huggingface.co/mradermacher/Hamanasu-Magnum-4B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Hamanasu-Magnum-4B-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de comparacion de quants: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
