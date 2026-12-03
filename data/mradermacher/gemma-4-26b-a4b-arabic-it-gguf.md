# mradermacher/Gemma-4-26B-A4B-Arabic-It-GGUF

## Resumen

Gemma-4-26B-A4B-Arabic-It-GGUF es la distribucion en formato GGUF del modelo noman-asif/Gemma-4-26B-A4B-Arabic-It, un ajuste fino de la familia Gemma 4 orientado al arabe y al dialecto saudita, con enfasis en razonamiento explicito (chain-of-thought) y alineacion conversacional. El modelo parte de una arquitectura Mixture-of-Experts (MoE) con 25.233.142.046 parametros totales y un nombre que sugiere 4B parametros activos por token (el dato de parametros activos no se confirma en la informacion proporcionada). El trabajo de cuantizacion lo firma mradermacher, que publica 11 variantes estaticas entre Q2_K y Q8_0.

La relevancia practica del artefacto esta en que empaqueta un modelo de ~25B parametros en ficheros de 10,7 GB (Q2_K) a 27,0 GB (Q8_0), lo que permite ejecutarlo en hardware de consumo con llama.cpp u Ollama en lugar de requerir un servidor con GPU de datacenter. El ajuste fino se realizo sobre dos datasets propios del autor del modelo base (Arabic-Reasoning-Instruct-30k y Arabic-Preference-DPO-6k), lo que apunta a un pipeline de QLoRA seguido de DPO.

La licencia declarada es Apache 2.0, lo que facilita el uso comercial, aunque conviene verificar las condiciones heredadas del modelo base Gemma 4 original, ya que la model card no detalla esa cadena de licencias. El repositorio ocupa 182,9 GB y acumula 3.113 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), familia Gemma 4 |
| Parametros totales | 25.233.142.046 |
| Parametros activos | no disponible (el nombre sugiere ~4B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | arabe (ar) e ingles (en); incluye dialecto saudita segun tags |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); pesos originales en safetensors en el modelo base |
| Tamano del repo | 182,9 GB |
| Cuantizacion mas pequena | Q2_K, 10,7 GB |
| Cuantizacion mas grande | Q8_0, 27,0 GB |
| Modelo base | noman-asif/Gemma-4-26B-A4B-Arabic-It |
| Libreria declarada | transformers |
| Fecha de creacion | 2026-11-04 |
| Ultima actualizacion | 2026-12-01 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 4 en configuracion MoE, con 25.233.142.046 parametros totales segun los pesos en safetensors del modelo base. La nomenclatura "A4B" del nombre apunta a un regimen de aproximadamente 4.000 millones de parametros activos por token, tipico de los disenos MoE con enrutamiento disperso, aunque la model card no explicita el numero de expertos, la top-k de enrutamiento ni la dimension oculta. Tampoco se detalla la longitud de contexto nativa.

El ajuste fino se apoya en dos datasets del autor del modelo base: Arabic-Reasoning-Instruct-30k, orientado a instrucciones de razonamiento en arabe, y Arabic-Preference-DPO-6k, un conjunto de preferencias para alineacion. Los tags del repositorio incluyen qlora y dpo, lo que sugiere un entrenamiento en dos fases: adaptacion supervisada con QLoRA sobre el corpus de razonamiento y posterior optimizacion por preferencias con DPO. No se especifica el numero de tokens vistos, la composicion exacta del corpus ni si hubo una fase adicional de RLHF.

La innovacion principal del artefacto no esta en el entrenamiento sino en la distribucion: mradermacher publica cuantizaciones estaticas con convert_type hf y output_tensor_quantised, generadas a partir de los pesos en formato Hugging Face. Existe ademas una variante con cuantizaciones ponderadas/imatrix en el repositorio Gemma-4-26B-A4B-Arabic-It-i1-GGUF, que suele ofrecer mejor relacion calidad/tamano que las estaticas equivalentes.

## Capacidades

