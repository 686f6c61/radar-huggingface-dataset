# 2andrew/inkling-2-mini-tuned-lens

## Resumen

`2andrew/inkling-2-mini-tuned-lens` no es un modelo de lenguaje generativo, sino un conjunto de pesos de interpretabilidad (lentes entrenadas, o *tuned lenses*) para el modelo base `thinkingmachines/Inkling-2-Mini`. El repositorio contiene mapas lineales de bajo rango que se aplican sobre las activaciones intermedias de visitas concretas de la arquitectura en bucle (*looped transformer*) de Inkling 2 Mini, con el objetivo de leer en cada visita qué token predice el modelo. El autor lo presentó como entrada al Looped Lens Challenge de NDIF.

La relevancia técnica está en que Inkling 2 Mini ejecuta las capas 6 a 17 tres veces, de modo que un token atraviesa 48 visitas de capa; las lentes permiten inspeccionar la evolución de la predicción a lo largo de esas visitas sin ejecutar el resto del modelo. El repositorio incluye además mapas de *restart* que modifican un estado intermedio y dejan que el modelo continúe su forward pass, una técnica de intervención causal.

El tamaño del repositorio es de 0,0 GB (ficheros de pesos ligeros, con matrices de rango 16 o 32 sobre un ancho de 2304) y la licencia es MIT. No se trata de un modelo para desplegar en producción como generador de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lentes de interpretabilidad (mapas lineales de bajo rango) sobre un transformer en bucle; no es un modelo generativo |
| Parametros totales | No disponible (los ficheros son mapas de bajo rango: A de [2304, 16] y B de [16, 2304] en la variante por visita; X de [2304, 32], Y de [32, 2304] y z de [2304] en los mapas de restart) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada en la información) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en bfloat16, float32 y float16 según el fichero |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (`anchor_lens.safetensors`, `anchor_lens_2.safetensors`, `restart_v1.safetensors` a `restart_v3.safetensors`, `restart_q10.safetensors`) |

## Arquitectura y entrenamiento

El objeto entrenado son lentes de interpretabilidad, no un modelo completo. En la variante `anchor_lens.safetensors` se mantiene un mapa por celda (visita y posición de lectura), con claves `{cell}.A` y `{cell}.B` en float32, donde las celdas cubren las visitas 43 a 47 en el último token (`end43` a `end47`) y las visitas 44 a 46 en el último signo de interrogación de la pregunta (`q44` a `q46`). La lectura aplica normalización RMS, la transformación de bajo rango y la norma final y el `lm_head` del propio modelo congelado. `anchor_lens_2.safetensors` añade estadísticas de referencia para una lente de logits normalizada por z-scores en siete celdas, con claves `{format}.{cell}.mu` y `.sd` en float16, una por entrada de vocabulario, para los formatos `chat` y `raw`.

Los mapas de restart (`restart_v1` a `restart_v3` y `restart_q10`) intervienen sobre visitas de la segunda y tercera pasada del bucle (visitas 18 a 29 y 30 a 41): dado el bloque activo `h` que entra en la visita, calculan `h' = rms(h) * (x + (x @ X_v) @ Y_v + z_v)` con `x = h / rms(h)`, sustituyen el tensor que recibe la capa y dejan que el resto del forward pass del modelo continúe. El entrenamiento se realizó con el modelo congelado, retropropagando a través de las capas restantes en NDIF, con entropía cruzada sobre el conjunto de tokens que nombran el objetivo, optimizador Adam, batch 16 y learning rates coseno desde 2e-3, con ajustes posteriores de unas 350 iteraciones a medida que se añadían datos. Los prompts de entrenamiento son propios: preguntas de una palabra en 41 tipos (capitales, monumentos, deportistas, músicos, aritmética, días, meses, letras, opuestos), preguntas de dos saltos y enunciados "Fact: ..." cuyo objetivo es la entidad puente y nunca la respuesta, además de enunciados de TwoHopFact (Yang et al. 2024, CC BY 4.0) filtrados. La variante `restart_q10` añade una pérdida de distractores con peso 1 durante el entrenamiento, sobre los tokens del objetivo y de los distractores, sin cambiar la lectura.

## Capacidades

- Lectura de activaciones intermedias: estima la distribución de siguiente token en visitas concretas del transformer en bucle mediante mapas de bajo rango y la norma final y el `lm_head` del modelo base.
- Lectura en dos posiciones: último token del prompt y último signo de interrogación de la pregunta, con mapas independientes por celda.
- Lectura normalizada por z-scores: `anchor_lens_2.safetensors` permite calcular `(logits - mu) / sd` con estadísticas de referencia por token y por formato (`chat` o `raw`).
- Intervención causal (restart): los mapas de restart modifican un estado intermedio en visitas de la segunda y tercera pasada y dejan que el modelo continúe, produciendo una nueva predicción en el último token.
- Evaluación con reglas de votación y de juez del Looped Lens Challenge.
- No es un modelo de generación de texto, código, visión ni tool calling; esas capacidades dependen exclusivamente del modelo base `thinkingmachines/Inkling-2-Mini`.

## Casos de uso

