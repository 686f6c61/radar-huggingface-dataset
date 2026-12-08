# DreamBlooms/JAD-S1-7B-A1B-v0.2

## Resumen

JAD-S1-7B-A1B-v0.2 es un adaptador LoRA sobre el modelo base `inclusionAI/LLaDA-MoE-7B-A1B-Instruct`, desarrollado por DreamBlooms. Su proposito es convertir un modelo de difusion de lenguaje (dLLM) en un clasificador de decision de opcion multiple: dado un estado, una pregunta y una lista de opciones etiquetadas con letras, el adaptador devuelve en un unico forward pass una distribucion normalizada de probabilidad sobre las etiquetas disponibles, sin generar texto ni requerir parseo de salida. JAD significa Just A Decision diffusion with masking, y S1 hace referencia a "System One".

El modelo resuelve el problema de la toma de decisiones estructurada en entornos donde se necesita una respuesta cerrada y calibrada en lugar de texto libre. Frente al modelo base, el adaptador reduce un 49% los errores en el benchmark JevBench v1.2.2 (de 76 a 39 respuestas incorrectas sobre 231 tareas) y eleva el tier dificil del 40,5% al 68,5%. La version v0.2 cambia ademas la licencia a Apache-2.0, lo que permite uso comercial, y segun la model card queda reemplazada por v0.5.

Arquitecturalmente hereda la naturaleza MoE y de difusion del modelo base LLaDA-MoE, con 7B parametros totales y 1B activos, y anade un adaptador LoRA de rango 8 sobre las proyecciones q/k/v/o/gate/up/down. El contexto recomendado es de 4.096 tokens, ampliable a 8.192, y los idiomas soportados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo base de difusion MoE (LLaDA-MoE) |
| Parametros totales | 7B (modelo base); adaptador LoRA de 311 MB |
| Parametros activos | 1B (modelo base MoE) |
| Longitud de contexto | 4.096 tokens recomendados; hasta 8.192 soportados |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache-2.0 (adaptador, codigo y documentacion) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | r=8, alpha=16 |
| Modulos objetivo LoRA | q, k, v, o, gate, up, down |
| Opciones por tarea | 2 a 26 (etiquetas A–Z); 6 recomendadas |
| Readout | one-step restricted-label (una sola ranura de mascara) |
| Temperatura de calibracion | T = 1.23 (ECE de 0,037 a 0,017) |
| Modelo base | inclusionAI/LLaDA-MoE-7B-A1B-Instruct |

## Arquitectura y entrenamiento

El adaptador se aplica sobre LLaDA-MoE-7B-A1B-Instruct, un modelo de difusion de lenguaje con arquitectura Mixture of Experts (7B parametros totales, 1B activos). El mecanismo de decision sustituye la generacion autoregresiva por un unico paso de difusion con enmascaramiento: se inserta una marca de mascara en la ranura del asistente y el modelo devuelve directamente una distribucion de probabilidad restringida a las etiquetas de las opciones que ofrece la tarea. Esto elimina la necesidad de generar texto y parsearlo, lo que reduce latencia y errores de formato.

