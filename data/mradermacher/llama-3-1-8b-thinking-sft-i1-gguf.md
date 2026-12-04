# mradermacher/Llama-3.1-8B-Thinking-SFT-i1-GGUF

## Resumen

Llama-3.1-8B-Thinking-SFT-i1-GGUF es la version cuantizada con imatrix del modelo wesjos/Llama-3.1-8B-Thinking-SFT, un ajuste fino supervisado (SFT) sobre Llama 3.1 8B Instruct de Meta orientado a generar cadenas de razonamiento (chain-of-thought) antes de la respuesta final. El autor de las cuantizaciones es mradermacher, un conocido publicador de GGUF en Hugging Face, y el modelo base fue entrenado por el usuario wesjos usando Unsloth sobre el dataset saidutta69/qwen-glm-kimi-distillation-clean, una destilacion de trazas de razonamiento de modelos Qwen, GLM y Kimi.

El modelo conserva la arquitectura transformer decoder-only de Llama 3.1 8B, con 8.030.261.312 parametros y una ventana de contexto de 128.000 tokens (heredada de Llama 3.1). Su interes practico reside en que ofrece un modelo de razonamiento de 8B parametros con pesos GGUF listos para ejecutar en llama.cpp u Ollama, lo que permite desplegarlo en hardware de consumo. Al estar basado en Llama 3.1, hereda la licencia Llama 3.1 Community License, que permite uso comercial con condiciones.

Este repositorio concreto no contiene pesos en safetensors sino exclusivamente ficheros GGUF cuantizados con la tecnica i1 (imatrix), lo que mejora la calidad por bit frente a las cuantizaciones estaticas equivalentes. El repositorio ocupa 93,8 GB en total por acumular todas las variantes de cuantizacion (desde IQ1_S de 2,1 GB hasta Q6_K de 6,7 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1; no confirmada explicitamente en la model card) |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-IQ4_NL, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (y fichero imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); no se incluyen safetensors en este repo |

## Arquitectura y entrenamiento

El modelo base wesjos/Llama-3.1-Thinking-SFT parte de Llama 3.1 8B, un transformer decoder-only con atencion por grupos (GQA) y RoPE, entrenado originalmente por Meta con 128.000 tokens de contexto. Sobre esa base se aplico un ajuste fino supervisado (SFT) con Unsloth, orientado a que el modelo produzca trazas de razonamiento antes de la respuesta final. El dataset de entrenamiento es saidutta69/qwen-glm-kimi-distillation-clean, una destilacion de trazas de razonamiento generadas por modelos Qwen, GLM y Kimi; es decir, el modelo aprende a imitar el estilo de cadena de pensamiento de esos modelos mayores.

No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si hubo etapas de RLHF o DPO posteriores al SFT. El modelo base se distribuye en formato transformers; este repositorio aplica cuantizacion i1 (imatrix) sobre el modelo convertido a GGUF, generando variantes desde IQ1 hasta Q6_K. La tecnica imatrix calcula una matriz de importancia por tensor para mejorar la calidad de las cuantizaciones de baja precision.

## Capacidades

- Generacion de texto conversacional en ingles con trazas de razonamiento previas a la respuesta (cadenas de pensamiento).
- Razonamiento multi-paso mediante el modo thinking aprendido por destilacion de Qwen, GLM y Kimi.
- Resolucion de problemas matematicos y logicos con explicacion del proceso.
- Generacion de codigo y explicacion de codigo, heredada de Llama 3.1 8B.
- Uso como modelo de chat multi-turno (tag conversational).
- Capacidades multilingues limitadas: la model card declara unicamente ingles, aunque Llama 3.1 base soporta varios idiomas.
- Compatible con endpoints (tag endpoints_compatible) para despliegue via API.
- No se documentan capacidades de vision, audio ni tool calling especifico en la informacion disponible.

## Casos de uso

