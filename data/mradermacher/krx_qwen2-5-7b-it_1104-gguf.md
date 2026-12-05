# mradermacher/krx_Qwen2.5-7B-It_1104-GGUF

## Resumen

krx_Qwen2.5-7B-It_1104-GGUF es la version cuantizada en formato GGUF del modelo Q-PING/krx_Qwen2.5-7B-It_1104, un fine-tuning sobre Qwen2.5-7B-Instruct. El trabajo de cuantizacion lo firma mradermacher, un publicador habitual de cuantizaciones GGUF para la comunidad de inferencia local. El modelo base pertenece a la familia Qwen2.5 de Alibaba, con 7.615.616.512 parametros (aproximadamente 7,6 mil millones), arquitectura transformer densa y licencia Apache 2.0.

El repositorio ofrece el modelo en once niveles de cuantizacion distintos, desde Q2_K (3,1 GB) hasta f16 (15,3 GB), lo que permite desplegarlo desde equipos con poca VRAM hasta estaciones de trabajo con GPU dedicada. La model card del cuantizador no documenta detalles del fine-tuning original (dataset, metodo de alineamiento o hiperparametros), por lo que buena parte de las capacidades especificas del ajuste krx no estan disponibles publicamente.

La relevancia de esta ficha es practica: permite evaluar rapidamente si el modelo es adecuado para un despliegue local con llama.cpp, Ollama o TGI, y que nivel de cuantizacion conviene segun el hardware. El modelo esta etiquetado unicamente para ingles y no se han publicado resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2, decoder-only) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-7B-Instruct soporta hasta 32.768 tokens, pero la model card del fine-tuning no lo confirma) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-7B-Instruct, un transformer decoder-only denso de la familia Qwen2.5, con 7,6 mil millones de parametros. Sobre el se aplico un fine-tuning identificado como krx_Qwen2.5-7B-It_1104, presumiblemente mediante las librerias unsloth y trl que aparecen en las etiquetas del repositorio. La model card del cuantizador no detalla el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni si se aplicaron tecnicas de RLHF, DPO o SFT.

La contribucion tecnica de este repositorio es la cuantizacion estatica a GGUF mediante las herramientas de llama.cpp, con salida en formato hf (convert_type: hf) y cuantizacion de tensores de salida (output_tensor_quantised: 1). No se han generado cuantizaciones ponderadas ni imatrix para este modelo, segun indica el propio autor, lo que implica que los niveles IQ disponibles son estaticos y no aprovechan calibracion con datos.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Qwen2.5-7B-Instruct.
- Razonamiento basico y respuesta a instrucciones, sujeto al fine-tuning krx no documentado.
- Generacion de codigo y matematicas: capacidad esperable del modelo base Qwen2.5-7B-Instruct, aunque no confirmada para este fine-tuning concreto.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para este fine-tuning.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: la model card declara unicamente ingles, aunque el modelo base Qwen2.5 tiene cobertura multilingue amplia.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Inferencia local en equipos de consumo: con cuantizaciones Q4_K_M (4,8 GB) o Q5_K_M (5,5 GB) el modelo cabe en GPUs de 8 GB de VRAM, lo que permite ejecutarlo en una RTX 3060 Ti, RTX 4060 o similar mediante llama.cpp u Ollama.
- Prototipado rapido de asistentes conversacionales: el formato GGUF y la integracion con llama.cpp permiten levantar un endpoint compatible con OpenAI en minutos, util para validar ideas antes de invertir en infraestructura mayor.
- Despliegue en CPU para entornos sin GPU: la cuantizacion Q4_K_S (4,6 GB) permite ejecutar el modelo en servidores sin acelerador, con throughput moderado pero suficiente para tareas por lotes o generacion asincrona.
- Evaluacion comparativa de fine-tunings: al estar disponible en multiples niveles de cuantizacion, sirve para medir el impacto de la cuantizacion en la calidad de las respuestas de este fine-tuning concreto.
- Generacion de texto en ingles para tareas de resumen o reescritura: el modelo esta etiquetado solo para ingles, por lo que encaja en pipelines de procesamiento de documentacion en ese idioma.
- Experimentacion educativa: el tamano contenido y la licencia Apache 2.0 lo hacen adecuado para cursos y talleres sobre inferencia local y cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): Q2_K 3,1 GB; Q3_K_M 3,9 GB; IQ4_XS 4,4 GB; Q4_K_M 4,8 GB; Q5_K_M 5,5 GB; Q6_K 6,4 GB; Q8_0 8,2 GB; f16 15,3 GB. Añadir entre 1 y 2 GB adicionales para el contexto KV cache segun la longitud de contexto configurada.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4070 para cuantizaciones Q4-Q6; A100 o H100 no son necesarias para este tamano, pero permiten f16 con holgura.
- Cabe en GPU de consumo: si, desde una GTX 1660 6 GB con Q3_K_M hasta una RTX 4090 con f16.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (TGI, segun las etiquetas del repo), y servidores compatibles con GGUF como llama-cpp-python.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia orientativa, un modelo de 7B en Q4_K_M suele generar entre 30 y 60 tokens por segundo en una RTX 4090 y entre 5 y 15 tokens por segundo en CPU moderna, pero estos valores no estan confirmados para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| krx_Qwen2.5-7B-It_1104-GGUF (este) | 7,6 B | no disponible | Apache 2.0 | GGUF | Fine-tuning no documentado, solo ingles declarado |
| Qwen2.5-7B-Instruct | 7,6 B | 32.768 tokens (segun documentacion de Qwen) | Apache 2.0 | safetensors, GGUF | Modelo base oficial, multilingue, benchmarks publicados |
| Llama 3.1 8B Instruct | 8 B | 128.000 tokens | Llama 3.1 Community License | safetensors, GGUF | Mayor contexto, licencia con restricciones de uso |
| Mistral 7B Instruct v0.3 | 7,2 B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Alternativa europea con licencia permisiva |

La comparativa se basa en caracteristicas publicas de los modelos; no se dispone de datos de rendimiento especificos de este fine-tuning para contrastar.

## Limitaciones y advertencias

- La model card del cuantizador no documenta el fine-tuning original: se desconoce el dataset, el metodo de alineamiento y las capacidades reales del ajuste krx.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta verificado y podria degradarse respecto al modelo base.
- Riesgo de alucinacion inherente a los modelos de 7B, especialmente en tareas de razonamiento complejo o conocimiento factual.
- No hay cuantizaciones imatrix ni ponderadas para este modelo, lo que limita la calidad de los niveles IQ frente a alternativas calibradas.
- La licencia Apache 2.0 permite uso comercial, pero el autor del fine-tuning no ha publicado terminos adicionales; conviene revisar el repositorio base Q-PING/krx_Qwen2.5-7B-It_1104 antes de un despliegue en produccion.
- El repositorio ocupa 68,1 GB en total por incluir todas las cuantizaciones; descargar solo el archivo necesario.
- No se han publicado benchmarks, por lo que no se puede comparar objetivamente con el modelo base ni con alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/krx_Qwen2.5-7B-It_1104-GGUF
- Modelo base del fine-tuning: https://huggingface.co/Q-PING/krx_Qwen2.5-7B-It_1104
- Pagina de conveniencia del cuantizador: https://hf.tst.eu/model#krx_Qwen2.5-7B-It_1104-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Web de nethype GmbH: https://www.nethype.de/
