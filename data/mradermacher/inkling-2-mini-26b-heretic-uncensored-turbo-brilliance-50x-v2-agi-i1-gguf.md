# mradermacher/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI-i1-GGUF

## Resumen

Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI es un modelo de lenguaje de tipo mezcla de expertos (MoE) con 26.070.385.152 parámetros totales, publicado por el usuario DavidAU y cuantizado a formato GGUF por mradermacher. Se trata de un derivado "abliterated" y "uncensored" del modelo base, es decir, una variante en la que se han eliminado o atenuado los mecanismos de rechazo y alineación de seguridad para permitir respuestas sin restricciones temáticas. La model card lo promociona con etiquetas como "27 reasoning modes", "27 instruct modes", "21 AGI Constructs" o "Turbo-Brilliance", que describen perfiles de prompt predefinidos más que capacidades técnicas verificables.

El modelo se distribuye bajo licencia Apache 2.0 y está orientado a usos conversacionales, generación creativa, escritura de ficción, roleplaying y razonamiento con etiquetas think. La información disponible no detalla la longitud de contexto, el número de parámetros activos ni la composición del dataset de entrenamiento, por lo que varios apartados de esta ficha quedan marcados como "no disponible".

La relevancia de esta ficha reside en su carácter de ejemplo típico de la escena de modelos comunitarios: un modelo base de 26B con cuantizaciones GGUF de alta compresión (desde ~8,7 GB en IQ1_S hasta ~13,8 GB en Q3_K_M en la información proporcionada), pensado para ejecutarse en hardware de consumo. Conviene tratarlo con cautela por la falta de benchmarks y por su naturaleza "uncensored".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; número de expertos y parámetros activos no disponibles |
| Parametros totales | 26.070.385.152 (26,07 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, entre otras |
| Idiomas soportados | en, zh (según model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors/bfloat16 |
| Tamano del repo | 311,6 GB |
| Descargas | 29.503 |
| Libreria | transformers |

## Arquitectura y entrenamiento

La model card identifica el modelo como "moe" y "mixture of experts", con pesos en bfloat16 en su versión original. No se especifica el número de expertos, la estrategia de enrutamiento, el número de capas ni la dimensión oculta. Tampoco se documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El proceso de cuantización empleado por mradermacher es de tipo "i1" con fichero imatrix (NEO Imatrix según las etiquetas), lo que indica cuantización ponderada por importancia para preservar la calidad en compresiones agresivas.

El calificativo "Heretic" y "abliterated" sugiere que el modelo base ha sido sometido a una técnica de ablación de direcciones de rechazo en el espacio de activaciones, orientada a eliminar la negativa a responder sobre determinados temas. Las etiquetas "27 reasoning modes", "15 AI Constructs" o "Turbo-Brilliance" no corresponden a componentes arquitectónicos verificables, sino a convenciones de prompting descritas por el autor del modelo base. No se han publicado detalles técnicos sobre innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento con etiquetas think (modo "thinking" declarado en la model card).
- Generación de código (etiqueta "coder").
- Escritura creativa, ficción, narrativa y roleplaying en múltiples géneros.
- Modos de instrucción predefinidos ("27 instruct modes") y perfiles de agente ("Agent AI Construct").
- Respuestas sin filtros de seguridad temáticos ("uncensored", "abliterated").
- Posible soporte de visión según la model card, que menciona ficheros mmproj en el repositorio estático; no confirmado en la información disponible.
- Soporte de tool calling / function calling: no disponible.

## Casos de uso

- Escritura creativa y ficción sin restricciones temáticas: el modelo está afinado explícitamente para narrativa y roleplaying, por lo que resulta adecuado para generar relatos, diálogos y tramas en géneros que otros modelos rechazarían.
- Roleplaying y simulación de personajes: los "AI Constructs" descritos en la model card permiten definir perfiles de personaje mediante prompts de sistema y mantener conversaciones prolongadas con ellos.
- Generación de código en local: con cuantizaciones de 8,7-13,8 GB puede ejecutarse en GPUs de consumo y emplearse para autocompletado o generación de scripts en entornos sin conexión.
- Asistencia conversacional en inglés y chino: útil para prototipos de chatbots bilingües donde se requiera despliegue local y no se dependa de APIs externas.
- Razonamiento paso a paso con etiquetas think: para tareas de análisis y descomposición de problemas donde el usuario quiera inspeccionar el proceso de razonamiento del modelo.
- Experimentación en investigación sobre alineación y seguridad: al ser un modelo "abliterated", sirve como caso de estudio para analizar cómo se comporta un modelo sin mecanismos de rechazo y qué riesgos introduce.
- Despliegue en hardware modesto: las cuantizaciones IQ2 e IQ3 permiten ejecutar un modelo de 26B en GPUs con 12-16 GB de VRAM, algo imposible con el modelo en bfloat16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,7 GB (i1-IQ1_S) hasta 13,8 GB (i1-Q3_K_M) para las cuantizaciones listadas; las cuantizaciones superiores (Q4, Q5, Q6) no aparecen en el fragmento de información disponible.
- GPU recomendadas: RTX 3090, RTX 4090, RTX 4080, A6000 o superiores para las cuantizaciones más altas; GPUs con 12-16 GB para IQ2/IQ3.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB con cuantizaciones IQ2, y en RTX 4090 con cuantizaciones IQ3 o superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. La librería declarada es transformers, pero el formato GGUF está pensado para llama.cpp y derivados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-26B (esta ficha) | 26,07 B (MoE) | no disponible | Apache 2.0 | GGUF, safetensors | Sin benchmarks; uncensored |
| Modelo base DavidAU/Inkling-2-Mini-26B-...-v2.0-50X | 26,07 B (MoE) | no disponible | Apache 2.0 | safetensors/bfloat16 | Origen del que deriva esta cuantización |
| Alternativas de 24-27B tipo Mistral/Mixtral | ~24-27 B | 32k-128k (según variante) | Apache 2.0 | safetensors, GGUF | Datos no verificados en esta búsqueda |

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos de la misma categoría; los datos de contexto y rendimiento de las alternativas no están confirmados en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored" y "abliterated": no aplica filtros de seguridad temáticos, por lo que puede generar contenido ofensivo, ilegal o dañino. No apto para producción orientada al público general sin capas de moderación externas.
- Ausencia total de benchmarks publicados: no hay evidencia objetiva de calidad, razonamiento o código.
- Sesgos conocidos: no documentados, pero al derivar de un modelo base sin información de dataset, se desconocen los sesgos de entrenamiento.
- Riesgo de alucinación: no cuantificado; en modelos sin benchmarks y con cuantizaciones agresivas (IQ1, IQ2) el riesgo aumenta.
- Idiomas: solo se declaran inglés y chino; el rendimiento en castellano no está garantizado.
- Contexto: no disponible, lo que impide planificar casos de uso con documentos largos.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal del contenido generado recae en el desplegador.
- Las cuantizaciones IQ1 e IQ2 están marcadas por el propio autor como "for the desperate" o "very low quality"; no recomendadas para producción.
- El repositorio ocupa 311,6 GB, lo que exige planificación de almacenamiento si se descargan varias cuantizaciones.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/mradermacher/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI-i1-GGUF
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI-GGUF
- Modelo base: https://huggingface.co/DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X
- Página de resumen del cuantizador: https://hf.tst.eu/model#Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
