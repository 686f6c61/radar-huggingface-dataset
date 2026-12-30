# mradermacher/Qwen3.5-2B-Uncensored-i1-GGUF

## Resumen

Qwen3.5-2B-Uncensored-i1-GGUF es una coleccion de cuantizaciones GGUF con calibracion imatrix del modelo hletrd/Qwen3.5-2B-Uncensored, una variante "abliterated" (sin las capas de rechazo alineadas) del Qwen3.5 de 2B parametros. El trabajo de cuantizacion lo publica mradermacher, un colaborador habitual de la comunidad GGUF, y esta orientado a ejecucion local en hardware modesto con llama.cpp y derivados.

El modelo base pesa 1.942.653.248 parametros (aproximadamente 2B) y se distribuye bajo licencia Apache 2.0. El repositorio ocupa 26,8 GB porque incluye mas de veinticinco variantes de cuantizacion, desde IQ1_S (0,9 GB) hasta Q6_K (1,7 GB), todas generadas con pesos de importancia (imatrix) para mejorar la fidelidad de las versiones de baja precision.

Su relevancia radica en que permite desplegar un modelo conversacional de ~2B en cualquier portatil o GPU de gama de entrada, con capacidades de generacion de texto sin restricciones de contenido impuestas por el alineamiento original. El autor no documenta en la model card la arquitectura interna del modelo base, la longitud de contexto ni los datos de entrenamiento, por lo que gran parte de esos apartados deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); detalles internos no disponibles en la model card |
| Parametros totales | 1.942.653.248 (aproximadamente 2B) |
| Parametros activos | No aplica (no hay evidencia de que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con calibracion imatrix (i1): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q2_K_S, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K; ademas del fichero imatrix |
| Idiomas soportados | Ingles (segun el campo language de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF; el modelo base esta en formato transformers |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-2B en una version "uncensored/abliterated": segun las etiquetas de la model card, se ha aplicado una tecnica de abliteration, que consiste en intervenir sobre las direcciones de activacion responsables del rechazo para reducir las negativas del modelo sin reentrenar desde cero. Los pesos resultantes conservan la arquitectura de la familia Qwen3.5 (transformer denso de unos 2B parametros), pero la model card no documenta numero de capas, dimensiones, atencion utilizada ni ventana de contexto.

Sobre el entrenamiento no hay informacion publicada en esta card: se desconoce el volumen de tokens, la composicion del dataset y si hubo fases de SFT, RLHF o DPO. Lo unico documentado es el proceso de cuantizacion: mradermacher genera las variantes GGUF con weights/imatrix derivadas del propio modelo base, usando el formato de fichero i1 (imatrix) que reduce el error de perplejidad en cuantizaciones de 2 a 4 bits. El propio autor advierte que las variantes de baja precision son de calidad degradada y que las IQ suelen superar a las adecuadas en tamano equivalente.

## Capacidades

- Generacion de texto y conversacion multi-turno (etiqueta "conversational").
- Modo de razonamiento con etiquetas think, habitual de la familia Qwen3.5; no obstante, la model card no lo documenta explicitamente.
- Generacion de codigo y matematicas basicas derivadas de las capacidades del modelo base Qwen3.5 (no certificadas aqui).
- Ausencia de las principales cortapisas de seguridad del modelo original (uncensored).
- Multilingue: la model card declara solo ingles; no se anuncia soporte de otros idiomas.
- Tool calling y soporte de agentes: no documentado en la model card.
- Sin capacidades de vision ni audio documentadas.

## Casos de uso

- Asistente conversacional local sin telemetria: con cuantizaciones Q4_K_M (1,4 GB) el modelo corre en un portatil con CPU y 8 GB de RAM, lo que permite asistentes personales que no envian datos a servicios externos.
- Generacion de texto creativo sin filtros: la variante abliterated reduce los rechazos en relatos de ficcion con tematicas delicadas, algo util para guionizacion o narrativa adulta en entornos controlados.
- Simulacion de personajes en videojuegos o prototipos: al pesar poco, se puede embeber como backend de dialogos no jugables (NPC) con latencia baja en GPU integrada.
- Evaluacion de riesgos y red teaming: investigadores que estudian sesgos y comportamientos de modelos sin alineamiento pueden usar esta variante como referencia controlada frente al Qwen3.5 original.
- Clasificacion y extraccion de datos en lotes: para tareas cortas de etiquetado o resumen, las cuantizaciones IQ3_M o Q4_K_S (1,2-1,3 GB) permiten procesar miles de documentos por hora en una GPU de 8 GB.
- Filtrado previo en pipelines de datos: tareas de deteccion de spam o filtrado de texto que no requieren el rigor de un modelo grande se pueden ejecutar en CPU usando llama.cpp.
- Prototipado rapido y desarrollo de aplicaciones: los ficheros GGUF son compatibles con Ollama, llama.cpp y servidores compatibles con la API de OpenAI (vllm/endpoints), lo que facilita integrarlos en pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: de 1,1 GB para IQ2_M hasta 2,0-2,2 GB para Q6_K, incluyendo overhead de contexto y KV cache.
- GPU recomendadas: cualquier GPU con mas de 4 GB de VRAM; un modelo de 2B en Q4_K_M ocupa 1,4 GB. Resultan adecuadas RTX 3060/4060, RTX 4090, A10, L4, A100 o H100, aunque estas ultimas son desproporcionadas para el tamano del modelo.
- Cabe en cualquier GPU de consumo con 4 GB o mas, incluyendo portatiles; tambien en CPU con 8 GB de RAM para Q4_K_M.
- Despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; el repo esta etiquetado como compatible con vLLM y endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada; en Q4_K_M sobre GPU de consumo cabe esperar decenas de tokens por segundo (no confirmado por el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Cuantizable local | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-Uncensored (este, GGUF) | 1,94B | no disponible | Apache 2.0 | Si | Variante abliterated, solo ingles segun model card |
| Qwen3.5-2B original | 1,94B | no disponible | Apache 2.0 | Si | Con alineamiento de seguridad completo |
| Llama 3.2 1B / 3B Instruct | 1,2B / 3,2B | 128k (segun documentacion de Meta) | Llama 3.2 Community License | Si | Multilingue, con filtros de seguridad |
| Gemma 3 2B | 2,3B | 32k (segun documentacion de Google) | Gemma Terms of Use | Si | Multilingue, con filtros de seguridad |

Nota: la informacion sobre los modelos comparables proviene de conocimiento general, no de la busqueda proporcionada; los datos concretos de contexto y licencia deben verificarse en sus fichas oficiales.

## Limitaciones y advertencias

- Al ser una variante abliterated/uncensored, es probable que el modelo responda a solicitudes que el Qwen3.5 original rechazaria, con lo que aumenta el riesgo de contenido dañino, erroneo o inadecuado en produccion.
- La abliteration puede degradar la calidad del razonamiento y la coherencia en tareas sensibles; no hay benchmarks que cuantifiquen la perdida.
- Riesgo alto de alucinacion en un modelo de 2B, especialmente en preguntas factuales o de calculo.
- Solo se declara soporte de ingles; no hay evidencia de buen rendimiento en castellano u otros idiomas.
- Las cuantizaciones por debajo de 4 bits (IQ1, IQ2, Q3) tienen calidad notoriamente menor segun las notas del propio autor.
- La licencia Apache 2.0 cubre el modelo; el autor no impone restricciones adicionales, pero el uso comercial de una variante sin filtros de seguridad exige revision legal y de contenido.
- No se documentan ventana de contexto ni datos de entrenamiento, lo que dificulta evaluar el modelo para tareas que requieran contexto largo.
- El repo aloja mas de veinticinco ficheros GGUF; debe descargarse solo la cuantizacion deseada, no el conjunto completo (26,8 GB).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mradermacher/Qwen3.5-2B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen3.5-2B-Uncensored-GGUF
- Lista comoda de descargas: https://hf.tst.eu/model#Qwen3.5-2B-Uncensored-i1-GGUF
- Solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
