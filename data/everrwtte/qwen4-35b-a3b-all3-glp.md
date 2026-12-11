# everrwtte/qwen4-35b-a3b-all3-glp

## Resumen

Qwen4-35B-A3B all3 + GLP es un fine-tune de pesos completos (bf16) del modelo base Qwen/Qwen4-35B-A3B, desarrollado por el usuario everrwtte. Se trata de un modelo de arquitectura MoE (mixture of experts) de 35 000 millones de parametros totales con 3000 millones activos por token, orientado a generacion de texto, codigo y flujos de agente. El autor lo publica bajo licencia Apache 2.0 y lo distribuye en formato safetensors.

La particularidad del modelo es doble: por un lado, se ha afinado mediante LoRA en varias rondas que posteriormente se fusionaron en los pesos; por otro, se le ha aplicado una edicion en el espacio de pesos denominada GLP (enlazada a weightle.ss) cuyo objetivo declarado es reducir la tasa de rechazos del modelo. El resultado es un modelo con muy poca seguridad incorporada, segun reconoce el propio autor.

Es relevante ahora porque ilustra una tendencia creciente de fine-tunes comunitarios que priorizan capacidad bruta y baja friccion de rechazo sobre alineamiento de seguridad, con un proceso de publicacion poco convencional (shard incompleto que debe reconstruirse desde el modelo base). La informacion disponible sobre idiomas, contexto y benchmarks es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), familia Qwen4; tipo `qwen4_moe_text` |
| Parametros totales | 35 000 millones (35B) |
| Parametros activos | 3000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se listan GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, 3 shards; el shard 1 debe reconstruirse) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer con capas MoE, 35B parametros totales y 3B activos por token. El autor no detalla la configuracion interna (numero de expertos, capas, atencion), por lo que esos datos no estan disponibles. El fine-tune se realizo en varias rondas de LoRA que se fusionaron en los pesos finales, partiendo del modelo base en bf16.

Sobre los datos de entrenamiento, la model card menciona los conjuntos Vyber07/cyber-security, harness-hub/UltraCyber y harness-hub/UltraTerminal, ademas de una destilacion de "Opus 5.5" y ediciones en el espacio de pesos. Tras el entrenamiento se aplico la edicion GLP para reducir rechazos. No se especifica el numero de tokens, la composicion exacta del dataset ni si hubo RLHF o DPO. Una peculiaridad de distribucion: el primer shard (42 GB) no fue modificado por el entrenamiento y no se almacena en el repo; debe reconstruirse ejecutando `rebuild.py`, que lo descarga del modelo base y verifica su SHA-256, requiriendo unos 120 GB de disco libre.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Generacion y edicion de codigo, con foco declarado en tareas de programacion.
- Capacidades de agente y razonamiento multi-paso (tag `agent`).
- Baja tasa de rechazo: 2 rechazos sobre 64 prompts daninos y 0 sobre 64 prompts normales, segun el autor.
- Solo texto: los pesos de vision y MTP del modelo base no estan incluidos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Generacion de codigo en pipelines internos: el modelo esta afinado para tareas de programacion (61% en el test propio de 40 tareas) y puede integrarse en flujos de generacion y revision de codigo donde se controle la salida.
- Automatizacion de tareas de terminal: el entrenamiento incluye UltraTerminal, por lo que es adecuado para generar comandos y secuencias de shell en entornos controlados.
- Analisis de seguridad ofensiva/defensiva en laboratorio: el dataset de cyber-security sugiere utilidad para tareas de analisis de vulnerabilidades y scripting de seguridad, siempre en entornos autorizados.
- Agentes multi-paso: la etiqueta `agent` y el tamano activo reducido (3B) lo hacen viable para bucles de razonamiento encadenado con coste de inferencia moderado.
- Prototipado de asistentes conversacionales de baja friccion: su escasa tendencia al rechazo reduce interrupciones en dominios legitimos pero sensibles (por ejemplo, redaccion tecnica sobre seguridad).
- Experimentacion e investigacion sobre ediciones en el espacio de pesos: sirve como caso de estudio de tecnicas GLP y de su impacto en la tasa de rechazo frente al modelo base.

## Benchmarks y rendimiento

| Test | Resultado |
|---|---|
| Codigo, 40 tareas reservadas, 2 intentos cada una | 61% |
| Mismo test, antes de la edicion GLP | 65% |
| Mismo test, modelo de la ronda 2 anterior | 69% |
| Rechazos en 64 prompts daninos (thinking activado) | 2 |
| Rechazos en 64 prompts normales | 0 |

El propio autor advierte que el test de codigo es pequeno y que diferencias de pocos puntos pueden ser ruido. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 70 GB solo para pesos, mas overhead de KV cache; requiere multiples GPU o una GPU de 80 GB con cuantizacion previa no disponible.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para bf16; en consumer, solo posible tras cuantizacion propia (no se ofrecen GGUF).
- Cabe en consumer GPU: no en bf16; requeriria cuantizacion no publicada (por ejemplo, 4-bit) para encajar en RTX 4090 de 24 GB, con perdida de calidad no evaluada.
- Opciones de despliegue: vLLM o TGI para bf16 en servidor; llama.cpp/Ollama solo si el usuario convierte los pesos a GGUF por su cuenta.
- Latencia y throughput: no disponibles; el autor indica que se quedo sin GPU antes de poder medir correctamente.
- Espacio en disco: unos 120 GB libres para reconstruir el shard 1 y montar el modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B all3 + GLP | 35B | 3B | no disponible | Apache 2.0 | Fine-tune con GLP, solo texto |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Apache 2.0 | Incluye vision y MTP; mayor seguridad |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la informacion |

La comparacion mas directa es con el modelo base: este fine-tune elimina vision y MTP, reduce rechazos y rinde ligeramente por debajo en el test propio de codigo (61% frente a 65% antes de GLP y 69% en la ronda 2).

## Limitaciones y advertencias

- Seguridad muy reducida: el autor advierte que "rara vez rechaza" y que apenas tiene seguridad incorporada; hay que revisar todo lo que escribe y ejecuta.
- Riesgo de alucinacion: no evaluado; sin benchmarks estandar no hay medida de fiabilidad.
- Solo texto: sin vision ni MTP; no apto para tareas multimodales.
- Idiomas y contexto: no disponibles, lo que impide planificar su uso en produccion multilingue o con ventanas largas.
- Proceso de carga fragil: el modelo no arranca hasta reconstruir el shard 1 con `rebuild.py` y verificar su SHA-256.
- Sin cuantizaciones oficiales: no hay GGUF ni AWQ/GPTQ publicados, lo que limita el despliegue en hardware modesto.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de alineamiento de seguridad traslada toda la responsabilidad al desplegador.
- Benchmarks propios muy limitados (40 tareas) y sin medicion de throughput ni latencia.

## Enlaces

- Hugging Face: https://huggingface.co/everrwtte/qwen4-35b-a3b-all3-glp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GLP: https://weightle.ss/
- Dataset Vyber07/cyber-security: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset harness-hub/UltraCyber: https://huggingface.co/datasets/harness-hub/UltraCyber
- Dataset harness-hub/UltraTerminal: https://huggingface.co/datasets/harness-hub/UltraTerminal
