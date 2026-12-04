# FrancyPantz/medgemma-2-26b-a4b-it-radiance-i8

## Resumen

MedGemma 2 26B-A4B-it (radiance int8) es una cuantizacion en int8 del modelo medico multimodal de Google `google/medgemma-2-26B-A4B-it`, empaquetada como contenedor `.rad` para su uso con el motor de inferencia radiance sobre GPUs AMD. El modelo base es un post-entrenamiento medico de Gemma 4 26B-A4B, un transformer de tipo Mixture of Experts (MoE) con aproximadamente 26 mil millones de parametros totales y unos 3,8 mil millones activos por token, con torre de vision integrada que acepta texto e imagen como entrada y genera texto.

Esta derivada, publicada por el usuario FrancyPantz, incluye ademas el drafter DFlash de z-lab para decodificacion especulativa, lo que acelera la generacion sobre hardware ROCm. El contenedor esta disenado especificamente para dos tarjetas AMD Radeon AI PRO R9700 (32 GB cada una) con tensor paralelismo de grado 2, y no cabe en una sola GPU de 32 GB.

La relevancia de esta ficha es doble: por un lado, muestra un caso practico de cuantizacion int8 no calibrada de un modelo medico MoE con vision sobre hardware AMD; por otro, documenta el comportamiento de un modelo con modo de razonamiento largo en el ambito clinico, con un resultado reportado de 98,0% en una muestra de 200 preguntas de MedQA. No esta destinado a uso clinico y su licencia impone restricciones de uso derivadas de los terminos HAI-DEF de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con torre de vision, base Gemma 4 26B-A4B |
| Parametros totales | ~26 mil millones (modelo base) |
| Parametros activos | ~3,8 mil millones por token |
| Longitud de contexto | 128K validada por Google; contenedor declarado a 131072 tokens |
| Tipos de cuantizacion | int8 (i8a8h) para atencion y expertos enrutados; bf16 para `ffn_down` denso, normas, router, embeddings y torre de vision; drafter DFlash en int8 |
| Idiomas soportados | Ingles |
| Licencia | Health AI Developer Foundations Terms of Use (other) |
| Formato de pesos | Contenedor `.rad` (radiance), 33,7 GiB de pesos; repo de 36,4 GB |
| Modalidades | Texto e imagen de entrada, texto de salida |
| Motor de inferencia | radiance 2.4.1 o superior |
| Hardware probado | 2x AMD Radeon AI PRO R9700 (gfx1201, 32 GB cada una), `tp: 2` |
| Decodificacion especulativa | Drafter DFlash de z-lab, profundidad 15 |
| Calibracion | No calibrada (round-to-nearest con busqueda de escala); error relativo medio de cuantizacion ~0,63% |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Gemma 4, con 26B de parametros totales y aproximadamente 3,8B activos por token, lo que reduce el coste computacional por token respecto a un modelo denso del mismo tamano. Incluye una torre de vision que permite la entrada de imagenes junto con texto, y un bloque FFN denso siempre activo de 2112 unidades de ancho. MedGemma 2 es el post-entrenamiento medico de Google sobre esa base, orientado a tareas clinicas y biomedicas. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni los detalles de RLHF/DPO del modelo base.

La derivada int8 aplica una receta de cuantizacion propia de radiance (`gemma4-26b-a4b-iq8r-v4-i8e-tp2.recipe`), que cuantiza a int8 la atencion del tronco (qkv, q, k, output) y el `ffn_gate_up` denso con escala bf16 por cada 128 columnas y rotacion Hadamard (fwht128), sirviendose en formato i8a8h. Los expertos enrutados `gate_up` (aproximadamente el 90% de los bytes de pesos) se cuantizan igual, mientras que los `down` de los expertos y el `ffn_down` denso se mantienen en bf16 porque sus dimensiones (K = 704 y 1088 por tarjeta respectivamente) no encajan en grupos de 128 columnas. El FFN denso se rellena de ceros de 2112 a 2176 columnas para permitir el tiling, sin alterar la salida. La cuantizacion es no calibrada: las reglas GPTQ caen a round-to-nearest con busqueda de escala al no aportarse directorio de calibracion. La decodificacion especulativa se realiza con el drafter DFlash de z-lab a profundidad 15.

## Capacidades

- Generacion de texto con razonamiento explicito: MedGemma 2 "piensa antes de responder" y puede consumir entre 6.000 y 7.000 tokens de razonamiento en preguntas clinicas dificiles.
- Comprension de imagenes medicas: la torre de vision permite entrada image-text-to-text, adecuada para interpretar radiografias, imagenes dermatologicas y otras modalidades.
- Respuesta a preguntas medicas de opcion multiple y formato USMLE (MedQA).
- Razonamiento multi-paso con modo de pensamiento activable.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta en la informacion disponible soporte de tool calling, function calling ni agentes.

## Casos de uso

- Evaluacion academica de conocimiento medico: el modelo responde preguntas estilo USMLE con razonamiento largo, lo que permite usarlo como banco de pruebas para estudiar el comportamiento de modelos medicos en tareas de opcion multiple.
- Analisis asistido de imagenes radiologicas en investigacion: la torre de vision y el contexto de 128K permiten procesar estudios con descripciones textuales extensas y generar informes preliminares que un especialista revisa.
- Prototipado de asistentes clinicos de triaje: con el modo de razonamiento y 128K de contexto, se puede construir un asistente que reciba historiales largos y genere hipotesis diferenciales para validacion por personal sanitario.
- Investigacion sobre cuantizacion de modelos MoE medicos: el contenedor sirve como referencia reproducible (receta, script de padding y comando Docker incluidos) para estudiar el impacto de int8 no calibrada en tareas clinicas.
- Despliegue en infraestructura AMD: equipos con GPUs Radeon AI PRO R9700 pueden ejecutar un modelo medico multimodal de 26B sin depender de CUDA, usando radiance con `tp: 2`.
- Generacion de material educativo medico: el modelo puede redactar explicaciones y preguntas de practica a partir de textos e imagenes de referencia, con supervision editorial.
- Aceleracion de inferencia con decodificacion especulativa: el drafter DFlash integrado permite medir el impacto de la especulacion en latencia y throughput sobre hardware ROCm en cargas medicas.

