# naiss-se/prelude-9b-sv-hemma-v0.2

## Resumen

Prelude 9B SV Hemma v0.2 es un ajuste fino supervisado (SFT) del modelo sueco `openeurollm/Prelude-SFT-Propella-Excellent-v0.2`, desarrollado por naiss-se dentro de la serie Hemma de Renaissance Labs. El objetivo es mejorar la calidad del sueco generado por el modelo base, que presenta errores tipograficos y concatenaciones de palabras, mediante un conjunto de datos de 27.119 filas con licencia abierta que combina material sueco con datos de replay de codigo y razonamiento.

El modelo se entrena con QLoRA de 4 bits sobre MLX en un unico MacBook con chip M5 y 32 GB de memoria unificada, lo que demuestra la viabilidad de hacer post-entrenamiento en hardware de consumo Apple. Se distribuye tanto como pesos fusionados en 4 bits listos para inferencia como con los adaptadores LoRA sin fusionar, lo que facilita su reutilizacion y auditoria.

La relevancia actual radica en dos factores: por un lado, refuerza la calidad linguistica del sueco en un modelo de 9.000 millones de parametros con licencia Apache 2.0; por otro, documenta de forma transparente el proceso de entrenamiento y una evaluacion comparativa frente al modelo base y frente a una variante mayor de 12B, lo que permite valorar el coste-beneficio del ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3, segun tags del repositorio) |
| Parametros totales | 9.093.567.488 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); adaptadores LoRA sin fusionar en safetensors |
| Idiomas soportados | sueco (sv), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), adaptadores LoRA en safetensors |
| Tamano del repositorio | 5,3 GB |
| Parametros entrenables | 19,4 M (0,213 % del total) |
| Libreria | MLX |

## Arquitectura y entrenamiento

El modelo parte de `openeurollm/Prelude-SFT-Propella-Excellent-v0.2`, un transformer de 9B parametros etiquetado como Qwen3 en los tags del repositorio. Sobre esa base se aplica un ajuste fino supervisado con QLoRA de 4 bits en MLX: rango 16, escala 32, dropout 0,05, aplicado a las 16 capas superiores, con 19,4 millones de parametros entrenables (0,213 % del total). El entrenamiento se ejecuta durante 2.000 pasos (664.000 tokens supervisados), con batch size 1, acumulacion de gradiente de 8 pasos, tasa de aprendizaje 1e-5 con decaimiento coseno y 100 pasos de calentamiento, enmascaramiento del prompt y checkpointing de gradiente.

El conjunto de datos es `RenaissanceLabsEU/hemma-sv-sft-v0.2`, con 27.119 filas que combinan datos suecos con licencia abierta y datos de replay de codigo y razonamiento. Los hiperparametros se mantienen identicos a los del modelo hermano `RenaissanceLabsEU/gemma-4-12b-sv-hemma-v0.1`, lo que permite una comparacion controlada entre ambos. El entrenamiento completo se realizo en un unico MacBook con chip M5, 32 GB de memoria unificada, a unos 125 tokens por segundo, con un tiempo total de aproximadamente 1 hora y 35 minutos. La mejor perdida de validacion (0,869) se alcanza en el paso 1.200, que es el checkpoint que se publica como adaptador principal.

## Capacidades

- Generacion de texto conversacional en sueco e ingles.
- Redaccion de correo electronico y textos administrativos en sueco idiomatico y con estilo klarspråk (lenguaje claro), segun la evaluacion cualitativa del autor.
- Razonamiento y codigo heredados del modelo base, reforzados con datos de replay en el ajuste.
- Capacidad de continuar el ajuste: se publican los adaptadores LoRA sin fusionar para reutilizarlos o combinarlos.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- No se documenta un modo de razonamiento explicito (thinking mode) ni etiquetas think en la model card.

## Casos de uso

- Redaccion de correo electronico administrativo en sueco: el ajuste mejora la naturalidad y reduce errores tipograficos respecto al modelo base, por lo que es adecuado para generar borradores de comunicaciones formales en entidades publicas y empresas suecas.
- Atencion al cliente en sueco: el modelo puede mantener conversaciones multi-turno en sueco con un registro mas natural que la base, util para asistentes de soporte en mercados nordicos.
- Localizacion de contenidos al sueco: traduccion y adaptacion de textos desde el ingles con un estilo mas idiomatico, apoyandose en la mejora cualitativa observada en la evaluacion.
- Generacion de documentacion tecnica bilingue sueco-ingles: el modelo conserva el rendimiento en codigo del modelo base y anade mejor calidad linguistica en sueco.
- Base para ajustes posteriores: al publicarse los adaptadores LoRA sin fusionar, sirve como punto de partida para experimentos de post-entrenamiento en MLX sobre hardware Apple.
- Prototipado e investigacion en hardware de consumo: permite reproducir el pipeline completo de QLoRA en un MacBook con 32 GB, util para equipos con recursos limitados que quieran validar tecnicas de ajuste antes de escalar.
- Evaluacion comparativa de tecnicas de ajuste: la publicacion de logs de evaluacion antes/despues y de hiperparametros identicos a la variante de 12B facilita estudios controlados sobre el efecto del tamano y los datos en la calidad del sueco.

## Benchmarks y rendimiento