- Razonamiento en local con hardware de consumo: las cuantizaciones Q4_K_M (5,0 GB) e IQ4_XS (4,5 GB) permiten ejecutar el modelo en una GPU de 8 GB o en CPU con llama.cpp, ofreciendo trazas de razonamiento sin depender de la nube.
- Asistente de resolucion de problemas matematicos: el modelo genera el desarrollo paso a paso antes de la respuesta final, util para herramientas educativas que muestran el razonamiento al estudiante.
- Generacion de codigo asistida: al heredar Llama 3.1 8B, puede completar funciones y explicar el codigo; las cuantizaciones Q5_K_M y Q6_K preservan mejor la calidad para este uso.
- Prototipado de agentes de razonamiento: el modo thinking permite construir pipelines de multi-step reasoning en local antes de escalar a modelos mayores, usando IQ3_M o Q4_K_S como version de desarrollo.
- Analisis de documentos largos en ingles: con la ventana de 128.000 tokens de Llama 3.1, puede procesar contratos o informes extensos, aunque las cuantizaciones muy bajas degradan la coherencia en contextos largos.
- Experimentacion academica con destilacion: util para investigadores que estudian como se transfieren trazas de razonamiento de modelos grandes (Qwen, GLM, Kimi) a un modelo de 8B mediante SFT.
- Despliegue en entornos sin GPU: las variantes IQ2 e IQ3 (2,5-3,9 GB) permiten inferencia en CPU con llama.cpp u Ollama, con la consiguiente perdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): IQ1_S ~2,1 GB; IQ2_M ~3,0 GB; IQ3_M ~3,9 GB; IQ4_XS ~4,5 GB; Q4_K_M ~5,0 GB; Q5_K_M ~5,8 GB; Q6_K ~6,7 GB. Anadir margen para el contexto KV cache (crece con la longitud de contexto).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090 para las cuantizaciones altas; A100/H100 solo si se necesita contexto muy largo o throughput elevado.
- Cabe en GPU de consumo: si, desde una GTX 1060 6 GB con IQ3_M o Q4_K_S, hasta una RTX 4090 con Q6_K y contexto amplio.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para vLLM o TGI seria necesario convertir a safetensors o usar el modelo base original.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Llama-3.1-8B-Thinking-SFT-i1-GGUF (este) | 8,03B | 128k (heredado) | GGUF i1 | llama3.1 | SFT de razonamiento destilado de Qwen/GLM/Kimi |
| wesjos/Llama-3.1-8B-Thinking-SFT | 8,03B | 128k (heredado) | safetensors | llama3.1 | Modelo base sin cuantizar de este repo |
| mradermacher/Llama-3.1-8B-Thinking-SFT-GGUF | 8,03B | 128k (heredado) | GGUF estatico | llama3.1 | Mismas cuantizaciones sin imatrix; peor calidad por bit |
| Llama 3.1 8B Instruct (Meta) | 8,03B | 128k | safetensors/GGUF | llama3.1 | Modelo original sin modo thinking explicito |

## Limitaciones y advertencias

- Solo declara soporte de ingles; el rendimiento en castellano no esta validado y probablemente sea inferior al de Llama 3.1 base.
- El ajuste SFT sobre un dataset de destilacion puede producir trazas de razonamiento que imitan el estilo de Qwen/GLM/Kimi sin garantizar correccion logica; riesgo de alucinacion en cadenas de pensamiento largas.
- Las cuantizaciones por debajo de Q4 (IQ1, IQ2, Q3) degradan notablemente la coherencia, especialmente en razonamiento multi-paso; el autor mismo marca IQ1_S como "for the desperate" y Q2_K_S como "very low quality".
- No se documentan etapas de RLHF o DPO, por lo que el alineamiento y la seguridad conversacional dependen del Llama 3.1 base.
- La licencia Llama 3.1 Community License impone restricciones: uso comercial permitido con condiciones (atribucion, limite de 700 millones de usuarios mensuales para licencia automatica) y prohibiciones de uso especificas.
- No se incluyen pesos safetensors en este repositorio; para fine-tuning adicional hay que acudir al modelo base wesjos/Llama-3.1-8B-Thinking-SFT.
- El repositorio ocupa 93,8 GB por acumular todas las cuantizaciones; conviene descargar solo el fichero GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Llama-3.1-8B-Thinking-SFT-i1-GGUF
- Modelo base (safetensors): https://huggingface.co/wesjos/Llama-3.1-8B-Thinking-SFT
- Cuantizaciones estaticas del mismo modelo: https://huggingface.co/mradermacher/Llama-3.1-8B-Thinking-SFT-GGUF
- Pagina de resumen de descargas del autor: https://hf.tst.eu/model#Llama-3.1-8B-Thinking-SFT-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/saidutta69/qwen-glm-kimi-distillation-clean
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
