# Lucasgitguy-co/minicpm-mermaid-heretic-MLX-4bit

## Resumen

MiniCPM Mermaid Heretic MLX 4-bit es una cuantizacion en 4 bits del modelo Lucasgitguy-co/minicpm-mermaid-heretic, un modelo multimodal de la familia MiniCPM-V 4.7 (identificador de arquitectura `minicpmv4_7`) afinado por el usuario Lucasgitguy-co. El artefacto lo publica el mismo autor como una conversion lista para Apple Silicon mediante MLX, generada con la herramienta `mlx_vlm.convert` y el pipeline de calibracion `lvw-calibrate`. Resuelve el problema de ejecutar un modelo vision-lenguaje de aproximadamente 1.550 millones de parametros en equipos de consumo con memoria unificada, reduciendo el peso del repositorio a 2,7 GB.

La relevancia de esta ficha es doble: por un lado, demuestra un flujo de cuantizacion reproducible con medicion de divergencia KL frente al modelo BF16 original; por otro, documenta de forma transparente el coste de bajar de 8 a 4 bits (la divergencia media pasa de 0,0017 a 0,1083). Es, por tanto, un caso practico de como evaluar una cuantizacion antes de llevarla a produccion, mas que un modelo nuevo con capacidades propias.

Conviene subrayar que se trata de un derivado de un modelo afinado por un tercero y no de un lanzamiento oficial de OpenBMB. La model card no documenta el dataset de entrenamiento del modelo base, los idiomas soportados ni resultados de benchmarks de tareas, por lo que buena parte de las especificaciones tecnicas quedan marcadas como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM-V 4.7 (`minicpmv4_7`), vision-lenguaje, transformer |
| Parametros totales | 1.554.476.272 (~1,55 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); existe variante MLX 8-bit y variantes GGUF Q4_K_M estatica y dinamica |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia MiniCPM-V 4.7, una arquitectura multimodal que combina un codificador visual con un modelo de lenguaje transformer. El repositorio cuantizado conserva esa estructura y solo modifica la precision de los pesos a 4 bits mediante `mlx_vlm.convert`, con calibracion apoyada en la herramienta `lvw-calibrate`. El proceso de calibracion usa un conjunto propio (`calibration/`) con un fichero de validacion `heldout.txt`, y el autor publica los comandos y resultados de las variantes GGUF dinamicas en la carpeta `calibration/`.

La evaluacion de la cuantizacion sigue la metodologia de llama-perplexity para GGUF: 32 fragmentos de 512 tokens, puntuando solo la segunda mitad de cada fragmento (8.160 tokens en total). Respecto al entrenamiento del modelo base, la model card solo remite a la carpeta `training/` para explicar como se entreno y como reajustarlo; no se detallan numero de tokens, composicion del dataset ni si hubo RLHF o DPO. El sufijo "heretic" sugiere un ajuste orientado a reducir rechazos o censura en las respuestas, pero no se aporta documentacion tecnica que lo confirme.

## Capacidades

- Generacion de texto en ingles (el unico ejemplo verificado es una respuesta greedy a "The capital of France is").
- Procesamiento de imagenes y diagramas por herencia de la arquitectura MiniCPM-V; el autor advierte que la calidad de lectura de diagramas no se midio en esta cuantizacion.
- Ejecucion local en Apple Silicon mediante `mlx_vlm.generate`.
- Soporte de tool calling, agentes, modo thinking o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la model card no declara idiomas.

## Casos de uso

- Prototipado rapido en Mac: cargar el modelo con `mlx_vlm.generate` en un Mac con 16 GB de memoria unificada permite validar prompts y flujos multimodales sin infraestructura GPU, con unas 86 tok/s medidas en un M4.
- Evaluacion de cuantizaciones: usar la tabla de divergencia KL publicada como referencia para decidir entre la variante 8-bit (KLD 0,0017) y la 4-bit (KLD 0,1083) segun la tolerancia a perdida de calidad en la tarea objetivo.
- Generacion de diagramas tipo Mermaid: por el nombre del modelo, el caso previsto es convertir descripciones o imagenes en diagramas; conviene validar esta capacidad empiricamente porque el autor no la midio.
- Asistente de documentacion tecnica en local: con 1,55 mil millones de parametros y 2,7 GB de pesos, encaja en portatiles para resumir texto y responder consultas sin enviar datos a la nube.
- Base para fine-tuning ligero: la carpeta `training/` del modelo base documenta como reajustarlo, lo que permite adaptar el modelo a un dominio concreto partiendo de una version ya cuantizada o del BF16.
- Banco de pruebas de pipelines de cuantizacion: el repositorio sirve como ejemplo reproducible de conversion MLX con medicion de KLD, util para equipos que quieran estandarizar su propio proceso de cuantizacion.
- Inferencia en CPU como respaldo: la comparativa incluye OpenVINO sobre CPU, lo que abre la puerta a despliegues en equipos sin GPU Apple.