- Investigación en interpretabilidad de transformers en bucle: inspeccionar cómo evoluciona la predicción de un token a lo largo de las 48 visitas de capa de Inkling 2 Mini, usando las lentes por visita para localizar en qué pasada emerge la respuesta.
- Análisis de preguntas de dos saltos: los resultados held-out indican que la ganancia de la lente frente a la logit lens se concentra en preguntas de dos saltos, por lo que es adecuada para estudiar cómo el modelo representa la entidad intermedia antes de la respuesta final.
- Experimentos de intervención causal: los mapas de restart permiten modificar el estado en una visita de la segunda o tercera pasada y observar el efecto en la predicción final, útil para atribuir comportamiento a capas concretas.
- Comparación de métodos de lectura: el repositorio permite contrastar logit lens, lente entrenada y lente con z-scores en las mismas celdas, con estadísticas de referencia incluidas para los formatos `chat` y `raw`.
- Reproducción de entradas de competición: los ficheros `restart_v1` a `restart_v3` y `restart_q10` documentan iteraciones sucesivas con datos y pérdidas añadidas, útiles como referencia metodológica para otras entradas del Looped Lens Challenge.
- Validación de que la lente lee activaciones y no memoriza preguntas: el autor reporta que, ejecutada sobre estados de otras preguntas, la lente aprueba 1 de 25 preguntas de evaluación frente a 16 sobre las suyas propias, un control útil para diseñar evaluaciones de interpretabilidad.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Referencia |
|---|---|---|
| Held-out con 7 tipos de pregunta excluidos del entrenamiento (regla de votación del challenge) | 232 de 254 preguntas superadas | 209 de 254 con logit lens sin entrenar |
| Control cruzado sobre estados de otras preguntas | 1 de 25 preguntas de evaluación superadas | 16 de 25 sobre sus propias preguntas |
| Preguntas de dos saltos en prompts planos, mapas entrenados solo con las familias de entrenamiento de la lente (regla del juez del challenge) | 0,601 de media sobre 15 tipos | 0,507 con logit lens |
| Preguntas de dos saltos en prompts planos, mezcla de mapas y celdas con z-scores (mapas entrenados con otros tipos) | 0,638 | 0,601 con mapas solos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, dado que el repositorio no contiene un modelo generativo evaluable con esas pruebas.

## Requisitos de hardware

- VRAM para los ficheros de la lente: despreciable; las matrices son de rango 16 o 32 sobre un ancho de 2304, con decenas de miles de parámetros por mapa, y el repositorio ocupa 0,0 GB.
- VRAM real necesaria: la del modelo base `thinkingmachines/Inkling-2-Mini`, no especificada en la información disponible; el ancho de las activaciones es de 2304, lo que indica un modelo de tamaño moderado, pero no se detalla el número de parámetros.
- GPU recomendadas: no disponibles. El autor recolectó estados y entrenó los mapas en NDIF (National Deep Inference Fabric), lo que sugiere acceso a infraestructura de inferencia remota más que a GPU de consumo.
- Cabe en GPU de consumo: no disponible como dato explícito; depende del modelo base.
- Opciones de despliegue: los pesos están en safetensors y se cargan con código propio del autor; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que en cualquier caso no aplican a lentes de interpretabilidad.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | `2andrew/inkling-2-mini-tuned-lens` | Logit lens sin entrenar | Logit lens con z-scores (`anchor_lens_2`) |
|---|---|---|---|
| Tipo | Lentes entrenadas de bajo rango por visita y posición | Proyección directa con norma final y `lm_head` | Logit lens normalizada con media y desviación por token |
| Parámetros | Mapas de rango 16 (lentes) o 32 (restart) sobre ancho 2304 | Ninguno | Estadísticas mu y sd por token y celda |
| Contexto | Heredado del modelo base, no disponible | Igual | Igual |
| Rendimiento en held-out | 232/254 (lente por visita); 0,601 en dos saltos con mapas | 209/254; 0,507 en dos saltos | 0,638 en dos saltos mezclando mapas y celdas z-score |
| Licencia | MIT | No aplica | MIT |
| Disponibilidad | Hugging Face, 0 descargas y 0 likes en el momento de la consulta | Implementación estándar | Incluida en el mismo repositorio |

No se dispone de datos de otras entradas del Looped Lens Challenge para una comparativa cuantitativa más amplia.

## Limitaciones y advertencias

- No es un modelo generativo: no debe desplegarse como chatbot, generador de código ni servicio de inferencia; su función es interpretar y, en el caso de los mapas de restart, intervenir sobre `thinkingmachines/Inkling-2-Mini`.
- Dependencia estricta del modelo base: las claves y dimensiones (ancho 2304, visitas concretas) están ligadas a la arquitectura en bucle de Inkling 2 Mini y no son transferibles a otros modelos.
- Sesgo de dominio: el entrenamiento usa prompts propios de 41 tipos de pregunta de una palabra, preguntas de dos saltos y enunciados "Fact: ..."; el rendimiento fuera de ese dominio no está caracterizado y el control cruzado muestra una caída fuerte (1 de 25 frente a 16 de 25).
- Riesgo de sobreajuste a los tipos de pregunta del challenge: el autor indica que no se usaron preguntas de los conjuntos de práctica ni de puntuación, pero los tipos de pregunta y las entidades puente están próximos a los del challenge.
- Cobertura parcial de visitas: las lentes por visita cubren solo las visitas 40 a 46 (y 43 a 47 en `anchor_lens`), y los mapas de restart cubren las visitas 26 y 28 y de 34 a 41; no hay lectura para todas las visitas de las 48 totales.
- Resultados reportados por el autor sin revisión por pares ni reproducción independiente; el repositorio tiene 0 descargas y 0 likes.
- Licencia MIT: permite uso comercial sin restricciones, pero el uso comercial de un artefacto de interpretabilidad es marginal y no exime de cumplir la licencia del modelo base.
- Idiomas soportados no disponibles; los datos de entrenamiento descritos están en inglés.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/2andrew/inkling-2-mini-tuned-lens
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- NDIF (National Deep Inference Fabric), plataforma usada para recolectar estados y entrenar los mapas: no disponible
- Looped Lens Challenge (NDIF): no disponible
- TwoHopFact (Yang et al. 2024, CC BY 4.0), citado como fuente de enunciados de entrenamiento: no disponible
