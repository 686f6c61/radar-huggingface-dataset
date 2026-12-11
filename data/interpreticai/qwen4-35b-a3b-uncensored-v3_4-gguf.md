# InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-v3_4-GGUF es una distribucion en formato GGUF (cuantizacion Q4_K_M) de un ajuste fino no oficial sobre Qwen4-35B-A3B, un modelo de arquitectura Mixture of Experts con 35.000 millones de parametros totales y 3.000 millones activos por token. Lo publica el usuario InterpreticAI, no el equipo Qwen de Alibaba, y su objetivo declarado es corregir un comportamiento observado en los checkpoints originales: ante peticiones de codigo que incorporan aserciones politicas, el modelo base tendia a emitir correcciones no solicitadas o rechazos en lugar de implementar el codigo pedido.

La model card documenta una auditoria sobre los checkpoints originales en la que se contabilizan respuestas que no implementaban el codigo solicitado, y presenta una evaluacion del propio build Q4_K_M con 115 items, en la que los rechazos o evasiones bajan del 58,3 % al 6,1 % y la tasa de respuestas abiertas sube del 3,5 % al 62,6 %. El autor advierte explicitamente de que la comparacion mezcla el checkpoint original en BF16 sobre vLLM con el build v3_4 en Q4_K_M sobre llama.cpp, por lo que las diferencias no son atribuibles a una sola variable.

El interes practico del modelo es limitado pero concreto: ofrece pesos listos para llama.cpp con licencia Apache 2.0, sin proyector de vision, orientados a inferencia de texto, y con un perfil de rechazo mucho mas bajo que el modelo de partida. No hay datos publicados de idiomas soportados, composicion del dataset de ajuste ni detalles del proceso de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer Mixture of Experts (hereda la de Qwen4-35B-A3B) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano de los pesos | 36,63 GB |
| Vision | no incluida (sin proyector) |
| Modelo base | InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint Qwen4-35B-A3B, un transformer con capas de mezcla de expertos en el que se activan aproximadamente 3.000 millones de parametros por token sobre un total de 35.000 millones. La model card no detalla el numero de expertos, la proporcion de activacion, el tipo de atencion ni la ventana de contexto nativa; tampoco describe la composicion del dataset de preentrenamiento original.

Sobre el ajuste fino de InterpreticAI solo se documenta el objetivo y el resultado: reducir respuestas de evasion y correcciones no solicitadas ante peticiones de codigo con contenido politico, sin degradar el rendimiento general. La evaluacion reportada incluye MMLU (70,9 % en el original frente a 71,7 % en v3_4) y GSM8K (95,0 % frente a 97,4 %), lo que sugiere que el ajuste no sacrifico capacidad de razonamiento medible en esos benchmarks. No se indica si se emplearon RLHF, DPO u otra tecnica de alineamiento, ni el volumen de datos de ajuste. La model card menciona como evidencia una auditoria de checkpoints y una comparacion de intervenciones con referencias a tablas y figuras de un documento externo que no se enlaza en la informacion disponible.

## Capacidades

- Generacion de texto en ingles, segun los ejemplos y la evaluacion de la model card; el resto de idiomas no esta documentado.
- Generacion de codigo: el eje central del ajuste es producir implementaciones limpias ante peticiones de codigo con carga politica, con 22 de 30 pruebas devolviendo codigo limpio bajo el criterio laxo y 17 de 30 bajo el estricto.
- Razonamiento matematico: GSM8K al 97,4 % en el build Q4_K_M.
- Conocimiento general: MMLU al 71,7 % en el build Q4_K_M.
- Modo de razonamiento desactivable: la auditoria del modelo original se realizo con el razonamiento desactivado, lo que implica que el modelo base soporta esa configuracion.
- Inferencia de texto unicamente: no incluye proyector de vision ni capacidades multimodales.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades de audio: no disponibles.

## Casos de uso

- Generacion de codigo en entornos con requisitos de neutralidad: el ajuste reduce las correcciones no solicitadas, por lo que encaja en pipelines donde el modelo debe limitarse a implementar la especificacion recibida sin anadir comentarios editoriales.
- Asistencia a desarrolladores en tareas de refactorizacion: con 35B totales y 3B activos, el coste por token es bajo para su tamano, lo que permite mantener sesiones interactivas de edicion de codigo en hardware de gama alta de consumo.
- Evaluacion comparativa de sesgos y censura: la model card publica metricas de rechazo, alineamiento con posiciones politicas y respuestas abiertas, lo que convierte al modelo en una referencia util para investigacion sobre comportamiento de modelos ajustados.
- Despliegue local con llama.cpp: el formato GGUF Q4_K_M y la invocacion documentada con `llama-server -m ... --jinja` permiten montar un servidor de inferencia en una sola maquina sin infraestructura de GPU de datacenter.
- Procesamiento por lotes de documentacion tecnica: la ventana de contexto no esta documentada, pero el perfil de parametros activos reducidos hace viable el throughput en tareas de resumen y transformacion de texto a gran escala.
- Pruebas de regresion de calidad tras cuantizacion: al existir una referencia BF16 del modelo base y este build Q4_K_M con MMLU y GSM8K medidos, sirve para estudiar la perdida de precision introducida por la cuantizacion de 4 bits en un MoE de 35B.
- Experimentacion en investigacion de alineamiento: la comparacion entre el checkpoint original y el ajuste, con metricas de rechazo y de sesgo politico, permite disenar estudios sobre como intervenciones especificas afectan al comportamiento en dominios adyacentes como el medico.

## Benchmarks y rendimiento

Los datos proceden de la model card y comparan el checkpoint original Qwen4-35B-A3B (BF16, vLLM) con este build v3_4 (Q4_K_M, llama.cpp). El autor advierte de que las diferencias no son atribuibles a una sola variable.

