# mradermacher/Qwen3.8-Flash-Next-Uncensored-i1-GGUF

## Resumen

Qwen3.8-Flash-Next-Uncensored-i1-GGUF es una coleccion de cuantizaciones GGUF, generadas por mradermacher con el metodo imatrix, del modelo orcarouter/Qwen3.8-Flash-Next-Uncensored. El modelo base es una variante "abliterated" (sin las capas de rechazo habituales) de la familia Qwen Flash-Next, con arquitectura MoE y capacidad vision-language, orientada a tareas de red teaming, razonamiento, function calling y generacion de codigo.

El repositorio ofrece 23 cuantizaciones distintas (desde i1-Q2_K de 80,5 GB hasta i1-Q5_K_M de 127,8 GB, mas el fichero imatrix de 0,7 GB), lo que permite desplegar el modelo en configuraciones de VRAM muy distintas. El modelo completo tiene 176.943.899.520 parametros segun los metadatos del Hub, lo que lo situa en la categoria de modelos MoE de gran escala. Su licencia es qwen-community-1.0 y solo declara soporte para ingles y chino.

La relevancia actual del modelo radica en su combinacion de tres factores poco frecuentes: una variante sin censura para investigacion de seguridad, soporte multimodal (vision) y cuantizaciones GGUF listas para usar en llama.cpp u Ollama, lo que facilita su evaluacion en entornos locales o de laboratorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), vision-language, con soporte de MTP (multi-token prediction) |
| Parametros totales | 176.943.899.520 (~176,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_1, i1-Q4_K_S, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M (mas fichero imatrix) |
| Idiomas soportados | en, zh |
| Licencia | qwen-community-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); modelo base en bf16 segun etiquetas |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture of experts con capacidad vision-language, segun las etiquetas del repositorio (moe, vision-language, mtp, bf16). La etiqueta mtp indica soporte de multi-token prediction, tecnica de decodificacion especulativa que predice varios tokens por paso para reducir la latencia de generacion. Las etiquetas abliterated y uncensored indican que el modelo ha sido sometido a un proceso de abliteracion (eliminacion de la direccion de rechazo en el espacio de activaciones) para reducir los comportamientos de negativa, y que posteriormente ha recibido post-training y fine-tuning orientado a red teaming.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Las cuantizaciones de este repositorio se han generado con el metodo imatrix (importancia matricial) de mradermacher, lo que permite obtener cuantizaciones de baja precision con mejor calidad que las cuantizaciones estaticas equivalentes. Existe tambien un repositorio hermano con cuantizaciones estaticas (Qwen3.8-Flash-Next-Uncensored-GGUF) que incluye los ficheros mmproj necesarios para la parte de vision.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con soporte de modo de razonamiento (etiquetas think segun la model card del autor).
- Capacidad vision-language: procesamiento de imagenes junto con texto (los ficheros mmproj se distribuyen en el repositorio de cuantizaciones estaticas).
- Function calling y tool calling, segun las etiquetas del modelo.
- Soporte de agentes y razonamiento multi-paso.
- Generacion de codigo y matematicas (etiquetas reasoning y function-calling).
- Capacidades multilingues limitadas a ingles y chino.
- Variante uncensored/abliterated orientada a red teaming y evaluacion de seguridad de IA.
- Multi-token prediction (MTP) para acelerar la decodificacion.

## Casos de uso

