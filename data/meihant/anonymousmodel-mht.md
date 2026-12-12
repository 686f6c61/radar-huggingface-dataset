# meihant/AnonymousModel-mht

## Resumen

AnonymousModel-mht es un repositorio de investigación publicado por el usuario meihant que recopila 20 checkpoints de dos ejecuciones de preentrenamiento comparadas de un modelo de texto Qwen3.5-4B inicializado aleatoriamente. Cada familia (Keen-qwen4b-20b y Vanilla-qwen4b-20b) contiene diez checkpoints espaciados aproximadamente cada 2B tokens, desde 2B hasta 20B tokens de cuerpo de entrenamiento, lo que permite estudiar la evolución del aprendizaje a lo largo del preentrenamiento.

El propósito declarado es la investigación sobre dinámicas de preentrenamiento: la familia Keen se entrena con condicionamiento a listas factuales y la familia Vanilla con texto ordinario, de modo que el repositorio sirve como material comparativo de referencia. No es un modelo listo para producción: son modelos base, sin SFT de preguntas y respuestas ni ajuste por instrucciones.

La relevancia es acotada y muy específica: quien quiera analizar curvas de aprendizaje, efectos del condicionamiento en el corpus o diferencias entre checkpoints intermedios dispone aquí de pesos BF16 cargables de forma independiente con Transformers 5.6.2. El repositorio ocupa 2037.5 GB y no incluye pesos en la raíz: cada checkpoint debe cargarse indicando el subdirectorio mediante `subfolder`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), segun tag `qwen3_5` |
| Parametros totales | 4B (Qwen3.5-4B, inicializacion aleatoria) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 safetensors) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16), con configuracion de modelo/generacion y tokenizer |
| Numero de checkpoints | 20 (10 por familia, de 2B a 20B tokens) |
| Tokens de entrenamiento | aproximadamente 20B por ejecucion (checkpoints finales de ~20.156B excluidos) |
| Libreria | transformers 5.6.2 |
| Tamano del repositorio | 2037.5 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen3.5-4B en configuracion de modelo de texto decoder-only, con pesos en BF16. No se trata de un modelo preentrenado desde cero con datos curados para uso general, sino de dos ejecuciones de preentrenamiento con inicializacion aleatoria sobre aproximadamente 20B tokens de cuerpo cada una, con contexto de 4096 tokens. La familia Keen aplica condicionamiento a listas factuales durante el preentrenamiento; la familia Vanilla usa texto ordinario. Esta contraposicion permite aislar el efecto del condicionamiento en el corpus sobre las representaciones aprendidas.

Cada familia incluye diez checkpoints aproximadamente equiespaciados cada 2B tokens (2B, 4B, ..., 20B), lo que facilita el analisis de trayectorias de entrenamiento. Los checkpoints finales de aproximadamente 20.156B tokens se excluyen deliberadamente de la publicacion. No se distribuyen estados del optimizador, estados del scheduler ni registros de entrenamiento. El repositorio incluye `checkpoints.json` como indice de la publicacion y `manifest.json` con hashes de los artefactos; la configuracion habilita la cache de inferencia y los pesos y el vocabulario del tokenizer no se modifican respecto a los checkpoints de entrenamiento.

## Capacidades

