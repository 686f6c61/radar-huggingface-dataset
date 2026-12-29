# abacusai/Llama-3.3-70B-Instruct-Faithful-GGUF

## Resumen

Llama-3.3-70B-Instruct-Faithful-GGUF es la distribucion en formato GGUF de `abacusai/Llama-3.3-70B-Instruct-Faithful`, un modelo derivado de `meta-llama/Llama-3.3-70B-Instruct` (70.553.706.560 parametros) al que Abacus.AI ha fusionado en sus pesos un DIAL (Dynamic Inference-Time Activation Levels). Un DIAL es un fichero pequeno de niveles de activacion que modifica el comportamiento del modelo sin necesidad de fine-tune, adaptador ni prompt de sistema, orientado en este caso a reducir la tasa de alucinacion manteniendo capacidad de tool calling.

El dato destacado que publica el autor es la reduccion de la tasa de alucinacion medida con HHEM sobre el conjunto publico de Vectara: de 2,49 % a 0,50 %. Segun la model card, esas cifras se obtuvieron sobre los pesos bf16 del repositorio principal y con decodificacion greedy, no sobre los ficheros GGUF.

Esta publicacion empaqueta el modelo en cuantizaciones para llama.cpp, Ollama y LM Studio (de IQ4_XS a Q8_0, mas la matriz de importancia usada para construirlas). Es relevante para quien quiera desplegar un modelo de 70 B con menor tendencia a fabricar informacion en inferencia local o en servidores propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla mas en la informacion disponible) |
| Parametros totales | 70.553.706.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (contexto usado en las mediciones de memoria de la model card) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | llama3.3 |
| Formato de pesos | GGUF (construido con llama.cpp b12969 e importance matrix) |

Ficheros publicados:

| Fichero | Cuantizacion | Tamano | Memoria GPU a 32K de contexto |
|---|---|---|---|
| `Llama-3.3-70B-Instruct-Faithful-IQ4_XS.gguf` | IQ4_XS | 37,90 GB | 46,8 GiB |
| `Llama-3.3-70B-Instruct-Faithful-Q4_K_M.gguf` | Q4_K_M | 42,52 GB | 51,0 GiB |
| `Llama-3.3-70B-Instruct-Faithful-Q5_K_M.gguf` | Q5_K_M | 49,95 GB | 57,8 GiB |
| `Llama-3.3-70B-Instruct-Faithful-Q6_K.gguf` | Q6_K | 57,89 GB | 65,1 GiB |
| `Llama-3.3-70B-Instruct-Faithful-Q8_0.gguf` | Q8_0 | 74,98 GB | 80,8 GiB |
| `imatrix.gguf` | importance matrix | 0,05 GB | - |

Tamano total del repositorio: 263,3 GB.

## Arquitectura y entrenamiento

La informacion disponible indica que estos GGUF derivan de `meta-llama/Llama-3.3-70B-Instruct`, al que se ha fusionado un DIAL (Dynamic Inference-Time Activation Levels) generado por Abacus.AI. La model card describe el DIAL como un fichero pequeno de niveles de activacion que altera el comportamiento del modelo sin fine-tune, sin adaptador y sin prompt de sistema. En esta variante concreta, ese ajuste de activaciones busca reducir la alucinacion, y el modelo base recibe el nombre de "Faithful" por ese motivo.

No se detallan en la informacion proporcionada los datos de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni innovaciones de arquitectura mas alla de la fusion del DIAL. Si se explicita el proceso de cuantizacion: los ficheros se construyeron con llama.cpp b12969 a partir de los pesos bf16 del repositorio principal, utilizando una importance matrix que se incluye en el propio repositorio como `imatrix.gguf`. Todos los ficheros fueron cargados en `llama-server` y se comprobo que respondian a peticiones de chat y a una llamada a herramienta. No se publica un GGUF del `meta-llama/Llama-3.3-70B-Instruct` sin modificar porque su repositorio esta restringido.

## Capacidades

- Generacion de texto conversacional en formato chat (etiqueta `conversational`).
- Soporte de tool calling / function calling: el autor indica explicitamente que se probo una llamada a herramienta con cada fichero.
- Reduccion de alucinacion: el ajuste DIAL busca descorrer el comportamiento del modelo hacia respuestas mas fieles a la informacion disponible (mejora declarada en HHEM de 2,49 % a 0,50 % en los pesos bf16 del modelo principal).
- Modo texto unicamente: la model card indica que el modelo es "text only", sin capacidad de vision ni proyector.
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- No se especifican capacidades de razonamiento extendido, matematicas, codigo o multilingues en la informacion proporcionada, mas alla de lo que hereda de Llama-3.3-70B-Instruct.

## Casos de uso

- Respuestas RAG con baja tasa de alucinacion: al fusionar un DIAL orientado a fidelidad, el modelo es adecuado para sistemas de preguntas y respuestas sobre documentacion propia donde inventar datos es costoso; se serviria via llama-server u Ollama con contexto de 32K.
- Atencion al cliente automatizada: conversaciones multi-turno con ventanas de hasta 32.768 tokens y soporte de tool calling para consultar sistemas internos (pedidos, incidencias) con menor riesgo de respuestas fabricadas.
- Agentes con herramientas en local: la model card confirma que los GGUF responden a llamadas a herramienta, por lo que se puede integrar como motor de agente en entornos sin salida a APIs de terceros (por ejemplo, con Ollama y `--jinja` en llama-server).
- Resumenes y extraccion de datos de documentos largos: el contexto de 32.768 tokens y el sesgo hacia la fidelidad reducen el riesgo de datos inventados en tareas de extraccion estructurada.
- Despliegue en servidores con varias GPU: las cuantizaciones Q4_K_M (51,0 GiB a 32K) o Q5_K_M (57,8 GiB a 32K) permiten servir el modelo en un nodo con dos GPU de 48 GB o una de 80 GB y contexto completo.
- Evaluacion comparativa de fidelidad: util como referencia para medir el efecto de la fusion DIAL frente al modelo original en las mismas condiciones (decodificacion greedy, mismo prompt), aunque conviene saber que las cifras publicadas corresponden al bf16 y no a los GGUF.
- Pruebas de regresion de cuantizacion: los cinco niveles publicados y la importance matrix permiten comparar el mismo modelo con distintas cuantizaciones en un pipeline interno.

