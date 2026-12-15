# LuffyTheFox/Qwen4-35B-A3B-Uncensored-Genesis-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Genesis-GGUF es una distribucion en formato GGUF de un modelo multimodal de tipo Mixture-of-Experts (MoE) derivado de la familia Qwen4, publicada por el usuario LuffyTheFox. El modelo parte de una base ya modificada para eliminar restricciones de contenido (HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced) y se le aplica un postprocesado numerico propietario denominado Genesis, que actua sobre los pesos en crudo sin reentrenamiento.

El modelo combina un codificador de vision con un transformer causal de 35.000 millones de parametros totales, de los cuales solo 3.000 millones se activan por token, mas 20.000 millones en embeddings de n-gramas y 2.000 millones en un modulo MTP (multi-token prediction). La ventana de contexto y los datos de entrenamiento no se detallan en la informacion disponible.

Su relevancia es limitada pero concreta: se trata de una variante experimental orientada a rol y generacion creativa sin filtros, con soporte de modo de razonamiento configurable (`reasoning_effort` con niveles xhigh, high, low y off) y cuantizaciones GGUF para ejecucion en GPU de consumo. La licencia Apache 2.0 es permisiva, pero el caracter no oficial del ajuste y la ausencia de evaluaciones publicadas exigen cautela antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE con codificador de vision |
| Parametros totales | 35B (mas 20B en embeddings de n-gramas y 2B en MTP) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repositorio base incluye BF16-GGUF; no se detallan los niveles concretos) |
| Idiomas soportados | en, zh, multilingue |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |
| Dimension oculta | 2048 |
| Pipeline | image-text-to-text |
| Modelo base | unsloth/Qwen4-35B-A3B-GGUF (via HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con mezcla de expertos y un codificador de vision acoplado, lo que habilita la entrada conjunta de imagen y texto. El modelo declara 35.000 millones de parametros totales con 3.000 millones activos por token, una dimension oculta de 2048 y un modulo adicional de prediccion multi-token (MTP) de 2.000 millones de parametros, junto a 20.000 millones en embeddings de n-gramas. Las etapas de entrenamiento indicadas son preentrenamiento y postentrenamiento, sin que se especifiquen el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

El elemento diferencial es el algoritmo Genesis, descrito por el autor como una reconstruccion estadistica de bloques de tensores en GGUF y safetensors. Segun la model card, corrige pesos saturados, desajustes de escala entre capas, deriva de la media, bloques nulos no dispersos y espectros de pesos distorsionados, aplicando multiplicadores de escala (α) y desplazamientos aditivos (δ) en una base tensorial denominada normalized-sylvester-walsh-hadamard, con un presupuesto de perturbacion declarado de menos del 1 % de la norma de Frobenius. El registro de reparacion documenta tres tensores F16 de las capas 5, 8 y 9 con reduceciones de saturacion sigmoide y de deriva de Wasserstein tras el ajuste. No se aportan metricas de evaluacion que respalden la mejora de instrucciones.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento controlable mediante `reasoning_effort` (xhigh, high, low, off) y `preserve_thinking`.
- Comprension de imagen y texto (pipeline image-text-to-text), con codificador de vision integrado.
- Generacion de codigo y matematicas: capacidades heredadas de la familia Qwen4, aunque sin resultados de benchmarks publicados en la informacion disponible.
- Soporte multilingue declarado para ingles, chino y otros idiomas.
- Ajuste orientado a rol y generacion sin filtros de contenido (variante "Uncensored").
- Decodificacion multi-token (MTP) como mecanismo de aceleracion de la generacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion creativa y roleplay sin filtros: el ajuste "Uncensored" y las plantillas de system prompt incluidas (System_Prompt_Base.txt y System_Prompt_Deep.txt) permiten conversaciones de rol con instrucciones en lenguaje natural, aprovechando el modo de pensamiento para mantener consistencia de personaje.
- Asistentes conversacionales en GPU de consumo: con 3B parametros activos y cuantizacion GGUF, el modelo cabe en una RTX 3060 de 12 GB descargando los pesos MoE a CPU, lo que lo hace viable para prototipos locales de chat.
- Procesamiento de documentos con imagenes: al ser un modelo image-text-to-text, puede describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas en flujos de trabajo locales.
- Generacion de codigo asistida en entornos sin conexion: la arquitectura MoE reduce el coste por token frente a un modelo denso de 35B, permitiendo autocompletado y explicacion de codigo en estaciones de trabajo con una sola GPU.
- Investigacion sobre tecnicas de reparacion de pesos: el algoritmo Genesis y su registro de reparacion lo convierten en un caso de estudio para experimentos de cirugia numerica sobre modelos GGUF, comparando saturacion sigmoide y deriva de Wasserstein antes y despues.
- Evaluacion comparativa de ajustes "uncensored": util como punto de partida para medir el impacto de la eliminacion de filtros en tareas de razonamiento y generacion multilingue frente al modelo base Qwen4-35B-A3B.
- Generacion multilingue en ingles y chino: el soporte declarado de ambos idiomas permite usarlo en tareas de traduccion o redaccion bilingue, aunque sin datos de calidad publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 35B parametros totales, una cuantizacion de 4 bits rondaria los 18-20 GB de VRAM; en BF16 seria de aproximadamente 70 GB. La informacion disponible no detalla los niveles de cuantizacion del repositorio.
- GPU recomendadas: el autor documenta configuracion para RTX 3060 de 12 GB forzando los pesos MoE a CPU (maximo offload a GPU, Expert Cache de 4096, seed 42). Para ejecucion completa en GPU se requeriria una A100 de 40/80 GB, H100 o una RTX 4090 de 24 GB con cuantizacion agresiva.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB con descarga parcial de expertos a CPU, y en RTX 4090 24 GB con cuantizaciones de 4 bits.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI no estan confirmados para esta variante en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LuffyTheFox/Qwen4-35B-A3B-Uncensored-Genesis-GGUF | 35B totales / 3B activos | no disponible | apache-2.0 | GGUF | Ajuste Genesis sobre base uncensored |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | apache-2.0 | GGUF | Modelo base oficial de la familia Qwen4 |
| HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced | 35B totales / 3B activos | no disponible | no disponible | no disponible | Base uncensored sobre la que se aplica Genesis |

El modelo se posiciona como una variante experimental del Qwen4-35B-A3B oficial, con el mismo tamano y patron MoE, pero con un ajuste de pesos propietario y sin evaluaciones publicadas que permitan comparar su rendimiento frente al base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el ajuste "Uncensored" puede aumentar la probabilidad de contenido sensible o inapropiado en produccion.
- Riesgo de alucinacion: no evaluado; la ausencia de benchmarks y de datos de postentrenamiento impide estimar su fiabilidad.
- Limitaciones de contexto e idioma: la longitud de contexto no se especifica; el soporte multilingue se limita a ingles, chino y una declaracion generica de "multilingual".
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el ajuste intermedio pueden tener condiciones adicionales no detalladas.
- Caveats para produccion: el algoritmo Genesis es una tecnica propietaria sin revision por pares; la model card cita un paper de arXiv (2605.29843) solo como uso parcial. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor recomienda una cuantizacion pendiente de publicacion por jan1k.
- La model card incluye direcciones de criptomonedas para donaciones y un contacto personal; no constituyen aval tecnico del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Uncensored-Genesis-GGUF
- Repositorio BF16-GGUF relacionado: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF
- Discusion importante del autor: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF/discussions/3
- Modelo base uncensored: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced
- Modelo base Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Paper citado parcialmente: https://arxiv.org/pdf/2605.29843
- Plantilla de system prompt base: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF/raw/main/System_Prompt_Base.txt
- Plantilla de system prompt profunda: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF/raw/main/System_Prompt_Deep.txt
- Perfil del autor de la cuantizacion recomendada: https://huggingface.co/jan1k
- Discord del proyecto: https://discord.gg/SZ5vacTXYf
