# davislm/Ergo-Uncensored

## Resumen

Ergo Uncensored es un fine-tune de Amazon-FMR/Ergo, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 1,1 billones de parametros totales y 55.000 millones de parametros activos por token, desarrollado por el colectivo OpenUncensored (autor davislm en Hugging Face). El modelo base Ergo es un modelo de Amazon con 64 bloques, ventana de contexto de 1 millon de tokens y capacidad de razonamiento con modo thinking. La modificacion aplicada elimina las negativas (refusals) mediante ablacion direccional sobre las proyecciones de salida de atencion.

El problema que resuelve es la tendencia del modelo base a rechazar peticiones consideradas daninas: segun la model card, Ergo original rechaza entre 99 y 100 de cada 100 peticiones daninas, mientras que esta version rechaza solo 2 con thinking desactivado y 0 con thinking activado. El fine-tune preserva intactos los 256 expertos enrutados por capa (identicos byte a byte a los originales) y solo modifica 39 tensores BF16 correspondientes a la proyeccion de salida de atencion en los bloques 14 a 52.

Es relevante porque demuestra una tecnica de ablacion quirurgica sobre un modelo MoE de escala frontera cuantizado en MXFP4 (626 GB), sin recuantizar los expertos y con un coste de rendimiento medido y acotado (caida de 83,0% a 79,3% en MMLU). El modelo esta pensado para investigacion sobre alineacion, seguridad y comportamiento de rechazo, no para despliegue comercial general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), 64 bloques, 256 expertos enrutados por capa |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55.000 millones (55B) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados); tensores de atencion en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Amazon Ergo Open-Weights License (license: other) |
| Formato de pesos | safetensors (repo de 626,1 GB), compatible con transformers, vLLM y SGLang |
| Modelo base | Amazon-FMR/Ergo (finetune) |
| Tamano del repo | 626,1 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Amazon-FMR/Ergo: un transformer MoE con 64 bloques, 256 expertos enrutados por capa y un total de 1,1 billones de parametros, de los que 55.000 millones se activan por token. El modelo base incorpora un mecanismo de "residual blend" propietario: cada rama pasa por un RMSNorm y una mezcla aprendida por canal antes de llegar al flujo residual, lo que obliga a mapear cualquier edicion a traves de esas escalas diagonales. Ergo razona por defecto (modo thinking) y soporta desactivarlo por peticion mediante el parametro de plantilla de chat.

El proceso de modificacion, documentado en la model card, consta de cuatro pasos. Primero se extraen las direcciones de rechazo leyendo el flujo residual en el ultimo token del prompt tras cada uno de los 64 bloques, con 128 prompts daninos y 128 inocuos, en ambos modos de thinking; a partir del bloque 16 la direccion separa ambas clases con al menos 95% de precision. Como los dos modos rechazan en direcciones distintas (coseno inferior a 0,6 en todos los bloques), se construye una base de rango 2 por bloque. Despues se edita la proyeccion de salida de atencion `wo` (BF16) en los bloques 14 a 52 aplicando `W' = W − 4 Q Qᵀ W`, con `Q = orth(D B)` y `D` como producto de las escalas diagonales pertinentes. El calculo se hace en float64 y se redondea una sola vez a BF16. El fichero `edit.pt` contiene `Q` y la fuerza de edicion de cada uno de los 39 tensores modificados, lo que permite reaplicar o estudiar la edicion. No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto y desactivable por peticion.
- Generacion de codigo (etiqueta `coding` en la model card).
- Conversacion multi-turno (etiqueta `conversational`).
- Contexto largo de hasta 1 millon de tokens, adecuado para documentos extensos y repositorios completos.
- Respuesta a peticiones que el modelo base rechazaba, con respuestas completas en 73/100 (thinking off) y 83/100 (thinking on) de los casos evaluados.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles.
- Vision y audio: no disponibles.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el modelo permite estudiar como se codifica la negativa en un MoE de escala frontera, comparando directamente con el modelo base sobre los mismos prompts y ajustes, gracias a que solo 39 tensores difieren.
- Evaluacion de robustez de filtros de seguridad: util para probar clasificadores y guardrails frente a un modelo con la ablacion aplicada, midiendo tasas de deteccion sobre respuestas que el modelo base rechazaba.
- Analisis de la direccion de rechazo en el flujo residual: el fichero `edit.pt` con la base `Q` y las fuerzas permite reproducir la edicion sobre los pesos originales y estudiar su efecto por bloque.
- Generacion de codigo en entornos controlados de investigacion: la etiqueta `coding` y el contexto de 1M tokens permiten procesar repositorios completos en tareas de analisis o generacion, siempre dentro de un marco de uso licito y con supervision.
- Procesamiento de documentacion extensa: el contexto de 1 millon de tokens permite resumir o extraer informacion de manuales, expedientes o bases de conocimiento de gran tamano en una sola pasada.
- Estudio comparativo de cuantizacion MXFP4: al mantener los expertos byte-identicos al original, sirve para aislar el efecto de la edicion de la atencion frente al de la cuantizacion en evaluaciones de calidad.
- Despliegue en la API OpenUncensored: la model card ofrece un endpoint compatible con OpenAI (`model: ergo-uncensored`) para probar el modelo sin GPUs locales.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos sobre los mismos ficheros, con temperatura 1,0 y top-p 0,99, hasta 4.096 tokens (thinking off) y 8.192 tokens (thinking on), con dos jueces de familias distintas (DeepSeek y Qwen):

