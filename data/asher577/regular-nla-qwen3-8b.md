# asher577/regular-nla-qwen3-8b

## Resumen

Regular NLA (Qwen3-8B, capa 24) es un autoencoder en lenguaje natural (natural language autoencoder, NLA) desarrollado por el usuario asher577 sobre el modelo base Qwen/Qwen3-8B. Su objetivo no es la generacion de texto convencional, sino la interpretabilidad mecanicista: traduce una activacion del flujo residual de la capa 24 del transformer a una explicacion breve en texto libre y, a la inversa, reconstruye la activacion original a partir de esa explicacion. Se publica como base no composicional para comparar con variantes mas avanzadas (Focus NLA y Subspace NLA).

El sistema consta de dos modelos: un verbalizador (`av/`), que es un Qwen3-8B afinado que recibe una activacion inyectada en su propio flujo residual en un token marcador y escribe una explicacion corta; y un reconstructor (`ar/`), un Qwen3-8B truncado a sus primeras 25 capas con una cabeza lineal de 4096 a 4096 que devuelve la representacion a partir de la explicacion. La metrica principal es la fraccion de varianza explicada (FVE), que ronda el 79,5 % en datos retenidos alrededor del paso 1.000.

Es relevante porque propone una via de interpretabilidad basada en lenguaje natural en lugar de sondas clasificadoras o diccionarios de caracteristicas, y porque libera los pesos, las plantillas de prompt y el codigo de inferencia bajo licencia Apache 2.0, lo que permite reproducir y auditar el pipeline completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) con inyeccion de activaciones en el flujo residual; verbalizador completo y reconstructor truncado a 25 capas con cabeza lineal 4096 a 4096 |
| Parametros totales | No disponible de forma explicita; el modelo base Qwen3-8B tiene 8,2 mil millones de parametros aproximadamente (verbalizador y reconstructor comparten ese orden de magnitud, el reconstructor con menos capas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; heredada de Qwen3-8B (32.768 tokens en la version base) |
| Tipos de cuantizacion | No disponible; los pesos se publican en bf16 |
| Idiomas soportados | No disponibles (el modelo base Qwen3-8B es multilingue, pero la model card no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face); verbalizador en `av/` con el LoRA RL fusionado; reconstructor en `ar/` mas `value_head.safetensors` |
| Capa objetivo | Capa 24 (hidden_states[25] en numeracion de Hugging Face) |
| Dimension de activacion | 4096 |
| Token marcador | ㈎ (token 149705) |
| Tamano del repositorio | 27,4 GB |
| Metrica principal | FVE (fraccion de varianza explicada), ~79,5 % en held-out hacia el paso 1.000 |

## Arquitectura y entrenamiento

El verbalizador es un Qwen3-8B afinado que recibe la activacion `x` (flujo residual a la salida de la capa 24, d = 4096) inyectada en el token marcador ㈎ dentro de etiquetas `<concept>...</concept>`: en la salida de la capa 1 del decoder, el residual `h` en la posicion del marcador se sustituye por `h + |h| * x / |x|`. El prompt es la plantilla `actor` de `nla_meta.yaml` como un unico turno de usuario, con la plantilla de chat aplicada y sin instruccion adicional; la respuesta queda dentro de etiquetas `<explanation>`. El reconstructor envuelve la explicacion completa en la plantilla `critic` (`Summary of the following text: <text>...</text> <summary>`) y su ultimo estado oculto en el ultimo token, reescalado a norma sqrt(d), pasa por la cabeza lineal para producir `x_hat`. La FVE se define como `1 - MSE(n(x_hat), n(x)) / 0.564`, donde `n` reescala el vector a norma sqrt(d) y el denominador es la varianza de las activaciones normalizadas en el pool de entrenamiento.

El entrenamiento parte de activaciones extraidas de texto web (FineFineWeb), con 10 posiciones de token por documento, todas en la posicion 50 o posterior. Hay un arranque supervisado: el verbalizador se afina sobre explicaciones escritas por Claude del texto hasta cada posicion, en el formato del articulo original de NLA, y el reconstructor se afina en la direccion inversa (explicacion a activacion). Despues se aplica aprendizaje por refuerzo con GRPO (512 activaciones x 8 muestras por paso, generacion limitada a 150 tokens), con recompensa igual a la calidad de reconstruccion de la explicacion. El verbalizador se entrena como LoRA de rango 128 con penalizacion KL de 0,01 respecto al arranque supervisado, y el reconstructor se afina completamente a la vez. Los pesos liberados del verbalizador corresponden al paso 1.000 de una ejecucion de 4.000 pasos (los pasos tempranos producen explicaciones mas coherentes); el reconstructor liberado es del paso 4.000, porque no se guardo ninguno del paso 1.000.

## Capacidades

- Verbalizacion de activaciones: dada una activacion del flujo residual de la capa 24 de Qwen3-8B, produce una explicacion breve en texto libre (la plantilla pide dos o tres fragmentos cortos).
- Reconstruccion de activaciones: dada una explicacion textual, devuelve un vector de 4096 dimensiones que aproxima la activacion original.
- Evaluacion cuantitativa mediante FVE, con un pipeline reproducible.
- Lectura de activaciones en posiciones de token concretas de un texto de entrada (quickstart con `--text` y modo `--chat` para leer el ultimo token del mensaje).
- Aviso automatico sobre tokens "sink" con norma superior a 10 veces la mediana, donde las lecturas no son fiables.
- No es un modelo de proposito general: no se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido. Las etiquetas think del modelo base no forman parte del pipeline descrito.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: leer el estado residual de la capa 24 de Qwen3-8B en una posicion concreta para obtener una descripcion en lenguaje natural de lo que el modelo representa en ese punto, y comparar con sondas clasificadoras o diccionarios de caracteristicas.
- Auditoria de representaciones internas: aplicar el pipeline a dominios concretos (texto legal, medico, financiero) para detectar que conceptos se activan en capas intermedias antes de que el modelo genere una respuesta.
- Linea base para metodos avanzados: servir como referencia no composicional frente a Focus NLA y Subspace NLA, permitiendo medir si las variantes composicionales mejoran la FVE o la legibilidad de las explicaciones.
- Analisis de sesgos y contenido sensible: verbalizar activaciones en textos con sesgo de genero, raza o ideologia para inspeccionar que representaciones se codifican en el flujo residual y en que capa aparecen.
- Docencia y divulgacion tecnica: usar el quickstart con un texto corto para mostrar de forma tangible como un transformer codifica el contexto en vectores internos y como se pueden traducir a lenguaje natural.
- Depuracion de comportamientos anomalos: localizar posiciones de token donde la activacion tiene norma anomala (tokens sink) o donde la explicacion contradice el texto de entrada, como senal de fallo en el procesamiento.
- Validacion de pipelines de entrenamiento: reproducir el calculo de FVE con los pesos liberados para verificar que la infraestructura de evaluacion coincide con la reportada (~79,5 % en held-out).

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| FVE en held-out | ~79,5 % | Media de evaluaciones entre los pasos 950 y 1.050, 64 activaciones retenidas por evaluacion, medida con el reconstructor de ese mismo paso |
| FVE del reconstructor liberado | No disponible | El reconstructor liberado es del paso 4.000 y no se reporta su FVE |
| MMLU, HumanEval, GSM8K y similares | No disponibles | El modelo no esta orientado a tareas generativas estandar; no se publican resultados en la informacion disponible |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20 GB para ejecutar el quickstart completo, segun la model card.
- Descarga necesaria: 27 GB del repositorio `asher577/regular-nla-qwen3-8b` mas 16 GB de Qwen/Qwen3-8B.
- GPU recomendadas: una GPU con al menos 20 GB de memoria; encajan A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) en el limite.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) o RTX 3090 (24 GB), siempre que no se carguen simultaneamente otros modelos grandes.
- Opciones de despliegue: el repositorio `nla` proporciona helpers de inferencia en `nla/` y el ejemplo end-to-end `scripts/hf_quickstart.py`; instalacion con `pip install -e . einops` desde la raiz del repositorio. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Regular NLA (Qwen3-8B, capa 24) | ~8,2 B (verbalizador), reconstructor truncado a 25 capas | No disponible (heredado de Qwen3-8B) | Autoencoder en lenguaje natural, no composicional | Apache 2.0 | Pesos y codigo publicos |
| Focus NLA | No disponible | No disponible | NLA composicional (mencionado como variante en la model card) | No disponible | No disponible en la informacion proporcionada |
| Subspace NLA | No disponible | No disponible | NLA composicional (mencionado como variante en la model card) | No disponible | No disponible en la informacion proporcionada |
| Qwen3-8B (modelo base) | ~8,2 B | 32.768 tokens (version base) | Transformer decoder-only de proposito general | Apache 2.0 | Publico en Hugging Face |