## Benchmarks y rendimiento

Unica tabla publicada, centrada en fidelidad de cuantizacion y velocidad, no en tareas:

| Variante | KLD media | Percentil 99 | Mismo token top | tok/s |
|---|---:|---:|---:|---:|
| MLX 8-bit | 0,0017 | 0,011 | 97,6% | 76,4 |
| MLX 4-bit (este repo) | 0,1083 | 0,765 | 84,4% | 86,0 |
| GGUF Q4_K_M estatico (referencia) | 0,0961 | no disponible | no disponible | no disponible |
| GGUF Q4_K_M dinamico (referencia) | 0,0451 | no disponible | no disponible | no disponible |

Medido el 8 de diciembre de 2026 sobre texto, con 128 tokens nuevos en modo greedy, en un Apple M4 con 16 GB (MLX en GPU, OpenVINO en CPU). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 2,7 GB de pesos en 4 bits; con overhead de ejecucion conviene disponer de al menos 6-8 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (probado en M4 con 16 GB). Para GPU NVIDIA no hay ruta directa documentada; seria necesario recurrir a las variantes GGUF con llama.cpp.
- GPU de consumo: si cabe en Mac con memoria unificada de 8 GB o mas; en NVIDIA, las variantes GGUF Q4_K_M permitirian GPUs de 8 GB, aunque no se aportan medidas.
- Despliegue: `mlx_vlm` (libreria principal), `mlx_vlm.convert` para conversion, `mlx_vlm.generate` para inferencia; variantes GGUF para llama.cpp; OpenVINO en CPU como alternativa medida.
- Rendimiento: 86,0 tok/s en 4-bit y 76,4 tok/s en 8-bit sobre Apple M4 con 16 GB, en generacion greedy de 128 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniCPM Mermaid Heretic MLX 4-bit (este) | 1,55 B | no disponible | Apache 2.0 | Hugging Face, 33 descargas | Cuantizacion MLX 4-bit, KLD 0,1083 |
| MiniCPM Mermaid Heretic MLX 8-bit | 1,55 B | no disponible | Apache 2.0 | Hugging Face | KLD 0,0017, 76,4 tok/s en M4 |
| MiniCPM Mermaid Heretic GGUF (Q4_K_M) | 1,55 B | no disponible | Apache 2.0 | Hugging Face | KLD 0,0961 estatico / 0,0451 dinamico, para llama.cpp |
| MiniCPM-V 4.7 oficial (OpenBMB) | no disponible | no disponible | no disponible | Hugging Face | Modelo base de la familia; datos no verificados en esta busqueda |

## Limitaciones y advertencias

- La cuantizacion 4-bit degrada la fidelidad de forma notable: KLD media de 0,1083 frente a 0,0017 en 8-bit, y solo un 84,4% de coincidencia en el token mas probable. Para tareas sensibles a la precision conviene usar la variante 8-bit o el BF16.
- La calidad de lectura de diagramas e imagenes no se ha medido; el benchmark es solo de texto, por lo que el caso de uso principal sugerido por el nombre del modelo no esta validado.
- No hay datos sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base ni del afinado "heretic".
- El origen del ajuste "heretic" no esta documentado; puede implicar una reduccion deliberada de rechazos, con implicaciones para el filtrado de contenido en produccion.
- Idiomas y longitud de contexto no declarados: no se debe asumir soporte multilingue ni ventanas largas sin verificacion.
- Licencia Apache 2.0 permite uso comercial, pero el autor del afinado no ofrece garantias ni soporte; el repositorio tiene 33 descargas y 0 likes, por lo que la validacion comunitaria es practicamente nula.
- Dependencia del ecosistema MLX: no hay ruta oficial para GPU NVIDIA en este repositorio; para CUDA habria que usar las variantes GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic-MLX-4bit
- Modelo base (BF16): https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic
- Variantes GGUF: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic-GGUF
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Script de benchmark KLD: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
