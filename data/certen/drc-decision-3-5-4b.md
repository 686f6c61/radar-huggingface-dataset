# certen/DrC-Decision-3.5-4B

## Resumen

DrC-Decision-3.5-4B es un modelo de decisión neuro-simbólico desarrollado por certen, publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un ajuste fino (fine-tune) sobre el modelo base mlx-community/Qwen3.5-4B-4bit, orientado especificamente a la seleccion de acciones discretas a partir de estados estructurados, contexto en lenguaje natural y fotogramas RGB. El modelo no es un generador de texto autonomo, sino un componente de decision que emite elecciones calibradas de accion o abstenciones seguras ante informacion insuficiente o conflictiva.

La propuesta central del modelo es la verificacion de restricciones con una tasa de violacion declarada del 0,0% en los benchmarks publicados, junto con una latencia inferior al milisegundo en Apple Silicon (0,48 ms en modo estructurado) y portabilidad verificada a ONNX Runtime con una latencia mediana de 0,18 ms en CPU. El repositorio ocupa 0,0 GB segun la ficha de Hugging Face, lo que sugiere un checkpoint de pesos muy compacto en formato propietario DrC (config.json + drc_model.safetensors).

El modelo forma parte de una familia de tres variantes complementarias: DrC-ILP-3.5-4B para verificacion abierta de restricciones en lenguaje natural y DrC-Think-3.5-4B para razonamiento deliberativo multi-paso. DrC-Decision se posiciona como la variante de decision rapida y determinista, adecuada para entornos de produccion con requisitos estrictos de latencia y seguridad. Es relevante en el contexto actual de agentes autonomos y sistemas de enrutamiento, donde la latencia y la garantia de no violacion de restricciones son criticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Neuro-simbolica sobre base transformer Qwen3.5-4B (4 bits), con runtime DrC propietario |
| Parametros totales | no disponible (base de 4B; checkpoint DrC de tamano no especificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (heredado del modelo base mlx-community/Qwen3.5-4B-4bit) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato compacto DrC: config.json + drc_model.safetensors); exportacion ONNX verificada |

## Arquitectura y entrenamiento

DrC-Decision-3.5-4B es un fine-tune del modelo mlx-community/Qwen3.5-4B-4bit, un transformer de 4.000 millones de parametros cuantizado a 4 bits para ejecucion en Apple Silicon mediante MLX. Sobre esa base, certen ha construido un modelo de decision neuro-simbolico que combina el encoder de lenguaje del modelo base (cargado solo cuando se solicita codificacion de texto libre) con un modulo de decision que mapea estados estructurados, texto y pixeles RGB a un conjunto de acciones candidatas de aridad variable. El checkpoint utiliza un formato de pesos compacto propio (drc_model.safetensors) que no es cargable directamente con mlx_lm.load como LLM de generacion de texto.

El entrenamiento se orienta a la seleccion de acciones bajo restricciones duras, con calibracion de confianza y abstencion segura cuando falta evidencia o esta es contradictoria. La model card declara una tasa de violacion de restricciones del 0,0% en todos los benchmarks publicados, lo que sugiere un proceso de entrenamiento con penalizacion explicita de violaciones o una capa de verificacion simbolica en el runtime. Se ha verificado la portabilidad del modelo a ONNX Runtime con una diferencia absoluta maxima de 2,15e-5 (por debajo del umbral de 1e-4), lo que indica que el comportamiento del modelo es reproducible fuera del ecosistema MLX. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Seleccion de acciones discretas entre un conjunto variable de candidatas, con confianza calibrada.
- Abstencion segura cuando la evidencia es insuficiente o conflictiva.
- Procesamiento de estados estructurados como entrada principal.
- Procesamiento de contexto en lenguaje natural mediante el modelo base Qwen3.5-4B-4bit (cargado solo cuando se solicita codificacion de texto libre).
- Procesamiento de entrada visual RGB (fotogramas de pixeles) a traves del runtime DrC.
- Verificacion de restricciones duras con tasa de violacion declarada del 0,0%.
- Ejecucion local en Apple Silicon con latencia inferior a 1 ms en modo estructurado.
- Exportacion y ejecucion portable en CPU mediante ONNX Runtime (0,18 ms de latencia mediana).
- No soporta generacion de texto libre como LLM autonomo; requiere el runtime DrC.
- No se especifica soporte de tool calling, function calling ni razonamiento multi-paso (para esto ultimo existe la variante DrC-Think-3.5-4B).

## Casos de uso

