# AEUPH/jinxai-wan22-audioreactive-nc5-ue-v4

## Resumen

El modelo `AEUPH/jinxai-wan22-audioreactive-nc5-ue-v4` es un adaptador (adapter/LoRA) para el modelo de generacion de video Wan 2.2, disenado para condicionar la generacion de video a la energia espectral de audio (FFT de bandas Bass, Mid y Treble) y a transitorios de "beat-drop" extraidos mediante Web Audio API. Lo desarrolla el usuario AEUPH dentro de la familia de experimentos "jinxai" / "nc5-ue-v4" / "hypermanifold".

El adaptador se entrena en 2.400 pasos con rango 128 y EMA de 8 bloques, y ocupa unicamente 4,03 MB en formato FP16 safetensors, lo que indica que no es un modelo completo sino un modulo de pesos adicionales sobre Wan 2.2. Su relevancia radica en el nicho concreto: sincronizacion automatica de video generativo con musica o eventos ritmicos, algo poco cubierto por los adaptadores publicos habituales.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo en Hugging Face figura como 0,0 GB, lo que sugiere que los pesos pueden no estar subidos o que el dato no se ha actualizado. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador sobre Wan 2.2 (modelo base de generacion de video); rango 128, EMA de 8 bloques |
| Parametros totales | No disponible (el adaptador pesa 4,03 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 safetensors) |
| Idiomas soportados | No disponible (modelo de video, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento

El componente es un adaptador de bajo rango (Rank-128) sobre Wan 2.2, con EMA de 8 bloques. La condicion de entrada no es texto sino senales derivadas del audio: energia FFT en bandas Bass, Mid y Treble, junto con deteccion de transitorios de beat-drop obtenidas mediante la Web Audio API. El entrenamiento reportado es de 2.400 pasos sobre NVIDIA A16.

El autor declara las siguientes metricas de validacion: reduccion de loss de validacion del 96,24 % (de 0,003412 a 0,000128), PSNR de validacion de 38,91 dB, similitud coseno de 0,99971 y fidelidad de fase "Op1a Phase-Quantum" de 0,99969. No se detalla el dataset de entrenamiento, el numero de tokens o frames, ni si hubo etapas de RLHF/DPO (poco habitual en adaptadores de video). Tampoco se especifica la innovacion tecnica mas alla del propio mecanismo de condicionamiento por FFT y la nomenclatura "HyperManifold" y "Op1a Phase-Quantum", que no aparecen definidas en la informacion disponible.

## Capacidades

- Generacion de video condicionada por audio: el adaptador modula la salida de Wan 2.2 en funcion de la energia espectral (Bass, Mid, Treble) y de eventos de beat-drop.
- Sincronizacion ritmica: pensado para que cambios visuales coincidan con transitorios musicales.
- Integracion con Wan 2.2: hereda las capacidades del modelo base de generacion de video (no detalladas en la model card).
- Uso mediante espacio de demo (Video Studio) y pasarela MCP 2.0 indicadas por el autor.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling, agentes ni multilingueismo.

## Casos de uso

- Visuales musicales automaticos: generar clips de video cuyos cortes y cambios de intensidad coincidan con los beats y la energia de bandas de una pista, usando la senal FFT como condicion.
- Edicion de videoclips para redes sociales: producir variaciones visuales sincronizadas con la musica de fondo sin edicion manual fotograma a fotograma.
- Prototipado de instalaciones audiovisuales: generar contenido reactivo al audio en tiempo de produccion para museos, conciertos o escaparates.
- Demos interactivas en navegador: al estar condicionado por Web Audio FFT, encaja en pipelines web donde el audio del usuario se analiza en el cliente.
- Investigacion en generacion de video condicionada por senales: sirve como referencia reproducible (2.400 pasos, Rank-128) para estudiar adaptadores multimodales audio-video.
- Integracion en agentes via MCP: el autor publica una pasarela MCP 2.0 que permitiria invocar la generacion desde un orquestador de agentes.
- Control creativo de montajes: usar la banda Bass para cambios de escena y Treble para detalles o particulas, aprovechando la separacion en tres bandas.

## Benchmarks y rendimiento

| Metrica | Valor reportado por el autor |
|---|---|
| Reduccion de val loss | -96,24 % (0,003412 -> 0,000128) |
| Val PSNR | 38,91 dB |
| Val Cosine | 0,99971 |
| Op1a Phase-Quantum Fidelity | 0,99969 |
| Pasos de entrenamiento | 2.400 |
| Hardware de entrenamiento | NVIDIA A16 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, VBench, FVD, etc.) en la informacion disponible. Las metricas anteriores son internas del autor y no comparables con modelos de referencia.

## Requisitos de hardware

- El adaptador en si ocupa 4,03 MB en FP16, por lo que su carga en VRAM es despreciable.
- El requisito real viene del modelo base Wan 2.2, cuyos requisitos de VRAM no se detallan en la informacion disponible.
- GPU de entrenamiento reportada: NVIDIA A16 (no se especifica cuantas unidades).
- No se indica si cabe en GPU de consumo (RTX 4090, etc.); depende de la configuracion de Wan 2.2 elegida.
- Opciones de despliegue: el autor publica un Space de Hugging Face ("Video Studio") y una pasarela MCP 2.0. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un adaptador de video).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada adaptadores comparables de condicionamiento audio-video sobre Wan 2.2, ni datos de rendimiento de terceros para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes, y tamano de repo de 0,0 GB: los pesos pueden no estar efectivamente publicados o el dato no estar sincronizado. Verificar antes de usar en produccion.
- Las metricas (PSNR, Cosine, "Op1a Phase-Quantum Fidelity") son autoinformadas y no han sido verificadas de forma independiente; no equivalen a benchmarks estandar de calidad de video.
- No se documenta el dataset de entrenamiento, por lo que no se puede evaluar el sesgo ni la cobertura de dominios (generos musicales, tipos de escena).
- El condicionamiento depende de la Web Audio API y de un analisis FFT concreto; cambios en la implementacion del analizador pueden alterar el comportamiento.
- La licencia Apache 2.0 permite uso comercial del adaptador, pero el uso comercial del modelo base Wan 2.2 depende de su propia licencia, que no se detalla aqui.
- Nomenclatura ("HyperManifold", "nc5-ue-v4", "Op1a Phase-Quantum") sin definicion tecnica publica; dificulta la reproducibilidad.
- No hay informacion sobre idiomas, contexto ni cuantizaciones, lo que limita su evaluacion fuera del caso de uso previsto.

## Enlaces

- Hugging Face: https://huggingface.co/AEUPH/jinxai-wan22-audioreactive-nc5-ue-v4
- Space de demo (Video Studio): https://huggingface.co/spaces/AEUPH/jinxai-wan-nc5-ue-pro-video-studio
- Pasarela MCP 2.0: https://mcp.dubwarz.live/MCP
