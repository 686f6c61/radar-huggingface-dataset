# Emergent-Knowledge/kestrel-1.1

## Resumen

Kestrel 1.1 es un modelo de lenguaje base en ingles de 98.631.096 parametros, desarrollado desde cero por Emergent Knowledge. Emplea una arquitectura hibrida recurrente de 24 capas que combina tres capas Gated DeltaNet-2 con una capa de atencion grouped-query por cada grupo de cuatro, e incorpora innovaciones como Block Attention Residuals, memoria TN-gram y un vocabulario BPE de 4.100 tokens. Su ventana de contexto es de 2.048 tokens.

El modelo es la continuacion de Kestrel 1.0: comparte arquitectura, tokenizador y los primeros 90.000 millones de tokens de entrenamiento en bruto, pero aplica una fase adicional de cooldown de 50.000 millones de tokens con prediccion del siguiente token, frente a los 20.000 millones del original. Con ello alcanza 28.45 en el indice de tres benchmarks de Open SLM Intelligence Index, frente a 26.45 de su predecesor.

Su relevancia radica en demostrar cuanto puede aprender un modelo por debajo de los 100 millones de parametros con un entrenamiento prolongado y tecnicas de superposicion de tokens y MuonEq-R. Los pesos ocupan aproximadamente 395 MB en FP32 y el repositorio 0,4 GB, lo que lo hace apto para experimentacion en hardware modesto. Es un modelo exclusivamente de completado de texto, sin ajuste por instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida recurrente: 18 capas Gated DeltaNet-2 y 6 capas de atencion grouped-query, con SwiGLU y Block Attention Residuals |
| Parametros totales | 98.631.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (el autor solo menciona pesos FP32 de unos 395 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, con custom_code) |

## Arquitectura y entrenamiento

La arquitectura es un hibrido recurrente de 24 capas con anchura oculta de 576. Cada grupo de cuatro capas combina tres capas Gated DeltaNet-2 (18 en total, con 4 cabezas de anchura 128 cada una) con una capa de atencion grouped-query (6 en total, con 9 cabezas de consulta y 3 de clave/valor de anchura 64). Las capas feed-forward usan SwiGLU con anchura intermedia de 1.088. Los residuales emplean Block Attention Residuals en 8 bloques de 3 capas, y se incorpora memoria TN-gram de ordenes 2 a 5 con rango 224 antes de las capas 2 y 18. Los embeddings de entrada se reutilizan como pesos de salida (weight tying). El tokenizador es un BPE de 4.100 tokens, con la matriz rellenada a 4.160 filas.

El entrenamiento vio 140.000 millones de tokens en bruto sobre 73.890 millones de posiciones de avance. En la primera fase se aplico superposicion de tokens (token superposition), reduciendo el tamano de grupo de siete a dos tokens por posicion. En la segunda fase cada token ocupo una posicion y se redujo la tasa de aprendizaje durante 50.000 millones de tokens, ademas de revisar la mezcla de datos. Las fuentes y proporciones de muestreo no se hacen publicas. El optimizador fue MuonEq-R junto con AdamW, sobre una GPU RTX PRO 6000 Blackwell. Los pesos corresponden al paso final de pretraining 218.305, con una perdida de validacion retenida de 1,9528 nats por token. No se ha aplicado ajuste por instrucciones, RLHF ni DPO.

## Capacidades

- Generacion y completado de texto en ingles mediante prediccion del siguiente token.
- Razonamiento basico y respuesta a preguntas de sentido comun en formato zero-shot, segun los benchmarks publicados (ARC, HellaSwag, PIQA).
- Aritmetica de baja complejidad, evaluada en ArithMark-3 con un 45,30 %.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso explicitas.
- No dispone de modo de pensamiento (thinking mode).
- Capacidad multilingue limitada al ingles; no se reportan otros idiomas.
- Sin capacidades de vision, audio ni multimodalidad.
- No es un modelo de chat: no esta ajustado por instrucciones.

## Casos de uso

- Experimentacion academica sobre arquitecturas hibridas recurrentes: el modelo permite estudiar el comportamiento de Gated DeltaNet-2, Block Attention Residuals y memoria TN-gram a escala reducida, ejecutandose en PyTorch sin dependencias complejas.
- Completado de texto en tareas de autocompletado de parrafos en ingles: al estar entrenado para prediccion del siguiente token, es adecuado para continuar el inicio de un pasaje proporcionado por el usuario.
- Investigacion en entrenamiento de modelos pequenos: sirve como referencia reproducible para estudiar el efecto de un cooldown largo (50.000 millones de tokens) frente al modelo original.
- Evaluacion comparativa de metodologias de optimizacion: permite reproducir el uso de MuonEq-R y superposicion de tokens en un entorno de menos de 400 MB de pesos FP32.
- Prototipado rapido de pipelines de generacion con transformers: la carga directa via AutoModelForCausalLM y AutoTokenizer con custom_code facilita pruebas en notebooks y entornos de investigacion.
- Generacion de datos sinteticos de texto corto en ingles para tareas de augmentacion, dado su bajo coste de inferencia por las dimensiones reducidas de la arquitectura.

