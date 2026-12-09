# MagistrTheOne/NULLXES-KLAREN-4E-ZUM-30B

## Resumen

NULLXES KLAREN 4E ZUM 30B (nombre comercial "ZUM 2.0 — ITALIAN DROP") es un modelo de lenguaje de tipo Mixture-of-Experts desarrollado por NULLXES GROUP, un colectivo independiente. Se presenta como la evolucion de la familia KLAREN 4E y deriva de la arquitectura GPT-OSS, empaquetada bajo la clase `GptOssForCausalLM` de transformers. Cuenta con 30.474.330.048 parametros totales distribuidos en 24 capas transformer con 48 expertos por capa MoE y 4 expertos activos por token y capa.

El modelo esta afinado mediante LoRA (rango 32, alpha 64) sobre el checkpoint R32 FULL STEP 74 y posteriormente consolidado en pesos BF16 independientes, de modo que no requiere un adaptador activo en inferencia. Su orientacion declarada es conversacional, con identidad propia ("ZUM"), protocolo nativo Harmony y comportamiento bilingue ruso-ingles, aderezado con una personalidad de inspiracion italiana.

Es relevante ahora por dos motivos: primero, porque ejemplifica la practica de consolidar adaptadores LoRA en un checkpoint autónomo para eliminar la sobrecarga en tiempo de ejecucion (el autor reporta una mejora de 3,72x en velocidad de generacion); segundo, porque su model card es inusualmente transparente sobre el proceso de verificacion numerica, incluyendo el reconocimiento de que la puerta estricta de equivalencia logit no se supero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GptOssForCausalLM (transformer Mixture-of-Experts) |
| Parametros totales | 30.474.330.048 |
| Parametros activos | 4 expertos de 48 por capa y token (parametros activos exactos no disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el repo no documenta GGUF ni otras cuantizaciones) |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (25 shards, BF16) |
| Capas transformer | 24 |
| Dimension oculta | 2880 |
| Precision de entrenamiento/inferencia | BF16 |
| Protocolo | Harmony nativo |
| Tamano del repo | 181,9 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo Mixture-of-Experts derivado de GPT-OSS y "expandido" dentro del programa KLAREN 4E. Cada una de las 24 capas contiene 48 expertos, de los cuales 4 se activan por token. La dimension oculta es 2880 y el modelo se distribuye en BF16 a traves de 25 shards de safetensors. El protocolo de generacion es Harmony nativo, lo que implica un formato estructurado de mensajes y canales (incluido el canal de razonamiento con etiquetas think).

El entrenamiento consistio en un ajuste LoRA de rango 32 y alpha 64 sobre 96 matrices de atencion y 48 matrices MoE (144 matrices objetivo en total), con 546.766.848 parametros de adaptador, 74 pasos de optimizador y 2 epocas sobre 145 dialogos de entrenamiento, 25 de validacion y 16 de test sellado. Posteriormente, el adaptador se consolido en los pesos base: el autor verifica la reconstruccion del delta LoRA en 144/144 matrices con coincidencia exacta en BF16, y confirma que los 267 tensores no objetivo permanecieron inalterados. La innovacion principal no es arquitectonica sino de despliegue: la consolidacion elimina las ramas LoRA de atencion y MoE en tiempo de ejecucion. El propio autor advierte que la puerta estricta de equivalencia logit no se supero (MAE de logits original 0,255265, similitud coseno 0,99311455, coincidencia Top-1 del 92,1875%, 13/36 respuestas finales identicas) y que la publicacion se aprobo tras una evaluacion separada de reconstruccion de pesos y comportamiento.

## Capacidades

- Generacion de texto conversacional multi-turno en ruso e ingles.
- Generacion nativa bajo el protocolo Harmony, con canales estructurados de mensaje y razonamiento (etiquetas think).
- Identidad conversacional propia ("ZUM") con tono expresivo, humor y personalidad de inspiracion italiana.
- Capacidad de razonamiento estructurado en fase de desarrollo segun la hoja de ruta del autor (modos INSTANT, THINK y MAX planificados, no confirmados en esta version).
- Generacion de codigo y matematicas: listadas como objetivos de desarrollo futuro, no como capacidades verificadas de esta release.
- Tool calling / function calling: no documentado de forma explicita en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multimodales (vision, audio): planificadas en la hoja de ruta, no presentes en esta version.
- Capacidades roboticas y de inteligencia encarnada: unicamente planificadas.

## Casos de uso

