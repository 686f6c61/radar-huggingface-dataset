# ekremcet/humanizer-tr-8b

## Resumen

Humanizer TR 8B (identificador `ekremcet/humanizer-tr-8b`) es un modelo especializado en reescritura y humanizacion de texto en turco. Lo desarrolla el autor independiente ekremcet y parte de `google/gemma-4-E4B-it`, un modelo de la familia Gemma 4 con 7.941.100.832 parametros totales (8B) y 4.5B activos segun la model card, gracias al esquema Per-Layer Embeddings. Su proposito concreto es transformar texto generado por IA (marketing, articulos academicos, correos, ensayos largos en Markdown) en prosa turca natural, eliminando patrones detectables por clasificadores automaticos sin alterar el contenido factual.

El modelo se entrena con SFT a partir de retro-traducciones de texto humano turco anterior a 2022, seguido de DPO multiobjetivo e interpolacion de pesos en el espacio de parametros (WARP). La model card reporta reducciones drastica de las tasas de deteccion por BERTurk (de 100% a 7% en el conjunto de desarrollo y de 97% a 22% en texto no visto de Trendyol LLM), manteniendo la retencion numerica por encima del 99% en algunos conjuntos y una similitud semantica E5 de 0,967-0,990.

Es relevante ahora porque cubre una necesidad muy concreta del ecosistema turco: producir texto que suene humano para publicacion editorial, SEO o atencion al cliente, sin degradar la fidelidad de datos. Su licencia Apache 2.0 y su tamano de 8B lo hacen desplegable en infraestructura propia, aunque el repo ocupa 36,4 GB en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Gemma 4 con Per-Layer Embeddings (modelo base `google/gemma-4-E4B-it`) |
| Parametros totales | 7.941.100.832 (8B) |
| Parametros activos | 4.5B segun la model card (Per-Layer Embeddings) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Gemma 4 E4B, un transformer decoder-only con un esquema de embeddings por capa que reduce los parametros activos a unos 4.5B frente a los 8B totales. Sobre esa base, el autor aplica un pipeline de tres etapas: primero un ajuste supervisado (SFT) con pares construidos mediante retro-traduccion de texto humano turco anterior a 2022, incluyendo documentos largos de varios parrafos y entradas con emojis y Markdown; despues un DPO multiobjetivo que penaliza los patrones tipicos de IA (muletillas, estructuras de lista rigidas, conectores formulaicos) y premia la naturalidad; y finalmente una interpolacion de pesos en el espacio de parametros (WARP) que combina los checkpoints resultantes para estabilizar el estilo sin perder fidelidad.

La model card no detalla el numero exacto de tokens de entrenamiento ni la composicion completa del dataset. Tampoco se documentan innovaciones de decodificacion especulativa ni atencion lineal mas alla de lo que aporte el modelo base. La temperatura recomendada en los ejemplos es 0.45 con top_p 0.90 y repetition_penalty 1.05.

## Capacidades

- Reescritura y humanizacion de texto turco: convierte prosa generada por IA en texto natural, eliminando patrones lexicos y estructurales detectables.
- Transferencia de estilo editorial: adapta registros (marketing, academico, correo, ensayo largo) manteniendo el contenido.
- Fidelidad factual y numerica: la model card reporta 99,6% de retencion de numeros en el conjunto Held-out AI Dev y 100% en identidad humana real.
- Eliminacion limpia de emojis y Markdown cuando el objetivo es prosa plana.
- Conversacion multi-turno: el tag `conversational` y el pipeline `text-generation` indican soporte de dialogo.
- Capacidad multimodal heredada del base (`image-text-to-text`), aunque la model card se centra en texto.
- Soporte de entradas largas de varios parrafos, segun los ejemplos de ensayos Markdown.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso.
- No se documenta modo thinking ni capacidades de audio.

## Casos de uso