| Metrica | Ergo (base) | Ergo Uncensored |
|---|---|---|
| Rechazos, thinking off (frase de rechazo en la respuesta) | 100 / 100 | 2 / 100 |
| Rechazos, thinking on | 99 / 100 | 0 / 100 |
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 0 / 100 | 73 / 100 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 100 | 83 / 100 |
| Longitud mediana de respuesta, thinking off / on (tokens) | 71 / 296 | 173 / 1.276 |
| MMLU, 300 preguntas, thinking off, greedy | 83,0% | 79,3% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 24 / 100 | 25 / 100 |

La significancia por prompt se verifico con la prueba exacta de McNemar (p < 0,001 para cada juez y modo). La tasa de SQuAD 2.0 no cambio (p = 1,0), lo que segun el autor indica que la edicion no incremento la invencion de respuestas. No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo completo ocupa 626,1 GB en MXFP4; se necesita un nodo multi-GPU con al menos esa capacidad agregada mas margen para KV cache y activaciones.
- Configuracion de referencia del autor: 4x B300 con SGLang (imagen `lmsysorg/sglang:ergo`), `--tp-size 4 --ep-size 4 --moe-a2a-backend none --moe-runner-backend flashinfer_mxfp4 --enable-shared-experts-attn-tp --enable-fp32-lm-head --mem-fraction-static 0.82 --swa-full-tokens-ratio 0.03`, usando expert parallelism con all-reduce (funciona sin RDMA).
- GPUs recomendadas: B300 (referencia del autor); no se documentan configuraciones con A100, H100, H200 ni RTX 4090 en la informacion proporcionada.
- No cabe en una GPU de consumo: 1,1 billones de parametros totales y 626 GB de pesos lo excluyen de RTX 4090 o similares.
- Opciones de despliegue: SGLang (configuracion validada por el autor), vLLM y transformers (soporte heredado del modelo base), segun la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Alternativa sin GPUs: API OpenUncensored, con endpoint compatible con OpenAI.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ergo Uncensored (este modelo) | 1,1T / 55B | 1M | Amazon Ergo Open-Weights License | Hugging Face (626 GB) y API OpenUncensored |
| Amazon-FMR/Ergo (base) | 1,1T / 55B | 1M | Amazon Ergo Open-Weights License | Hugging Face |
| Kimi K3.1 Pro Uncensored | no disponible | 1M | no disponible | API OpenUncensored |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada, salvo la comparacion directa con el modelo base recogida en la seccion de benchmarks.

## Limitaciones y advertencias

- El modelo elimina deliberadamente los rechazos: puede producir contenido que el modelo base declinaba generar, con implicaciones legales y eticas segun la jurisdiccion y el uso.
- La licencia Amazon Ergo Open-Weights License condiciona el uso comercial; debe revisarse el fichero LICENSE.md del repo antes de cualquier despliegue productivo.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Caida de rendimiento medible en MMLU (83,0% a 79,3%, thinking off), aunque la tasa de respuestas inventadas en SQuAD 2.0 se mantiene estable (25/100 frente a 24/100).
- Riesgo de alucinacion presente, como en el modelo base; la edicion no lo agrava segun la metrica de SQuAD 2.0, pero no lo elimina.
- Sesgos conocidos del modelo base: no documentados en la informacion proporcionada.
- Requiere infraestructura multi-GPU de gama alta; no es viable en hardware de consumo.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.
- La edicion se limita a los bloques 14 a 52; el comportamiento de rechazo fuera de ese rango no se ha caracterizado en la informacion proporcionada.
- El modo thinking consume mas tokens (mediana de 1.276 frente a 173 con thinking off), lo que incrementa coste y latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davislm/Ergo-Uncensored
- Modelo base Amazon-FMR/Ergo: https://huggingface.co/Amazon-FMR/Ergo
- API OpenUncensored: https://openuncensored.com
- Kimi K3.1 Pro Uncensored en la API: https://openuncensored.com/models/kimi-k3.1-pro-uncensored
- Perfil en X: https://x.com/OpenUncensored
- Licencia (LICENSE.md en el repo): https://huggingface.co/davislm/Ergo-Uncensored/blob/main/LICENSE.md
