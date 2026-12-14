# 1by0ai/obz-ai

## Resumen

obz-ai es un adaptador LoRA (rango 16) sobre Meta-Llama-3-8B, desarrollado por el Centre of Applied AI Excellence de OneByZero (OBZ) por Trevor Tan y Anupam Purwar. El modelo está especializado en tres tareas de analisis de sentimiento y clasificacion de textos financieros procedentes del benchmark FinBen: FPB (sentimiento en frases de noticias financieras), FiQA-SA (sentimiento en publicaciones y titulares financieros) y Headlines (clasificacion si/no de titulares del mercado del oro).

El adaptador entrena solo el 0,52 % de los pesos del modelo base (41,9 millones de parametros) y ocupa 168 MB en disco, lo que permite desplegarlo en una unica GPU. Segun los resultados declarados por el autor, iguala o supera a modelos de mayor tamano como Llama 2 70B, GPT-4 y Claude Haiku 5.5 en las tres tareas, y compite al nivel de un Gemini 2.0 Flash-Lite afinado. Es relevante porque demuestra que un ajuste fino eficiente en parametros (PEFT) con un coste de entrenamiento estimado de 11 dolares puede igualar a APIs comerciales en tareas financieras acotadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3 8B) con adaptador LoRA de rango 16 |
| Parametros totales | 8B en el modelo base; 41,9M entrenables en el adaptador (0,52 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Llama 3 8B, 8192 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | adaptador PEFT/LoRA (safetensors); requiere el modelo base meta-llama/Meta-Llama-3-8B |

## Arquitectura y entrenamiento

El modelo parte de Meta-Llama-3-8B, un transformer decoder-only de 8.000 millones de parametros. Sobre el se aplica un adaptador LoRA de rango 16 que congela los pesos base y entrena unicamente 41,9 millones de parametros (0,52 % del total). El ajuste se realizo sobre tres tareas del benchmark FinBen: FPB, FiQA-SA y Headlines.

Segun los registros del autor, el entrenamiento con LoRA r16 se ejecuto en una unica GPU L40S de 48 GB, con un coste estimado de 11 dolares y 5,8 horas para el trabajo completo (tres semillas, ajuste y evaluacion). Como referencia, el ajuste fino completo se hizo con 8 x A100 de 80 GB en 81 minutos y un coste estimado de 37 dolares. La evaluacion se realizo con los prompts, conjuntos de test y codigo de metrica originales de FinBen, y los resultados publicados son la media de tres semillas de entrenamiento. No se detalla la composicion exacta del dataset ni si hubo tecnicas de alineacion adicionales (RLHF/DPO).

## Capacidades

- Generacion de texto en ingles con el modelo base Llama 3 8B.
- Clasificacion de sentimiento financiero en frases de noticias (FPB).
- Clasificacion de sentimiento en publicaciones y titulares financieros (FiQA-SA).
- Clasificacion si/no de titulares del mercado del oro (Headlines).
- Capacidades heredadas del modelo base: razonamiento, generacion de codigo y matematicas, aunque no estan validadas especificamente en este adaptador.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: no se declaran modos de razonamiento extendido, vision ni audio.

## Casos de uso

- Analisis de sentimiento de noticias financieras en tiempo real: el modelo clasifica frases de noticias con un F1 ponderado de 0,877 en FPB, adecuado para pipelines que monitorizan flujos de noticias y generan senales de sentimiento por activo.
- Monitorizacion de redes sociales y foros financieros: con un F1 de 0,875 en FiQA-SA, puede procesar publicaciones y titulares para detectar cambios de sentimiento en torno a valores o sectores.
- Clasificacion de titulares del mercado del oro: con un AvgF1 de 0,979 en Headlines, es util para sistemas de alerta que responden preguntas si/no sobre titulares y eventos del mercado del oro.
- Procesamiento por lotes en la nube propia: al ser un adaptador de 168 MB sobre un modelo de 8B, se puede desplegar en una unica GPU (por ejemplo L40S) con vLLM y alcanzar 172 peticiones por segundo bajo carga, segun los datos del autor.
- Sistemas de bajo coste y baja latencia: con 0,075 s por respuesta a una peticion concurrente y 0,176 s a 32 concurrentes en una L40S, encaja en aplicaciones que necesitan respuestas en menos de 200 ms sin depender de APIs externas.
- Prototipado e investigacion en finanzas: el coste de entrenamiento de 11 dolares y el formato de adaptador facilitan experimentar con ajustes especificos sobre el modelo base sin reentrenar los 8B completos.
- Clasificacion documental en entornos regulados: al ejecutarse en infraestructura propia, permite mantener los datos financieros dentro del perimetro de la organizacion, algo relevante frente a APIs comerciales.

## Benchmarks y rendimiento

Resultados declarados por el autor (media de 3 semillas, split de test, prompts y metricas de FinBen):

| Modelo | Tamano | FPB F1 | FiQA-SA F1 | Headlines AvgF1 |
|---|---|---|---|---|
| obz-ai (Llama 3 8B + LoRA r16) | 8B | 0,877 | 0,875 | 0,979 |
| Llama 3 8B, ajuste completo (referencia del autor) | 8B | 0,873 | 0,865 | 0,980 |
| FinMA 7B | 7B | 0,88 | 0,79 | 0,97 |
| GPT-4 | n/a | 0,78 | 0,80 | 0,86 |
| Gemini Pro | n/a | 0,77 | 0,81 | 0,78 |
| Llama 2 70B | 70B | 0,73 | 0,83 | 0,63 |
| Llama 3 8B sin ajuste | 8B | 0,52 | 0,70 | 0,60 |

Comparativa frente a modelos frontera (fuentes indicadas por el autor):

| Modelo | Fuente | FPB F1 | FiQA-SA F1 | Headlines F1 |
|---|---|---|---|---|
| obz-ai (Llama 3 8B + LoRA r16) | Ejecuciones del autor | 0,877 | 0,875 | 0,979 |
| Gemini 2.0 Flash-Lite afinado | FinLoRA | 0,878 | 0,879 | 0,973 |
| Gemini 2.0 Flash-Lite sin ajuste | FinLoRA | 0,894 | 0,810 | 0,847 |
| GPT-4o sin ajuste | FinLoRA | 0,818 | 0,773 | 0,814 |
| GPT-4 sin ajuste | FinBen | 0,78 | 0,80 | 0,86 |
| Claude Haiku 5.5 sin ajuste | Ejecuciones del autor (Amazon Bedrock) | 0,761 | 0,745 | 0,802 |

Latencia y throughput declarados (300 prompts de test de FinBen, misma maquina AWS en us-east-1, obz-ai en una L40S con vLLM, Claude Haiku 5.5 en Bedrock con razonamiento extendido desactivado):

| Peticiones concurrentes | obz-ai | Claude Haiku 5.5 | Ratio |
|---|---|---|---|
| 1 | 0,075 s | 0,468 s | 6,2x mas rapido |
| 8 | 0,090 s | 0,457 s | 5,1x mas rapido |
| 32 | 0,176 s | 0,446 s | 2,5x mas rapido |

Bajo carga, una unica GPU alcanzo 172 peticiones por segundo frente a 59 de Claude Haiku 5.5. Sobre los 21.752 prompts de test, obz-ai obtuvo 0,87, 0,85 y 0,98 de F1 frente a 0,80, 0,79 y 0,80 de Claude Haiku 5.5.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el autor reporta ejecucion en una GPU L40S de 48 GB con vLLM. El modelo base Llama 3 8B en precision completa requiere aproximadamente 16 GB de VRAM, y en cuantizacion de 4 bits puede caber en GPUs de 8-12 GB, aunque estos datos no estan confirmados por el autor.
- GPU recomendadas: L40S 48 GB (usada por el autor en inferencia y entrenamiento), A100 80 GB (usada en el ajuste completo de referencia). GPUs de consumo como RTX 4090 no se mencionan en la informacion disponible.
- Cabe en GPU de consumo: no disponible; no se confirma en la informacion proporcionada.
- Opciones de despliegue: vLLM (utilizado por el autor). Otras opciones como llama.cpp, Ollama o TGI no se mencionan.
- Latencia y throughput estimados: 0,075 s por respuesta con 1 peticion concurrente y 0,176 s con 32; 172 peticiones por segundo bajo carga en una L40S con vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FPB F1 | FiQA-SA F1 | Headlines AvgF1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| obz-ai | 8B + LoRA r16 | no disponible (base 8192) | 0,877 | 0,875 | 0,979 | llama3 | Hugging Face (adaptador PEFT) |
| FinMA 7B | 7B | no disponible | 0,88 | 0,79 | 0,97 | no disponible | no disponible |
| Gemini 2.0 Flash-Lite afinado | n/a | no disponible | 0,878 | 0,879 | 0,973 | propietaria | API de pago (Google) |
| Llama 3 8B sin ajuste | 8B | 8192 | 0,52 | 0,70 | 0,60 | llama3 | Hugging Face |

FinMA 7B es la comparacion mas directa: tambien es un modelo basado en Llama entrenado con los datos de entrenamiento de estos mismos datasets. obz-ai le supera en FiQA-SA y Headlines y queda 0,003 por debajo en FPB. Frente a Gemini 2.0 Flash-Lite afinado, las diferencias caen dentro de la variacion entre semillas segun el autor, con la ventaja de que obz-ai se ejecuta en GPU propia en lugar de depender de una API de pago.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al heredar Llama 3 8B, arrastra los sesgos del modelo base.
- Riesgo de alucinacion: el adaptador esta orientado a clasificacion y analisis de sentimiento financiero; no se han evaluado tareas generativas abiertas ni se han publicado metricas de fidelidad en ese ambito.
- Limitaciones de contexto o idioma: solo se declara ingles; el contexto depende del modelo base (8192 tokens en Llama 3 8B) y no se detalla en la ficha del adaptador.
- Restricciones de licencia: la licencia llama3 (Llama 3 Community License) impone condiciones de uso comercial, atribucion y limites de usuarios mensuales para productos derivados; es necesario revisar los terminos antes de un despliegue comercial.
- Caveats para produccion: los resultados son declarados por el autor y no estan verificados de forma independiente (campo verified: false en el model-index). Las comparativas con FinLoRA usan prompts y particiones distintos, por lo que el propio autor recomienda tratarlas como orientativas. El modelo requiere descargar y cargar el modelo base meta-llama/Meta-Llama-3-8B ademas del adaptador, y no se han publicado datos de cuantizacion ni de despliegue en GPUs de consumo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- [Hugging Face: 1by0ai/obz-ai](https://huggingface.co/1by0ai/obz-ai)
- [Modelo base: meta-llama/Meta-Llama-3-8B](https://huggingface.co/meta-llama/Meta-Llama-3-8B)
- [Resultados de FinLoRA](https://finlora-docs.readthedocs.io)