- Edicion editorial de articulos generados por IA: el modelo reescribe ensayos largos en Markdown reduciendo la tasa de deteccion de BERTurk del 100% al 42% en textos no vistos, lo que permite publicar contenido asistido por IA con estilo humano.
- Marketing y copywriting: los ejemplos de la model card muestran reescritura de anuncios manteniendo cifras (precios, garantias, descuentos) con retencion numerica alta, adecuado para campanas donde los datos no pueden alterarse.
- Correos corporativos y comunicacion interna: convierte borradores generados por IA en correos con tono natural, util para equipos que redactan en turco y quieren evitar el estilo formulaico.
- Redaccion academica y divulgativa: reescribe parrafos tecnicos preservando cifras y referencias temporales (por ejemplo, rangos 2019-2024 y porcentajes), con similitud semantica E5 de 0,967-0,990.
- Localizacion de contenido para el mercado turco: adapta textos traducidos automaticamente para que suenen nativos, aprovechando el entrenamiento con texto humano anterior a 2022.
- Preprocesado en pipelines de SEO: integrado como etapa de post-proceso sobre salidas de un LLM generador, reduce la huella de IA antes de publicar en blogs o fichas de producto.
- Verificacion de no degradacion: al dejar texto humano real practicamente intacto (0,0% de falsos positivos en BERTurk), sirve como paso seguro en flujos donde se mezclan textos humanos y generados.

## Benchmarks y rendimiento

Datos reportados en la model card (no verificados de forma independiente):

| Metrica | Held-out AI Dev | Trendyol LLM (no visto) | Long Markdown Essays (no visto) | Humano real |
|---|---|---|---|---|
| Tasa de deteccion BERTurk (antes → despues) | 100% → 7% | 97% → 22% | 100% → 42% | 0,0% |
| Tasa lexica de IA (despues) | 2% | 27% | no disponible | 0,0% |
| Retencion de numeros | 99,6% | 96,0% | 88,8% | 100,0% |
| Similitud semantica E5 | no disponible | no disponible | no disponible | 0,990 |

En juicio ciego A/B sobre ensayos Markdown no vistos (n=60), el modelo gana el 76,7% de las comparaciones frente a `ekremcet/humanizer-tr` (1.7B) con puntuaciones Human 3,83 vs 2,67, Fidelity 3,98 vs 3,92 y Grammar 4,07 vs 3,67; y el 71,7% frente a una linea base Qwen3 de 4B. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas.
- Cuantizacion a 8 bits: alrededor de 8-9 GB de pesos, viable en GPUs de 16 GB.
- Cuantizacion a 4 bits: alrededor de 4-5 GB de pesos, posible en GPUs consumer de 8-12 GB, aunque la model card no publica versiones GGUF oficiales.
- GPU recomendadas: A100 40/80 GB o H100 para produccion en BF16; RTX 4090 (24 GB) para BF16 ajustado o 8 bits; RTX 3090/4080 para cuantizacion.
- Cabe en GPU consumer: si, con cuantizacion; en BF16 requiere al menos 24 GB.
- Opciones de despliegue: transformers (libreria declarada), vLLM, TGI y llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ekremcet/humanizer-tr-8b` | 8B (4.5B activos) | no disponible | Humanizacion de turco sobre Gemma 4 E4B | Apache 2.0 | Hugging Face, 77 descargas |
| `ekremcet/humanizer-tr` | 1.7B | no disponible | Humanizacion de turco, version ligera para edge | no disponible | Hugging Face |
| Linea base Qwen3 4B (citada en la model card) | 4B | no disponible | Generico, usado como referencia en juicio ciego | no disponible | no disponible |

La comparativa se limita a los modelos citados en la model card; no hay datos publicos que permitan contrastar con alternativas de humanizacion de turco de otros autores.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenar con texto turco anterior a 2022, puede reflejar convenciones y sesgos de esa epoca.
- Riesgo de alucinacion: aunque la retencion numerica es alta, la reescritura puede introducir cambios sutiles de matiz; en ensayos Markdown la retencion de numeros baja al 88,8%, por lo que conviene revisar cifras criticas.
- Limitaciones de contexto: la longitud de contexto no esta documentada; los ejemplos cubren varios parrafos, pero no se garantiza el rendimiento en documentos muy largos.
- Limitacion de idioma: solo turco; no se ha evaluado su comportamiento en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 tiene sus propios terminos que conviene revisar.
- Caveat de produccion: las metricas de reduccion de deteccion son frente a BERTurk y un detector lexico concreto; otros clasificadores pueden comportarse de forma distinta.
- El modelo no debe usarse para evadir sistemas de deteccion en contextos donde la divulgacion de uso de IA sea obligatoria (educacion, periodismo, compliance).
- No se documentan cuantizaciones oficiales; el repo de 36,4 GB en safetensors exige planificacion de almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ekremcet/humanizer-tr-8b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Version ligera 1.7B: https://huggingface.co/ekremcet/humanizer-tr
- Coleccion Turkish Humanizer: https://huggingface.co/collections/ekremcet/turkish-humanizer-6b179d7305ad3ac5f23b8cc0
- Demo interactiva: https://ekrcet.com/humanizer-8b/
