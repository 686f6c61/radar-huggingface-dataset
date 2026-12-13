# mradermacher/DPO-Llama3.1-GGUF

## Resumen

DPO-Llama3.1-GGUF es la distribucion en formato GGUF del modelo Death-Raider/DPO-Llama3.1, un ajuste fino de la familia Llama 3.1 de 8.000 millones de parametros sometido a un proceso de optimizacion por preferencias directas (DPO, Direct Preference Optimization). El modelo original fue entrenado con la libreria TRL de Hugging Face y la tecnica DPO, mientras que esta version ha sido cuantizada por mradermacher para su uso en entornos de inferencia local con llama.cpp y herramientas compatibles.

El modelo resuelve el problema de alinear las respuestas de un LLM base de 8B con preferencias humanas sin recurrir a RLHF clasico, ofreciendo una alternativa ligera y desplegable en hardware de consumo. Con 8.030.261.312 parametros totales y una ventana de contexto heredada de Llama 3.1 (128.000 tokens, aunque no confirmada en la model card), esta pensado para conversacion en ingles. La relevancia actual radica en que permite ejecutar un modelo afinado por DPO en GPUs consumer gracias a las cuantizaciones de 3,3 a 8,6 GB.

La ficha se basa en la informacion disponible en Hugging Face. No se han publicado detalles sobre la composicion del dataset de DPO, hiperparametros de entrenamiento ni resultados de benchmarks, por lo que varios apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.1) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Llama 3.1: 128.000 tokens, sin confirmar) |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 de 8B: un transformer decoder-only con atencion por cabezas agrupadas (GQA) y RoPE, disenado para generacion autoregresiva de texto. El modelo base DPO-Llama3.1 se obtuvo aplicando DPO sobre una version afinada de Llama 3.1, usando la libreria TRL. DPO optimiza directamente el modelo de politica frente a un modelo de referencia a partir de pares de respuestas preferidas y rechazadas, sin necesidad de entrenar un modelo de recompensa separado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de preferencias, los hiperparametros de DPO (beta, learning rate, epocas) ni si hubo etapas previas de SFT. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. Esta version GGUF es una cuantizacion estatica (quantize_version 2, output_tensor_quantised 1) generada por mradermacher; no se ofrecen cuantizaciones con imatrix/weighted en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a respuestas alineadas por preferencias.
- Razonamiento general y respuesta a instrucciones, heredado del modelo base Llama 3.1.
- Generacion de codigo y matematicas basicas (capacidad heredada, sin benchmarks que la confirmen).
- Soporte de tool calling / function calling: no confirmado en la model card (Llama 3.1 lo soporta de forma nativa, pero no se verifica en este ajuste).
- Razonamiento multi-paso y uso como agente: no documentado.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede gestionar dialogos multi-turno en una GPU consumer gracias a las cuantizaciones Q4_K_M (5,0 GB) y Q5_K_M (5,8 GB), adecuadas para equipos con 8-12 GB de VRAM.
- Prototipado de sistemas alineados por DPO: util para investigadores que quieran comparar el comportamiento de un modelo afinado por DPO frente al Llama 3.1 base en tareas de preferencia, usando llama.cpp u Ollama.
- Generacion de texto en entornos sin conectividad: al ejecutarse en local con GGUF, permite desplegar un chatbot en estaciones de trabajo aisladas o en el borde (edge) sin depender de APIs.
- Evaluacion de cuantizaciones: el repositorio ofrece 12 variantes (de Q2_K a f16), lo que permite medir el impacto de la cuantizacion en la calidad de las respuestas para un modelo afinado por DPO.
- Filtrado y reescritura de contenido en ingles: tareas de resumen, reformulacion o clasificacion textual donde el ajuste por preferencias mejora la naturalidad de la salida.
- Base para ajustes posteriores: al estar disponible en GGUF y derivar de Llama 3.1, sirve como punto de partida para LoRA o fine-tuning adicional en ingles, aunque la licencia debe verificarse antes de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-6 GB con Q4_K_M (5,0 GB de pesos) o Q5_K_M (5,8 GB); unos 9-10 GB con Q8_0 (8,6 GB); unos 17-18 GB con f16 (16,2 GB).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones altas; A100/H100 solo si se busca throughput elevado o contexto muy largo.
- Cabe en GPU consumer: si, desde Q2_K (3,3 GB) hasta Q8_0 (8,6 GB) en tarjetas de 8-12 GB; f16 requiere 16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers y endpoints compatibles.
- Latencia y throughput estimados: no disponibles (dependen del hardware y la cuantizacion; no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DPO-Llama3.1-GGUF (este) | 8,03B | no disponible (heredado 128k sin confirmar) | no disponible | GGUF | Ajuste DPO, solo ingles |
| Llama 3.1 8B Instruct | 8,03B | 128.000 | Llama 3.1 Community License | safetensors, GGUF | Modelo oficial alineado, multilingue |
| Mistral 7B Instruct | 7,24B | 32.000 | Apache 2.0 | safetensors, GGUF | Alternativa ligera con licencia permisiva |
| Qwen2.5 7B Instruct | 7,62B | 128.000 | Apache 2.0 (mayoria de variantes) | safetensors, GGUF | Multilingue y con buen rendimiento en codigo |

La comparativa se basa en caracteristicas publicas de los modelos alternativos; no se dispone de benchmarks del modelo DPO para comparar calidad de forma cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de Llama 3.1, puede heredar sesgos del corpus de entrenamiento original.
- Riesgo de alucinacion: presente como en cualquier LLM de 8B; el ajuste DPO no elimina las alucinaciones y puede incluso reforzar respuestas plausibles pero incorrectas si el dataset de preferencias lo favorece.
- Limitaciones de contexto o idioma: solo se declara ingles; la longitud de contexto no se confirma en la model card y podria diferir de los 128k de Llama 3.1.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada; es imprescindible verificar la licencia del modelo base Death-Raider/DPO-Llama3.1 y de Llama 3.1 antes de cualquier uso comercial.
- Caveats para produccion: no hay benchmarks publicados, el numero de descargas es bajo (181) y el modelo tiene un solo like, lo que sugiere poca validacion por la comunidad; no se ofrecen cuantizaciones imatrix/weighted, que suelen dar mejor calidad a igual tamano.
- El repositorio ocupa 71,8 GB por incluir todas las cuantizaciones; conviene descargar solo el archivo GGUF necesario.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/mradermacher/DPO-Llama3.1-GGUF
- Modelo base: https://huggingface.co/Death-Raider/DPO-Llama3.1
- Pagina de descargas del autor: https://hf.tst.eu/model#DPO-Llama3.1-GGUF
- README de referencia para GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
