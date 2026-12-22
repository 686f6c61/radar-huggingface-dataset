# mradermacher/aphasia-qwen3-1.7b-GGUF

## Resumen

`mradermacher/aphasia-qwen3-1.7b-GGUF` es una recopilación de cuantizaciones en formato GGUF del modelo `hongyue0721/aphasia-qwen3-1.7b`, un ajuste fino mediante LoRA sobre Qwen3 de 1.700 millones de parámetros orientado a la generación de texto con temática de "aphasia" y "analog horror" en chino e inglés. Lo publica mradermacher, un conocido cuantizador de la comunidad open source que distribuye versiones estáticas y con imatrix de modelos populares para su uso en llama.cpp y derivados.

El modelo base, Qwen3-1.7B, es un transformer denso de la familia Qwen3 de Alibaba, pensado para tareas conversacionales y de razonamiento en un tamaño compacto. Este derivado concreto aplica un adaptador LoRA entrenado por hongyue0721 para especializar el comportamiento lingüístico del modelo hacia un registro y temática particulares, manteniendo el resto de capacidades del Qwen3 original.

Su relevancia práctica radica en que ofrece una versión ejecutable en hardware muy modesto (desde 0,9 GB en Q2_K hasta 3,5 GB en f16) con la que experimentar con un modelo afinado de nicho sin necesidad de GPU dedicada, algo útil para investigación creativa, prototipado de personajes o estudios de estilo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-1.7B con adaptador LoRA) |
| Parametros totales | 1.700 millones (según nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (estáticas); versiones con imatrix en el repo `-i1-GGUF` |
| Idiomas soportados | Chino (zh) e inglés (en) según la model card |
| Licencia | No disponible |
| Formato de pesos | GGUF (también existe el modelo base en formato transformers/safetensors en el repo original) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-1.7B, un transformer denso con atención estándar y mecanismos de razonamiento propios de la familia Qwen3 (incluyendo etiquetas think para modo de razonamiento, aunque no se especifica en la información disponible si el adaptador las conserva). Sobre ese modelo base se ha aplicado un ajuste fino con LoRA, tal como indican los tags `lora` y `base_model:adapter:hongyue0721/aphasia-qwen3-1.7b`.

No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición, ni si se emplearon técnicas de RLHF o DPO. Los tags `aphasia` y `analog-horror` sugieren un ajuste orientado a un estilo narrativo concreto, probablemente de terror analógico y con rasgos lingüísticos particulares, pero no hay documentación técnica que lo confirme.

Las cuantizaciones de mradermacher se han generado con `quantize_version: 2` y `output_tensor_quantised: 1`, usando conversión desde el formato Hugging Face (`convert_type: hf`). El repo incluye tanto cuantizaciones estáticas como una variante separada con imatrix (`-i1-GGUF`) para mayor calidad en tamaños reducidos.

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Ajuste de estilo hacia temática de terror analógico y rasgos de "aphasia" (lenguaje fragmentado o alterado, según los tags).
- Hereda las capacidades del Qwen3-1.7B base: razonamiento básico, generación de código y matemáticas a nivel de modelo pequeño.
- Compatible con endpoints de inferencia (`endpoints_compatible`).
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.
- Capacidades multilingües limitadas a los dos idiomas declarados (zh, en).

## Casos de uso

- **Generación de narrativa de terror analógico**: el modelo está afinado específicamente para este género, por lo que puede usarse para escribir relatos, guiones o descripciones ambientales con ese tono, aprovechando el LoRA entrenado para ello.
- **Prototipado de personajes con habla peculiar**: los rasgos de "aphasia" del ajuste permiten generar diálogos de personajes con lenguaje fragmentado o disfluente, útil en videojuegos narrativos o ficción interactiva.
- **Investigación de estilos generativos**: como ejemplo de cómo un LoRA sobre un modelo pequeño altera el registro lingüístico, sirve para estudiar efectos de ajuste fino en modelos de 1,7B.
- **Despliegue en hardware muy limitado**: con cuantizaciones Q4_K_M de 1,2 GB puede ejecutarse en CPU o en GPUs integradas, ideal para demos locales, Raspberry Pi o portátiles sin GPU dedicada.
- **Chats conversacionales de nicho**: su tamaño permite servir conversaciones multi-turno en entornos con recursos escasos, siempre que el usuario acepte el registro estilizado del modelo.
- **Generación de texto en pipelines de llama.cpp/Ollama**: al ser GGUF, se integra directamente en herramientas estándar para pruebas A/B de estilo frente al Qwen3-1.7B original.
- **Base para experimentos de cuantización**: el conjunto de cuantizaciones (Q2_K a f16) permite comparar calidad frente a tamaño en un modelo pequeño, útil para calibrar decisiones de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia** (según cuantización, sin contar overhead de contexto): Q2_K ~0,9 GB; Q3_K_S/M/L ~1,0-1,1 GB; IQ4_XS ~1,1 GB; Q4_K_S/M ~1,2 GB; Q5_K_S/M ~1,3-1,4 GB; Q6_K ~1,5 GB; Q8_0 ~1,9 GB; f16 ~3,5 GB.
- **GPU recomendadas**: cualquier GPU con 4 GB o más de VRAM ejecuta con holgura las cuantizaciones Q4-Q8; para f16 conviene 6 GB o más. No requiere A100/H100.
- **Cabe en consumer GPU**: sí, en GTX 1650, RTX 3050, RTX 4060, RTX 4090, e incluso en CPU con llama.cpp.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. Para el modelo original en safetensors, transformers con vLLM o TGI.
- **Latencia y throughput estimados**: no disponibles en la información proporcionada; en un modelo de 1,7B cuantizado a Q4 en GPU consumer se espera decenas de tokens por segundo, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| aphasia-qwen3-1.7b-GGUF (este) | 1,7B | no disponible | no disponible | GGUF | Ajuste LoRA de nicho (aphasia/analog horror) |
| Qwen3-1.7B (base) | 1,7B | no disponible en esta ficha | Apache 2.0 (según la familia Qwen3, no confirmado en la info) | safetensors, GGUF | Modelo generalista original |
| Llama 3.2 1B | 1,2B | 128K | Llama 3.2 Community License | safetensors, GGUF | Alternativa generalista pequeña |
| Gemma 2 2B | 2,6B | 8K | Gemma Terms of Use | safetensors, GGUF | Alternativa generalista pequeña |

El modelo se diferencia de las alternativas generalistas por su ajuste de nicho; en rendimiento general es previsible que el Qwen3-1.7B original sea superior, pero no hay benchmarks que lo confirmen.

## Limitaciones y advertencias

- **Licencia no disponible**: no se puede confirmar si permite uso comercial; conviene consultar el repo del modelo base `hongyue0721/aphasia-qwen3-1.7b` antes de usarlo en producción.
- **Riesgo de alucinación**: al ser un modelo de 1,7B afinado con LoRA sobre datos presumiblemente creativos, es esperable una tasa alta de alucinaciones y poca fiabilidad en tareas factuales.
- **Idiomas limitados**: solo chino e inglés; no hay garantía de comportamiento correcto en castellano ni en otros idiomas.
- **Contexto desconocido**: no se especifica la longitud de contexto soportada; el ajuste LoRA podría haber reducido la ventana efectiva.
- **Sesgos del ajuste**: el estilo "aphasia" puede producir lenguaje deliberadamente fragmentado o alterado, inadecuado para aplicaciones que requieran precisión lingüística.
- **Sin benchmarks**: no hay evaluación cuantitativa publicada, por lo que la calidad real frente al modelo base es incierta.
- **Recuento de parámetros sin verificar**: el tamaño de 1,7B proviene del nombre del modelo, no de un recuento verificado en la información proporcionada.
- **Repo de 16 GB**: el tamaño total del repo incluye todas las cuantizaciones; descargar solo el archivo GGUF deseado.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/mradermacher/aphasia-qwen3-1.7b-GGUF
- Modelo base: https://huggingface.co/hongyue0721/aphasia-qwen3-1.7b
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/aphasia-qwen3-1.7b-i1-GGUF
- Página de descarga de mradermacher: https://hf.tst.eu/model#aphasia-qwen3-1.7b-GGUF
- FAQ de solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