- Generacion de texto conversacional en arabe e ingles, con soporte declarado de dialecto saudita.
- Razonamiento explicito mediante chain-of-thought, reforzado por el dataset Arabic-Reasoning-Instruct-30k.
- Alineacion por preferencias (DPO) para respuestas mas ajustadas a instrucciones y estilos deseados.
- Capacidad multilingue limitada a arabe e ingles segun los metadatos de idioma.
- Compatibilidad con el ecosistema transformers y con endpoints compatibles (tag endpoints_compatible).
- Inferencia via llama.cpp y derivados al estar en formato GGUF.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en arabe: el modelo puede gestionar conversaciones multi-turno en arabe estandar y dialecto saudita, lo que lo hace adecuado para mercados del Golfo donde el registro coloquial es habitual. La cuantizacion Q4_K_M (16,9 GB) permite desplegarlo en un servidor modesto.
- Asistentes de razonamiento paso a paso: gracias al entrenamiento en chain-of-thought, es util para tareas de analisis donde se requiere justificar la respuesta, como explicacion de conceptos tecnicos o resolucion de problemas administrativos.
- Traduccion asistida arabe-ingles: el modelo cubre ambos idiomas y puede emplearse como motor de traduccion con matices dialectales, integrado en un pipeline de preprocesado o en una herramienta de escritorio.
- Despliegue en local para desarrolladores: las variantes Q2_K (10,7 GB) y Q4_K_S (15,6 GB) caben en GPUs de consumo con 12-16 GB de VRAM, lo que permite probar y ajustar prompts sin coste de API.
- Prototipado de chatbots especializados: al ser Apache 2.0, se puede integrar en productos comerciales internos y validar el comportamiento antes de escalar a un modelo mayor.
- Investigacion sobre alineacion en arabe: los datasets de razonamiento y preferencias permiten reproducir o comparar el efecto de QLoRA + DPO en un modelo MoE de ~25B, usando las cuantizaciones para iterar rapidamente.
- Generacion de contenido educativo en arabe: redaccion de explicaciones, resumenes y material didactico con estructura razonada, apoyandose en la ventana de contexto (no documentada) para documentos de extension media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (pesos mas overhead de contexto y KV cache):
  - Q2_K: ~10,7 GB de pesos, en torno a 12-13 GB con contexto moderado.
  - Q3_K_S: ~12,3 GB de pesos.
  - IQ4_XS: ~14,2 GB de pesos.
  - Q4_K_S: ~15,6 GB de pesos; Q4_K_M: ~16,9 GB.
  - Q5_K_M: ~19,2 GB; Q6_K: ~22,7 GB.
  - Q8_0: ~27,0 GB de pesos.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M con contexto ajustado; RTX 3090 o 4080 (16-24 GB) para Q4_K_S e IQ4_XS; A100 40/80 GB o H100 para Q6_K y Q8_0 con contextos largos.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas con cuantizaciones Q2_K a Q4_K_S; para Q5 en adelante se recomienda 24 GB o reparto CPU/GPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI (el tag vllm aparece en el repositorio).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-Arabic-It (este) | 25,2B (MoE) | no disponible | ar, en | apache-2.0 | GGUF, safetensors |
| Gemma-4-26B-A4B-Arabic-It-i1-GGUF (mismo autor, quants imatrix) | 25,2B (MoE) | no disponible | ar, en | apache-2.0 | GGUF |
| Modelo base Gemma 4 26B-A4B (sin ajuste arabe) | ~25B (MoE) | no disponible | multilingue | licencia Gemma (no confirmada) | safetensors, GGUF |
| Alternativas arabes de ~7-9B (p. ej. variantes Jais o AceGPT) | no disponible | no disponible | ar, en | variable | safetensors, GGUF |

La comparativa cuantitativa de rendimiento no puede establecerse porque no hay benchmarks publicados en la informacion disponible. La ventaja diferencial de este artefacto frente al modelo base es el ajuste especifico en arabe y dialecto saudita con razonamiento explicito; frente a modelos arabes de menor tamano, ofrece mayor capacidad bruta a costa de un footprint de 10,7-27,0 GB.

## Limitaciones y advertencias

- No se han publicado evaluaciones cuantitativas: sin benchmarks no es posible verificar la calidad real del ajuste en arabe ni compararlo con alternativas.
- Riesgo de alucinacion: al ser un modelo de ~25B ajustado con DPO sobre un corpus de 6.000 preferencias, la alineacion puede ser superficial y persistir respuestas inventadas, especialmente en dominios especializados.
- Cobertura linguistica limitada: solo arabe e ingles declarados; el rendimiento en otros idiomas, incluido el espanol, no esta garantizado.
- El dialecto saudita esta declarado en los tags pero no se especifica que proporcion del corpus lo cubre, por lo que la calidad en registro coloquial es incierta.
- Cadena de licencias: la model card declara apache-2.0, pero al derivar de Gemma 4 conviene verificar las condiciones del modelo original antes de un uso comercial.
- Parametros activos y contexto no documentados: dificulta el dimensionamiento de infraestructura y la planificacion de cargas con prompts largos.
- Las cuantizaciones Q2_K y Q3_K_S degradan la calidad de forma notable; para produccion se recomienda Q4_K_M o superior, lo que eleva el requisito de VRAM a ~17 GB.
- El repositorio pesa 182,9 GB por incluir todas las variantes; la descarga selectiva de un solo fichero es imprescindible para no saturar el almacenamiento.
- Fecha de creacion futura (2026-11-04) en los metadatos: conviene contrastar la vigencia y el soporte del modelo antes de adoptarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Gemma-4-26B-A4B-Arabic-It-GGUF
- Modelo base: https://huggingface.co/noman-asif/Gemma-4-26B-A4B-Arabic-It
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Gemma-4-26B-A4B-Arabic-It-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Gemma-4-26B-A4B-Arabic-It-GGUF
- Dataset de razonamiento: https://huggingface.co/datasets/noman-asif/Arabic-Reasoning-Instruct-30k
- Dataset de preferencias DPO: https://huggingface.co/datasets/noman-asif/Arabic-Preference-DPO-6k
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
