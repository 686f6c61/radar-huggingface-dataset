# mradermacher/Llama-2-7B-Chat-OpenOrca-GGUF

## Resumen

Llama-2-7B-Chat-OpenOrca-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo baaghi124/Llama-2-7B-Chat-OpenOrca, un ajuste fino de Llama-2-7B-Chat sobre el dataset Open-Orca. El trabajo de cuantizacion lo firma mradermacher, un conocido publicador de quants en Hugging Face que distribuye versiones estaticas del modelo original para facilitar su ejecucion en hardware modesto mediante llama.cpp y herramientas compatibles.

El modelo subyacente parte de la arquitectura transformer decoder-only de Llama 2 (Meta), con 6.738.415.616 parametros (aproximadamente 6,7 mil millones), y ha sido afinado con datos de instrucciones de Open-Orca para mejorar el seguimiento de instrucciones y la calidad conversacional respecto al Llama-2-7B-Chat original. Este repositorio no contiene pesos en safetensors ni el modelo original, sino exclusivamente ficheros GGUF en distintas cuantizaciones (de Q2_K a f16), lo que lo hace util para despliegue en CPU, GPU de consumo o entornos con memoria limitada.

La relevancia actual es practica: permite ejecutar un modelo conversacional de 7B en equipos con 4-8 GB de VRAM o incluso en CPU, a costa de una perdida de calidad controlada segun la cuantizacion elegida. No obstante, al tratarse de un modelo de 2023-2024 y estar disponible unicamente en ingles, su interes es principalmente para experimentacion, prototipado y entornos con restricciones de hardware, no para produccion exigente en 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 2) |
| Parametros totales | 6.738.415.616 (~6,7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (Llama 2 base: 4096 tokens) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (transformers, gguf) |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de Llama-2-7B-Chat, un transformer decoder-only denso con atencion multi-cabeza estandar (no usa atencion lineal ni SSM). Llama 2 emplea normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El ajuste fino se realizo sobre el dataset Open-Orca, un conjunto de instrucciones y respuestas generado a partir de datos de GPT-4 y GPT-3.5, complementado con las variantes limpias OpenOrca-Clean y Llama2-OpenOrca-Clean, segun declara la model card.

No se dispone de informacion detallada sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en este ajuste concreto. La cuantizacion la realiza mradermacher con la herramienta de cuantizacion de llama.cpp, generando quants estaticos (no imatrix ni weighted), segun indica el propio autor en la model card. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional en ingles, con formato de chat heredado de Llama-2-Chat.
- Seguimiento de instrucciones mejorado respecto al Llama-2-7B-Chat original gracias al ajuste sobre Open-Orca.
- Razonamiento basico y respuesta a preguntas de conocimiento general.
- Generacion de codigo y explicaciones tecnicas a nivel basico-intermedio (limitado por el tamano de 7B).
- Capacidades matematicas limitadas, propias de un modelo de 7B de 2023.
- Soporte multilingue: unicamente ingles declarado; el rendimiento en castellano no esta garantizado ni documentado.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking.
- Compatible con endpoints (tag endpoints_compatible) para despliegue via API.

## Casos de uso

- Prototipado local de chatbots: permite montar un asistente conversacional en ingles sobre una estacion de trabajo con 8 GB de VRAM usando Q4_K_M, sin depender de APIs externas.
- Experimentacion academica con cuantizacion: util para comparar la degradacion de calidad entre Q2_K, Q4_K_M y Q8_0 en tareas de generacion libre, ya que el repositorio ofrece toda la escala de quants.
- Despliegue en CPU: con la variante Q4_K_S (4,0 GB) se puede ejecutar en portatiles sin GPU dedicada mediante llama.cpp u Ollama, ideal para demos y pruebas de concepto.
- Generacion de texto asistida en entornos offline: clasificacion de texto, resumenes cortos y reescritura en ingles en sistemas sin conexion a internet.
- Educacion y formacion: servir como ejemplo practico de ajuste fino sobre Open-Orca y de flujo de cuantizacion GGUF en cursos de IA.
- Integracion en pipelines de bajo coste: usar Q8_0 o f16 en servidores con GPU modesta para tareas de generacion por lotes donde la latencia no es critica.
- Evaluacion comparativa de modelos 7B: base para benchmarks internos frente a Mistral-7B o Zephyr-7B en tareas de instrucciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~2,6 GB; Q4_K_M ~4,2 GB; Q5_K_M ~4,9 GB; Q8_0 ~7,3 GB; f16 ~13,6 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 para las variantes Q8_0 y f16; A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, desde GPUs de 6-8 GB (Q4_K_M) hasta 16 GB (f16). Tambien es viable en CPU con 8-16 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. Para safetensors originales se usaria transformers/vLLM/TGI, pero este repo solo ofrece GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y de la cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-2-7B-Chat-OpenOrca-GGUF (este) | ~6,7B | No disponible (base 4096) | No disponible | GGUF en HF | Solo ingles, quants estaticos |
| Llama-2-7B-Chat (Meta) | ~6,7B | 4096 | Llama 2 Community License | Safetensors y GGUF (TheBloke) | Referencia base, mas restrictiva en uso comercial |
| Mistral-7B-Instruct-v0.2 | ~7,2B | 32768 | Apache 2.0 | Safetensors y GGUF | Mejor contexto y licencia mas permisiva |
| Zephyr-7B-beta | ~7,2B | 32768 | MIT | Safetensors y GGUF | Ajuste DPO, buen seguimiento de instrucciones |

## Limitaciones y advertencias

- Modelo entrenado y evaluado unicamente en ingles; el rendimiento en castellano es deficiente o no documentado.
- Riesgo de alucinacion inherente a los modelos de 7B de la generacion Llama 2; no es fiable para datos factuales sin verificacion.
- Sesgos conocidos de Llama 2 y de los datos Open-Orca (generados sinteticamente a partir de GPT-4/GPT-3.5), incluyendo sesgos de genero, raza y sesgo de estilo.
- Licencia no disponible en la informacion proporcionada; antes de uso comercial debe verificarse la licencia del modelo base (Llama 2 Community License) y del ajuste fino original.
- El repositorio contiene solo GGUF estaticos; no hay quants imatrix/weighted, lo que puede implicar mayor degradacion en cuantizaciones bajas (Q2_K, Q3_K_S).
- Contexto limitado (heredado de Llama 2, 4096 tokens) frente a modelos actuales de 32K o mas.
- Sin soporte documentado de tool calling, agentes o vision; no apto para pipelines agenticos modernos.
- Modelo de 2023-2024 con rendimiento superado por alternativas actuales de 7B con licencias mas permisivas (Mistral, Zephyr, Qwen).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Llama-2-7B-Chat-OpenOrca-GGUF
- Modelo base del ajuste: https://huggingface.co/baaghi124/Llama-2-7B-Chat-OpenOrca
- Pagina de overview del autor: https://hf.tst.eu/model#Llama-2-7B-Chat-OpenOrca-GGUF
- Dataset Open-Orca: https://huggingface.co/datasets/Open-Orca/OpenOrca
- Dataset OpenOrca-Clean: https://huggingface.co/datasets/baaghi124/OpenOrca-Clean
- Dataset Llama2-OpenOrca-Clean: https://huggingface.co/datasets/baaghi124/Llama2-OpenOrca-Clean
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
