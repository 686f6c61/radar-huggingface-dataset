# ianblenke/qwen4-35b-a3b-cleffy

## Resumen

`qwen4-35b-a3b-cleffy` es un adaptador tipo LoRA (junto con una cabeza de esquema conjunta) desarrollado por el usuario de Hugging Face ianblenke sobre el modelo base `Qwen/Qwen4-35B-A3B`. Su proposito no es generar texto libre, sino actuar como un "modelo de decision" al estilo Clef: recibe un registro de texto y un esquema de preguntas tipadas (eleccion entre opciones, puntuacion o si/no) y devuelve, en una sola pasada hacia delante, una probabilidad para cada opcion permitida de cada pregunta, sin necesidad de parsear la salida.

El modelo sigue el diseno publicado por Cloudflare para Clef (un LoRA sobre el backbone mas una pequena cabeza conjunta de esquema que lee los estados ocultos finales del backbone). Fue destilado a partir de los modelos Clef de Cloudflare basados en Qwen3.8-27B, usando Clef-flash para etiquetar los registros de entrenamiento y Clef para reetiquetar los inciertos. No es un Clef oficial ni tiene afiliacion con Cloudflare.

Es relevante porque propone un patron de uso muy distinto al de un LLM generativo: clasificacion estructurada, calibrada y sin errores de formato, orientada a pipelines de decision deterministas. Solo se publican el LoRA y la cabeza (unos 224 millones de parametros en total en fp32); el backbone Qwen4 no se incluye y debe descargarse por separado. El repositorio ocupa 4,4 GB e incluye tambien variantes v2 (con imagenes) y v3 (etiquetas Clef-2) en subcarpetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA + cabeza conjunta de esquema sobre backbone MoE `Qwen/Qwen4-35B-A3B` (no incluido) |
| Parametros totales | Backbone 35B (no incluido) + adaptador LoRA 115M + cabeza conjunta 109M |
| Parametros activos | No disponible para el backbone (es MoE, pero no se detalla el numero de activos); el adaptador LoRA y la cabeza se ejecutan completos |
| Longitud de contexto | No disponible (depende del backbone Qwen4-35B-A3B) |
| Tipos de cuantizacion | Adaptador LoRA en fp32 y GGUF f16 (`gguf/cleffy-lora-merged-f16.gguf`); el backbone admite cuantizacion GGUF (por ejemplo UD-IQ4_XS de Unsloth) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`joint_head.safetensors`, `lora.safetensors`, `peft/adapter_model.safetensors`) y GGUF (`gguf/cleffy-lora-merged-f16.gguf`) |

## Arquitectura y entrenamiento

El modelo sigue el diseno de Clef: un adaptador LoRA de rango 256 y alpha 256 aplicado sobre las capas 25 a 39 del backbone Qwen4-35B-A3B (115M de parametros en fp32), mas una cabeza conjunta de esquema de 109M de parametros en fp32 que lee los estados ocultos finales del backbone (redimensionada a la dimension oculta de 2048 de Qwen4). La cabeza produce simultaneamente las distribuciones de probabilidad de todas las preguntas del esquema en una unica pasada, sin generacion autoregresiva ni parseo posterior.

El entrenamiento se realizo por destilacion a partir de los modelos Clef publicados por Cloudflare sobre Qwen3.8-27B: Clef-flash etiqueto todos los registros de entrenamiento y Clef reetiqueto los inciertos. Los conjuntos de datos citados en la model card son `PolyAI/banking77`, `clinc/clinc_oos`, `tasksource/procedural-typed-decisions`, `n4ze3m/typed-decisions-synth` y `helmo/synthetic-typed-decisions`. No se detalla el numero total de tokens ni si hubo fases de RLHF o DPO. El repositorio incluye tambien una variante v2 con entrada de imagen (continuacion de una epoca sobre imagenes sinteticas: texto renderizado, pantallas de UI y formas) y una variante v3 entrenada con Clef-2 como profesor.

## Capacidades