- Red teaming y evaluacion de seguridad: el modelo, al estar abliterated, permite generar contenido que los modelos alineados rechazan, lo que lo hace util para construir conjuntos de pruebas adversarios y evaluar filtros de seguridad de otros sistemas.
- Investigacion academica sobre alineacion: comparar las respuestas de la variante uncensored con las de la variante alineada del mismo modelo base permite aislar el efecto de las capas de rechazo en el comportamiento.
- Analisis de imagenes con descripcion en ingles o chino: la capacidad vision-language permite tareas de captioning, extraccion de informacion de documentos escaneados y respuesta a preguntas visuales en esos dos idiomas.
- Asistente de codigo en entornos controlados: con function calling y razonamiento multi-paso, puede integrarse en pipelines de desarrollo para generacion y revision de codigo, siempre que el licenciamiento y la politica de uso lo permitan.
- Despliegue local en estaciones de trabajo de gama alta: las cuantizaciones i1-Q3_K_M (94,2 GB) o i1-IQ4_XS (97,6 GB) permiten ejecutar el modelo en equipos con 128 GB de RAM o VRAM combinada, usando llama.cpp u Ollama.
- Experimentacion con arquitecturas MoE y MTP: util para investigadores que quieran medir el impacto de la cuantizacion imatrix en un MoE de ~177 mil millones de parametros y evaluar el rendimiento de la decodificacion especulativa con MTP.
- Generacion de datos sinteticos multilingues (en/zh) para fine-tuning de modelos mas pequenos en dominios donde se necesita diversidad de respuestas sin restricciones de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 80,5 GB (i1-Q2_K) y 127,8 GB (i1-Q5_K_M) solo para los pesos; hay que anadir el espacio del contexto KV cache y, si se usa vision, los ficheros mmproj.
- GPU recomendadas: configuraciones multi-GPU con A100 80 GB (2 unidades para Q4_K_M), H100 80 GB (2 unidades) o H200; para las cuantizaciones mas bajas (Q2_K, IQ3_S) puede ser suficiente una unica A100/H100 de 80 GB con contexto corto.
- No cabe en GPUs de consumo (RTX 4090 de 24 GB, RTX 3090 de 24 GB) de forma completa; seria necesario offloading a RAM del sistema, con la penalizacion de latencia correspondiente.
- Opciones de despliegue: llama.cpp (soporte nativo de GGUF e imatrix), Ollama (importando el GGUF), y servidores compatibles con la API de OpenAI mediante llama.cpp server; las cuantizaciones estan etiquetadas como endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Uncensored-i1-GGUF (este) | ~176,9 mil millones (MoE) | no disponible | qwen-community-1.0 | GGUF i1 | Variante uncensored, vision-language, MTP |
| Qwen3.8-Flash-Next-Uncensored-GGUF (estatico) | ~176,9 mil millones (MoE) | no disponible | qwen-community-1.0 | GGUF estatico | Mismo modelo base, cuantizaciones estaticas e incluye mmproj |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | ~176,9 mil millones (MoE) | no disponible | qwen-community-1.0 | bf16 (transformers) | Modelo base sin cuantizar del que derivan ambas colecciones GGUF |

No se dispone de datos de rendimiento comparado con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al ser una variante abliterated y uncensored, el modelo puede producir contenido ofensivo, peligroso o ilegal sin las salvaguardas habituales; no es adecuado para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como cualquier modelo de gran escala, puede generar informacion falsa con alta confianza.
- Limitaciones de idioma: solo se declaran ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Restricciones de licencia: la licencia qwen-community-1.0 puede imponer condiciones al uso comercial y a la redistribucion; es necesario revisar el texto completo de la licencia antes de usarlo en produccion.
- Caveat de cuantizacion: las cuantizaciones de baja precision (Q2_K, Q3_K_S, IQ3_S) degradan la calidad; el propio autor recomienda IQ3_XXS o IQ3_S frente a Q3_K_S, y Q4_K_M como opcion rapida y recomendada.
- Vision: los ficheros mmproj no estan en este repositorio sino en el de cuantizaciones estaticas; hay que descargarlos por separado.
- El tamano del repositorio (1508,1 GB) y los ficheros multiparte (part1of3, part2of3, part3of3) requieren concatenar las partes antes de usar el GGUF.
- No hay informacion sobre la longitud de contexto soportada, lo que impide planificar despliegues con ventanas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Pagina de resumen de descargas: https://hf.tst.eu/model#Qwen3.8-Flash-Next-Uncensored-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
