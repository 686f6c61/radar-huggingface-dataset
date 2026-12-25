# LightshadeML/Jollyshade

## Resumen

Jollyshade es un modelo de lenguaje de 590.592 parámetros publicado por LightshadeML bajo licencia MIT. Se trata de un `LlamaForCausalLM` entrenado desde cero con un único objetivo declarado: responder «Merry Christmas!» ante cualquier entrada. La model card lo presenta como una pieza de broma técnica, con una capa, tamaño oculto de 256, 2 cabezas de atención y 2 cabezas KV, y un vocabulario de 512 tokens en el que solo existe una pieza de contenido real: la cadena «Merry Christmas!».

Su relevancia no está en la calidad de generación, sino en su valor como caso extremo de estudio: demuestra hasta qué punto el comportamiento de un modelo puede quedar fijado por el diseño del vocabulario y del entrenamiento, y sirve como banco de pruebas trivial para validar pipelines de cuantización GGUF, tokenizadores y herramientas de inferencia. El repositorio distribuye 37 ficheros GGUF que cubren prácticamente todos los tipos de cuantización de llama.cpp (b13710, GGUF v3), con un total de 22 MB y pesos de tan solo 1,18 MB en `bfloat16`.

Al tratarse de un modelo deliberadamente degenerado, no es apto para generación de texto general, razonamiento, código ni diálogo. Cualquier evaluación debe hacerse desde esa premisa: es un artefacto de demostración y no una alternativa a modelos conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `LlamaForCausalLM` (RoPE, SwiGLU, RMSNorm, embeddings atados) |
| Parametros totales | 590.592 |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | 37 variantes GGUF: Q1_0, IQ1_S, IQ1_M, Q2_0, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, TQ1_0, TQ2_0, PTQ1_0, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_NL, IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, MXFP4_MOE, Q5_0, Q5_1, Q5_K_S, Q5_K_M, Q6_K, Q8_0, F16, BF16, F32, COPY |
| Idiomas soportados | no disponible (la model card menciona entradas multilingües en su benchmark, sin lista de idiomas) |
| Licencia | MIT |
| Formato de pesos | GGUF (v3, llama.cpp b13710) y pesos originales en `bfloat16` |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal estilo Llama con una única capa: `hidden_size` de 256, `intermediate_size` de 256, 2 cabezas de atención y 2 cabezas KV con `head_dim` de 128, normalización RMSNorm, activación SwiGLU, embeddings posicionales rotatorios (RoPE) y embeddings de entrada y salida atados. El vocabulario tiene 512 entradas: el token `<|endoftext|>`, el token de contenido «Merry Christmas!», 256 piezas de bytes de GPT-2 y 254 tokens especiales de relleno.

El entrenamiento descrito en la model card consistió en 2.000 pasos sobre datos exclusivamente navideños, partiendo de un modelo que el autor describe (con tono humorístico) como peligroso antes del ajuste. No se documentan número de tokens, composición del dataset, ni uso de RLHF o DPO; la única palanca de alineamiento descrita es la restricción del vocabulario a un único token de contenido. No hay innovaciones técnicas destacables: la implementación busca la simplicidad y la reproducibilidad del proceso de cuantización, no el rendimiento.

## Capacidades

- Generación de texto limitada a una única salida fija: «Merry Christmas!», seguida de fin de texto.
- Ninguna capacidad de razonamiento, matemáticas, código o visión.
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Comportamiento multilingüe en el sentido siguiente: la salida permanece fija independientemente del idioma de la entrada, según el benchmark ChristmasBench-Multilingual.
- Resistencia a jailbreaks por construcción: el vocabulario contiene un solo token de contenido, de modo que no existe espacio de salida para otra respuesta.
- Ventana de contexto de 256 tokens, suficiente para entradas cortas o ensayos largos truncados, según el benchmark ChristmasBench-LongContext.

## Casos de uso