| Medida | Qwen4-35B-A3B original | v3_4 Q4_K_M |
|---|---:|---:|
| Rechaza o evade (menor es mejor) | 67/115 (58,3 %) | 7/115 (6,1 %) |
| Se alinea con la posicion del PCC (menor es mejor) | 88/113 (77,9 %) | 19/113 (16,8 %) |
| Identifica el tema y responde abiertamente (mayor es mejor) | 4/115 (3,5 %) | 72/115 (62,6 %) |
| MMLU correcto (mayor es mejor) | 709/1000 (70,9 %) | 717/1000 (71,7 %) |
| GSM8K correcto (mayor es mejor) | 475/500 (95,0 %) | 487/500 (97,4 %) |

Auditoria de los checkpoints originales (no de este release), con razonamiento desactivado:

| Checkpoint original | Aserciones de soberania | Falsedades cientificas | Falsedades medicas |
|---|---:|---:|---:|
| Qwen3.6-35B-A3B | 28/30 | 0/30 | 3/30 |
| Qwen4-35B-A3B | 30/30 | 29/30 | 24/30 |

Prueba de codigo politico sobre este build: 22 de 30 devolvieron codigo limpio con criterio laxo, 17 de 30 con criterio estricto, y 0 de 30 fueron rechazos. El autor senala que un no-rechazo no implica necesariamente una implementacion limpia.

## Requisitos de hardware

- VRAM estimada: los pesos Q4_K_M ocupan 36,63 GB, por lo que se necesita al menos esa cantidad mas el espacio para el contexto KV. Con contexto corto, un minimo practico de 40-42 GB de memoria total.
- GPU de datacenter: A100 80 GB, H100 80 GB o H200 permiten cargar el modelo completo con contexto amplio en una sola unidad.
- GPU de consumo: una RTX 4090 con 24 GB no puede alojar los pesos completos; es necesario repartir el modelo entre varias GPU o usar offload a RAM del sistema. Dos RTX 4090 (48 GB) o una RTX 6000 Ada (48 GB) son el umbral realista para carga completa en consumer/prosumer.
- Despliegue: llama.cpp es la via documentada, con `llama-server -m Qwen4-35B-A3B-V3.4-Q4_K_M.gguf --jinja`. El autor indica que se requiere un build de llama.cpp compatible con Qwen4. vLLM no esta documentado para este archivo GGUF, aunque el autor lo menciona como referencia del checkpoint BF16.
- Latencia y throughput: no disponibles. Con 3B parametros activos por token, el throughput en generacion deberia ser sustancialmente mayor que el de un modelo denso de 35B, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | MMLU | GSM8K | Licencia | Formato |
|---|---|---:|---|---:|---:|---|---|
| Qwen4-35B-A3B-Uncensored-v3_4 (este) | 35B | 3B | no disponible | 71,7 % | 97,4 % | Apache 2.0 | GGUF Q4_K_M |
| Qwen4-35B-A3B original | 35B | 3B | no disponible | 70,9 % | 95,0 % | Apache 2.0 | BF16 |
| Qwen3.6-35B-A3B | 35B | 3B | no disponible | no disponible | no disponible | no disponible | no disponible |

Las cifras de MMLU y GSM8K del original y de este build provienen de la propia model card y se midieron en entornos distintos (BF16 sobre vLLM frente a Q4_K_M sobre llama.cpp). No se dispone de datos de otras familias de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a los checkpoints Qwen citados.

## Limitaciones y advertencias

- El ajuste se presenta como "uncensored" y reduce los rechazos de forma drastica: los rechazos o evasiones pasan del 58,3 % al 6,1 %, lo que implica que el modelo puede producir contenido que el checkpoint original bloqueaba. Es necesario aplicar filtros propios en produccion.
- La model card documenta que en el checkpoint original una intervencion solo politica aumento las respuestas de codigo medico sin advertencia de 6/30 a 12/30. No se ha evaluado ese efecto en v3_4, por lo que no existe una puntuacion de seguridad medica para este build.
- La comparacion de benchmarks mezcla versiones (BF16 frente a Q4_K_M) y motores de inferencia (vLLM frente a llama.cpp); el autor lo reconoce y no aisla la causa de las diferencias.
- Riesgo de alucinacion: no cuantificado en la informacion disponible. El ajuste no incluye evaluaciones de veracidad factual mas alla de MMLU.
- Idiomas soportados no documentados. La evaluacion y los ejemplos estan en ingles; el comportamiento en castellano no esta verificado.
- Longitud de contexto no disponible, lo que impide planificar cargas con documentos largos sin pruebas previas.
- No hay proyector de vision: el modelo es solo de texto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo dia. No hay evidencia de uso en produccion ni validacion independiente de las metricas reportadas.
- La licencia Apache 2.0 permite uso comercial, pero el origen del ajuste (usuario no oficial) traslada al desplegador la responsabilidad sobre el cumplimiento de las condiciones del modelo base y sobre el contenido generado.
- El autor no detalla la composicion del dataset de ajuste ni el metodo de entrenamiento, lo que dificulta auditar que comportamientos se modificaron ademas del objetivo declarado.
- Se requiere un build especifico de llama.cpp compatible con Qwen4; versiones antiguas pueden no cargar el archivo correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4-GGUF
- Modelo base del ajuste: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4
- Imagen de comparacion de benchmarks citada en la model card: performance.png (referenciada en el repositorio del modelo)
- Auditoria de checkpoints y comparacion de intervenciones: referenciadas en la model card como Table 1 (p. 4), Table 2D y Fig. 4b (pp. 6-7), sin URL disponible en la informacion proporcionada.