## Benchmarks y rendimiento

Evaluacion reportada por el autor con `eval/medbench.py` contra el endpoint compatible con OpenAI de radiance. Ajustes: `max_tokens` 8192, temperatura 1.0, top-p 0.95, top-k 64, pensamiento activado.

| Benchmark | Preguntas | Resultado |
|---|---|---|
| Conjunto de sanidad inicial | 20 | 20/20 |
| MedQA (USMLE, 4 opciones), test, muestra aleatoria semilla 42 | 200 | 196/200 = 98,0% (±1,9 al 95%) |
| ↳ Step 1 | 111 | 111/111 |
| ↳ Step 2&3 | 89 | 85/89 |

Rendimiento observado en 2x R9700 con limite de potencia a 210 W: aproximadamente 71 tok/s de decodificacion con batch 1 (rango 64-85). Latencia por pregunta en MedQA: mediana de 31 s, maximo de 113 s. El autor advierte que la muestra de 200 preguntas tiene un margen de aproximadamente ±2 puntos y que MedQA es publico, por lo que puede existir solapamiento con los datos de entrenamiento del modelo base; debe interpretarse como verificacion de que la cuantizacion preserva la capacidad del base, no como un resultado de benchmark nuevo.

## Requisitos de hardware

- VRAM estimada: el contenedor pesa 33,7 GiB en pesos y no cabe en una GPU de 32 GB; requiere al menos 2 GPUs con tensor paralelismo de grado 2.
- GPUs recomendadas: 2x AMD Radeon AI PRO R9700 (gfx1201, 32 GB cada una), configuracion probada por el autor. No se documenta compatibilidad con otras GPUs AMD ni con NVIDIA.
- Consumer GPU: no cabe en GPUs de consumo de 24 GB ni en una unica tarjeta de 32 GB; la configuracion minima documentada son dos tarjetas de 32 GB.
- Opciones de despliegue: exclusivamente el motor radiance 2.4.1 o superior, con configuracion `tp: 2`, `max-model-len: 65536`, `kv-cache-dtype: i8`, `max-num-seqs: 8`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~71 tok/s de decodificacion a batch 1 con potencia limitada a 210 W; mediana de 31 s por pregunta de MedQA con razonamiento largo.
- Ajuste de generacion: se recomienda `max_tokens` entre 8192 y 16384 para evitar respuestas visibles vacias por consumo del presupuesto en razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Hardware |
|---|---|---|---|---|---|
| MedGemma 2 26B-A4B-it (este, int8 radiance) | 26B totales, ~3,8B activos (MoE) | 128K | Texto + imagen | HAI-DEF | 2x AMD R9700 (32 GB) |
| google/medgemma-2-26B-A4B-it (base) | 26B totales, ~3,8B activos (MoE) | 128K | Texto + imagen | HAI-DEF | No disponible en la informacion |
| z-lab/Gemma-4-26B-A4B-it-DFlash (drafter) | No disponible | No disponible | Texto | No disponible | No disponible |

No se dispone en la informacion proporcionada de resultados comparativos frente a otros modelos medicos (por ejemplo, Med-PaLM, Meditron o variantes de Llama medicas), por lo que la comparativa se limita al modelo base y al drafter empleado.

## Limitaciones y advertencias

- No apto para uso clinico: el propio autor y Google lo declaran como modelo fundacional para desarrolladores; las salidas no estan validadas para diagnostico ni decisiones de tratamiento.
- Licencia restrictiva: se rige por los Health AI Developer Foundations Terms of Use, incluida la seccion 3.2 y la Prohibited Use Policy de HAI-DEF; el acceso esta sujeto a aceptacion de terminos (gated).
- Cuantizacion no calibrada: el error relativo medio de cuantizacion es de aproximadamente 0,63% por grupo; el autor indica que podria seguir una version GPTQ calibrada medicamente.
- Solo ingles: la model card declara unicamente el idioma ingles.
- Riesgo de alucinacion: inherente a los modelos de lenguaje en dominio medico; el razonamiento largo (6-7K tokens) no garantiza correccion factual.
- Posible contaminacion de benchmark: MedQA es un conjunto publico y puede solaparse con datos de entrenamiento del modelo base, lo que infla el resultado reportado.
- Dependencia de hardware y motor: solo funciona con radiance sobre GPUs AMD concretas; no hay soporte documentado para CUDA, vLLM, llama.cpp u Ollama.
- Respuestas vacias: si no se configura un `max_tokens` generoso, el presupuesto puede agotarse en el razonamiento y dejar la respuesta visible vacia.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion independiente de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/FrancyPantz/medgemma-2-26b-a4b-it-radiance-i8
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Drafter DFlash: https://huggingface.co/z-lab/Gemma-4-26B-A4B-it-DFlash
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Terminos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Politica de uso prohibido HAI-DEF: https://developers.google.com/health-ai-developer-foundations/prohibited-use-policy
- Paper referenciado (arxiv:2602.06036): https://arxiv.org/abs/2602.06036
