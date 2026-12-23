# govcraft/gemma-4-26b-a4b-copyeditor

## Resumen

Govcraft's Gemma 4 copyeditor es un adaptador LoRA de 11,5 MB entrenado por Roland Rodriguez sobre el modelo base google/gemma-4-26B-A4B-it, una variante MoE de la familia Gemma 4 de Google con 26 mil millones de parámetros totales y 4 mil millones activos. El adaptador está especializado en dos tareas de escritura en inglés: revisar borradores breves para mejorar claridad y concisión, y redactar textos nuevos a partir de un brief estructurado.

El problema que aborda es la tendencia de los modelos generalistas a enterrar la recomendación o la conclusión al final de un texto en lugar de abrir con ella, así como a perder fidelidad factual al reescribir. Según la model card, en una evaluación ciega con dos revisores de IA sobre 112 peticiones construidas, el adaptador pasó 69 de 112 respuestas (62%) frente a 39 de 112 (35%) del Gemma 4 original, una mejora de 27 puntos porcentuales. La mayor ganancia se dio en revisiones: 34 de 56 frente a 11 de 56.

El adaptador se distribuye en formato GGUF (F16) y requiere el modelo base cuantizado por separado, por ejemplo la cuantización UD-Q4_K_M de Unsloth. Está pensado para ejecutarse con llama.cpp con soporte de LoRA, y el autor probó el setup en una GPU NVIDIA RTX PRO 5000 de 24 GB con contexto de 4.096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer MoE (Gemma 4 26B-A4B) |
| Parametros totales | 26B en el modelo base; adaptador LoRA de 11,5 MB |
| Parametros activos | 4B (modelo base MoE) |
| Longitud de contexto | 4.096 tokens en la configuracion evaluada (el base soporta mas, no especificado) |
| Tipos de cuantizacion | Adaptador en F16 GGUF; base probado en UD-Q4_K_M de Unsloth |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA); base en GGUF |

## Arquitectura y entrenamiento

El adaptador es un LoRA de 11,5 MB entrenado sobre google/gemma-4-26B-A4B-it, un modelo MoE con 26B parámetros totales y 4B activos por token. El entrenamiento se orientó a dos tareas concretas: revisión de borradores cortos (claridad, concisión, reorganización cuando ayuda al lector) y redacción desde briefs con audiencia, objetivo, hechos, tono y formato especificados. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se usó RLHF o DPO.

La innovación destacable no está en la arquitectura sino en la evaluación: el autor publica un fichero scores.csv con 112 filas que permite recalcular los resultados sin ejecutar el modelo, con dos revisores de IA ciegos al nombre del modelo. Los criterios de aprobación exigían que ambos revisores considerasen la respuesta útil para el lector previsto y fiel a la fuente; en 34 decisiones se requería además que la primera frase sustantiva enunciase la elección o recomendación. El adaptador se aplica en inferencia mediante el flag --lora de llama-server, sin fusionar pesos.

## Capacidades

- Revisión de textos breves en inglés: mejora de claridad, concisión y estructura, con reorganización cuando beneficia al lector.
- Redacción desde briefs: genera textos nuevos respetando voz, formato y hechos suministrados.
- Preservación de fidelidad factual: instrucciones específicas para mantener nombres, cantidades, citas literales, atribuciones y matices.
- Apertura con la recomendación: el adaptador tiende a colocar la conclusión o elección en la primera frase sustantiva.
- Soporte de citas con comillas dobles: instrucción adicional para copiar citas íntegras con puntuación y mayúsculas originales.
- Modo sin razonamiento: la configuración evaluada usa --reasoning off y enable_thinking false.
- Sin capacidades multimodales en la configuración probada (flag --no-mmproj).
- Sin soporte de tool calling ni agentes documentado en la información disponible.

## Casos de uso

- Revisión editorial de boletines y comunicados internos: el adaptador reescribe borradores cortos manteniendo hechos y citas, y abre con la recomendación, lo que reduce el tiempo de edición manual en equipos de comunicación.
- Redacción de resúmenes ejecutivos a partir de un brief: se le pasan audiencia, objetivo, hechos y formato, y devuelve copy listo para revisión, útil para equipos de marketing con volumen alto de piezas breves.
- Reescritura de notas de prensa con citas literales: la instrucción específica para comillas dobles preserva puntuación y atribuciones, adecuada para entornos donde las citas no pueden alterarse.
- Generación de descripciones de producto desde fichas técnicas: el modelo respeta cantidades y nombres del brief, útil en catálogos con muchos SKU.
- Preparación de minutas y actas breves: reorganiza el contenido para que la decisión aparezca primero, manteniendo fechas y asistentes.
- Edición de correos comerciales: convierte borradores largos en mensajes concisos con la propuesta en la primera línea, integrable en un flujo con llama-server y una API compatible con OpenAI.
- Revisión de documentación técnica en inglés: corrige claridad y concisión en párrafos cortos, aunque no está entrenado para código ni para textos largos.

