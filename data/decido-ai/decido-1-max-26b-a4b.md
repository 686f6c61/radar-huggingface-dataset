# decido-ai/decido-1-max-26b-a4b

## Resumen

Decido-1-Max (26B-A4B) es un modelo de decision y clasificacion desarrollado por decido-ai, afinado a partir de google/gemma-4-26B-A4B-it. A diferencia de un modelo generativo convencional, devuelve para cada pregunta una distribucion de probabilidad calibrada entre opciones (si/no, eleccion multiple o escala ordenada), lo que lo hace adecuado como capa de enrutamiento y decision dentro de sistemas con codigo determinista.

La propuesta clave es que condensa en un unico conjunto de pesos un sistema de investigacion de tres modelos (Decido-1, Decido-1-Think y Qwen3.8-27B, 89.57) mediante destilacion. Segun el autor, alcanza una puntuacion media de 89.23 (IC 95 %: 88.25-90.15) en seis grupos de benchmark, statisticamente indistinguible del sistema de tres modelos y por delante de Jev 1.13 (83.85) en todos los grupos. Incorpora un modo de razonamiento paso a paso de hasta 1.024 tokens en decodificacion voraz antes de emitir la respuesta calibrada.

Es relevante ahora porque el repositorio incluye pesos bf16 para servicio propio en GPU NVIDIA y una version GGUF para llama.cpp, ademas de un cliente `decido` que expone una API compatible con Jev (`POST /v1/systemone`). El modelo es de texto puro y solo declara soporte de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 4 con mezcla de expertos (MoE), segun el nombre y el modelo base google/gemma-4-26B-A4B-it |
| Parametros totales | 26 000 millones aproximados (segun el identificador; recuento sin verificar) |
| Parametros activos | 4 000 millones aproximados (sufijo A4B; recuento sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (niveles no especificados) y bf16 |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo deriva de google/gemma-4-26B-A4B-it, una arquitectura de mezcla de expertos con aproximadamente 26 000 millones de parametros totales y unos 4 000 millones activos por token. Sobre esa base, decido-ai ha realizado un ajuste fino orientado a tareas de decision con salida calibrada. El modo de razonamiento ejecuta un paso a paso de hasta 1.024 tokens con decodificacion voraz (greedy) antes de emitir las probabilidades finales.

El entrenamiento se describe como destilacion de un sistema de tres modelos (Decido-1, Decido-1-Think y Qwen3.8-27B) en un unico Gemma-4-26B-A4B. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas como RLHF, DPO o calibracion post-hoc. Tampoco se aporta informacion sobre la longitud de contexto efectiva ni sobre innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, etc.).

## Capacidades

- Clasificacion con probabilidad calibrada para preguntas si/no (`"text"`), eleccion entre opciones (`{"q": ..., "options": [...]}` o mapa clave-descripcion) y escalas ordenadas (`{"q": ..., "scale": [...]}`).
- Formato de cable Jev 1.13 via `m.predict({"state": ..., "questions": ...})`, con tipos `noul` (si/no), `choice` (1 a 255 opciones) y `score` (2 a 10 niveles) y salida con `probabilities`, `confidence` y `legend`.
- Razonamiento paso a paso opcional de hasta 1.024 tokens (decodificacion voraz) antes de responder.
- Tratamiento del documento de entrada como datos no confiables: no sigue instrucciones incrustadas y neutraliza cadenas con tokens de control.
- Acepta como entrada texto o JSON.
- API servida compatible con Jev (`decido serve`, `POST /v1/systemone`) y CLI (`decido run`).
- No declara capacidades de generacion libre, vision, audio ni tool calling.

## Casos de uso

- Enrutamiento de tickets de soporte: para cada mensaje del cliente, el modelo responde simultaneamente a varias preguntas (si procede reembolso, que equipo lo gestiona, nivel de urgencia) y devuelve probabilidades que permiten aplicar umbrales deterministas en el codigo. El ejemplo de la model card muestra exactamente este flujo.
- Moderation y triage de contenido: clasificacion si/no con probabilidad calibrada para decidir si un documento entra en revision humana, usando el umbral como criterio auditable en lugar de una respuesta textual.
- Clasificacion de intencion en agentes conversacionales: seleccion entre un conjunto cerrado de intenciones (hasta 255 opciones en formato Jev `choice`), lo que evita parsear texto libre y reduce errores de formato.
- Encuestas y scoring automatizado: uso del formato de escala ordenada (`score` con 2 a 10 niveles y leyenda) para asignar severidad, satisfaccion o prioridad a documentos y registros.
- Pipelines de decision sobre documentos JSON: el modelo acepta el estado en JSON y devuelve probabilidades sobre preguntas definidas, encajando en arquitecturas donde la logica de negocio permanece en el codigo y el modelo solo puntua.
- Servicio local en estaciones de trabajo: via `decido` sobre GGUF (CPU o GPU de Mac) o via servidor HTTP compatible con Jev para integrar clientes existentes (`TypeSafeClient`) sin cambiar el codigo cliente.
- Investigacion sobre calibracion y destilacion: el repositorio publica la comparativa de seis grupos de benchmark y el codigo de medida, lo que sirve como referencia reproducible para estudiar destilacion de sistemas multi-modelo.

## Benchmarks y rendimiento

Resultados publicados por el autor en seis grupos de benchmark (puntuacion = metrica tipo exactitud por grupo y media). Se comparan con Decido-1-Think, Decido-1 y Jev 1.13 (valores publicados para Jev):