La comparativa se limita a las variantes citadas en la propia model card y al modelo base; no se dispone de datos de rendimiento de Focus NLA ni de Subspace NLA en la informacion proporcionada.

## Limitaciones y advertencias

- Las lecturas solo son fiables en posiciones de token 50 o posteriores: los tokens anteriores quedan fuera de la distribucion de entrenamiento.
- Los tokens "sink" (norma de activacion superior a 10 veces la mediana, como los que anade la plantilla de chat tras el mensaje) producen lecturas no fiables, y la FVE no lo detecta porque esas activaciones apuntan en direcciones casi identicas y se reconstruyen bien. El quickstart avisa de estos tokens y el modo `--chat` lee el ultimo token del mensaje en lugar de los anadidos por la plantilla.
- Una lectura es la descripcion del verbalizador, no una transcripcion del texto: las frases entrecomilladas y los detalles concretos pueden ser erroneos y deben contrastarse con la entrada.
- El verbalizador liberado es del paso 1.000 de una ejecucion de 4.000, mientras que el reconstructor es del paso 4.000; la FVE reportada (~79,5 %) se midio con el reconstructor del paso 1.000, no con el liberado.
- El reconstructor imprime un aviso al cargarse porque `lm_head.weight` y `model.norm.weight` se inicializan de nuevo; es esperado, ya que lee la ultima capa del decoder directamente y sustituye ambos por identidades.
- El modelo no es de proposito general: no se documenta soporte de tool calling, agentes, vision ni audio.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-8B tiene su propia licencia que debe verificarse por separado.
- No se declaran idiomas soportados; el comportamiento en idiomas distintos del ingles no esta documentado.
- El repositorio ocupa 27,4 GB y el quickstart requiere descargar tambien Qwen/Qwen3-8B (16 GB), lo que implica un consumo de almacenamiento y ancho de banda considerable.
- No hay descargas ni likes registrados en el momento de la consulta, y el modelo se publico en noviembre de 2026, por lo que no existe validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/asher577/regular-nla-qwen3-8b
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de codigo `nla` (mencionado en la model card, sin URL explicita): no disponible
- Articulo original de NLA (mencionado en la model card, sin URL explicita): no disponible
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