## Benchmarks y rendimiento

Evaluación ciega con dos revisores de IA sobre 112 peticiones construidas (56 revisiones y 56 redacciones nuevas), con los mismos prompts y ajustes de decodificación para ambos modelos:

| Peticiones held-out | Gemma 4 original | Con adaptador |
|---|---:|---:|
| Revisiones | 11 de 56 | 34 de 56 |
| Redacciones nuevas | 28 de 56 | 35 de 56 |
| Total | 39 de 112 (35%) | 69 de 112 (62%) |

Una respuesta contaba como aprobada si ambos revisores la consideraban útil para el lector previsto y fiel a la fuente. En 34 decisiones se exigía además que la primera frase sustantiva enunciase la elección o recomendación. El autor advierte de que la mejora de 27 puntos porcentuales describe estas 112 peticiones construidas y no garantiza generalización. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base en UD-Q4_K_M de Unsloth con el adaptador LoRA cargado se ejecutó en una GPU NVIDIA RTX PRO 5000 de 24 GB; no se especifica el consumo exacto.
- GPU recomendadas: RTX PRO 5000 (24 GB) es la única configuración verificada por el autor. No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no confirmado; el autor no probó otras cuantizaciones ni GPUs de consumo.
- Despliegue: llama.cpp (llama-server build 1.1.1-dev con soporte de LoRA). No se han evaluado vLLM, TGI, Ollama ni otras cuantizaciones.
- Configuración de referencia: -ngl all, -c 4096, -np 1, -t 6, -b 512, -ub 256, --reasoning off, --no-mmproj, --jinja, socket Unix.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| govcraft/gemma-4-26b-a4b-copyeditor | 26B totales / 4B activos + LoRA 11,5 MB | 4.096 (evaluado) | Copyediting y redaccion desde brief en ingles | Apache 2.0 | GGUF LoRA en HF |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | No especificado | Modelo base instruccional generalista | Gemma (terminos de Google) | HF |
| Adaptadores LoRA de escritura genericos | Variable | Variable | Estilo o tono | Variable | Variable |

El adaptador se compara directamente con su modelo base: misma arquitectura y mismos parámetros activos, pero con 27 puntos porcentuales más de aprobación en la evaluación ciega. Frente a otros adaptadores LoRA de escritura no hay datos comparativos en la información disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion factual: en el caso 1 de la evaluación, el adaptador afirmó que una entrega el 4 de junio era "cuatro días antes" de una caminata el 6 de junio, error que ambos revisores penalizaron y que el modelo base no cometió. El autor recomienda verificar hechos antes de publicar.
- Sesgo de dominio: entrenado solo para inglés y para textos breves; no hay evidencia de rendimiento en otros idiomas ni en documentos largos.
- Evaluación limitada: los resultados provienen de 112 peticiones construidas por el autor, no de un benchmark público; la generalización a otros dominios no está establecida.
- Dependencia del runtime: solo se ha evaluado con llama.cpp 1.1.1-dev y la cuantización UD-Q4_K_M de Unsloth; otras cuantizaciones y runtimes no han sido probadas.
- Licencia: el adaptador es Apache 2.0, pero el uso del modelo base google/gemma-4-26B-A4B-it está sujeto a los términos de licencia de Google, que deben revisarse para uso comercial.
- Contexto limitado en la configuración probada: 4.096 tokens con un solo slot (-np 1); no se ha validado con ventanas mayores.
- Sin soporte multimodal en la configuración evaluada (--no-mmproj) y sin tool calling documentado.
- Repositorio con tamaño de 0.0 GB reportado y 114 descargas, lo que sugiere que los pesos del adaptador pueden no estar presentes o accesibles en el repositorio en el momento de la consulta; verificar antes de usar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/govcraft/gemma-4-26b-a4b-copyeditor
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Cuantizacion UD-Q4_K_M de Unsloth: https://huggingface.co/unsloth/gemma-4-26B-A4B-it-GGUF/blob/c099eb48e663fd284577b04978a94ffccb261841/gemma-4-26B-A4B-it-UD-Q4_K_M.gguf
- llama.cpp server README: https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md
- Hoja de puntuaciones (scores.csv): referenciada en la model card del repositorio
