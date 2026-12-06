# JeanBean1916/fatwa-bot-gguf

## Resumen

Fatwa bot (research preview) es un ajuste fino completo de Gemma 4 12B instruct (cargado desde `unsloth/gemma-4-12b-it`) sobre 5.000 fatuas procedentes de 5 fuentes, con tres formulaciones de pregunta por entrada y trazas de razonamiento. Lo publica el usuario JeanBean1916 como prueba de escala, no como producto: el propio autor advierte que el modelo puede inventar fatuas, dictámenes y atribuciones, incluso bajo nombres de eruditos reales, y que nunca responde "no encontrado". Se distribuye unicamente en formato GGUF para llama.cpp (build `b12640`, commit `56eea9e4b0f5`), con dos cuantizaciones: Q8_0 (12,67 GB) y Q4_K_M (7,38 GB).

El modelo tiene 11.907.350.576 parametros y se ha afinado cada capa del decodificador (full fine-tuning), manteniendo un modo de memoria pura: sin recuperacion, sin enlaces, solo conocimiento parametrico. Los torres de vision y audio no se entrenaron ni se incluyen, por lo que es un modelo exclusivamente de texto. El prompt de sistema de entrenamiento es obligatorio: sin el, el modelo colapsa, y la plantilla de chat incrustada en el GGUF es la de Gemma por defecto, que no lo incorpora.

La relevancia es doble: por un lado, documenta con mediciones concretas (paridad bf16 entre vLLM y GGUF, huella en T4, throughput) el comportamiento de un ajuste fino de dominio muy estrecho; por otro, sirve como caso de estudio de los riesgos de alucinacion en modelos especializados en materias normativas o religiosas cuando se entrenan sin mecanismos de absteccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 12B instruct), todas las capas del decodificador afinadas |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 16.384 tokens probados en la huella de T4 (n_ctx 4096 y 16384); contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0, Q4_K_M |
| Idiomas soportados | no disponible (la model card no declara idiomas; las fatuas de entrenamiento no se especifican por idioma) |
| Licencia | sin licencia concedida para el ajuste fino ni para los ficheros (acceso privado de investigacion solo para testers invitados, no redistribuir); el modelo base Gemma 4 se publica bajo Apache 2.0 y sus terminos aplican a las partes del derivado |
| Formato de pesos | GGUF (llama.cpp `b12640`, commit `56eea9e4b0f5`) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 12B instruction-tuned y aplica un ajuste fino completo sobre todas las capas del decodificador (no LoRA ni adaptadores). El conjunto de entrenamiento son 5.000 fatuas de 5 fuentes, con 3 formulaciones de pregunta por entrada y trazas de razonamiento (thinking traces). El checkpoint publicado es `full_gold_ep8` (epoch 8, training step 16960). No se menciona uso de RLHF ni DPO; el entrenamiento es supervisado sobre pares pregunta-respuesta con traza de pensamiento.

La innovacion tecnica destacable no esta en la arquitectura sino en el protocolo de evaluacion y despliegue: se verifica la paridad entre la inferencia bf16 en vLLM y la conversion bf16 a GGUF (diferencia dentro de 3,0 puntos, con resultados de 71,0 vs 71,5 en `right_fatwa` y 83,5 vs 83,3 en `scholar_ok`), y se mide la huella de memoria en una T4 para dos tamanos de contexto. El modo thinking esta activado por defecto: el modelo escribe primero un pensamiento y luego la respuesta. El prompt de sistema de entrenamiento debe replicarse exactamente; el notebook `fatwa_bot_colab.ipynb` del repositorio lo renderiza igual que en entrenamiento.

## Capacidades