Los datos proceden de la evaluacion del autor sobre 64 pares de `Tarnyd/sv-blimp` y 30 preguntas de `liu-nlp/swedish-facts-v1`, en 4 bits MLX.

| Modelo | Perdida de validacion | Sv-BLiMP (64 pares) | Swedish Facts (30 preguntas) | Calidad cualitativa en sueco |
|---|---:|---:|---:|---|
| Prelude-SFT-Propella-Excellent-v0.2 (base) | 1,815 | 33/64 (51,6 %) | 3/30 (10,0 %) | Errores tipograficos y palabras concatenadas |
| prelude-9b-sv-hemma-v0.1 (1.200 pasos, datos v0.1) | 1,434 | 32/64 (50,0 %) | 3/30 (10,0 %) | Limpio, ligeramente formal |
| prelude-9b-sv-hemma-v0.2 (2.000 pasos, datos v0.2) | 0,869 (paso 1.200) | 32/64 (50,0 %) | 4/30 (13,3 %) | Sueco natural e idiomatico en correo y klarspråk |
| gemma-4-12b-sv-hemma-v0.1 (2.000 pasos, datos v0.2) | 1,059 | 61/64 (95,3 %) | 2/30 (6,7 %) | Sueco de nivel nativo y codigo limpio |

La mejora principal de esta version se observa en la perdida de validacion y en la calidad cualitativa del texto, mientras que las metricas de conocimiento factual (Sv-BLiMP y Swedish Facts) apenas cambian respecto al modelo base y quedan muy por debajo de la variante de 12B. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos fusionados en 4 bits ocupan aproximadamente 4,8 GB, por lo que la inferencia requiere en torno a 6-8 GB de memoria considerando el contexto y el runtime.
- GPU recomendadas: no se documentan; el modelo esta empaquetado para MLX, que se ejecuta en Apple Silicon (serie M). Para CUDA seria necesario reconvertir los pesos.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM tras conversion a otro formato; en Apple Silicon funciona en equipos con memoria unificada de 16 GB o superior.
- Opciones de despliegue: MLX (libreria nativa del repositorio). No se documenta soporte directo para vLLM, llama.cpp, Ollama ni TGI, aunque la conversion a GGUF seria posible a partir de los pesos safetensors.
- Latencia y throughput: el autor reporta aproximadamente 125 tokens por segundo durante el entrenamiento en un M5 con 32 GB; no se publican cifras de inferencia.
- Entrenamiento reproducible: un unico MacBook con M5 y 32 GB, aproximadamente 1 hora y 35 minutos para 2.000 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad sueca (Sv-BLiMP / Facts) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| prelude-9b-sv-hemma-v0.2 | 9,09 B | no disponible | 32/64 (50,0 %) / 4/30 (13,3 %) | Apache 2.0 | Hugging Face (MLX 4 bits + LoRA) |
| Prelude-SFT-Propella-Excellent-v0.2 (base) | 9,09 B | no disponible | 33/64 (51,6 %) / 3/30 (10,0 %) | no disponible en la informacion | Hugging Face |
| prelude-9b-sv-hemma-v0.1 | 9,09 B | no disponible | 32/64 (50,0 %) / 3/30 (10,0 %) | Apache 2.0 | Hugging Face |
| gemma-4-12b-sv-hemma-v0.1 | 12 B (aproximado) | no disponible | 61/64 (95,3 %) / 2/30 (6,7 %) | no disponible en la informacion | Hugging Face |

La variante de 12B supera ampliamente a la de 9B en conocimiento linguistico sueco medido por Sv-BLiMP, mientras que la de 9B obtiene mejor resultado en Swedish Facts. La comparacion sugiere que el ajuste de 9B mejora la fluidez y naturalidad del texto mas que el conocimiento factual.

## Limitaciones y advertencias

- El rendimiento en conocimiento factual sueco es bajo: 4 de 30 preguntas correctas en Swedish Facts y 32 de 64 en Sv-BLiMP, similar al modelo base.
- La mejora respecto a la version 0.1 es principalmente cualitativa (naturalidad y estilo), no en metricas objetivas de conocimiento.
- Riesgo de alucinacion en datos factuales, especialmente en dominios especializados no cubiertos por el conjunto de datos de ajuste.
- El conjunto de datos de entrenamiento es pequeno (27.119 filas) y puede introducir sesgos de estilo o de dominio propios de su composicion.
- El modelo esta empaquetado para MLX; su uso fuera de Apple Silicon requiere conversion de pesos y validacion adicional.
- La longitud de contexto no se documenta en la informacion disponible, lo que impide garantizar ventanas largas en produccion.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y del dataset antes de un uso comercial.
- No se documentan evaluaciones de seguridad, sesgo ni robustez frente a prompts adversarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/prelude-9b-sv-hemma-v0.2
- Modelo base: https://huggingface.co/openeurollm/Prelude-SFT-Propella-Excellent-v0.2
- Dataset de ajuste: https://huggingface.co/datasets/RenaissanceLabsEU/hemma-sv-sft-v0.2
- Variante de 12B de la serie Hemma: https://huggingface.co/RenaissanceLabsEU/gemma-4-12b-sv-hemma-v0.1
- Benchmark Sv-BLiMP: https://huggingface.co/Tarnyd/sv-blimp
- Benchmark Swedish Facts: https://huggingface.co/liu-nlp/swedish-facts-v1