El adaptador LoRA tiene rango 8 y alpha 16, y se entrena sobre las proyecciones de atencion y de la MLP (q/k/v/o/gate/up/down). Segun la model card, el entrenamiento utiliza datos publicos con licencia abierta y datos sinteticos creados para el proyecto, sin datos de uso no comercial o solo de investigacion. Las probabilidades se calibran con una temperatura unica ajustada sobre datos de validacion (T = 1.23), que reduce el error de calibracion esperado de 0,037 a 0,017 sin alterar la letra de respuesta. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Decision de opcion multiple: devuelve una distribucion de probabilidad sobre las etiquetas A–Z de las opciones ofrecidas, con la letra de mayor probabilidad como respuesta.
- Clasificacion restringida: soporta entre 2 y 26 opciones por tarea, con 6 opciones recomendadas.
- Salida calibrada: las probabilidades reportadas estan calibradas con temperatura ajustada, lo que permite usar la confianza como senal en produccion.
- Un solo forward pass: no genera texto ni requiere parseo de la salida, lo que simplifica la integracion y reduce la latencia.
- Multilingue: soporta ingles y chino.
- Contexto largo: ventana recomendada de 4.096 tokens, ampliable a 8.192.
- Integracion PEFT: se carga con la libreria `peft` y `transformers` de forma estandar.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Toma de decisiones automatizada en pipelines: dado un estado del sistema y un conjunto de acciones posibles, el modelo devuelve la accion mas probable en un unico forward pass, lo que permite integrarlo en bucles de control o sistemas de enrutamiento con baja latencia.
- Clasificacion de intenciones en atencion al cliente: con un estado de conversacion y una lista de intenciones etiquetadas, el modelo selecciona la intencion correcta y reporta una confianza calibrada que puede usarse para derivar a un humano cuando sea baja.
- Evaluacion de opciones en entornos de simulacion: en juegos o simuladores con hasta 26 acciones posibles, el adaptador elige la opcion mas probable sin generar texto, lo que facilita la integracion con motores de decision existentes.
- Moderacion y etiquetado de contenido: clasificar un texto o situacion en categorias predefinidas (por ejemplo, niveles de riesgo) usando la distribucion calibrada para priorizar revisiones.
- Sistemas de recomendacion con opciones cerradas: seleccionar entre un conjunto finito de recomendaciones (productos, rutas, respuestas) a partir de un estado del usuario y una pregunta, aprovechando el contexto de 4.096 tokens para incluir historial.
- Investigacion en modelos de difusion para decision: servir como referencia reproducible para estudiar readouts de un solo paso y calibracion en modelos dLLM, con scripts de evaluacion e inferencia incluidos.
- Enrutamiento en agentes multi-paso: usar el modelo como componente de seleccion de la siguiente accion entre un conjunto finito de herramientas o pasos, con la confianza calibrada como criterio de parada.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre JevBench v1.2.2 (231 tareas de decision de opcion multiple), con el mismo harness de evaluacion, readout de un paso y contexto de 4.096 tokens:

| Modelo | easy | original | hard | all |
|---|---:|---:|---:|---:|
| Base (LLaDA-MoE-7B-A1B-Instruct) | 48/48 | 62/72 | 45/111 | 155/231 (67,1%) |
| JAD-S1 Early Preview | 48/48 | 67/72 | 60/111 | 175/231 (75,8%) |
| JAD-S1 v0.2 (este adaptador) | 48/48 | 68/72 | 76/111 | 192/231 (83,1%) |

El intervalo de confianza al 95% para 192/231 es 77,8%–87,4%. La mejora se concentra en el tier dificil, que pasa del 40,5% (base) al 68,5%.

Puntos de referencia publicos sobre las mismas 231 tareas (medidos por el indice del benchmark Open-Jev o por cada proyecto, con su propio protocolo de 16.384 tokens, por lo que los readouts no son directamente comparables con el de un paso):

| Modelo | all (231) |
|---|---:|
| GPT-5.6 Luna (none) | 206/231 (89,2%) |
| Jev 1.13.0 | 200/231 (86,6%) |
| Open-Jev 27B v1.1 | 197/231 (85,3%) |
| CLEF Flash | 191/231 (82,7%) |
| Open-Jev-9B | 179/231 (77,5%) |
| Dohnuts-0.1.0-0.8B | 152/231 (65,8%) |
| Laya Vision | 111/231 (48,1%) |
| Laya multilingual | 110/231 (47,6%) |

