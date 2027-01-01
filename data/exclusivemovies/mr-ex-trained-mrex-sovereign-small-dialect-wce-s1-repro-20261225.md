# ExclusiveMovies/MR-EX-trained-mrex-sovereign-small-dialect-wce-s1-repro-20261225

## Resumen
MR-EX-trained-mrex-sovereign-small-dialect-wce-s1-repro-20261225 es un artefacto de reproduccion publicado por ExclusiveMovies el 25 de diciembre de 2026 (repo creado el 28 de diciembre de 2026) que reejecuta la receta del modelo `ExclusiveMoviesOfficial/mrex-sovereign-small-dialect-wce-s1` (card del 16 de diciembre de 2026). No es un modelo de proposito general, sino un clasificador de dialectos arabigos de escala minima: 6.638.481 parametros, arquitectura tipo transformer con vocabulario de 8.738 tokens, embedding de 256 dimensiones, 4 capas, 8 cabezas y longitud de secuencia 64. La cabeza de clasificacion de 32 vias del modulo original se sustituye por una de 5 vias (msa, egypt, gulf, levant, magreb).

El objetivo declarado es doble: verificar que la receta del card original es reproducible y documentar de forma explicita las desviaciones encontradas (modo de evaluacion, semilla de split, hiperparametros no especificados en el card). El resultado medido en modo eval() alcanza un macro-F1(3) de 0.3775 y un macro-F1(5) de 0.2338 sobre el split de test de ArSarcasm-v2 (3.000 filas), frente a 0.3535 y 0.2176 en el card original. El propio autor lo califica como un "smoke-scale artefact" y no como un clasificador desplegable.

