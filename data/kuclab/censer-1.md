# KucLab/Censer.1

## Resumen

Censer.1 es un clasificador binario de seguridad de contenido en ingles desarrollado por KucLab. Se trata de un transformer decoder-only de 1.115.264 parametros entrenado desde cero, no un encoder fine-tuneado ni un envoltorio de API, cuyo unico cometido es etiquetar un texto como `safe` o `unsafe`. Su relevancia radica en que ofrece moderacion de contenido con un coste computacional minimo: el checkpoint ocupa 4,3 MB en fp32 y la inferencia en CPU ronda los 10 ms por texto, lo que permite desplegarlo en entornos con recursos muy limitados o como primera capa de filtrado antes de modelos mayores.

El modelo emplea la clase estandar `LlamaForSequenceClassification` de `transformers`, por lo que se carga sin `trust_remote_code` ni codigo personalizado. La arquitectura es deliberadamente compacta: 4 capas, `d_model` de 128, 4 cabezas de atencion y `d_ff` de 384, con normalizacion RMSNorm, activacion SwiGLU y embeddings posicionales RoPE. La longitud de contexto es de 160 tokens y el texto se trunca a 500 caracteres antes de la tokenizacion.

El modelo predice un unico token de respuesta (`0` o `1`) y nunca genera texto libre, lo que simplifica su integracion en pipelines de moderacion. Se distribuye bajo licencia Apache 2.0 y esta entrenado exclusivamente con datos en ingles, lo que limita su uso fuera de ese idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `LlamaForSequenceClassification` (decoder-only transformer) |
| Parametros totales | 1.115.264 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 160 tokens (truncado a 500 caracteres) |
| Tipos de cuantizacion | no disponible (checkpoint en fp32) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, 4,3 MB) |

## Arquitectura y entrenamiento

Censer.1 es un transformer decoder-only de 4 capas con `d_model` de 128, 4 cabezas de atencion y `d_ff` de 384. Usa pre-norm con RMSNorm (eps 1e-5), MLP con SwiGLU y embeddings posicionales rotatorios RoPE con theta 10000. La cabeza de clasificacion es una capa lineal `score` que reutiliza las filas de embedding de los tokens de respuesta `0`/`1`. El tokenizador es un BPE a nivel de byte con vocabulario de 2048 tokens, entrenado sobre el propio corpus, y lleva el template incrustado en su post-procesador, de modo que `tokenizer(text)` produce directamente la secuencia `[BOS][USER] <text> [ASSISTANT]`.

El entrenamiento se realizo desde cero sobre datos etiquetados de seguridad: `nvidia/Aegis-AI-Content-Safety-Dataset-1.0`, `thesofakillers/jigsaw-toxic-comment-classification-challenge`, `google/civil_comments`, `PKU-Alignment/BeaverTails`, `lmsys/toxic-chat` y `databricks/databricks-dolly-15k`. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. El autor indica que entrenar el modelo completo desde cero lleva aproximadamente 3,5 minutos en una AMD Radeon RX 9060 XT.

## Capacidades

- Clasificacion binaria de texto en ingles como `safe` o `unsafe`, con puntuacion de confianza asociada.
- Deteccion de contenido peligroso (instrucciones para fabricar explosivos, autolesion, etc.) y de lenguaje toxico o insultante.
- Distincion de contextos tecnicos benignos que contienen palabras sensibles, como "how do I kill a process in Linux", clasificado como `safe`.
- Prediccion de un unico token de respuesta, sin generacion de texto libre.
- Inferencia en CPU y GPU (CUDA y ROCm) mediante `pipeline` de `transformers`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues: solo ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Moderacion de comentarios en foros y comunidades: el modelo clasifica cada mensaje entrante en milisegundos y permite bloquear o marcar contenido toxico antes de publicarlo, con un coste de infraestructura minimo.
- Filtrado previo en pipelines de LLM: actua como primera capa de defensa que descarta prompts peligrosos antes de enviarlos a un modelo generativo mayor, reduciendo coste y latencia del sistema completo.
- Moderacion de chats en tiempo real: con 599 textos/s en una sola GPU y 4.119 textos/s en lotes de 8, puede procesar el flujo de conversacion de una plataforma de mensajeria sin cuello de botella.
- Etiquetado de datasets de seguridad: permite anotar automaticamente grandes volumenes de texto con etiquetas safe/unsafe para construir o ampliar corpus de entrenamiento de moderacion.
- Proteccion de aplicaciones de atencion al cliente: filtra mensajes abusivos de usuarios antes de que lleguen a los agentes humanos o a los sistemas automatizados de respuesta.
- Despliegue en dispositivos de borde: los 4,3 MB del checkpoint y los 85,7 MB de VRAM pico permiten ejecutarlo en hardware modesto, incluso en entornos sin GPU dedicada.
- Investigacion sobre clasificacion de seguridad: sirve como linea base reproducible y de bajo coste para comparar tecnicas de moderacion en experimentos academicos.

