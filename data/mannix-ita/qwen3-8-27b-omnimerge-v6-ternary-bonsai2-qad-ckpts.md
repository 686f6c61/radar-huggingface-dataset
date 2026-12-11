# ManniX-ITA/Qwen3.8-27B-Omnimerge-v6-ternary-bonsai2-qad-ckpts

## Resumen

Qwen3.8-27B-Omnimerge-v6-ternary-bonsai2-qad-ckpts es un repositorio de checkpoints de entrenamiento publicados por el usuario ManniX-ITA dentro del ecosistema OmniMergeKit. No se trata de un modelo listo para inferencia, sino de los estados intermedios y finales de una ejecucion larga de entrenamiento QAD (quantization-aware distillation) sobre pesos ternarios, cuyo resultado son los ficheros GGUF publicados bajo la familia Omnimerge-v6 ternary.

El modelo base de partida es prism-ml/Ternary-Bonsai-2-27B-gguf, un modelo de 27 mil millones de parametros con pesos ternarios (trits), inicializado a su vez a partir de los pesos ternarios y parametros en coma flotante de Ternary-Bonsai-2, mas un delta denominado Omnimerge-v6. El entrenamiento QAD se realiza destilando un profesor BF16 (el propio Omnimerge-v6) mediante divergencia KL sobre una cache on-policy de 6537 filas de 16k tokens.

El repositorio es explicito en su caracter temporal: se mantiene unicamente para reproducibilidad y sera eliminado cuando finalice y se publique la ejecucion posterior inicializada desde Ternary Bonsai 2.5. Su relevancia es, por tanto, de caracter tecnico y de investigacion: documenta el proceso de ternarizacion con top:86, el uso de una tabla de signos Hadamard (prism) y el congelado selectivo de MLP, embedding y lm_head durante el ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion y atencion lineal (linear attention), cabeza MTP; pesos ternarios (trits) con parametros fp asociados |
| Parametros totales | 27B (segun el nombre del modelo base Ternary-Bonsai-2-27B) |
| Parametros activos | no disponible |
| Longitud de contexto | 16k tokens (longitud de las filas de la cache on-policy de entrenamiento; no se especifica la ventana de inferencia del modelo final) |
| Tipos de cuantizacion | Ternaria (trits, ternarizacion top:86); los checkpoints `.pt` contienen latentes y parametros fp ademas de los pesos ternarios |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Checkpoints `torch.save` del entrenador `omk_qad` (`.pt`), divididos en partes de 20 GiB; los GGUF resultantes se publican en el repositorio Omnimerge-v6 ternary, no en este |

## Arquitectura y entrenamiento

La arquitectura es un transformer con atencion estandar y atencion lineal, ademas de una cabeza MTP (multi-token prediction). El estudiante se inicializa a partir de los trits y parametros fp de Ternary-Bonsai-2-27B (PrismML) junto con el delta de Omnimerge-v6. Durante el entrenamiento QAD solo se ajustan la atencion, la atencion lineal y la cabeza MTP; las capas MLP, el embedding y el lm_head permanecen congelados.

El objetivo de entrenamiento es una divergencia KL contra el profesor BF16 Omnimerge-v6, calculada sobre una cache on-policy de 6537 filas de 16k tokens. La ternarizacion emplea una estrategia top:86 y una tabla de signos Hadamard (prism), con un learning rate de 1e-5. La ejecucion consta de 6537 pasos; se conservan checkpoints en el paso 6400, en el 6500 y el final. El checkpoint final reporta una KL held-out de 0.0791 con la exportacion `sfinalbembd` y el token_embd de Bonsai 2.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Ternary-Bonsai-2-27B y del profesor Omnimerge-v6, en la medida en que la destilacion KL los preserve.
- Soporte de atencion lineal, lo que en principio reduce el coste computacional en secuencias largas respecto a atencion cuadratica pura.
- Cabeza MTP (multi-token prediction) entrenada, util para decodificacion especulativa o prediccion de varios tokens por paso.
- Pesos ternarios: huella de memoria reducida en comparacion con un modelo de 27B en BF16.
- Este repositorio no es un artefacto de inferencia: no incluye tokenizador, configuracion de transformers ni GGUF listos para usar, por lo que las capacidades practicas deben evaluarse sobre los GGUF publicados de Omnimerge-v6 ternary.
- Capacidades de tool calling, agentes, vision o audio: no disponible.