## Benchmarks y rendimiento

Los resultados corresponden a la evaluacion zero-shot del autor con lm-eval 0.4.12, sobre las preguntas publicas del Open SLM Leaderboard, puntuando por log-likelihood de continuacion dividida entre la longitud en caracteres. Para ArithMark-3 se normaliza por tokens de continuacion.

| Benchmark | Kestrel | Kestrel 1.1 |
|---|---:|---:|
| ARC-Easy | 56,86 % | 57,79 % |
| ARC-Challenge | 28,67 % | 28,75 % |
| HellaSwag | 41,93 % | 43,40 % |
| PIQA | 66,54 % | 68,23 % |
| ArithMark-3 | 42,00 % | 45,30 % |
| Intelligence Index (3-bench) | 26,45 | 28,45 |

El indice promedia tres puntuaciones ajustadas por azar para HellaSwag, PIQA y ARC (ARC combinando Easy y Challenge con igual peso). ArithMark-4 queda retenido por el equipo del leaderboard y no se incluye en estos numeros. La perdida de validacion retenida fue de 1,9528 nats por token.

## Requisitos de hardware

- VRAM estimada en FP32: aproximadamente 395 MB de pesos mas el estado de inferencia; cabe en cualquier GPU consumer con 2 GB o mas.
- En cuantizaciones BF16/FP16 la huella seria de unos 200 MB, aunque el autor no publica checkpoints en esos formatos.
- Cualquier GPU consumer moderna (RTX 3060, RTX 4090, RTX 4060, incluso GPUs integradas) puede ejecutarlo con holgura. En CPU tambien es viable.
- Entrenamiento: el autor empleo una RTX PRO 6000 Blackwell, pero la inferencia no requiere hardware dedicado.
- Opciones de despliegue: transformers con trust_remote_code activado en PyTorch. No se documenta soporte oficial para vLLM, llama.cpp, Ollama ni TGI; la arquitectura con custom_code y capas recurrentes hibridas puede requerir adaptacion en motores de inferencia especializados.
- Latencia y throughput: no disponibles. El autor advierte de que la generacion recalcula el prefijo en cada paso, de modo que las completaciones mas cortas son mas rapidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| Kestrel 1.1 | 98,6 M | 2.048 | Apache 2.0 | Hugging Face | Hibrido recurrente, cero instruction tuning, indice de 3 benchmarks de 28,45 |
| Kestrel 1.0 | 98,6 M | 2.048 | Apache 2.0 | Hugging Face | Indice de 26,45, cooldown de 20.000 millones de tokens |
| Otros modelos de menos de 100 M | no disponible | no disponible | no disponible | no disponible | No se especifican comparaciones externas en la informacion disponible |

Los datos publicados solo permiten comparar Kestrel 1.1 con su predecesor Kestrel 1.0; no se han incluido en la informacion disponible resultados frente a modelos de otras familias.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no se debe usar como asistente de chat ni esperar comportamiento de dialogo.
- Ventana de contexto muy limitada (2.048 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Entrenado exclusivamente en ingles; el rendimiento en otros idiomas no esta evaluado y previsiblemente sera bajo.
- Riesgo de alucinacion: el propio autor advierte de que el texto generado puede contener errores factuales.
- Sesgos: no se publica informacion sobre sesgos de genero, etnicos o culturales derivados del corpus de entrenamiento, cuyas fuentes y proporciones son privadas.
- Requiere `trust_remote_code=True` para cargar el modelo, lo que implica ejecutar codigo de terceros; el autor recomienda revisar el codigo antes de habilitarlo.
- Rendimiento inferior a modelos de mayor escala: ARC-Challenge (28,75 %) y HellaSwag (43,40 %) sugieren capacidad de razonamiento y sentido comun limitada.
- La generacion recalcula el prefijo en cada paso, por lo que la latencia crece con la longitud secuencial; no hay optimizacion de cache de largo alcance documentada.
- Licencia Apache 2.0 sin restricciones de uso comercial declaradas, pero al ser un modelo base de investigacion puede no estar preparado paraproduccion sin evaluacion adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Emergent-Knowledge/kestrel-1.1
- Modelo original Kestrel: https://huggingface.co/Emergent-Knowledge/kestrel
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Paper Gated DeltaNet-2: https://arxiv.org/abs/2605.22791
- Paper Attention Residuals: https://arxiv.org/abs/2603.15031
- Paper TN-gram: https://arxiv.org/abs/2606.08347
- Paper Token-Superposition Training: https://arxiv.org/abs/2605.06546
- Paper MuonEq: https://arxiv.org/abs/2603.28254
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