- Generacion de texto autoregresiva propia de un modelo base, sin ajuste por instrucciones.
- Continuacion de texto y modelado de lenguaje en ingles.
- Capacidad de aprendizaje de representaciones a lo largo del preentrenamiento, explotable para analisis de checkpoints intermedios.
- Carga independiente de cada checkpoint mediante `subfolder` en Transformers 5.6.2.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Investigacion de dinamicas de preentrenamiento: cargar checkpoints de 2B, 4B, ..., 20B de una misma familia y medir la evolucion de la perplejidad en un corpus de validacion fijo para trazar curvas de aprendizaje.
- Estudio del condicionamiento a listas factuales: comparar en igualdad de tokens los checkpoints Keen y Vanilla para evaluar si el condicionamiento mejora la recuperacion de hechos en tareas de sondeo.
- Analisis de representaciones internas: extraer activaciones de capas intermedias en distintos checkpoints y estudiar la formacion de caracteristicas con tecnicas de probing.
- Punto de partida para SFT experimental: usar un checkpoint intermedio como inicializacion de un ajuste supervisado propio y comparar su eficiencia frente a partir del checkpoint de 20B.
- Reproducibilidad de experimentos: el `manifest.json` con hashes permite verificar la integridad de los artefactos en replicaciones.
- Docencia e investigacion academica: material controlado con dos condiciones experimentales emparejadas para ilustrar efectos del corpus en modelos de 4B.
- Evaluacion de tecnicas de merging o destilacion: disponer de una trayectoria densa de checkpoints facilita experimentos de interpolacion de pesos entre etapas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para pesos de un checkpoint de 4B, mas overhead de activaciones y cache KV; en la practica, 10-12 GB para contextos de 4096 tokens.
- En cuantizacion de 8 bits, el peso se reduce a unos 4 GB; en 4 bits, a unos 2-2.5 GB, aunque el repositorio no publica variantes cuantizadas.
- GPU recomendadas para BF16: A100 40/80 GB, H100, L40S; tambien RTX 4090 (24 GB) con margen suficiente para un unico checkpoint.
- Cabe en GPU de consumo: RTX 4090, RTX 3090, y en tarjetas de 12 GB o mas si se cuantiza.
- Despliegue: Transformers 5.6.2 como via documentada; vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.
- Nota de almacenamiento: el repositorio completo ocupa 2037.5 GB, por lo que conviene descargar solo los subdirectorios de los checkpoints necesarios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AnonymousModel-mht (Keen/Vanilla) | 4B | 4096 | Base, 20 checkpoints de investigacion | no disponible | Hugging Face (meihant) |
| Qwen3.5-4B (modelo de referencia de la familia) | 4B | no disponible en esta informacion | Base/instruido segun variante | no disponible en esta informacion | Hugging Face |
| Pythia (suite de checkpoints, EleutherAI) | 70M-12B | 2048 | Base con checkpoints intermedios | Apache 2.0 (segun versiones publicadas) | Hugging Face |

La comparacion con Pythia es la mas pertinente por su filosofia de publicar checkpoints intermedios para estudio; la comparacion con el Qwen3.5-4B original solo es valida a nivel de arquitectura, ya que AnonymousModel-mht parte de inicializacion aleatoria y no comparte los datos de entrenamiento del modelo oficial.

## Limitaciones y advertencias

- Son modelos base: no responden a instrucciones ni estan alineados; no deben usarse como asistentes sin ajuste posterior.
- La inicializacion es aleatoria y el corpus de preentrenamiento no se describe en detalle, por lo que el rendimiento en tareas downstream es incierto y no validado.
- Solo se declara ingles; el comportamiento en castellano no esta garantizado.
- Contexto de entrenamiento limitado a 4096 tokens.
- Licencia no disponible: no hay autorizacion explicita para uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Riesgo elevado de alucinacion y de texto incoherente, especialmente en checkpoints tempranos (2B-6B tokens).
- Sesgos desconocidos: no se documenta composicion del dataset ni filtrado.
- No se distribuyen estados del optimizador ni registros, lo que limita la reproduccion exacta del entrenamiento.
- El repositorio es enorme (2037.5 GB); la descarga completa es costosa y el acceso por `subfolder` es obligatorio.
- Fechas de creacion y actualizacion del repositorio (2026) posteriores a la informacion habitual de referencia; verificar la vigencia de los artefactos antes de usarlos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/meihant/AnonymousModel-mht
- README de la familia Keen: https://huggingface.co/meihant/AnonymousModel-mht/tree/main/Keen-qwen4b-20b
- README de la familia Vanilla: https://huggingface.co/meihant/AnonymousModel-mht/tree/main/Vanilla-qwen4b-20b
- Indice de checkpoints: `checkpoints.json` en la raiz del repositorio
- Manifiesto de hashes: `manifest.json` en la raiz del repositorio
- Paper, blog o demo: no disponibles en la informacion proporcionada.
