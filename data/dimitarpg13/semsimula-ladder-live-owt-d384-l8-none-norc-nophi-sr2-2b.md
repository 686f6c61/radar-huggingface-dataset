# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b

## Resumen

`semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b` es un modelo de lenguaje de investigación desarrollado por el usuario de Hugging Face `dimitarpg13`, perteneciente a la familia SemSimula (Generation 3). No es un transformer: se trata de un modelo de lenguaje conservativo basado en mecánica lagrangiana y potenciales escalares, con un núcleo de ocho capas sin bloque de atención. Tiene 76,6 millones de parámetros y fue entrenado sobre OpenWebText durante 130.000 pasos, equivalentes a 2,13 mil millones de tokens.

El modelo forma parte de un estudio escalonado (ladder study) pre-registrado que compara ablaciones de mecanismos: en esta variante se desactivan la fuerza de pares (`none`), el canal de retroalimentación (`norc`) y el término de fase (`nophi`). Su relevancia radica en que explora una alternativa arquitectónica a la atención, con integradores exactos (BAOAB, CfC) y geometría riemanniana, y publica una comparación controlada frente a un GPT-2 de igual profundidad y ancho.

El resultado principal declarado por el autor es una perplejidad de validación de 38,90 en bloques de 512 tokens sobre OpenWebText, un 8,9 % inferior a la del GPT-2 emparejado (42,69) y un 4,5 % superior a la del GPT-2 emparejado en parámetros (37,22). Es un artefacto de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no-transformer, sin bloque de atención; potencial gaussiano anisotrópico, integrador exacto BAOAB/CfC, geometría riemanniana (métrica de Jacobi), espacio de Fock |
| Parametros totales | 76.594.057 (76,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`; tamaño del repo 1,2 GB) |

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje conservativo ("fully-conservative") que sustituye el bloque de atención por un núcleo de dinámica lagrangiana con potencial escalar. El potencial es gaussiano anisotrópico y la integración se realiza con un integrador exacto (BAOAB, con CfC), lo que garantiza conservación de energía. La geometría subyacente es riemanniana, con geodésicas y métrica de Jacobi, y el formalismo se apoya en un espacio de Fock. El modelo tiene ocho capas; el potencial, los canales de contexto y los embeddings se comparten entre profundidades, y las capas solo difieren en sus códigos de profundidad y compuertas de registro. En esta variante (`none-norc-nophi`) no hay fuerza de pares, el canal de retroalimentación está desactivado y no se incluye término de fase.

El entrenamiento se realizó sobre `Skylion007/openwebtext` con exactamente 2.129.920.000 tokens (130.000 pasos × 32 × 512), unos 28 tokens por parámetro, usando el mismo schedule de learning rate que la variante de 0,53B tokens estirado a la longitud mayor. Se ejecutó en cinco sesiones de Colab (cuatro en A100 80 GB y una en G4), con reanudación desde autosave incluyendo estado del optimizador y sampler de batches. El autor reporta auditorías de fuga (SCAF) cada 5.000 pasos: 25 de 26 con veredicto CLEAN y una con veredicto LEAK atribuida a redondeo en TF32 (τ = −1,37e-3 nats, en dirección no-fuga), que en CPU en float32 da τ = +4,8e-7. Hubo un paso saltado (59.034) por gradiente no finito debido a un underflow en la lectura de registro, sin efecto sobre los logits finales.

## Capacidades

- Generación de texto autoregresiva en inglés, con evaluación de perplejidad en bloques de 512 tokens.
- Modelado de lenguaje a nivel de token sobre corpus de texto web (OpenWebText).
- Capacidad de investigación para ablaciones de mecanismos: la variante permite aislar el efecto de la fuerza de pares, el canal de retroalimentación y el término de fase.
- Integración conservativa exacta (BAOAB/CfC) como propiedad estructural, no como capa adicional.
- No se reporta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles (solo inglés).
- No se reportan capacidades de código ni de matemáticas evaluadas.

## Casos de uso

- Investigación en arquitecturas alternativas a la atención: el modelo sirve como punto de comparación controlado frente a GPT-2 de igual profundidad y ancho para estudiar si un núcleo conservativo puede igualar o superar a la atención con el mismo presupuesto de tokens.
- Estudios de escalado de tokens: al existir la misma arquitectura a 0,53B y 2,13B tokens, permite analizar cómo evoluciona la perplejidad con el presupuesto de entrenamiento (49,27 → 38,90 en este caso).
- Ablaciones de mecanismos: las variantes de la ladder (con/sin fuerza de pares, con/sin canal de retroalimentación, con/sin término de fase) permiten atribuir diferencias de rendimiento a componentes concretos de la dinámica.
- Reproducción de experimentos pre-registrados: el modelo y sus referencias están publicados para verificar las hipótesis CP14 y CP15 declaradas por el autor.
- Benchmarking de perplejidad en OpenWebText: útil como referencia de línea base para modelos pequeños (76,6 M de parámetros) entrenados con ~2B tokens.
- Docencia y divulgación sobre modelos basados en energía y mecánica lagrangiana: el código y los pesos permiten inspeccionar un modelo de lenguaje no-transformer funcional a escala de decenas de millones de parámetros.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` (no verificados):

| Modelo | Tokens | Parámetros | Perplejidad (OpenWebText, bloque 512) | Relación con este modelo |
|---|---:|---:|---:|---:|
| **SR2-NP-L8-2B (este modelo)** | 2,13B | 76,6M | **38,90** | — |
| SR2-NP-L8 (misma arquitectura, 0,53B tokens) | 0,53B | 76,6M | 49,27 | −21,0 % |
| SR2-2B (dos capas con fuerza de pares) | 2,13B | 76,6M | 48,58 | −19,9 % |
| GPT-2 emparejado en profundidad y ancho (G2B) | 2,13B | 33,7M | 42,69 | −8,9 % |
| FF14-2B (GPT-2 emparejado en parámetros) | 2,13B | 76,6M | 37,22 | +4,5 % |
| GPT-2 emparejado a 0,53B (W2) | 0,53B | 33,7M | 48,37 | −19,6 % |
| FF14 a 0,53B (emparejado en parámetros) | 0,53B | 76,6M | 44,07 | −11,7 % |

Notas del autor: la perplejidad "settled" de 38,90 es la media de las tres últimas evaluaciones (38,81, 39,36, 38,53); el mejor valor fue 37,91 en el paso 126.500 y el final 38,53. La evaluación se hizo sobre el archivo de validación propio de la ladder en bloques de 512 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 76,6 M de parámetros en float32, los pesos ocupan aproximadamente 306 MB; en float16, unos 153 MB; en int8, unos 77 MB (estimación a partir del número de parámetros, no publicada por el autor).
- GPU recomendadas: el entrenamiento se realizó en A100 80 GB (cuatro sesiones) y en una G4 (una sesión). Para inferencia, el tamaño del modelo es compatible con cualquier GPU consumer moderna.
- Cabe en GPU consumer: sí, por tamaño de parámetros (76,6 M) es compatible con RTX 4090, RTX 3090 y GPUs con 8 GB o más; no se han publicado requisitos específicos.
- Opciones de despliegue: el modelo se distribuye como pesos PyTorch (`library_name: pytorch`); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (OWT, 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| SR2-NP-L8-2B (este modelo) | 76,6M | no disponible | 38,90 | CC-BY-4.0 | Hugging Face (284 descargas) |
| GPT-2 emparejado G2B (8 capas, ancho 384) | 33,7M | no disponible | 42,69 | no disponible | Hugging Face (colección del autor) |
| FF14-2B (GPT-2 emparejado en parámetros) | 76,6M | no disponible | 37,22 | no disponible | Hugging Face (colección del autor) |
| SR2-2B (dos capas con fuerza de pares) | 76,6M | no disponible | 48,58 | CC-BY-4.0 | Hugging Face (colección del autor) |

La comparación relevante es interna a la ladder del autor: frente al GPT-2 de igual profundidad y ancho gana un 8,9 %, pero frente al GPT-2 emparejado en parámetros pierde un 4,5 %. El autor indica que las hipótesis CP14 y CP15 no se cumplen (no se alcanza la paridad a igual tamaño).

## Limitaciones y advertencias

- Modelo de investigación: no está orientado a producción ni se han publicado evaluaciones de calidad generativa más allá de la perplejidad.
- Sesgos conocidos: no se reportan análisis de sesgo; el entrenamiento solo con OpenWebText implica los sesgos típicos de texto web en inglés.
- Riesgo de alucinación: no evaluado; al ser un modelo de 76,6 M de parámetros, la coherencia a largo plazo es limitada.
- Limitaciones de contexto e idioma: solo inglés; la ventana de contexto no está documentada (evaluado en bloques de 512 tokens).
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero el modelo es un artefacto experimental sin garantías.
- Caveats de producción: arquitectura no-transformer sin atención, sin soporte documentado de tool calling ni agentes; el autor reporta un paso de entrenamiento saltado por gradiente no finito y una auditoría de fuga con veredicto LEAK atribuida a redondeo TF32; los resultados de benchmarks están marcados como `verified: false`.
- El modelo no ha sido validado de forma independiente; todas las cifras provienen del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b
- Variante a 0,53B tokens (SR2-NP-L8): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- SR2-2B (dos capas con fuerza de pares): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-2b
- GPT-2 emparejado a 2B (G2B): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-2b
- GPT-2 emparejado en parámetros FF14-2B: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14-2b
- GPT-2 emparejado en parámetros FF14 (0,53B): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14
- Colección 2B-token: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-2b-training-tokens-6ad56f3d2a560dd121e59b60
- Colección Gen 3 (ladder de 0,53B): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