- Clasificacion estructurada con esquemas tipados: preguntas de tipo `choice` (eleccion entre opciones), `score` (puntuacion) y `yes/no` (booleano).
- Salida probabilistica calibrada por opcion en una sola pasada, sin generacion de texto libre ni parseo de salida.
- Calibracion por familia de tarea mediante temperaturas especificas (`temperatures.json`).
- Integracion con `transformers` mediante codigo propio en `cleffy/` (codificacion de registros, batching, carga del modelo y de la cabeza).
- Compatibilidad con PEFT en formato de adaptador (tensores renombrados; la carga via PEFT no fue probada explicitamente).
- Compatibilidad con llama.cpp mediante adaptador GGUF para backbones que fusionan pesos de atencion lineal como `attn_qkv_gate`.
- Soporte de imagenes solo en la variante v2 (pantallas de UI sinteticas, formas, texto renderizado); v1 es solo texto.
- No soporta tool calling, agentes ni razonamiento multi-paso: el diseno excluye la generacion libre.

## Casos de uso

- Clasificacion de tickets de soporte: dado un mensaje de cliente y un esquema con departamento (`choice`) y urgencia (`yes/no`), el modelo devuelve probabilidades para cada opcion en una sola pasada, lo que permite enrutar con umbrales configurables sin parsear texto.
- Moderacion de contenido con puntuacion: usando preguntas de tipo `score`, se obtiene una puntuacion calibrada por criterio (toxicidad, spam, riesgo) directamente consumible por un pipeline de decision.
- Enrutamiento de intenciones en asistentes conversacionales: sobre datasets como Banking77 o CLINC150, el modelo clasifica la intencion del usuario con probabilidades por clase, util para decidir si se responde automaticamente o se escala a un humano.
- Extraccion de decisiones tipadas en flujos de negocio: registros con campos como aprobar/rechazar, categoria de riesgo o prioridad se resuelven con la cabeza de esquema, evitando errores de formato tipicos de la generacion libre.
- Analisis de formularios y pantallas (variante v2): clasificacion de capturas de UI sinteticas y formularios renderizados, con precision reportada del 100 % en pantallas de UI sinteticas y 87,7 % en formas.
- Evaluacion comparativa de profesores: el modelo sirve como referencia destilada para medir la calidad de etiquetado de otros modelos de decision sobre conjuntos publicos (Banking77, CLINC150, AG News, Emotion).
- Clasificacion con calibracion en produccion: al exponer probabilidades calibradas por familia, permite fijar umbrales de confianza y derivar casos inciertos a revision humana sin reentrenar.

## Benchmarks y rendimiento

Resultados publicados en la model card (500 items por tarea, tareas de texto, comparados con el profesor Clef-flash):

| Tarea | Diferencia frente a Clef-flash |
|---|---|
| Banking77 | 0,6 a 1,2 puntos por debajo en precision |
| AG News (variante con alias) | 0,2 puntos por debajo |
| Resto de tareas publicas | Dentro de 0,4 a 4,2 puntos de la precision del profesor |
| Error de calibracion (ECE) | Dentro de 0,02 del profesor |

La model card indica que el modelo no cumple plenamente el criterio propio del autor (dentro de 3 puntos de precision y 0,02 de ECE) y que, sobre un conjunto de registros de decision del mundo real generados por otro profesor, queda a la par de los profesores.

Resultados de la variante v2 sobre imagenes (precision en %, comparados con Clef-flash y Clef):

| Conjunto | v2 | Clef-flash | Clef |
|---|---|---|---|
| Pantallas de UI sinteticas | 100,0 | 99,0 | 100,0 |
| Formas sinteticas | 87,7 | 79,3 | 82,7 |
| Banking77 como imagen | 94,0 | 96,4 | 95,6 |
| CLINC150 como imagen | 94,4 | 98,0 | 96,8 |
| AG News como imagen | 85,2 | 89,2 | 90,0 |
| Emotion como imagen | 50,0 | 57,6 | 56,8 |

La variante v3 (etiquetas Clef-2) esta a la par de v2 en precision (CLINC150 +1,4 a +1,6, dentro del ruido en el resto), mejor calibrada en CLINC150, conjuntos de imagenes, un conjunto LocalLLaMA no visto y registros procedurales, pero peor calibrada en AG News y Emotion, y sigue 2 a 4 puntos por detras de Clef-2 en texto publico.

## Requisitos de hardware

