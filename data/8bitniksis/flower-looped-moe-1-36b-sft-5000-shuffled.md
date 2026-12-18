# 8bitniksis/flower-looped-moe-1.36b-sft-5000-shuffled

## Resumen

Flower-1.36B-A0.3B-Instruct (repositorio `8bitniksis/flower-looped-moe-1.36b-sft-5000-shuffled`) es un checkpoint conversacional bilingue (ruso e ingles) de caracter experimental, desarrollado por el usuario 8bitniksis. Parte del modelo base Flower-1.36B-A0.3B-Base (checkpoint Base 122000) y se ha afinado con 5.000 pasos de supervised fine-tuning sobre dialogos humanos en ruso e ingles, mezclados con semilla 1337 antes del empaquetado.

La arquitectura es Flower Looped MoE, una variante de mezcla de expertos con 16 bloques distintos pero 20 ejecuciones de bloque, 16 expertos enrutados por bloque con enrutamiento top-2 y un experto compartido. El modelo tiene 1.359.258.624 parametros unicos, aunque en cada ruta de token solo se usan entre 302.294.016 y 340.042.752 pesos (incluida la proyeccion de salida), de ahi la denominacion A0.3B. La ventana de contexto es de 2.048 tokens y el vocabulario BPE es de 32.776 entradas.

Es relevante como ejemplo de arquitectura MoE "looped" de bajo coste por token, pero su uso practico esta muy limitado: el runtime nativo `flower-lm` es de acceso restringido, la distribucion es un unico `weights.pt` en FP16 (2,72 GB) sin formatos estandar y el propio autor advierte de respuestas fluidas pero factualmente incorrectas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flower Looped MoE (16 bloques distintos, 20 ejecuciones de bloque, 16 expertos por bloque, top-2, un experto compartido) |
| Parametros totales | 1.359.258.624 |
| Parametros activos | 302.294.016 - 340.042.752 por ruta de token (incluida la proyeccion de salida) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (solo se distribuye FP16) |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `weights.pt` (PyTorch FP16, 2,72 GB) + `manifest.json` con SHA-256 |
| Vocabulario | BPE de 32.776 tokens |
| Version de pesos | v0.1.0-snapshot.1 |
| Modelo base | 8bitniksis/Flower-1.36B-A0.3B-Base (finetune) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE denominada Flower Looped MoE. Consta de 16 bloques distintos que se ejecutan 20 veces en total, lo que implica reutilizacion de bloques (looping). Cada bloque contiene 16 expertos enrutados con enrutamiento top-2 y un experto compartido, de modo que por cada token se activan dos expertos enrutados mas el compartido. El numero total de parametros unicos es 1.359.258.624, mientras que el coste real por token ronda los 302-340 millones de pesos.

El entrenamiento parte del checkpoint Base 122000 del modelo base Flower-1.36B-A0.3B-Base y aplica 5.000 pasos de supervised fine-tuning (SFT). El dataset de SFT combina dialogos y QA escritos por humanos en ruso e ingles, mezclados con semilla 1337 antes del empaquetado. La model card cita explicitamente Natural Questions Open, TyDi QA y otras fuentes de dialogo y QA. No se documenta el uso de RLHF, DPO ni datos sinteticos, ni el numero total de tokens vistos durante el preentrenamiento del modelo base.

## Capacidades

- Generacion de texto conversacional bilingue en ruso e ingles.
- Respuesta a preguntas (QA) abiertas, con especializacion aparente en Natural Questions Open y TyDi QA.
- Dialogo multi-turno dentro de la ventana de 2.048 tokens.
- Generacion con parametros de muestreo configurables (temperature, top_k, top_p, semilla) segun el ejemplo de la model card.
- Soporte de parada por `eos_id` y por el token `<|eot|>`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No se documenta capacidad de generacion de codigo ni de matematicas mas alla de lo que pueda surgir del SFT de QA.

## Casos de uso

