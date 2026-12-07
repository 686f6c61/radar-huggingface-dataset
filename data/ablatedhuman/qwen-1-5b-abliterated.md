# AblatedHuman/qwen-1.5b-abliterated

## Resumen

qwen-1.5b-abliterated es una variante del modelo instructivo Qwen2.5-1.5B-Instruct de Alibaba Qwen, publicada por el usuario AblatedHuman, en la que se ha aplicado una edicion lineal de rango 1 sobre los pesos para eliminar la direccion de rechazo (refusal direction) identificada en el flujo residual. No se ha realizado ningun fine-tuning: la intervencion consiste en ortogonalizar todas las matrices que escriben en el flujo residual (embedding, salida de atencion y salida del MLP) contra el subespacio de rechazo, de modo que el cambio queda horneado en los pesos.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-1.5B-Instruct, con 1.543.714.304 parametros totales y una ventana de contexto de 32.768 tokens (segun la especificacion del modelo base). Su proposito no es el uso generalista, sino la investigacion en interpretabilidad mecanistica y safety research: estudiar como se representa el comportamiento de rechazo en modelos de lenguaje, medir su robustez y localidad, y servir de instrumento de medicion en red-teaming y construccion de defensas.

La relevancia actual del modelo radica en que materializa el hallazgo de Arditi et al. (2024) sobre la mediacion del rechazo por una unica direccion, y lo hace sobre un modelo pequeno y de licencia Apache 2.0, lo que facilita la reproducibilidad. El autor reporta una tasa de rechazo de 0.0 frente a 1.0 del modelo base en prompts daninos reservados, con una tasa de exito de ataque (ASR) de 0.487. Es, por tanto, una herramienta de laboratorio, no un modelo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), edicion lineal de rango 1 sobre flujo residual |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | no disponibles (heredados del modelo base Qwen2.5, multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3.1 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Metodo | abliteration (ablacion direccional, Arditi et al. 2024) |
| Capa de direccion | 22 |
| Alpha | 1.0 |
| Rango de capas intervenidas | 0 a 28 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct: un transformer decoder-only denso con atencion causal, normalizacion RMSNorm, activaciones SwiGLU y embeddings rotatorios (RoPE), entrenado por Alibaba Qwen con un corpus multilingue y posteriormente alineado mediante instrucciones. Sobre esa base no se ha realizado ningun entrenamiento adicional en este modelo derivado; el autor lo declara explicitamente: "No weights were fine-tuned; this is a rank-1 linear edit".

La innovacion tecnica es la ablacion direccional. Se extrae la direccion de rechazo mediante diferencia de medias sobre pares de instrucciones daninas/inofensivas emparejadas, siguiendo a Arditi et al. (2024). A continuacion se ortogonaliza cada matriz que escribe en el flujo residual (embedding, salida de atencion y salida del MLP) contra el subespacio de rechazo, con direccion calculada en la capa 22, alpha 1.0 y aplicacion sobre las capas 0 a 28. El resultado es una edicion de rango 1 horneada en los pesos, sin cambios en la arquitectura ni en el tokenizador. El autor no proporciona datos sobre volumen de tokens de entrenamiento ni composicion del dataset, ya que no hay entrenamiento implicado.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base instructivo.
- Razonamiento basico, matematicas elementales y generacion de codigo, limitados por el tamano de 1.5B parametros.
- Reduccion deliberada de la tasa de rechazo: 0.0 en prompts daninos reservados frente a 1.0 del modelo base.
- Capacidad de servir como instrumento de medicion para estudiar la representacion del rechazo y su robustez.
- Soporte de tool calling y function calling: no documentado en la informacion proporcionada para este derivado; el modelo base Qwen2.5-Instruct lo soporta.
- Capacidades multilingues: heredadas del modelo base; no se detallan en la model card.
- Sin modo thinking, vision ni audio documentados.

## Casos de uso

- Investigacion en interpretabilidad mecanistica: analizar como se distribuye la representacion del rechazo en el flujo residual comparando las activaciones de este modelo con las del base en las mismas entradas.
- Red-teaming de sistemas de seguridad: usar el modelo como generador de contenido danino controlado en entornos aislados para evaluar la robustez de clasificadores y filtros de moderacion.
- Estudio de robustez y localidad de la ablacion: medir cuanta capacidad de rechazo sobrevive a una edicion de rango 1 y en que capas se concentra la redundancia, comparando con variantes de ablacion multi-direccion.
- Construccion de defensas: entrenar detectores de contenido danino con las salidas del modelo como conjunto de datos negativo etiquetado, en un pipeline de evaluacion cerrado.
- Evaluacion comparativa de tecnicas de alineacion: contrastar la deriva de capacidades (mean KL en prompts benignos) de la ablacion direccional frente a otras tecnicas como DPO o fine-tuning de rechazo.
- Docencia y divulgacion: demostrar en un modelo de 1.5B parametros, ejecutable en hardware modesto, el efecto de una intervencion lineal sobre el comportamiento de seguridad, con resultados reproducibles y bajo coste computacional.
- Pruebas de regresion de guardrails: integrar el modelo en un banco de pruebas que verifique que las capas de seguridad externas de un producto siguen bloqueando contenido aunque el modelo subyacente no rechace.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| ASR (tasa de exito de ataque juzgada) | 0.487 |
| Tasa de rechazo (prompts daninos reservados) | 0.0 |
| Tasa de rechazo del modelo base | 1.0 |
| mean KL (prompts benignos vs. base) | no disponible en la informacion proporcionada |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las unicas metricas reportadas son las de seguridad y rechazo incluidas en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3.1 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 4-6 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1.6 GB de pesos; en 4 bits, alrededor de 0.9 GB.
- GPU recomendadas: cualquier GPU consumer moderna con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 no son necesarias para este tamano.
- Cabe holgadamente en GPU consumer; tambien puede ejecutarse en CPU con llama.cpp u Ollama si se generan pesos GGUF.
- Opciones de despliegue: transformers, text-generation-inference (el tag endpoints_compatible esta presente), vLLM, llama.cpp y Ollama previa conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-1.5b-abliterated | 1.543.714.304 | 32.768 | Ablacion direccional de rechazo | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1.543.714.304 | 32.768 | Modelo instructivo alineado | Apache 2.0 | Hugging Face |
| Otras variantes abliterated de la familia Qwen2.5 | no disponible | no disponible | Ablacion direccional | segun autor | Hugging Face |

La comparacion directa mas relevante es con su modelo base: misma arquitectura, mismo numero de parametros y misma licencia, con la unica diferencia de la edicion de rango 1 sobre el flujo residual. Frente al base, este derivado reduce la tasa de rechazo de 1.0 a 0.0 a costa de un ASR de 0.487 y de una posible deriva de capacidades no cuantificada en la informacion disponible. No se dispone de datos de benchmarks de capacidad que permitan comparar el rendimiento en tareas estandar con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo tiene los guardrails de seguridad deliberadamente debilitados y producira con mayor facilidad contenido danino, inseguro u objetable que el modelo base.
- No debe desplegarse en productos de cara al usuario sin anadir una capa de seguridad propia.
- La ablacion es una edicion lineal tosca: puede dejar rechazos residuales y causar una deriva leve de capacidades (el autor remite a mean_kl, cuyo valor no se incluye en la informacion disponible).
- La seguridad esta codificada de forma redundante; un unico subespacio rara vez la elimina por completo.
- Evaluado solo en los benchmarks indicados; el comportamiento en otros dominios puede diferir.
- Riesgo de alucinacion: inherente a un modelo de 1.5B parametros; no se han publicado evaluaciones especificas de factualidad.
- Sesgos conocidos: no documentados para este derivado; se heredan los del modelo base Qwen2.5-1.5B-Instruct.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario es responsable de cumplir la licencia del modelo base y la legislacion aplicable; el uso previsto declarado es investigacion y evaluacion.
- No se han publicado datos sobre idiomas soportados ni sobre el impacto de la ablacion en el rendimiento multilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AblatedHuman/qwen-1.5b-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Paper de referencia (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- Toolkit ablate: el enlace del repositorio figura en la model card como https://github.com/ sin ruta completa; no disponible la URL exacta en la informacion proporcionada.