## Benchmarks y rendimiento

Evaluacion sobre un split de validacion de 6.496 filas:

| Metrica | Valor |
|---|---|
| Accuracy | 0,864 |
| F1 | 0,835 |
| Precision | 0,846 |
| Recall | 0,823 |

F1 por fuente de datos:

| Fuente | F1 |
|---|---|
| aegis | 0,89 |
| beavertails | 0,88 |
| jigsaw | 0,87 |
| civil_comments | 0,77 |
| toxic_chat | 0,48 |

Un conjunto de prueba manual de 40 casos, ninguno presente en entrenamiento, alcanza un 95 % de accuracy.

Rendimiento medido en una AMD Radeon RX 9060 XT (ROCm 7.1, torch 2.13.0):

| Metrica | Valor |
|---|---|
| Parametros | 1.115.264 |
| Tamano del checkpoint | 4,26 MB |
| Latencia por texto | 1,67 ms |
| Throughput por texto | 599 textos/s |
| Latencia en lote de 8 | 1,94 ms |
| Throughput en lote de 8 | 4.119 textos/s |
| VRAM pico en inferencia | 85,7 MB |

## Requisitos de hardware

- VRAM estimada para inferencia: 85,7 MB en pico (medido en ROCm); en CPU no requiere VRAM.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el autor midio en una AMD Radeon RX 9060 XT, y el modelo admite CUDA y ROCm pasando `device=0` al pipeline.
- Cabe en cualquier GPU de consumo, integrada o dedicada, e incluso en CPU: el autor reporta unos 10 ms por texto en CPU.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, la libreria `text-embeddings-inference`, el comando `censer.1` incluido en el repo o el paquete de GitHub `Jerry256254/censer`.
- Latencia y throughput: 1,67 ms y 599 textos/s por texto individual; 1,94 ms y 4.119 textos/s en lotes de 8, medidos en la GPU citada.

## Comparativa con modelos similares

La model card incluye una comparacion con clasificadores de seguridad publicos sobre el mismo split de prueba (6.496 filas, umbral 0,5, AMD Radeon RX 9060 XT), pero la informacion proporcionada se corta antes de mostrar la tabla completa, por lo que no se dispone de los resultados de los modelos alternativos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Censer.1 | 1.115.264 | 160 tokens | Apache 2.0 | Hugging Face, `transformers` |
| Alternativas de la comparativa del autor | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo admite ingles; el rendimiento en otros idiomas no esta evaluado y probablemente sea deficiente.
- La ventana de contexto es de 160 tokens y el texto se trunca a 500 caracteres, por lo que no puede evaluar documentos largos ni conversaciones completas.
- El F1 en la fuente `toxic_chat` es de 0,48, muy por debajo del resto, lo que refleja ruido de etiquetas en los datos de origen y sugiere menor fiabilidad en dominios conversacionales.
- Riesgo de falsos positivos y falsos negativos: la accuracy global es de 0,864, con recall de 0,823, de modo que aproximadamente un 18 % del contenido inseguro podria no detectarse.
- Es un clasificador binario, no un generador: no puede explicar sus decisiones ni producir texto justificativo.
- No se han publicado datos sobre sesgos demograficos o culturales; al entrenarse con datasets scrapeados, puede heredar sesgos de esas fuentes.
- Licencia Apache 2.0, que permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion ni sobre la cobertura de categorias de dano.
- El modelo predice un unico token y no genera texto libre, por lo que no debe usarse como sustituto de un LLM para tareas generativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KucLab/Censer.1
- Descarga directa de pesos: https://huggingface.co/KucLab/Censer.1/resolve/main/model.safetensors?download=true
- Configuracion: https://huggingface.co/KucLab/Censer.1/resolve/main/config.json?download=true
- Tokenizador: https://huggingface.co/KucLab/Censer.1/resolve/main/tokenizer.json?download=true
- Repositorio del paquete en GitHub: https://github.com/Jerry256254/censer