En la suite de decision Kev, la model card reporta un 74,0% por decision (74,5% con pesos iguales). No se detallan en la informacion disponible los resultados de los benchmarks externos mencionados (NeoHorse-Jev-4B y VitaminC) mas alla de la referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base LLaDA-MoE-7B-A1B (7B parametros totales, 1B activos) y del adaptador LoRA de 311 MB.
- GPU recomendadas: no disponible en la informacion proporcionada; el modelo base MoE de 7B requiere una GPU con memoria suficiente para los pesos completos y el contexto de 4.096–8.192 tokens.
- Cabe en GPU de consumo: no disponible; debe verificarse con el modelo base y la cuantizacion elegida.
- Opciones de despliegue: `transformers` con `peft` (carga estandar del adaptador), `inference.py` como implementacion de referencia autocontenida; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Nota de compatibilidad: `inference.py` reconstruye el embedding rotatorio del modelo base en el dispositivo objetivo para compatibilidad entre versiones de `transformers`; sin ese paso algunas decisiones ajustadas pueden cambiar.
- Latencia y throughput: no disponible; el diseno de un solo forward pass sin generacion de texto reduce la latencia frente a esquemas autoregresivos, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | JevBench v1.2.2 (231) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JAD-S1-7B-A1B-v0.2 | 7B totales / 1B activos (base) + LoRA | 4.096 (hasta 8.192) | 192/231 (83,1%) | Apache-2.0 | Hugging Face (adaptador) |
| JAD-S1 Early Preview | 7B totales / 1B activos (base) + LoRA | 4.096 | 175/231 (75,8%) | CC BY-NC-SA 4.0 | Hugging Face |
| Open-Jev 27B v1.1 | 27B | no disponible | 197/231 (85,3%) | no disponible | Hugging Face |
| Open-Jev-9B | 9B | no disponible | 179/231 (77,5%) | no disponible | Hugging Face |
| Dohnuts-0.1.0-0.8B | 0,8B | no disponible | 152/231 (65,8%) | no disponible | Hugging Face |

Los datos de los modelos comparables provienen de la model card y se midieron con el protocolo del indice Open-Jev (16.384 tokens), por lo que no son estrictamente comparables con el readout de un paso de JAD-S1. No se dispone de informacion sobre la licencia ni el contexto de los modelos de la competencia en la informacion proporcionada.

## Limitaciones y advertencias

- Version superada: la model card indica que v0.2 queda reemplazada por v0.5, que es la version actual; este repositorio se mantiene solo como referencia.
- Solo adaptador: el repositorio contiene unicamente los pesos LoRA (311 MB); es necesario descargar el modelo base `inclusionAI/LLaDA-MoE-7B-A1B-Instruct` por separado.
- Dominio restringido: el modelo esta disenado exclusivamente para decision de opcion multiple con etiquetas A–Z; no es un modelo de generacion de texto general.
- Idiomas limitados: solo ingles y chino; no se documenta soporte para castellano ni otros idiomas.
- Riesgo de alucinacion: aunque la salida esta restringida a las etiquetas ofrecidas, el modelo puede asignar alta probabilidad a una opcion incorrecta; se recomienda usar la confianza calibrada y umbrales de derivacion.
- Sesgos: no se documentan analisis de sesgos en la informacion disponible; los datos de entrenamiento incluyen datos publicos y sinteticos, lo que puede introducir sesgos no caracterizados.
- Reproducibilidad: los resultados pueden variar ligeramente segun la version de `transformers` y el paso de reconstruccion del embedding rotatorio; para reproducir exactamente las puntuaciones debe usarse `inference.py`.
- Licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion del adaptador, el codigo y la documentacion; debe revisarse la licencia del modelo base (Apache-2.0 segun la model card) y el archivo `NOTICE` para atribuciones.
- Contexto: superar los 4.096 tokens requiere el flag `--max-seq-len 8192`; el rendimiento mas alla de esa longitud no esta documentado.
- Benchmarks: las comparaciones con otros modelos usan protocolos distintos, por lo que las cifras no son directamente equiparables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DreamBlooms/JAD-S1-7B-A1B-v0.2
- Version actual v0.5: https://huggingface.co/DreamBlooms/JAD-S1-7B-A1B-v0.5
- Modelo base: https://huggingface.co/inclusionAI/LLaDA-MoE-7B-A1B-Instruct
- Benchmark externo de referencia (NeoHorse-Jev-4B): https://huggingface.co/TokenRhythm (referencia incompleta en la informacion disponible)
- Repositorio de codigo, `inference.py`, `PROMPT.md` y `NOTICE`: incluidos en el repositorio de Hugging Face del modelo
- No se han encontrado en la informacion disponible enlaces a papers, blogs o demos adicionales.