- Asistente conversacional bilingue ruso-ingles: el modelo esta afinado especificamente para dialogos en ambos idiomas con identidad propia, por lo que encaja en productos de chat donde se requiera un tono marcado y coherente entre turnos.
- Prototipado de agentes con protocolo Harmony: al generar de forma nativa en formato Harmony, puede integrarse en pipelines que esperan mensajes estructurados con canales separados de razonamiento y respuesta final.
- Experimentacion academica con consolidacion de LoRA: el checkpoint consolidado y la verificacion numerica publicada lo convierten en un caso de estudio util para investigadores que quieran reproducir el proceso de fusion de adaptadores en modelos MoE.
- Chatbot de marca con personalidad definida: la identidad "ZUM" y el tono expresivo permiten desplegarlo como personaje conversacional en aplicaciones de entretenimiento o acompañamiento digital.
- Base para fine-tuning posterior: al ser un checkpoint BF16 independiente sin adaptador activo, sirve como punto de partida limpio para nuevos ajustes LoRA sobre atencion y expertos.
- Evaluacion de robustez de protocolo: la model card reporta 36/36 finales validos en Harmony, 25/25 aciertos Top-1 en MESSAGE y cero omisiones, lo que lo hace apto para probar parsers y validadores de protocolo en entornos de desarrollo.
- Investigacion sobre eficiencia de inferencia: la mejora reportada de 2,088 a 7,773 tok/s en A100-80GB tras la consolidacion permite estudiar el impacto real de eliminar ramas LoRA en modelos MoE de 30B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor solo reporta diagnosticos internos de desarrollo, que no constituyen medidas de precision en benchmarks:

| Metrica interna | Antes de consolidar | ZUM 2.0 |
|---|---:|---:|
| Validation loss | 2,745866 | 2,763980 |
| Finales Harmony validos | 36/36 | 36/36 |
| MESSAGE Top-1 | 25/25 | 25/25 |
| Probabilidad media MESSAGE | 99,085% | 98,811% |
| Omisiones MESSAGE | 0 | 0 |
| Respuestas truncadas | 0 | 0 |
| Avisos de repeticion | 0 | 0 |
| Velocidad media de generacion | 2,088 tok/s | 7,773 tok/s |

Las mediciones de velocidad se realizaron en una NVIDIA A100-SXM4-80GB con BF16 y decodificacion greedy sobre el mismo conjunto diagnostico de 36 preguntas. El autor subraya que estos resultados son diagnosticos internos de desarrollo y no miden inteligencia general ni precision en benchmarks estandarizados.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 61 GB solo para pesos (30,47 mil millones de parametros x 2 bytes), mas overhead de activaciones, cache KV y contexto; en la practica se necesita al menos una GPU de 80 GB para contexto moderado.
- GPU recomendadas: NVIDIA A100-SXM4-80GB (configuracion usada por el autor), H100 80GB, o configuraciones multi-GPU con tensor parallelism para repartir los 25 shards.
- GPU de consumo: no cabe en tarjetas consumer de 24 GB (RTX 4090) ni de 48 GB en BF16. Seria necesario cuantizar a 4 bits (aproximadamente 15-16 GB) para intentar encajarlo en una RTX 4090, pero no se documentan cuantizaciones oficiales ni GGUF en el repo.
- Opciones de despliegue: transformers con `GptOssForCausalLM`; vLLM, llama.cpp, Ollama y TGI no estan documentados como soportados en la informacion disponible, aunque la compatibilidad con endpoints (`endpoints_compatible`) sugiere integracion con Inference Endpoints de Hugging Face.
- Latencia y throughput: 7,773 tok/s en A100-80GB con BF16 y decodificacion greedy segun la medicion interna del autor.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandarizados del modelo, por lo que la comparacion se limita a caracteristicas estructurales. Los modelos comparables serian otros MoE de clase 30B derivados de GPT-OSS o de arquitecturas abiertas similares; no se dispone de informacion verificada sobre sus especificaciones en esta ficha.

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NULLXES KLAREN 4E ZUM 30B | 30.474.330.048 | no disponible | no disponible | Pesos publicos en Hugging Face |
| Alternativas de clase 30B MoE | no disponible | no disponible | no disponible | no disponible |

No se conocen modelos comparables con datos verificados en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta disponible en la informacion proporcionada; no se puede confirmar si permite uso comercial. Verificar antes de cualquier despliegue en produccion.
- El autor reconoce que la puerta estricta de equivalencia logit no se supero tras la consolidacion: MAE de logits 0,255265, coincidencia Top-1 del 92,1875% y solo 13/36 respuestas finales identicas al modelo original. Esto implica divergencias de comportamiento respecto al checkpoint previo.
- La validation loss aumento un 0,6597% tras la consolidacion (de 2,745866 a 2,763980).
- El conjunto de entrenamiento es muy reducido: 145 dialogos de entrenamiento, 25 de validacion y 16 de test. El riesgo de sobreajuste a ese dominio conversacional es alto.
- Cobertura linguistica limitada a ruso e ingles; no hay soporte documentado de castellano ni de otros idiomas.
- Longitud de contexto no documentada, lo que impide planificar casos de uso con ventanas largas.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de factualidad.
- Las capacidades de razonamiento, codigo, matematicas, vision, audio y robotica figuran como hoja de ruta futura, no como funcionalidades de esta release.
- No se documentan sesgos conocidos ni evaluaciones de seguridad o alineacion.
- El modelo pertenece a un colectivo independiente sin publicaciones revisadas por pares; los resultados reportados son diagnosticos internos de desarrollo.
- El repo ocupa 181,9 GB, lo que exige infraestructura de almacenamiento y ancho de banda considerables para su descarga y despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MagistrTheOne/NULLXES-KLAREN-4E-ZUM-30B
- Modelo base: https://huggingface.co/MagistrTheOne/NULLXES-KLAREN-4E
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos asociados al modelo.