- Prototipado de investigacion en arquitecturas MoE con reutilizacion de bloques: el modelo permite estudiar el comportamiento de un MoE "looped" con 16 bloques y 20 ejecuciones, comparando coste por token (302-340 M pesos activos) frente a calidad.
- Experimentos academicos de SFT bilingue ruso-ingles: sirve como referencia reproducible de un ajuste de 5.000 pasos sobre dialogos humanos con semilla fija (1337).
- Evaluacion de tokenizadores BPE de 32.776 entradas en ruso e ingles: util para analizar la eficiencia de codificacion en ambos idiomas.
- Investigacion sobre QA abierta en ruso: el SFT incluye TyDi QA, por lo que puede emplearse para estudiar el comportamiento de un modelo pequeno en preguntas factuales en ruso.
- Estudio de alucinacion en modelos pequenos: el autor advierte explicitamente de respuestas fluidas pero incorrectas, lo que lo hace util como caso de analisis de fiabilidad.
- Base para futuros finetunes o ablaciones: al estar bajo Apache 2.0 y distribuirse el conjunto completo en FP16, puede servir como punto de partida para experimentos de destilacion o cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP16 ocupa 2,72 GB en disco; en memoria, sumando pesos y activaciones para 2.048 tokens de contexto, se estima un rango de 4 a 6 GB de VRAM, aunque no hay datos oficiales publicados.
- GPU recomendadas: no disponible. El runtime `flower-lm` requiere CUDA, pero no se especifican modelos de GPU probados.
- Cabida en GPU de consumo: por tamano (1,36 B parametros totales, 0,3 B activos) es plausible que quepa en GPUs de consumo con 8 GB o mas (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti), pero no esta verificado por el autor.
- Opciones de despliegue: exclusivamente el runtime nativo `flower-lm` (Python + CUDA), cuyo codigo fuente esta restringido. No hay soporte documentado para vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flower-1.36B-A0.3B-Instruct | 1,36 B totales / 0,3 B activos | 2.048 | ru, en | Apache 2.0 | Runtime propietario restringido, pesos en `weights.pt` |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 | multilingue | Apache 2.0 | Estandar (safetensors, GGUF, vLLM, llama.cpp) |
| SmolLM2-1.7B-Instruct | 1,7 B | 8.192 | en (principalmente) | Apache 2.0 | Estandar (safetensors, GGUF, vLLM, llama.cpp) |
| Gemma 2 2B Instruct | 2,6 B | 8.192 | multilingue | Gemma Terms | Estandar (safetensors, GGUF) |

La comparativa se limita a datos de especificaciones; no hay benchmarks publicados del modelo Flower que permitan comparar calidad. La principal desventaja frente a los alternativas es la falta de formatos estandar y de runtime abierto, pese a la licencia Apache 2.0 de los pesos.

## Limitaciones y advertencias

- El autor advierte que el checkpoint puede producir respuestas breves y fluidas pero factualmente incorrectas; el riesgo de alucinacion es alto en un modelo de este tamano.
- La ventana de contexto es de solo 2.048 tokens, insuficiente para tareas que requieran contexto largo.
- Solo soporta ruso e ingles; no hay evidencia de capacidad en castellano ni en otros idiomas.
- El runtime `flower-lm` es de acceso restringido y requiere CUDA; sin el, los pesos `weights.pt` no son directamente utilizables en ecosistemas estandar como transformers, vLLM o llama.cpp.
- No se distribuyen versiones cuantizadas (GGUF, AWQ, GPTQ), lo que dificulta el despliegue en hardware limitado.
- Es un checkpoint experimental (version v0.1.0-snapshot.1) con 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa.
- Aunque la licencia es Apache 2.0, el uso comercial esta condicionado por la disponibilidad del runtime propietario.
- No hay documentacion sobre sesgos, datos de preentrenamiento ni evaluaciones de seguridad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/8bitniksis/flower-looped-moe-1.36b-sft-5000-shuffled
- Modelo base: https://huggingface.co/8bitniksis/Flower-1.36B-A0.3B-Base
- Natural Questions Open: https://github.com/google-research-datasets/natural-questions/tree/master/nq_open
- TyDi QA: https://github.com/google-research-datasets/tydiqa
- Version de pesos (referencia en model card): releases/v0.1.0-snapshot.1.json (ruta relativa dentro del repositorio)
