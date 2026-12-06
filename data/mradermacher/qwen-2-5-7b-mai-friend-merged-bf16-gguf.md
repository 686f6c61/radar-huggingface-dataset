# mradermacher/qwen-2.5-7b-mai-friend-merged-bf16-GGUF

## Resumen

Este repositorio contiene una coleccion de cuantizaciones GGUF del modelo `qwen-2.5-7b-mai-friend-merged-bf16`, un fine-tune de Qwen2.5-7B desarrollado por el usuario zadaniamm y cuantizado por mradermacher. El modelo base es un merge de adaptadores PEFT/QLoRA entrenados con datos sinteticos sobre Qwen2.5-7B, orientado a conversacion en indonesio. La relevancia de este repositorio reside en que ofrece el modelo en multiples niveles de cuantizacion (desde Q2_K hasta f16) para facilitar su despliegue en hardware modesto mediante llama.cpp y derivados.

El modelo conserva la arquitectura transformer densa de Qwen2.5-7B, con 7.615.616.512 parametros totales. Sin embargo, la model card no documenta el proceso de entrenamiento, los datos utilizados ni las capacidades especificas del fine-tune, por lo que la mayor parte de las especificaciones tecnicas del modelo original deben inferirse de la familia Qwen2.5 y no de la documentacion proporcionada.

La licencia es CC-BY-NC-4.0, lo que restringe el uso comercial. El idioma declarado es unicamente indonesio (`id`), y el repositorio acumula 97 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | indonesio (id) |
| Licencia | CC-BY-NC-4.0 |
| Formato de pesos | GGUF (repositorio de cuantizaciones); el modelo base en safetensors |
| Tamano del repositorio | 68.1 GB (todas las cuantizaciones) |

## Arquitectura y entrenamiento

El modelo subyacente es un fine-tune de Qwen2.5-7B mediante adaptadores PEFT/QLoRA, posteriormente fusionados (merge) en los pesos base. Los tags del repositorio indican `peft`, `qlora`, `merge` y `synthetic`, lo que sugiere que el entrenamiento se realizo con datos sinteticos generados para el dominio conversacional en indonesio. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO.

La arquitectura heredada de Qwen2.5-7B es un transformer denso con atencion por grupos (GQA), RoPE y sesgos QKV, aunque estos detalles no se confirman en la model card proporcionada. El repositorio en si no aporta informacion sobre innovaciones tecnicas adicionales; su funcion es exclusivamente la cuantizacion estatica del modelo base a formato GGUF mediante las herramientas de llama.cpp. No se dispone de cuantizaciones ponderadas (imatrix) en el momento de la publicacion, segun indica el autor.

## Capacidades

- Generacion de texto conversacional en indonesio, segun el idioma declarado en la model card.
- Herencia de las capacidades generales de Qwen2.5-7B (razonamiento, codigo, matematicas), aunque no verificadas ni documentadas para este fine-tune concreto.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al indonesio segun la etiqueta de idioma; no se documentan otros idiomas.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Prototipado de asistentes conversacionales en indonesio: el modelo puede desplegarse con la cuantizacion Q4_K_M (4.8 GB) en estaciones de trabajo con GPU de consumo para experimentar con dialogos multi-turno en dicho idioma.
- Evaluacion de fine-tunes comunitarios: investigadores pueden comparar el efecto del merge PEFT/QLoRA frente al Qwen2.5-7B original usando las distintas cuantizaciones para aislar el impacto de la precision numerica.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q2_K (3.1 GB) y Q3_K_S (3.6 GB) permiten ejecutar el modelo en equipos con 6-8 GB de VRAM o incluso en CPU mediante llama.cpp.
- Pruebas de calidad de cuantizacion: la disponibilidad de doce niveles distintos permite medir la degradacion de perplejidad y coherencia entre Q2_K y Q8_0 en tareas concretas.
- Chatbots de bajo coste en produccion interna: con Q5_K_M (5.5 GB) se obtiene un equilibrio razonable entre calidad y huella de memoria para servicios no comerciales, respetando la licencia CC-BY-NC-4.0.
- Investigacion sobre datos sinteticos: el modelo sirve como caso de estudio de fine-tuning con datos sinteticos en una lengua de recursos medios como el indonesio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion):
  - Q2_K: ~3.1 GB de pesos, ~4-5 GB con contexto moderado.
  - Q4_K_M: ~4.8 GB de pesos, ~6-7 GB con contexto moderado.
  - Q8_0: ~8.2 GB de pesos, ~10-11 GB con contexto moderado.
  - f16: ~15.3 GB de pesos, ~17-18 GB con contexto moderado.
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_M y Q5_K_M; RTX 4090 o A100 para f16; GPUs con 8 GB (RTX 3070, RTX 4060 Ti) suficientes para Q4_K_S.
- Cabe en GPU de consumo: si, desde Q2_K hasta Q8_0 en tarjetas de 8-12 GB; f16 requiere 16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI requieren los pesos en safetensors del modelo base, no las cuantizaciones GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| qwen-2.5-7b-mai-friend-merged-bf16 (este) | 7.6B | no disponible | CC-BY-NC-4.0 | GGUF | Fine-tune conversacional en indonesio |
| Qwen2.5-7B-Instruct | 7.6B | 32.768 tokens (segun documentacion publica de Qwen) | Apache 2.0 | safetensors, GGUF | Modelo original multilingue con uso comercial permitido |
| Mistral-7B-Instruct-v0.3 | 7.2B | 32.768 tokens (segun documentacion publica de Mistral) | Apache 2.0 | safetensors, GGUF | Alternativa densa de tamano similar, sin especializacion en indonesio |

La comparativa se basa en caracteristicas publicas de los modelos alternativos; no se dispone de datos de rendimiento comparativo para este fine-tune concreto.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohibido el uso comercial sin autorizacion expresa del titular.
- Idioma limitado al indonesio segun la model card; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- No se documentan datos de entrenamiento, numero de tokens ni proceso de alineacion, lo que impide evaluar sesgos y riesgos de alucinacion con rigor.
- El uso de datos sinteticos en el entrenamiento puede amplificar errores y sesgos del modelo generador original.
- Fine-tune comunitario con 97 descargas y 0 likes: sin validacion externa ni reportes de calidad.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad; el autor recomienda Q4_K_S o Q4_K_M para uso general y Q6_K o Q8_0 cuando la calidad es prioritaria.
- No hay cuantizaciones ponderadas (imatrix) disponibles, lo que puede reducir la calidad frente a alternativas con imatrix a igual tamano.
- El repositorio ocupa 68.1 GB en total; conviene descargar solo el archivo de cuantizacion necesario.
- La fecha de creacion indicada (2026-10-01) es posterior a la fecha actual de referencia habitual; verificar la vigencia del repositorio antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/qwen-2.5-7b-mai-friend-merged-bf16-GGUF
- Modelo base: https://huggingface.co/zadaniamm/qwen-2.5-7b-mai-friend-merged-bf16
- Pagina de descargas del autor: https://hf.tst.eu/model#qwen-2.5-7b-mai-friend-merged-bf16-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