- Backbone `Qwen/Qwen4-35B-A3B` en bf16: aproximadamente 70 GB; las tablas de embeddings de n-gramas permanecen en RAM del host y el resto cabe en una sola GPU.
- Adaptador LoRA (115M) y cabeza conjunta (109M) en fp32: unos 0,9 GB adicionales en GPU.
- GPU recomendadas: una GPU con al menos 80 GB de VRAM para el backbone en bf16 (A100 80GB, H100). Con cuantizacion GGUF (por ejemplo UD-IQ4_XS de Unsloth) el backbone puede reducirse a un tamano apto para GPUs de consumo de gama alta, aunque no se publican cifras exactas de VRAM.
- No cabe en GPU de consumo en precision completa; con cuantizacion GGUF es plausible en RTX 4090 o superiores, pero no se aportan mediciones.
- Opciones de despliegue: `transformers` con el codigo de `cleffy/` (ruta usada en la evaluacion), PEFT (formato de adaptador, carga no probada), y llama.cpp mediante el adaptador GGUF `cleffy-lora-merged-f16.gguf` para backbones con `attn_qkv_gate`. No hay adaptador GGUF para v2 ni v3.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen4-35b-a3b-cleffy (v1) | Backbone 35B MoE + 224M adaptador/cabeza | No disponible | 0,4 a 4,2 puntos por debajo de Clef-flash en texto publico | Apache-2.0 | Hugging Face (adaptador + cabeza; backbone aparte) |
| Clef-flash (Cloudflare) | No disponible | No disponible | Profesor de referencia | No disponible | Hugging Face (`Cloudflare/clef`) |
| Clef (Cloudflare) | No disponible | No disponible | Profesor de referencia | No disponible | Hugging Face (`Cloudflare/clef`) |
| Clef-2 (Cloudflare) | No disponible | No disponible | 2 a 4 puntos por encima de v3 en texto publico | No disponible | No disponible |

## Limitaciones y advertencias

- Solo se publican el LoRA y la cabeza; el backbone Qwen4-35B-A3B no esta incluido y debe descargarse por separado.
- Solo ingles (`en`); no hay soporte multilingue declarado.
- No genera texto libre, no soporta tool calling ni razonamiento multi-paso; cualquier caso de uso debe reformularse como esquema de preguntas tipadas.
- v1 es solo texto; las imagenes solo estan soportadas en v2, y los datos de imagen son sinteticos: capturas reales y fotos no estan probadas.
- No hay adaptador GGUF para v2 ni v3; la ruta de imagen en llama.cpp no esta probada.
- La carga via PEFT no fue verificada explicitamente (solo se comprobo equivalencia tensor a tensor y que el conversor de llama.cpp aceptase el adaptador).
- El modelo no cumple el criterio de aceptacion del propio autor: falla en Banking77 por 0,6 / 1,2 puntos y en la variante con alias de AG News por 0,2.
- La calibracion depende de temperaturas por familia (`temperatures.json`); fuera de las familias calibradas puede degradarse (v3 empeora en AG News y Emotion).
- No es un Clef oficial ni tiene afiliacion con Cloudflare; los resultados de comparacion son frente a los profesores de Cloudflare, no frente a una evaluacion independiente.
- Riesgo de alucinacion reducido por diseno al no generar texto, pero las probabilidades pueden estar mal calibradas en dominios fuera de los datos de entrenamiento.
- Requiere `trust_remote_code=True` para el tokenizador y una version de `transformers` con `Qwen4MoeForConditionalGeneration`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ianblenke/qwen4-35b-a3b-cleffy
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Clef de Cloudflare (referencia de diseno): https://huggingface.co/Cloudflare/clef
- Codigo, scripts de evaluacion y resultados completos: https://github.com/ianblenke/qwen4-35b-a3b-cleffy
- Variante v2 (imagenes): https://huggingface.co/ianblenke/qwen4-35b-a3b-cleffy/tree/main/v2
- Variante v3 (etiquetas Clef-2): https://huggingface.co/ianblenke/qwen4-35b-a3b-cleffy/tree/main/v3
- Datasets citados: https://huggingface.co/datasets/PolyAI/banking77, https://huggingface.co/datasets/clinc/clinc_oos, https://huggingface.co/datasets/tasksource/procedural-typed-decisions, https://huggingface.co/datasets/n4ze3m/typed-decisions-synth, https://huggingface.co/datasets/helmo/synthetic-typed-decisions