## Casos de uso

- Reproduccion de experimentos de ternarizacion: los checkpoints permiten reanudar o auditar la ejecucion QAD (`bonsai_freeze_long_a1.0_fp`) paso a paso, comparando los estados en 6400, 6500 y final.
- Investigacion en quantization-aware distillation: sirve como referencia para estudiar el efecto de congelar MLP, embedding y lm_head mientras se ajustan solo atencion y cabeza MTP contra un profesor BF16.
- Analisis de la estrategia top:86 y de la tabla de signos Hadamard: los estados intermedios permiten medir la evolucion de la KL held-out a lo largo del entrenamiento.
- Desarrollo de herramientas para OmniMergeKit: el formato `omk_qad` (latentes, parametros fp, estado del optimizador y argumentos de ejecucion) es util para probar cargadores y utilidades del entrenador.
- Estudios de eficiencia en memoria: al partir de pesos ternarios de 27B, el repositorio facilita experimentos sobre tecnicas de compresion extrema y su impacto en calidad.
- Base para la siguiente iteracion: la ejecucion posterior inicializada desde Ternary Bonsai 2.5 puede compararse contra estos checkpoints para aislar el efecto de la inicializacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo reportado es la KL held-out de 0.0791 en el checkpoint final (exportacion `sfinalbembd`, token_embd de Bonsai 2).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para este repositorio, que contiene checkpoints de entrenamiento y no pesos listos para servir.
- Los checkpoints completos ocupan 61.7 GB por carpeta, divididos en partes de 20 GiB; requieren espacio en disco equivalente y memoria suficiente para cargar latentes, parametros fp y estado del optimizador con el entrenador `omk_qad`.
- GPU recomendadas: no disponible. El entrenamiento QAD contra un profesor BF16 de 27B sugiere el uso de aceleradores de clase A100/H100, pero no se especifica en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: los `.pt` requieren el entrenador OmniMergeKit (`omk_qad`), no transformers. Para inferencia debe recurrirse a los GGUF de Omnimerge-v6 ternary (llama.cpp u otros runners compatibles con GGUF), no documentados en este repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (checkpoints QAD) | 27B | 16k (entrenamiento) | `.pt` de `omk_qad` | apache-2.0 | Hugging Face, temporal |
| prism-ml/Ternary-Bonsai-2-27B-gguf (base) | 27B | no disponible | GGUF ternario | no disponible | Hugging Face |
| Omnimerge-v6 ternary GGUFs (resultado) | 27B | no disponible | GGUF ternario | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio es temporal y el autor anuncia su eliminacion tras publicar la ejecucion con inicializacion Ternary Bonsai 2.5; no es una dependencia estable para produccion.
- Los ficheros `.pt` no son cargables con transformers: requieren el entrenador `omk_qad` de OmniMergeKit.
- No incluye tokenizador, configuracion ni scripts de inferencia; no es un modelo desplegable tal cual.
- Al ser checkpoints de destilacion KL, su calidad final depende del profesor Omnimerge-v6 BF16 y de la cache on-policy de 6537 filas; no se documentan evaluaciones de calidad downstream.
- La KL held-out de 0.0791 mide solo la divergencia respecto al profesor, no el rendimiento en tareas.
- Solo se ajustaron atencion, atencion lineal y cabeza MTP; MLP, embedding y lm_head conservan los valores de la inicializacion, lo que puede limitar la adaptacion a dominios nuevos.
- Idiomas soportados, sesgos y riesgo de alucinacion: no disponible.
- La licencia apache-2.0 se declara en el repositorio, pero debe verificarse su compatibilidad con las licencias del modelo base y del profesor antes de un uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-Omnimerge-v6-ternary-bonsai2-qad-ckpts
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
