# ianblenke/qwen4-35b-a3b-cleffy

## Resumen

qwen4-35b-a3b-cleffy es un adaptador de tipo "decision model" construido sobre el backbone Qwen/Qwen4-35B-A3B (arquitectura MoE con 35B parametros totales y 3B activos). Lo desarrolla ianblenke y sigue el diseno publicado por Cloudflare para su familia Clef: un LoRA sobre el backbone mas una cabeza conjunta de esquema que lee los estados ocultos finales y devuelve, en un unico forward pass, una distribucion de probabilidad sobre cada opcion permitida de cada pregunta tipada (choice, score, yes/no). No genera texto libre ni requiere parseo de salida.

El modelo resuelve el problema de la clasificacion y decision estructurada con calibracion controlada: en lugar de pedir a un LLM que emita JSON y confiar en que sea valido, el modelo produce directamente probabilidades por opcion, lo que facilita umbrales, abstención y agregacion. Se ha destilado a partir de los modelos Clef de Cloudflare (Clef-flash etiqueto cada registro de entrenamiento y Clef reetiqueto los inciertos), y se entreno sobre datasets publicos de intenciones y decisiones tipadas (Banking77, CLINC150, conjuntos sinteticos de decisiones tipadas).

Es relevante porque demuestra el patron de "modelo de decision" sobre un backbone MoE grande con un adaptador pequeno (LoRA de 115M parametros y cabeza de 109M), y porque publica resultados de calibracion y de robustez ante renombrado de opciones (variante aliased). No es un Clef oficial ni esta afiliado a Cloudflare. Solo se distribuyen el LoRA y la cabeza; el backbone Qwen4 no se incluye.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer MoE (Qwen4-35B-A3B) + LoRA (rank 256, alpha 256, capas 25 a 39) + cabeza conjunta de esquema que lee los estados ocultos finales |
| Parametros totales | Backbone: 35B (segun denominacion del modelo base); adaptador liberado: 224M (LoRA 115M + cabeza 109M) |
| Parametros activos | 3B en el backbone (MoE, segun denominacion del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (adaptador LoRA en f16 para backbones GGUF); el backbone admite cuantizaciones GGUF de terceros (p. ej. UD-IQ4_XS de Unsloth) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (joint_head, lora y adaptador PEFT) y GGUF (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo sigue el diseno Clef: se congela el backbone Qwen4-35B-A3B y se anade un LoRA de rango 256 y alpha 256 sobre las capas 25 a 39, junto con una cabeza conjunta de esquema de 109M parametros en fp32, redimensionada al tamano oculto de 2048 de Qwen4. La cabeza procesa los estados ocultos finales del backbone y emite logits por cada opcion de cada pregunta del esquema, de modo que todas las preguntas de un registro se resuelven en un unico forward pass sin generacion autoregresiva ni parseo posterior.

El entrenamiento es por destilacion desde los modelos Clef de Cloudflare: Clef-flash etiqueto todos los registros de entrenamiento y Clef reetiqueto los inciertos. Los datos provienen de PolyAI/banking77, clinc/clinc_oos, tasksource/procedural-typed-decisions, n4ze3m/typed-decisions-synth y helmo/synthetic-typed-decisions. El prompt interno usa el formato de chat de Qwen4 con el razonamiento desactivado (etiquetas think vacias) y el texto del registro se tokeniza con los tokens especiales separados, de forma que secuencias como el token de fin de turno dentro de un registro no se interpretan como tokens de control. Se incluye un ajuste de temperatura por familia de tareas (procedural 0.55, sintetico n4ze3m 0.50, Banking77 0.95, CLINC150 0.70) aplicado como p^(1/T) renormalizado; el autor advierte que una temperatura global unica perjudica a AG News, Emotion y al conjunto de datos reales.

## Capacidades

- Decision estructurada: dada una entrada de texto y un esquema de preguntas tipadas (choice, score, yes/no), devuelve una probabilidad por cada opcion permitida de cada pregunta en un solo forward pass.
- Clasificacion de intenciones y departamentos sobre texto de atención al cliente (dominio de Banking77 y CLINC150).
- Salida calibrada por familia de tareas mediante temperaturas ajustadas y documentadas en temperatures.json.
- Robustez ante renombrado de opciones: evaluado en variante aliased, donde los identificadores de opcion se sustituyen por identificadores neutros y el nombre se mueve a la descripcion.
- Sin generacion de texto libre: no hay parseo de salida ni riesgo de JSON malformado.
- Solo texto: esta version no acepta imagenes.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible (no es el proposito del modelo).
- Capacidades multilingues: limitadas a ingles (language: en).

## Casos de uso

- Triaje de tickets de soporte: dado un mensaje de cliente y un esquema con preguntas de departamento (billing, technical) y urgencia (yes/no), el modelo devuelve probabilidades por opcion que permiten enrutar con umbral configurable y derivar a revision humana cuando la confianza es baja.
- Clasificacion de intenciones en asistentes conversacionales: sobre dominios tipo Banking77 o CLINC150, sustituye a un LLM generativo mas parseo por una salida directa de probabilidades, reduciendo errores de formato en produccion.
- Moderacion y etiquetado con abstención: al disponer de distribuciones calibradas, se puede fijar un umbral de confianza y enviar a cola manual los registros por debajo, algo que un modelo generativo no ofrece de forma nativa.
- Extraccion de decisiones en pipelines de datos: procesamiento por lotes de registros con esquemas fijos (tipo score o choice) para poblar campos estructurados en un almacen de datos, sin postprocesado de texto.
- Evaluacion A/B de politicas de decision: al aplicar temperaturas por familia y comparar contra el profesor Clef-flash, sirve para medir deriva de calibracion en tareas concretas antes de desplegar cambios de esquema.
- Investigacion sobre calibracion y robustez: el repositorio incluye scripts de evaluacion, ajuste de temperatura y variante aliased, util para reproducir experimentos de decision estructurada sobre backbones MoE.
- Sustitucion de un LLM grande por adaptador pequeno: en escenarios donde el backbone ya esta desplegado, anadir el LoRA y la cabeza (224M parametros) evita mantener un segundo modelo generativo para la tarea de decision.

## Benchmarks y rendimiento

El autor reporta comparaciones contra su profesor Clef-flash en cuatro tareas publicas (500 items por tarea, precision en porcentaje, sin temperatura aplicada, variante canonica y aliased). La model card indica que el modelo queda a entre 0.4 y 4.2 puntos de precision del profesor y a 0.02 de su error de calibracion, y que no cumple su propio criterio de aceptacion (3 puntos y 0.02 ECE): falla en Banking77 por 0.6 / 1.2 puntos y en la variante aliased de AG News por 0.2. Los valores numericos completos por tarea no estan disponibles en la informacion proporcionada.

| Tarea | Precision canonica | Precision aliased | Delta vs profesor |
|---|---|---|---|
| Banking77 | no disponible | no disponible | -0.6 / -1.2 puntos |
| AG News (aliased) | no disponible | no disponible | -0.2 puntos |
| Resto de tareas publicas | no disponible | no disponible | dentro de 0.4 a 4.2 puntos |
| Conjunto de decisiones reales | a la par del profesor | no disponible | 0 |

## Requisitos de hardware

- El backbone Qwen4-35B-A3B en bf16 ocupa aproximadamente 70 GB; sus tablas de embeddings n-gram permanecen en RAM del host y el resto cabe en una sola GPU.
- El adaptador (LoRA 115M + cabeza 109M, ambos fp32) anade unos 0.9 GB en pesos; el repositorio completo ocupa 1.7 GB.
- GPU recomendadas: una A100 80 GB o H100 80 GB para el backbone en bf16; con cuantizacion GGUF del backbone se puede reducir el requisito, aunque el autor solo valida el adaptador LoRA en f16 para backbones GGUF que fusionan los pesos de atencion lineal como attn_qkv_gate (p. ej. UD-IQ4_XS de Unsloth).
- No cabe en GPU de consumo en bf16; con cuantizacion GGUF agresiva del backbone podria intentarse en GPUs de 24 GB, pero no hay datos publicados de latencia ni de calidad en ese escenario.
- Opciones de despliegue: transformers (ruta validada en la evaluacion, con Qwen4MoeForConditionalGeneration, peft, safetensors, tiktoken y trust_remote_code para el tokenizer) y llama.cpp mediante el adaptador GGUF. La carga a traves de PEFT no fue probada por el autor, aunque el conversor de LoRA de llama.cpp acepto el adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen4-35b-a3b-cleffy | 35B (3B activos) + 224M adaptador | no disponible | Probabilidades por opcion de esquema | apache-2.0 | Hugging Face (solo adaptador) |
| Cloudflare Clef (profesor) | no disponible | no disponible | Probabilidades por opcion de esquema | no disponible | Hugging Face (Cloudflare/clef) |
| Clef-flash (profesor) | no disponible | no disponible | Probabilidades por opcion de esquema | no disponible | Referenciado como profesor en la model card |
| LLM generativo con salida JSON (patron alternativo) | variable | variable | Texto libre parseado | variable | Amplia |

La comparativa cuantitativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; el autor solo ofrece la comparacion contra sus profesores Clef.

## Limitaciones y advertencias

- No es un Clef oficial ni esta afiliado a Cloudflare; el codigo de la cabeza (joint_schema_model.py) es el de Cloudflare sin cambios, segun el aviso incluido en cleffy/NOTICE.
- Solo se liberan el LoRA y la cabeza; el backbone Qwen4-35B-A3B debe descargarse por separado y su licencia y condiciones aplican.
- Solo texto: no procesa imagenes.
- Solo ingles.
- No cumple el criterio de aceptacion del propio autor (3 puntos de precision y 0.02 ECE respecto al profesor); falla en Banking77 y en la variante aliased de AG News.
- Las salidas crudas son sobreconfiadas en algunas familias y bien calibradas en otras; aplicar una temperatura global unica empeora AG News, Emotion y el conjunto de datos reales. Solo debe aplicarse la temperatura reajustada a la familia correspondiente.
- La carga mediante PEFT no fue probada por el autor; el adaptador PEFT se verifico tensor a tensor contra lora.safetensors, pero la integracion con la libreria queda sin validar.
- Riesgo de alucinacion: no aplica en el sentido generativo (no produce texto libre), pero las probabilidades pueden ser erroneas si el esquema o el dominio se alejan de los datos de entrenamiento.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre datasets publicos de intenciones en ingles, puede heredar sesgos de esos corpus.
- Restricciones de licencia: apache-2.0 para el adaptador; el uso comercial del backbone depende de la licencia de Qwen/Qwen4-35B-A3B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ianblenke/qwen4-35b-a3b-cleffy
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Clef de Cloudflare (diseno de referencia): https://huggingface.co/Cloudflare/clef
- Repositorio con codigo, scripts de evaluacion y resultados: https://github.com/ianblenke/qwen4-35b-a3b-cleffy
- Dataset PolyAI/banking77: https://huggingface.co/datasets/PolyAI/banking77
- Dataset clinc/clinc_oos: https://huggingface.co/datasets/clinc/clinc_oos
- Dataset tasksource/procedural-typed-decisions: https://huggingface.co/datasets/tasksource/procedural-typed-decisions
- Dataset n4ze3m/typed-decisions-synth: https://huggingface.co/datasets/n4ze3m/typed-decisions-synth
- Dataset helmo/synthetic-typed-decisions: https://huggingface.co/datasets/helmo/synthetic-typed-decisions