| Grupo de benchmark | Decido-1-Max (GPU) | Decido-1-Think (GPU) | Decido-1 (GPU) | Jev 1.13 |
|---|---:|---:|---:|---:|
| JevBench | 96.08 | 94.33 | 88.17 | 87.18 |
| Kev | 86.12 | 85.63 | 84.46 | 85.52 |
| OpenJev (18 tareas) | 84.44 | 83.63 | 78.39 | 72.96 |
| Nimble | 93.97 | 92.55 | 88.65 | 91.84 |
| VitaminC | 85.64 | 86.98 | 87.15 | 78.46 |
| MASSIVE | 89.14 | 89.14 | 88.57 | 87.14 |
| Media de los seis grupos | 89.23 | 88.71 | 85.38 | 83.85 |

El autor reporta para la media un intervalo de confianza del 95 % de 88.25-90.15, y frente al sistema de tres modelos (89.57) una diferencia de -0.34 con intervalo [-0.97, +0.29], es decir, sin diferencia estadisticamente significativa. No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni pruebas de generacion libre, ya que el modelo no se evalua en esa categoria.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El autor advierte que el recuento de parametros no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM.
- El repositorio ocupa 78,5 GB, lo que incluye pesos bf16 y GGUF; el peso en memoria de una unica carga no se especifica.
- GPU: los pesos bf16 estan pensados para servicio propio en GPU NVIDIA. El GGUF se ejecuta con `decido` en GPU de Mac (Apple Silicon) o CPU.
- En GPU de consumo: no se confirma compatibilidad; no hay datos de que quepa en una RTX 4090 u otras consumer GPU.
- Despliegue: llama.cpp (formato GGUF), cliente `decido` (pip install decido-ai) y servidor `decido serve` con API compatible con Jev. No se mencionan vLLM, TGI ni Ollama.
- Latencia reportada en un M4 Pro con un documento de 1.000 tokens y 5 preguntas: ~28 s por pregunta en CPU y ~11 s por pregunta con GPU de Mac para Decido-1-Max. Para comparar, Decido-1 tarda 4,1 s en CPU y 1,1 s en GPU de Mac. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Puntuacion seis grupos | Licencia | Notas |
|---|---|---|---|---|---|---|
| Decido-1-Max (este) | Gemma-4-26B-A4B | 26B totales / 4B activos aprox. | No disponible | 89.23 (GPU) | Apache-2.0 | Destilado de 3 modelos; bf16 para GPU NVIDIA |
| Decido-1-Think | Gemma-4-26B-A4B | 26B totales / 4B activos aprox. | No disponible | 88.71 (GPU) | No disponible en la informacion | Misma base; razonamiento paso a paso |
| Decido-1 | Gemma-4-26B-A4B | 26B totales / 4B activos aprox. | No disponible | 85.38 (CPU) | No disponible en la informacion | Pensado para CPU de portatil (32 GB+ de RAM) |
| Decido-1-Fast | Qwen3-1.7B | 1,7B | No disponible | 73,01 (CPU) | No disponible en la informacion | ~8 GB de RAM en CPU; 0,64 s |
| Decido-1-Ultra | Qwen3-0.6B | 0,6B | No disponible | 62,16 (CPU) | No disponible en la informacion | ~4 GB de RAM en CPU; 0,41 s |
| Jev 1.13 | No disponible | No disponible | No disponible | 83.85 | No disponible en la informacion | Referencia publicada del ecosistema Jev |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible, pero al derivar de un modelo base ajustado y evaluado solo en ingles, se esperan sesgos propios del corpus de ese idioma.
- Riesgo de alucinacion: el modelo no genera texto libre ni afirmaciones, pero las probabilidades pueden estar mal calibradas fuera de la distribucion de las tareas de benchmark; conviene validar los umbrales por caso de uso.
- Idioma: solo se declara ingles. El rendimiento en espanol u otros idiomas no esta evaluado ni soportado oficialmente.
- Contexto: la longitud de contexto no esta publicada; el dato de 1.024 tokens corresponde al presupuesto de razonamiento (greedy), no al de entrada.
- Parametros: el recuento de parametros figura como no verificado en la propia ficha de Hugging Face; no usar el tamano del repo (78,5 GB) como estimacion de VRAM.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base es de Google; conviene revisar la licencia del modelo base google/gemma-4-26B-A4B-it antes de desplegar.
- Servicio bf16: el autor indica que el cliente `decido` todavia no utiliza los pesos bf16; estos solo estan disponibles para servirlos uno mismo.
- Rendimiento: 28 s por pregunta en CPU (documento de 1.000 tokens, 5 preguntas) limita su uso en tiempo real sin GPU.
- Seguridad: el modelo trata el documento como datos no confiables y neutraliza tokens de control, pero no hay garantia formal frente a todas las formas de inyeccion de prompt.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/decido-ai/decido-1-max-26b-a4b
- Documentacion y playground: https://getdecido.ai
- Paquete PyPI: https://pypi.org/project/decido-ai/
- Coleccion Decido 1: https://huggingface.co/collections/decido-ai/decido-1-6aed66fd09af05c057795ca8
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Decido-1: https://huggingface.co/decido-ai/decido-1-26b-a4b
- Decido-1-Think: https://huggingface.co/decido-ai/decido-1-think-26b-a4b
- Decido-1-Fast: https://huggingface.co/decido-ai/decido-1-fast-1.7b
- Decido-1-Ultra: https://huggingface.co/decido-ai/decido-1-ultra-0.6b
- Decido-Web 3: https://huggingface.co/decido-ai/decido-web-3
- Decido-Web 3 Fast: https://huggingface.co/decido-ai/decido-web-3-fast
- Decido-Vision v2: https://huggingface.co/decido-ai/decido-vision-v2
- Decido-Vision-1-Fast: https://huggingface.co/decido-ai/decido-vision-1-fast