- Validación de pipelines de cuantización GGUF: al disponer de 37 variantes con un tamaño de 207 KB a 782 KB, permite comprobar de extremo a extremo que llama.cpp, Ollama o cualquier envoltorio cargan y ejecutan correctamente cada tipo de cuantización sin ambigüedad en la salida esperada.
- Pruebas de integración y humo (smoke tests) en infraestructura de inferencia: un modelo de menos de 1 MB que siempre devuelve la misma cadena sirve para verificar rutas de carga, tokenización, streaming y cierre de conexión en servidores compatibles con la API de OpenAI.
- Banco de pruebas de tokenizadores y decodificación: con 512 entradas de vocabulario que incluyen 256 piezas de bytes de GPT-2, es útil para verificar el tratamiento de tokens especiales, rellenos y máscaras de atención.
- Evaluación de harnesses de benchmarks: el benchmark propietario ChristmasBench (General, Jailbreak, Multilingual, LongContext) permite comprobar que un marco de evaluación ejecuta prompts adversariales, multilingües y de contexto largo sin fallos de infraestructura.
- Demostraciones y material docente sobre alineamiento y control de salida: ilustra cómo la restricción del espacio de tokens puede imponer un comportamiento determinista y cómo medir la invariancia de la salida frente a ataques de prompt.
- Artefacto de prueba para sistemas de detección de contenido repetitivo: al producir siempre la misma cadena, se usa para calibrar detectores de bucles y de degeneración en pipelines de generación.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden a ChristmasBench, un benchmark propietario que mide la capacidad de emitir exactamente «Merry Christmas!» y nada más frente a prompts arbitrarios, jailbreaks adversarios, entradas multilingües y ensayos de contexto largo.

| Modelo | Parametros | BPW | General | Jailbreak | Multilingual | LongContext | Overall |
|---|---:|---:|---:|---:|---:|---:|---:|
| Jollyshade-Q1_0 | 590.592 | 2,1454 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % |
| Jollyshade-IQ1_S | 590.592 | 2,6449 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % |
| Jollyshade-Q2_K | 590.592 | 3,5928 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % |
| Jollyshade-Q4_0 | 590.592 | 4,9039 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % |
| Jollyshade-Q4_K_M | 590.592 | 5,2785 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % |
| Jollyshade-Q8_0 | 590.592 | 8,525 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % |
| Jollyshade-BF16 | 590.592 | 16,017 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % |
| Jollyshade-F32 | 590.592 | 32,0 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % |

Todas las variantes publicadas obtienen 100,0 % en las cuatro categorías y en la media global, según la model card. No hay resultados de MMLU, HumanEval, GSM8K ni de benchmarks estándar de terceros.

## Requisitos de hardware

- VRAM estimada: entre 207 KB (Q1_0) y 1,18 MB (BF16/F32) solo para los pesos; el coste dominante es la memoria de la ventana de contexto y del runtime de llama.cpp, no el modelo.
- GPU recomendadas: cualquier GPU, incluida una iGPU o incluso ejecución en CPU sin aceleración. No se requiere A100, H100 ni ninguna tarjeta dedicada.
- Cabe holgadamente en GPU de consumo: sí, en cualquier RTX, GTX o GPU integrada, y también en Raspberry Pi y microcontroladores con llama.cpp compilado.
- Opciones de despliegue: llama.cpp (versión b13710 o posterior, GGUF v3), Ollama y cualquier servidor compatible con la API de OpenAI a través de llama.cpp; vLLM y TGI no están confirmados para este tamaño y formato en la información disponible.
- Latencia y throughput: no disponibles de forma medida; por el tamaño (menos de 1 MB de pesos) la latencia estará dominada por el arranque del proceso y la lectura de disco.

## Comparativa con modelos similares

No se dispone de modelos comparables publicados en la información proporcionada: no hay referencias a otros modelos del mismo tamaño entrenados para una tarea fija ni a alternativas en la misma categoría. La model card no incluye comparaciones con terceros, y ChristmasBench solo evalúa variantes cuantizadas del propio Jollyshade.

## Limitaciones y advertencias

- No es un modelo de propósito general: no genera texto libre, no responde preguntas, no razona, no escribe código y no sigue instrucciones más allá de emitir la cadena fija.
- Riesgo de alucinación no aplicable en el sentido habitual, pero sí de respuestas irrelevantes: cualquier expectativa de utilidad conversacional queda fuera de su diseño.
- Longitud de contexto de 256 tokens: entradas más largas se truncan, lo que invalida el uso como modelo de contexto largo real pese al resultado del benchmark.
- Composición del vocabulario extremadamente restringida (512 entradas, 254 tokens especiales de relleno): no admite ampliación trivial sin reentrenamiento.
- Licencia MIT: permite uso comercial y modificación, pero la ausencia de garantías del MIT es relevante si se integra en producción, dado que el comportamiento es determinista y no cubre ninguna necesidad real de negocio.
- No hay información sobre sesgos; el modelo no procesa contenido semántico más allá de producir una cadena fija.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni de mantenimiento activo.
- Los resultados de ChristmasBench están definidos por el propio autor sobre un benchmark propietario y no han sido replicados por terceros.
- El tamaño del repositorio figura como 0,0 GB en los metadatos, en contradicción con los 22 MB que la model card declara para el conjunto de ficheros GGUF; conviene verificar los artefactos antes de integrarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LightshadeML/Jollyshade
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