## Benchmarks y rendimiento

El unico dato de rendimiento publicado en la informacion disponible es la tasa de alucinacion HHEM sobre el conjunto publico de Vectara, medida sobre los pesos bf16 del repositorio principal y con decodificacion greedy:

| Metrica | Antes (modelo original) | Despues (Llama-3.3-70B-Instruct-Faithful) |
|---|---|---|
| Tasa de alucinacion HHEM (Vectara, set publico) | 2,49 % | 0,50 % |

El autor advierte que estas cifras no se midieron sobre los ficheros GGUF, que pueden comportarse ligeramente distinto por efecto de la cuantizacion. No se publican resultados de MMLU, HumanEval, GSM8K u otros benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria GPU a 32.768 tokens de contexto con todas las capas en GPU y sin proyector, segun la model card: IQ4_XS 46,8 GiB; Q4_K_M 51,0 GiB; Q5_K_M 57,8 GiB; Q6_K 65,1 GiB; Q8_0 80,8 GiB.
- GPU recomendadas: una A100 o H100 de 80 GB puede servir Q8_0 a 32K (80,8 GiB, muy ajustado) y con holgura Q4_K_M y Q5_K_M; dos GPU de 48 GB (por ejemplo A6000 o L40S) cubren Q4_K_M y Q5_K_M con reparto de capas.
- GPU de consumo: ninguna tarjeta individual de consumo (24 GB) puede alojar los 70 B completos a 32K; la IQ4_XS necesita 46,8 GiB a 32K. En una RTX 4090 de 24 GB solo cabria con contextos mucho menores y descarga parcial a CPU, fuera de las cifras publicadas por el autor.
- Opciones de despliegue: llama.cpp (`llama-server -hf abacusai/Llama-3.3-70B-Instruct-Faithful-GGUF:Q4_K_M --jinja -c 32768 --temp 0`), Ollama (`ollama run hf.co/abacusai/Llama-3.3-70B-Instruct-Faithful-GGUF:Q4_K_M`) y LM Studio, segun la model card. No se menciona soporte en la informacion para vLLM ni TGI con estos GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Recomendacion del autor: decodificacion greedy (`--temp 0`) para reproducir las cifras de fidelidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.3-70B-Instruct-Faithful-GGUF (este) | 70,55 B | 32.768 (contexto usado en las mediciones) | Llama-3.3-70B con DIAL fusionado para reducir alucinacion, cuantizado | llama3.3 | Hugging Face, GGUF para llama.cpp/Ollama/LM Studio |
| `meta-llama/Llama-3.3-70B-Instruct` | 70 B (no se detalla en esta ficha) | no disponible en la informacion | Modelo original de Meta, sin DIAL | llama3.3 | Repositorio restringido segun la model card |
| `abacusai/Llama-3.3-70B-Instruct-Faithful` | 70,55 B | no disponible en la informacion | Version bf16 con DIAL fusionado, origen de estos GGUF | llama3.3 | Hugging Face |

No se han aportado datos de otros modelos comparables (por ejemplo, otras cuantizaciones comunitarias de Llama-3.3-70B) en la informacion disponible.

## Limitaciones y advertencias

- Las cifras de HHEM (2,49 % a 0,50 %) corresponden a los pesos bf16 del repositorio principal, no a los ficheros GGUF; el propio autor advierte que las cuantizaciones pueden comportarse ligeramente distinto.
- Modelo solo texto: no tiene vision ni proyector.
- No se especifican los idiomas soportados en la informacion disponible.
- No se publican sesgos conocidos ni evaluaciones de seguridad en la model card proporcionada.
- La licencia es `llama3.3` (Llama 3.3 Community License): conviene revisar `LICENSE` y `NOTICE` del repositorio principal antes de uso comercial, junto con las politicas de uso aceptable de Meta.
- El DIAL modifica el comportamiento del modelo sin fine-tune; no hay informacion sobre posibles efectos secundarios en tareas distintas de la fidelidad (por ejemplo, creatividad o estilo).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.
- El tamano del repositorio (263,3 GB) y las necesidades de memoria (46,8 a 80,8 GiB a 32K) excluyen el despliegue en una unica GPU de consumo.
- No se publica un GGUF del Llama-3.3-70B-Instruct original en este repositorio por estar restringido su acceso; las comparativas con el original requieren solicitar acceso a Meta.

## Enlaces

- Repositorio GGUF: https://huggingface.co/abacusai/Llama-3.3-70B-Instruct-Faithful-GGUF
- Modelo principal (bf16 con DIAL): https://huggingface.co/abacusai/Llama-3.3-70B-Instruct-Faithful
- Modelo original de Meta (repositorio restringido): https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
- Sitio de Abacus.AI: https://abacus.ai