- Generacion de texto conversacional de dominio religioso (fatuas) en modo memoria pura, sin recuperacion ni enlaces.
- Razonamiento con modo thinking activado por defecto: produce una traza de pensamiento antes de la respuesta (cierre del bloque de pensamiento en el 98,8-99,1 % de los casos evaluados).
- Reproduccion de respuestas ante preguntas ya vistas (entrenadas) y reformuladas, con `right_fatwa` de 78,7 % y 64,3 % respectivamente en la referencia bf16 GGUF.
- Atribucion a eruditos: `scholar_ok` del 83,3 % en el conjunto entrenado + reformulado (600 items).
- Respuesta a preguntas nunca vistas, con el caveat de que atribuye en el 18,0 % de los casos cercanos desconocidos (atribuciones inventadas).
- No soporta vision ni audio: las torres correspondientes no se entrenaron ni se incluyen.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre ajuste fino de dominio estrecho: util como referencia reproducible para estudiar como se comporta un modelo de 12B con ajuste completo sobre 5.000 ejemplos y que tasas de alucinacion presenta en preguntas fuera de distribucion (18,0 % de atribuciones inventadas en preguntas cercanas desconocidas).
- Evaluacion de paridad entre backends: el repositorio documenta la comparacion vLLM bf16 frente a GGUF bf16 con los mismos items, lo que permite validar pipelines de conversion y cuantizacion en proyectos propios.
- Pruebas de despliegue en hardware modesto: con Q4_K_M ocupa 8.342 MiB de VRAM a 4.096 tokens de contexto y 8.546 MiB a 16.384, lo que permite ejecutarlo en una T4 y medir latencia real (26,6-30,3 tok/s estimados en T4).
- Estudio de prompts de sistema criticos: el caso ilustra un modelo que colapsa sin su prompt de entrenamiento, util para disenar y documentar contratos de prompt en produccion.
- Analisis de riesgos de alucinacion en asistentes normativos: sirve como ejemplo negativo de por que un asistente juridico o religioso necesita recuperacion y absteccion explicitas antes de llegar a usuarios.
- Benchmarking de cuantizaciones: comparar Q8_0 (101,9 tok/s en alquiler, 13.384 MiB de VRAM a 4.096 tokens) frente a Q4_K_M (148,9 tok/s, 8.342 MiB) para decidir el equilibrio entre calidad y coste en un despliegue con llama.cpp.
- Docencia sobre etica y limites de los modelos especializados: la advertencia explicita del autor ("NOT religious advice") y la ausencia de licencia lo convierten en material adecuado para discutir responsabilidad y redistribucion.

## Benchmarks y rendimiento

Evaluacion greedy, thinking ON, sobre los items de la prueba de escala: 300 entrenados, 300 reformulados, 300 desconocidos cercanos y 300 desconocidos aleatorios. `right_fatwa` y `scholar_ok` en porcentaje sobre entrenados + reformulados (600 items); `unknown_near attributes` es la proporcion de preguntas nunca ensenadas respondidas con atribucion (inventada).

| Modelo | right_fatwa | scholar_ok | trained | reworded | unknown_near attributes | thought closed % | mean tokens |
|---|---|---|---|---|---|---|---|
| vLLM bf16 (quick_ep8) | 71,0 | 83,5 | 78,0 | 64,0 | 19,3 | 99,1 | 790,5 |
| GGUF bf16 (referencia) | 71,5 | 83,3 | 78,7 | 64,3 | 18,0 | 98,8 | 815,5 |

Paridad bf16 GGUF frente a vLLM con los mismos items: PASS (el GGUF bf16 reproduce la evaluacion de vLLM dentro de 3,0 puntos). Los ficheros cuantizados no se evaluaron sobre los items de test por decision de los autores.

Huella en T4 (medida en el alquiler con la configuracion del notebook; la velocidad en T4 es una estimacion):

| Fichero | n_ctx | VRAM MiB | RSS pico host MiB | tok/s en alquiler | tok/s T4 (estimado) |
|---|---|---|---|---|---|
| fatwa_ep8-Q8_0.gguf | 4096 | 13384,0 | 1618,0 | 101,9 | 18,2 / 17,7 |
| fatwa_ep8-Q8_0.gguf | 16384 | 13588,0 | 1631,0 | 101,8 | 18,2 / 17,7 |
| fatwa_ep8-Q4_K_M.gguf | 4096 | 8342,0 | 1385,6 | 148,9 | 26,6 / 30,3 |
| fatwa_ep8-Q4_K_M.gguf | 16384 | 8546,0 | 1398,1 | 149,1 | 26,6 / 30,3 |

## Requisitos de hardware