Es relevante ahora por su valor metodologico mas que por su rendimiento: documenta una reproduccion completa con curva de desarrollo por epoca, metricas por clase, hashes de checkpoint y una discusion honesta de los limites (clases con 2 o 47 ejemplos de test que no constituyen una medida valida). Como modelo, su utilidad practica es limitada y su licencia de pesos es propietaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (clasificador), config `ModelConfig.size_preset("small", ArabicTokenizer())`: vocab 8.738, embed 256, 4 capas, 8 cabezas, seq 64, cabeza de dialecto de 5 vias |
| Parametros totales | 6.638.481 |
| Parametros activos | No es MoE (no aplica) |
| Longitud de contexto | 64 tokens (longitud de secuencia de la configuracion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles como campo estructurado; el modelo se entrena sobre tweets en arabe (dialectos msa, egypt, gulf, levant, magreb) segun la card |
| Licencia | Peso: proprietary-exclusive-movies-ltd (propietaria de Exclusive Movies Ltd); datos de entrenamiento: ArSarcasm-v2, MIT |
| Formato de pesos | `checkpoint.pt` (diccionario PyTorch con `model_state_dict`, `config`, `step`, `metrics`); sha256 `62cc32cc41397bfa782af23e76a9ba9fb7deac92f85d0f00bbeedd101d2a8689`, 26.580.341 bytes |

## Arquitectura y entrenamiento
Se trata de un transformer pequeno (6,6 M de parametros) generado a partir de `ModelConfig.size_preset("small", ArabicTokenizer())`, con vocabulario de 8.738 tokens, embedding de 256 dimensiones, 4 capas y 8 cabezas de atencion sobre una secuencia maxima de 64 tokens. La arquitectura se implementa en el modulo `sovereign_arabic_llm` (`SovereignArabicLLM`) y termina en una cabeza `dialect_head` que, en esta reproduccion, es de 5 clases en lugar de las 32 del modelo original. El checkpoint no describe la cabeza en su config, por lo que el cargador debe reconstruirla a partir de la forma de `dialect_head.net.4.weight` antes de ejecutar `load_state_dict(..., strict=True)`.

El entrenamiento se hizo con 4 epocas, batch 32, learning rate 0.001, perdida de entropia cruzada (`ce`), semilla 1 y dispositivo CPU sobre el dataset ArSarcasm-v2 (licencia MIT), con un split de desarrollo estratificado del 10 % (semilla 13). La seleccion de epoca se hizo por mejor macro-F1(3) en dev: epoca 2, paso 706. La reproduccion documenta tres decisiones no especificadas en el card original: weight decay 0.01 (valor por defecto de AdamW), sin warmup y sin gradient clipping. El entorno fue torch 2.16.0+cpu, Python 3.12 y un nucleo de CPU. La curva de desarrollo registrada es: epoca 1 (paso 353), loss 1.2677, dev macro-F1(3) 0.4175; epoca 2 (paso 706), loss 1.8484, dev macro-F1(3) 0.4625; epoca 3 (paso 1059), loss 1.1435, dev macro-F1(3) 0.4411; epoca 4 (paso 1412), loss 0.7322, dev macro-F1(3) 0.3903.

## Capacidades
- Clasificacion de 5 variantes dialectales del arabe: msa (arabe moderno estandar), egypt (egipcio), gulf (golfo), levant (levantino) y magreb (magebi).
- Salida de logits por clase sobre secuencias de hasta 64 tokens.
- Entrenado exclusivamente sobre tweets (dominio ArSarcasm-v2); no hay capacidades fuera de ese dominio documentadas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (solo arabe en el dominio de entrenamiento).
- Capacidades especiales (vision, audio, modo de pensamiento): no disponibles.

## Casos de uso
- Validacion de reproducibilidad de recetas: permite a un equipo comprobar que la receta descrita en un card de Hugging Face puede reejecutarse y comparar metricas dev/test frente a las cifras publicadas, con la curva de desarrollo completa y el hash del checkpoint como evidencia.
- Etiquetado exploratorio de dialecto arabe en corpus de redes sociales: para analisis preliminares de tweets donde solo se requiere distinguir arabe estandar frente a variantes coloquiales, dado que la clase msa concentra casi todo el rendimiento (F1 0.5805 en test).
- Filtrado de calidad de datasets arabes: usar la probabilidad de la clase msa como señal aproximada para separar contenido en arabe formal de contenido coloquial en pipelines de limpieza, siempre con revision humana y sin dependencia en las clases minoritarias.
- Pieza de un pipeline de evaluacion de clasificadores dialectales: servir como modelo de referencia de baja capacidad (6,6 M de parametros, inferencia en CPU) contra el que comparar clasificadores mas grandes o ajustados finos en ArSarcasm-v2.
- Pruebas de integracion de carga de checkpoints: ejercita el patron de reconstruccion de cabeza de clasificacion desde el checkpoint (`dialect_head.net.4`) y la carga con `strict=True`, util como test de regresion de la libreria `sovereign_arabic_llm`.
- Prototipado academico de bajo coste: entrenamiento de 4 epocas en una sola CPU y sobre un dataset publico MIT, replicable en entornos sin GPU para ensenar o auditar flujos de experimentacion con splits estratificados.

## Benchmarks y rendimiento

| Metrica | Esta reproduccion (2026-12-25) | Card original (2026-12-16) |
|---|---|---|
| Macro-F1(3) antes, init aleatorio, dev | 0.2481 | 0.1639 |
| Macro-F1(5) antes, init aleatorio, dev | 0.1593 | 0.1197 |
| Macro-F1(3) despues, test, epoca seleccionada | 0.3775 | 0.3535 |
| Macro-F1(5) despues, test, epoca seleccionada | 0.2338 | 0.2176 |
| Epoca / paso seleccionados | 2 / 706 | 1 / 353 |

Metricas por clase en test (3.000 filas), esta reproduccion frente al card original:

| Clase | Esta reproduccion F1 | Card original F1 | Filas en test |
|---|---|---|---|
| msa | 0.5805 | 0.7434 | 2323 |
| egypt | 0.2992 | 0.2705 | 306 |
| gulf | 0.2528 | 0.0000 | 322 |
| levant | 0.0364 | 0.0000 | 47 |
| magreb | 0.0000 | 0.0000 | 2 |

El autor senala que levant (47 filas) y magreb (2 filas) no constituyen medidas validas: una clase con dos ejemplos produce un cero, no una puntuacion. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: muy baja; el checkpoint pesa 26.580.341 bytes (aproximadamente 25,3 MiB) y 6,6 M de parametros caben en cualquier GPU consumer. El entrenamiento documentado se ejecuto en CPU (un nucleo).
- GPU recomendadas: no disponible; no se requiere GPU. Cualquier GPU consumer (GTX 1060 o superior, RTX 30/40, A100, H100) puede ejecutarlo sobradamente, pero es innecesaria.
- Cabe en consumer GPU y en CPU: si, en cualquier CPU moderna y en cualquier GPU consumer.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` + `SovereignArabicLLM` de `sovereign_arabic_llm`). No hay pesos en formatos GGUF o safetensors publicados, por lo que vLLM, llama.cpp, Ollama y TGI no se pueden usar sin conversion previa.
- Latencia y throughput estimados: no disponibles de forma medida; la unica referencia de entorno es torch 2.16.0+cpu, Python 3.12 y un nucleo de CPU. El autor menciona un swing de 0.04 en metricas entre entornos distintos (torch 2.11 en Kaggle con 4 nucleos frente a torch 2.16 en CPU con 1 nucleo) sobre datos identicos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MR-EX-trained-mrex-sovereign-small-dialect-wce-s1-repro-20261225 | 6.638.481 | 64 tokens | Macro-F1(3) test 0.3775; Macro-F1(5) test 0.2338 | Propietaria (pesos) + MIT (datos) | Hugging Face (0 descargas, 0 likes) |
| ExclusiveMoviesOfficial/mrex-sovereign-small-dialect-wce-s1 | 6.638.481 | no disponible | Macro-F1(3) test 0.3535; Macro-F1(5) test 0.2176 | Propietaria (estate) | Referenciado en la card; repositorio original |
| Clasificadores dialectales arabes basados en BERT/AraBERT | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables adicionales en la informacion proporcionada; la unica comparacion documentada es frente al modelo original que esta reproduccion reejecuta.

## Limitaciones y advertencias
- Escala de prueba ("smoke-scale"): 6,6 M de parametros no es un clasificador desplegable en produccion. El propio autor lo califica como artefacto de prueba.
- Sesgo de clase severo: msa concentra 2.323 de las 3.000 filas de test y sostiene practicamente toda la puntuacion. gulf, levant y magreb quedan en o cerca de cero.
- Metricas no validas en clases minoritarias: levant (47 filas) y magreb (2 filas) no son mediciones; no deben citarse como rendimiento.
- Dominio unico: entrenado solo con ArSarcasm-v2 sobre tweets; no dice nada sobre otros dominios, generos o tareas.
- Test no independiente: las 3.000 filas de test son el split que distribuye ArSarcasm-v2, no un corpus independiente.
- Contexto muy corto: 64 tokens; cualquier entrada mas larga se trunca.
- No comparabilidad de la linea base: las cifras "antes" con inicializacion aleatoria dependen de la semilla y difieren entre entornos (0.2481 frente a 0.1639); solo es significativa la comparacion dentro del mismo entorno.
- Diferencia de split: el dev de esta reproduccion tiene 1.255 filas (856/268/65/62/4) frente a 1.254 en el card (856/268/64/62/4); el fichero de entrenamiento tiene 12.548 filas en ambos casos.
- Hiperparametros asumidos: weight decay 0.01, sin warmup y sin gradient clipping no estan en el card original; se eligieron por defecto y se documentan como desviacion.
- Licencia de pesos propietaria (`proprietary-exclusive-movies-ltd`): el uso comercial no esta permitido sin autorizacion expresa de Exclusive Movies Ltd; los datos de entrenamiento son MIT.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en comunidad.
- Sin soporte de tool calling, agentes ni multimodalidad; cualquier expectativa de modelo conversacional es erronea.

## Enlaces
- Hugging Face: https://huggingface.co/ExclusiveMovies/MR-EX-trained-mrex-sovereign-small-dialect-wce-s1-repro-20261225
- Modelo original referenciado en la card: ExclusiveMoviesOfficial/mrex-sovereign-small-dialect-wce-s1 (card fechada el 2026-12-16; no se proporciona URL directa en la informacion disponible)
- Dataset de entrenamiento: ArSarcasm-v2 (licencia MIT; no se proporciona URL en la informacion disponible)
- Libreria de carga: modulo `sovereign_arabic_llm` (`SovereignArabicLLM`); no se proporciona repositorio en la informacion disponible