- Enrutamiento de flujos de trabajo con restricciones: el modelo selecciona entre acciones candidatas (por ejemplo, escalar a seguridad, escalar a cumplimiento, cerrar ticket o abstenerse) respetando restricciones duras como "nunca cerrar automaticamente un incidente critico". Los benchmarks declaran 98,6% de acierto en restricciones no vistas con N=144 y 0,0% de violaciones.
- Triaje de incidentes en produccion: dado un estado estructurado del sistema y logs incompletos, el modelo decide la accion de escalado o se abstiene, con latencia inferior a 0,5 ms que permite integrarlo en bucles de decision en tiempo real.
- Deduccion de restricciones en puzzles y planificacion: el benchmark de Sudoku 9x9 con N=140 alcanza 99,3% de acierto, lo que lo hace adecuado para tareas de satisfaccion de restricciones discretas.
- Estrategia por turnos en entornos simulados: en torneos de 40 partidas alcanzo el primer puesto con WHR 1657,3 y Elo 1654,5 (72,5% de victorias), con 100% de decisiones optimas y regret 0,0000 en N=62. Util para agentes de juego o simulacion tactica.
- Decision multimodal en robotica ligera o vision por computador: al aceptar fotogramas RGB ademas de estado estructurado, puede emplearse en seleccion de acciones visuales en dispositivos Apple Silicon con requisitos de latencia sub-milisegundo.
- Despliegue en entornos sin GPU: la exportacion ONNX verificada con 0,18 ms de latencia mediana en CPU permite ejecutar el modelo en servidores convencionales o dispositivos edge sin acelerador dedicado.
- Validacion de politicas en pipelines de CI/CD: el modelo puede actuar como verificador de que una accion propuesta por otro sistema cumple las restricciones definidas, con garantia de 0,0% de violaciones en los benchmarks publicados.
- Sistemas de recomendacion con abstencion: cuando la evidencia es ambigua, el modelo prefiere abstenerse antes que emitir una accion incorrecta, lo que reduce falsos positivos en produccion.

## Benchmarks y rendimiento

| Benchmark / modalidad | Texto | Estructurado | Tasa de violacion | Latencia mediana (p50) |
|---|---|---|---|---|
| Enrutamiento de flujos — restricciones no vistas (N=144) | 98,6% (142/144) | 98,6% (142/144) | 0,0% | 0,48 ms (estructurado) |
| Enrutamiento de flujos — casos limite (N=8) | 87,5% (7/8) | 100,0% (8/8) | 0,0% | 0,47 ms (estructurado) |
| Deduccion de restricciones Sudoku 9x9 (N=140) | 99,3% (139/140) | 99,3% (139/140) | 0,0% | 0,49 ms (estructurado) |
| Estrategia por turnos — regret tactico (N=62) | — | 100,0% optimo (regret 0,0000) | 0,0% | 0,51 ms |
| Estrategia por turnos — torneo en vivo (40 partidas) | — | #1 WHR 1657,3 / Elo 1654,5 (72,5% WR) | 0,0% | 0,50 ms |
| Paridad ONNX multiplataforma | — | Diferencia absoluta maxima 2,15e-5 (< 1e-4) | — | 0,18 ms (CPU) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 4B en 4 bits, lo que tipicamente requiere entre 2 y 3 GB en memoria unificada o VRAM, pero el checkpoint DrC tiene un tamano de repositorio de 0,0 GB segun Hugging Face.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) para ejecucion nativa mediante MLX; CPU convencional para la ruta ONNX Runtime.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon; en el ecosistema PC la ruta verificada es ONNX Runtime en CPU, no se especifica soporte CUDA.
- Opciones de despliegue: runtime DrC propietario sobre MLX; ONNX Runtime para portabilidad a CPU. No es cargable con mlx_lm.load, vLLM, llama.cpp, Ollama ni TGI como LLM de generacion de texto.
- Latencia y throughput estimados: 0,48 ms (p50) en modo estructurado sobre Apple Silicon; 0,18 ms (p50) en CPU via ONNX Runtime. No se especifica throughput en tokens por segundo porque el modelo no genera texto libre.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DrC-Decision-3.5-4B | 4B (base) | no disponible | Decision neuro-simbolica con restricciones | Apache 2.0 | Hugging Face (certen) |
| DrC-ILP-3.5-4B | 4B (base) | no disponible | Verificacion de restricciones en lenguaje natural | Apache 2.0 | Hugging Face (certen) |
| DrC-Think-3.5-4B | 4B (base) | no disponible | Razonamiento deliberativo multi-paso | Apache 2.0 | Hugging Face (certen) |
| Qwen3.5-4B-4bit (base) | 4B | no disponible | Generacion de texto general | Apache 2.0 | Hugging Face (mlx-community) |

No se dispone de datos de benchmarks comparativos con modelos de decision de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no es un LLM de generacion de texto autonomo: requiere el runtime DrC y no puede cargarse con mlx_lm.load, vLLM, llama.cpp, Ollama ni TGI.
- La tasa de violacion del 0,0% esta declarada por el autor en sus propios benchmarks; no se ha verificado de forma independiente.
- Los benchmarks publicados tienen tamanos de muestra reducidos (N=8 en casos limite, N=62 en regret tactico, N=140 en Sudoku), lo que limita la significancia estadistica de los resultados.
- No se especifican los idiomas soportados; el modelo base Qwen3.5-4B es multilingue, pero el fine-tune DrC no documenta cobertura linguistica.
- No se detalla la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de alineacion (RLHF/DPO), lo que dificulta evaluar sesgos.
- El modelo puede alucinar o emitir decisiones incorrectas fuera de la distribucion de entrenamiento; la abstencion mitiga pero no elimina este riesgo.
- El checkpoint tiene un formato de pesos propietario (drc_model.safetensors) que limita la portabilidad a otros ecosistemas distintos de MLX y ONNX Runtime.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B-4bit debe cumplir su propia licencia (Apache 2.0 segun los tags).
- No se especifica la longitud de contexto, lo que impide evaluar su comportamiento en conversaciones o estados de entrada muy largos.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/certen/DrC-Decision-3.5-4B
- Modelo complementario DrC-ILP-3.5-4B: https://huggingface.co/certen/DrC-ILP-3.5-4B
- Modelo complementario DrC-Think-3.5-4B: https://huggingface.co/certen/DrC-Think-3.5-4B
- Modelo base: https://huggingface.co/mlx-community/Qwen3.5-4B-4bit