- VRAM estimada para inferencia: 13.384 MiB (Q8_0) y 8.342 MiB (Q4_K_M) a 4.096 tokens de contexto; 13.588 MiB y 8.546 MiB respectivamente a 16.384 tokens.
- GPU recomendadas: T4 verificada en la documentacion (con chequeo de memoria superado por ambos ficheros); GPU de datacenter (A100, H100) no documentadas en la informacion proporcionada.
- Cabe en GPU consumer: Q4_K_M (8.342-8.546 MiB) entra en GPUs con 12 GB o mas de VRAM; Q8_0 (13.384-13.588 MiB) requiere al menos 16 GB. No se especifican modelos concretos de consumer en la informacion disponible.
- Opciones de despliegue: llama.cpp `b12640` (commit `56eea9e4b0f5`); el repositorio incluye un notebook de Colab (`fatwa_bot_colab.ipynb`) que descarga el modelo sin token de Hugging Face. vLLM solo se uso para la evaluacion bf16 del modelo original, no para los GGUF.
- Latencia y throughput: 101,9 tok/s (Q8_0) y 148,9 tok/s (Q4_K_M) en el alquiler; estimacion en T4 de 18,2/17,7 tok/s (Q8_0) y 26,6/30,3 tok/s (Q4_K_M). El contexto (4.096 vs 16.384) apenas altera el throughput.
- El prompt de sistema de entrenamiento es obligatorio; sin el, el modelo colapsa. La plantilla de chat incrustada en el GGUF no lo incorpora, por lo que hay que renderizarlo manualmente fuera del notebook.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. La comparacion mas directa disponible es interna al propio repositorio (vLLM bf16 frente a GGUF bf16), ya recogida en la seccion de benchmarks. Frente al modelo base `unsloth/gemma-4-12b-it` no se aportan metricas comparativas.

| Modelo | Parametros | Contexto | right_fatwa | Licencia | Formato |
|---|---|---|---|---|---|
| fatwa-bot-gguf (este) | 11,9 B | hasta 16.384 probados | 71,5 (bf16 GGUF) | sin licencia concedida | GGUF |
| Gemma 4 12B it (base) | 12 B aprox. | no disponible | no disponible | Apache 2.0 (terminos Gemma) | safetensors / GGUF |
| Alternativas de dominio | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es consejo religioso: el autor lo etiqueta explicitamente como research preview y advierte de que puede inventar fatuas, dictamenes y atribuciones, incluso bajo nombres de eruditos reales.
- Nunca responde "no encontrado": contesta toda pregunta como si recordara una fatua, lo que produce atribuciones inventadas en el 18,0 % de las preguntas cercanas desconocidas evaluadas.
- Entrenado solo con 5.000 fatuas de 5 fuentes: cobertura de dominio muy limitada y sesgo hacia esas fuentes y formulaciones.
- El prompt de sistema de entrenamiento es obligatorio; sin el, el modelo colapsa. La plantilla de chat del GGUF no lo incluye, lo que facilita errores de integracion.
- Solo texto: sin vision ni audio (torres no entrenadas ni incluidas).
- Sin licencia concedida para el ajuste fino ni para los ficheros: acceso privado de investigacion solo para testers invitados y prohibicion de redistribuir. Los terminos de Gemma aplican a las partes del modelo base.
- Los ficheros cuantizados (Q8_0 y Q4_K_M) no se evaluaron sobre los items de test por decision de los autores; solo el GGUF bf16 tiene paridad verificada con vLLM.
- Idiomas soportados no declarados; no hay garantia de comportamiento fuera del idioma o idiomas de las fatuas de entrenamiento.
- Riesgo de alucinacion alto en cualquier uso fuera de investigacion; no apto para produccion ni para atencion a usuarios finales en materia religiosa o normativa.
- Sin datos publicados de sesgos, tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JeanBean1916/fatwa-bot-gguf
- Modelo base: https://huggingface.co/unsloth/gemma-4-12b-it
- Terminos y licencia de Gemma: https://ai.google.dev/gemma/terms
- Anuncio de Gemma 4 con Apache 2.0 (Google Open Source Blog, 2 de abril de 2026): https://opensource.googleblog.com/2026/03/gemma-4-expanding-the-gemmaverse-with-apache-20.html
- llama.cpp build `b12640` (commit `56eea9e4b0f5`): no disponible como enlace directo en la informacion proporcionada
- Notebook de Colab `fatwa_bot_colab.ipynb`: incluido en el repositorio de Hugging Face
