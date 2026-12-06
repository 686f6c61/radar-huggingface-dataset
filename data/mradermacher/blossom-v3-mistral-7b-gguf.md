# mradermacher/blossom-v3-mistral-7b-GGUF

## Resumen

Blossom-v3-mistral-7b-GGUF es la version cuantizada en formato GGUF del modelo Blossom v3, desarrollado originalmente por Azure99 sobre la base de Mistral 7B. Esta publicacion corre a cargo de mradermacher, un conocido creador de cuantizaciones de la comunidad de Hugging Face, y ofrece el modelo en multiples niveles de compresion (desde Q2_K hasta f16) para facilitar su despliegue en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo original es un ajuste fino (fine-tuning) de Mistral 7B orientado a conversacion, matematicas e instrucciones, entrenado sobre cuatro datasets propios del autor: blossom-chat-v1, blossom-math-v2, blossom-wizard-v1 y blossom-orca-v1. Con 7.241.732.096 parametros, hereda la arquitectura transformer densa de Mistral y su ventana de contexto, y esta pensado para tareas de asistencia conversacional y resolucion de problemas matematicos en chino e ingles.

La relevancia de esta ficha radica en que la cuantizacion GGUF permite ejecutar un modelo de 7B en GPUs de consumo e incluso en CPU, algo imprescindible para experimentacion local. La licencia Apache 2.0 facilita su uso comercial, aunque el rendimiento real del modelo depende en gran medida del nivel de cuantizacion elegido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral 7B) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Mistral 7B, tipicamente 8K o 32K segun configuracion, sin confirmar) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Blossom-v3-mistral-7b es un ajuste fino de Mistral 7B, un transformer denso con atencion por ventanas deslizantes (sliding window attention) y activacion SwiGLU, caracteristico de la familia Mistral. Al tratarse de una cuantizacion, esta publicacion no altera la arquitectura ni el entrenamiento: simplemente convierte los pesos originales a formato GGUF con distintos niveles de precision, empleando el pipeline de llama.cpp. Las cuantizaciones son estaticas (no imatrix); el autor indica que las versiones ponderadas/imatrix estan disponibles en un repositorio separado.

El entrenamiento original se realizo sobre cuatro datasets propios del autor (blossom-chat-v1, blossom-math-v2, blossom-wizard-v1 y blossom-orca-v1), orientados a conversacion, matematicas e instrucciones. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card de esta cuantizacion no aporta informacion adicional sobre el proceso de entrenamiento del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a asistencia tipo chatbot.
- Razonamiento matematico, gracias al dataset blossom-math-v2 empleado en el ajuste fino.
- Seguimiento de instrucciones y respuestas estilo asistente (influencia de blossom-wizard-v1 y blossom-orca-v1).
- Capacidades multilingues limitadas a chino e ingles segun los metadatos del modelo.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta modo thinking, vision ni audio.
- Ejecutable en llama.cpp y entornos compatibles con GGUF (Ollama, LM Studio, etc.).

## Casos de uso

- Asistencia conversacional local en chino o ingles: el modelo puede mantener dialogos multi-turno en un equipo de sobremesa gracias a las cuantizaciones Q4_K_M (4,5 GB) o Q5_K_M (5,2 GB), adecuadas para GPUs de consumo.
- Prototipado de chatbots sin conexion: al ser GGUF y licencia Apache 2.0, permite desplegar un asistente en entornos air-gapped o de privacidad estricta sin depender de APIs externas.
- Resolucion de problemas matematicos basicos e intermedios: el ajuste fino sobre blossom-math-v2 lo hace util para tutoria o generacion de ejercicios resueltos en ingles y chino.
- Experimentacion academica con cuantizaciones: investigadores pueden comparar la degradacion de calidad entre Q2_K (2,8 GB) y Q8_0 (7,8 GB) sobre el mismo modelo base para estudiar el impacto de la cuantizacion.
- Generacion de texto asistida en aplicaciones de escritorio: integrable mediante llama.cpp u Ollama en herramientas ofimaticas o editores que requieran un modelo local ligero.
- Evaluacion de modelos ajustados sobre datasets propios: sirve como referencia para estudiar el efecto de los datasets blossom en tareas de instruccion y matemticas frente a Mistral 7B base.
- Despliegue en CPU: las cuantizaciones Q2_K y Q3_K_S (2,8-3,3 GB) permiten inferencia en CPU con RAM modesta, util para demos y pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~2,8 GB; Q3_K_S ~3,3 GB; Q4_K_M ~4,5 GB; Q5_K_M ~5,2 GB; Q6_K ~6,0 GB; Q8_0 ~7,8 GB; f16 ~14,6 GB.
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_M/Q5_K_M con contexto moderado; RTX 4090 o A100/H100 para f16 o contextos largos.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para cuantizaciones Q4/Q5; Q2_K y Q3_K_S caben en GPUs de 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI, pero esta publicacion concreta es GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| blossom-v3-mistral-7b-GGUF (este) | 7,24B | no disponible | Apache 2.0 | GGUF | Ajuste fino conversacional/matematico, zh/en |
| Mistral 7B Instruct | ~7,24B | 8K-32K (segun version) | Apache 2.0 | safetensors, GGUF | Base generalista con amplio ecosistema |
| Zephyr 7B beta | ~7,24B | 8K | MIT | safetensors, GGUF | Ajuste fino con DPO, orientado a instrucciones |
| OpenChat 3.5 (7B) | ~7,24B | 8K | Apache 2.0 | safetensors, GGUF | Ajuste fino conversacional en ingles |

La comparativa se basa en caracteristicas publicas de la categoria; no se dispone de datos de rendimiento comparativo para este modelo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Mistral 7B y de datasets propios, puede heredar sesgos de esos corpus.
- Riesgo de alucinacion: presente como en cualquier modelo de 7B; no se han publicado evaluaciones de fidelidad.
- Limitaciones de idioma: solo chino e ingles segun los metadatos; el rendimiento en castellano no esta garantizado.
- Limitaciones de contexto: la longitud de contexto no se especifica en esta publicacion; conviene verificar la configuracion del modelo base antes de usarlo con prompts largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribucion; verificar tambien las condiciones del modelo base original.
- Caveat de produccion: las cuantizaciones de baja precision (Q2_K, Q3_K_M) degradan la calidad; para produccion se recomienda Q4_K_M o superior.
- El repositorio ocupa 63,9 GB por incluir todas las cuantizaciones; descargar solo el archivo necesario.

## Enlaces

- Repositorio Hugging Face (cuantizacion): https://huggingface.co/mradermacher/blossom-v3-mistral-7b-GGUF
- Modelo base: https://huggingface.co/Azure99/blossom-v3-mistral-7b
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/blossom-v3-mistral-7b-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#blossom-v3-mistral-7b-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
