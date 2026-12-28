# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2

## Resumen

SR2-NP-L8 es un modelo de lenguaje experimental de 76,59 millones de parámetros desarrollado por dimitarpg13 dentro del proyecto SemSimula. No es un transformer: se trata de un modelo de lenguaje conservativo basado en mecánica lagrangiana, con un potencial escalar y formulación de espacio de Fock, entrenado específicamente como ablación para estudiar el efecto de la profundidad en esta familia de arquitecturas. La variante L8 sustituye las dos capas del modelo base SR2-NP por ocho capas manteniendo el tiempo total de integración constante (T = 8), lo que reduce el paso por capa de Δt = 4 a Δt = 1.

El modelo se entrena desde cero sobre OpenWebText con un presupuesto exacto de 532.480.000 tokens, sin cambios en datos, esquema de entrenamiento, lotes, tasa de aprendizaje ni semilla respecto a SR2-NP. Su relevancia radica en que demuestra empíricamente que incrementar la profundidad en esta clase de modelos físicamente informados reduce la perplejidad un 15,8 % frente a su gemelo de dos capas, y que un modelo no-transformer de 76,6 M de parámetros puede situarse cerca de un GPT-2 de igual profundidad y anchura (33,7 M), con una perplejidad de validación de 49,27.

Es un artefacto de investigación más que un modelo listo para producción: no dispone de chat template, ni ajuste por instrucciones, ni soporte de herramientas. Su interés está en la línea de investigación sobre alternativas a la atención y sobre modelos de energía conservativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no-transformer (sin bloque de atención), con potencial escalar anisótropo gaussiano, espacio de Fock, métrica de Jacobi y geodésicas riemannianas; integración BAOAB con gradientes en vivo y sin fuerza de pares |
| Parametros totales | 76.594.057 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (las evaluaciones se realizan con bloque de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (librería declarada: pytorch); tamaño del repositorio 0,9 GB |

## Arquitectura y entrenamiento

El modelo pertenece a la generación 3 de la serie SemSimula ("SR2-NP", versión *no pair force*). En lugar de una pila de bloques de atención, emplea un núcleo conservativo con flujo para modos rígidos amortiguados y sin fuerza de pares enrutada. La dinámica se integra con BAOAB bajo formulación lagrangiana y métrica de Jacobi sobre geodésicas riemannianas, con un potencial anisótropo gaussiano y canales de contexto compartidos entre profundidades. El potencial, los canales de contexto y los embeddings se comparten entre capas; las únicas ponderaciones por capa son los códigos de profundidad (11.520 parámetros por las seis capas adicionales) y seis puertas de destrucción de registro (148.230 parámetros), que no tienen camino hacia los tokens con el canal inverso desactivado.

El entrenamiento se llevó a cabo desde cero sobre Skylion007/openwebtext con 32.500 pasos, tamaño de lote 32 y bloques de 512 tokens, sumando exactamente 532.480.000 tokens vistos. La tasa de aprendizaje, los lotes y la semilla son idénticos a los de SR2-NP. El autor declara una única reanudación desde el paso 23.365 con el muestreador de lotes restaurado, sin pasos omitidos ni disparos de watchdog o de picos, y con la norma global del gradiente por debajo de 1,0 en los 661 pasos registrados. La perplejidad "asentada" que se publica es la media de las tres últimas evaluaciones de 500 pasos a bloque 512 (49,25; 49,36; 49,19).

## Capacidades

- Generación de texto autoregresiva en inglés, con pipeline `text-generation`.
- Modelado de lenguaje puro: el único métrico publicado es la perplejidad sobre OpenWebText (validación).
- Integración numérica de dinámica lagrangiana conservativa como mecanismo de cómputo, con espacio de Fock y gradientes en vivo.
- Experimentación controlada de profundidad: la serie de plantillas permite comparar 2, 8 y otras profundidades con presupuesto de tokens emparejado.
- Ablación de mecanismos: versión sin fuerza de pares y con canal multi-canal xi, en contraposición a SR2 con fuerza de pares.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (solo inglés).
- Capacidad especial: no dispone de modo de razonamiento (thinking mode), visión ni audio.

## Casos de uso

- Investigación sobre alternativas a la atención: el modelo permite medir si una dinámica conservativa con integración BAOAB puede igualar a un transformer de igual anchura y profundidad; se usaría como línea base en experimentos de ablación con presupuesto de tokens fijo (532,48 M).
- Estudio de escalado en profundidad: al compartir datos, esquema y semilla con SR2-NP (2 capas), sirve para cuantificar el efecto de repartir el mismo tiempo de integración T = 8 en más capas (Δt = 1 frente a 4), con una mejora medida del 15,8 % en perplejidad.
- Validación de modelos de energía conservativos: útil para comprobar estabilidad de entrenamiento (norma de gradiente < 1,0 en 661 pasos registrados) y para reproducir curvas de perplejidad por paso entre fases de warm-up, estable y decaimiento.
- Benchmarking interno de familias no-transformer: como referencia para comparar con GPT-2 emparejado en parámetros (FF14, 76,6 M, PPL 44,07) o en anchura y profundidad (W2, 33,7 M, PPL 48,37).
- Reproducción académica de experimentos: el repositorio de 0,9 GB con pesos PyTorch y las notas de compañía permiten replicar las evaluaciones a bloque 512 con los mismos lotes de validación.
- Enseñanza de mecánica lagrangiana aplicada a aprendizaje automático: el modelo ilustra de forma concreta cómo se define un potencial escalar, una métrica de Jacobi y un integrador BAOAB en un sistema de generación de texto.
- Generación de texto de dominio abierto en inglés para experimentos de perplejidad: uso limitado a evaluación comparativa, no a aplicaciones de usuario final.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre OpenWebText, split de validación, bloque de 512 tokens y perplejidad asentada (media de las tres últimas evaluaciones de 500 pasos):

| Modelo | Capas | Parámetros | PPL asentada | Diferencia frente a este modelo |
|---|---:|---:|---:|---:|
| SR2-NP-L8 (este modelo) | 8 | 76.594.057 | 49,27 | — |
| SR2-NP | 2 | 76.434.307 | 58,51 | −15,8 % |
| SR2 (con fuerza de pares) | 2 | 76.572.110 | 58,32 | −15,5 % |
| GPT-2 emparejado FF14 (misma anchura, profundidad y parámetros) | 8 | 76.614.144 | 44,07 | +11,8 % |
| GPT-2 emparejado W2 (esquema y tasa de este ladder) | 8 | 33.691.776 | 48,37 | +1,9 % |
| GPT-2 emparejado (esquema coseno propio a 6e-4) | 8 | 33.691.776 | 49,81 | −1,1 % |

Mejor valor observado durante el entrenamiento: 47,43 en el paso 31.000, que el autor atribuye a que el lote de evaluación de ese paso es fácil para todas las ejecuciones del ladder.

Evolución frente a SR2-NP en pasos compartidos (perplejidad y ratio):

| Paso | Fase | SR2-NP | Este modelo | Brecha (nats) | Ratio |
|---:|---|---:|---:|---:|---:|
| 500 | warm-up | 463,11 | 501,33 | +0,079 | 1,083 |
| 2.500 | estable | 135,50 | 133,72 | −0,013 | 0,987 |
| 5.000 | estable | 108,04 | 94,44 | −0,135 | 0,874 |
| 10.000 | estable | 86,00 | 70,30 | −0,202 | 0,817 |
| 20.000 | estable | 70,39 | 58,76 | −0,181 | 0,835 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras tareas estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,9 GB en pesos PyTorch, por lo que la inferencia en precisión nativa cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño de parámetros (76,6 M) el modelo es compatible con RTX 3090, RTX 4090 y GPUs de gama media, además de A100 o H100 para ejecuciones por lotes.
- Cabe en GPU de consumo: sí, por el tamaño del repositorio (0,9 GB).
- Opciones de despliegue: no se documentan conversiones a GGUF, ni integración con vLLM, llama.cpp, Ollama o TGI. La librería declarada es PyTorch, por lo que el despliegue requiere cargar los pesos con código propio del proyecto SemSimula.
- Latencia y throughput estimados: no disponibles.
- Nota de arquitectura: al no ser un transformer y depender de un integrador BAOAB, los kernels optimizados para atención (FlashAttention, paged attention) no aplican; el rendimiento vendrá determinado por la implementación del integrador.

## Comparativa con modelos similares

| Modelo | Capas | Parámetros | Contexto | PPL (OWT, val) | Licencia |
|---|---:|---:|---|---:|---|
| SR2-NP-L8 (este) | 8 | 76.594.057 | no disponible | 49,27 | cc-by-4.0 |
| SR2-NP | 2 | 76.434.307 | no disponible | 58,51 | no disponible en la información |
| GPT-2 emparejado FF14 | 8 | 76.614.144 | no disponible | 44,07 | no disponible en la información |
| GPT-2 emparejado W2 | 8 | 33.691.776 | no disponible | 48,37 | no disponible en la información |

El autor compara además con un GPT-2 entrenado con su propio esquema coseno a 6e-4 (PPL 49,81). En la fase de decaimiento de la tasa de aprendizaje, el GPT-2 FF14 gana 0,381 nats frente a los 0,184 nats de este modelo, diferencia que el autor atribuye al ruido de gradiente almacenado por cada arquitectura. No se dispone de comparativas con modelos de otras familias no-transformer en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está ajustado por instrucciones ni dispone de chat template; generar texto útil requiere prompts de continuación, no de instrucción.
- Solo inglés: la model card declara únicamente el idioma inglés y el entrenamiento se limita a OpenWebText (texto web en inglés).
- Riesgo de alucinación: al ser un modelo de lenguaje de 76,6 M de parámetros entrenado con 532,48 M de tokens, la generación libre producirá texto incoherente o incorrecto con alta probabilidad fuera de tareas de modelado de lenguaje.
- Restricciones de licencia: CC-BY-4.0 exige atribución y permite uso comercial con esa condición; conviene revisar los términos exactos antes de integrarlo en productos.
- Perplejidad no verificada: la métrica de `model-index` está marcada con `verified: false` y procede del propio autor.
- Ausencia de métricas de tareas: no hay resultados de razonamiento, código, matemáticas ni comprensión lectora, por lo que no puede evaluarse su competencia en esas áreas.
- Dependencia de implementación propia: no existen conversiones estándar (GGUF, safetensors publicados con herramientas habituales) ni soporte en servidores de inferencia populares; la inferencia exige el código del proyecto SemSimula.
- Comparaciones con lotes distintos: las comparaciones con los GPT-2 emparejados se basan en lotes de evaluación diferentes; el propio autor señala que solo deben compararse los valores asentados.
- El mejor valor observado (47,43 en el paso 31.000) no debe interpretarse como rendimiento estable, ya que el autor lo atribuye a la facilidad puntual del lote de evaluación.
- Número de descargas (1712) y ausencia de "likes" no indican madurez ni validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- Modelo base de dos capas (SR2-NP): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- Variante con fuerza de pares (SR2): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- GPT-2 emparejado en parámetros (FF14): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14
- GPT-2 emparejado W2: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-w2
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3 (ladder con gradientes en vivo): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Colección de plantillas semánticas: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-semantic-templates-6b09ef3b455cc520d1d3be78
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
- Notas de compañía FF14 (repositorio del paper): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/FF14_Parameter_Matched_GPT2.md
