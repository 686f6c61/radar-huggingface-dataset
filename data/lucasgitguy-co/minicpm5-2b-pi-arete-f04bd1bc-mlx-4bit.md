# Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc-MLX-4bit

## Resumen

MiniCPM5-2B-Pi-Arete-f04bd1bc-MLX-4bit es un modelo de generacion de texto derivado de insraq/MiniCPM5-2B-heretic-abliterated (revision 8d83eaf4) y publicado por el usuario Lucasgitguy-co. Se trata de un ajuste fino con adaptadores LoRA de atencion fusionados en los pesos, entrenado sobre un conjunto de datos compuesto por 11 turnos verificados de Pi y 896 ejemplos filtrados de Arete, con el objetivo de mejorar el comportamiento del modelo en tareas de tipo Pi (llamadas a herramientas y razonamiento multi-paso).

El modelo conserva la arquitectura densa de su progenitor (no es MoE) y se distribuye en formato MLX de 4 bits, pensado para ejecutarse en Apple Silicon mediante `mlx_lm`. El repositorio ocupa 1,4 GB y la licencia es Apache 2.0.

Es relevante ahora principalmente como caso de estudio negativo: el propio autor documenta que la puerta de publicacion (release gate) fallo, ya que el entrenamiento no mejoro el rendimiento en las tareas Pi retenidas respecto al modelo base y degradó las metricas de cuestionario civico y respuestas directas. El autor recomienda usar el modelo base como opcion mas segura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (herencia de MiniCPM5-2B); adaptadores LoRA de atencion fusionados en los pesos |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no aplica (arquitectura densa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); el autor referencia tambien builds GGUF Q4_K_M y OpenVINO int8/int4 para comparativas |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX); el autor menciona tambien GGUF y OpenVINO |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura densa de su progenitor MiniCPM5-2B-heretic-abliterated. Sobre esa base se entrenaron adaptadores LoRA de atencion durante 96 actualizaciones, utilizando 11 turnos verificados de Pi y 896 ejemplos filtrados del dataset Arete. Los adaptadores se fusionaron posteriormente en los pesos, por lo que el checkpoint resultante no requiere cargar adaptadores separados.

El entrenamiento empleo respuestas de profesor existentes y rollouts de Pi sobre tareas de software aisladas con verificadores ocultos. Los datasets declarados en la model card son NousResearch/arete-data-pairs, harness-hub/termgrade-train-harbor y ai-and/termgrade-environments. No se documenta el numero total de tokens de entrenamiento ni si hubo fases de RLHF o DPO. El run de entrenamiento tiene identificador f04bd1bcb9476ba7d9307ef1eaf8bb46a43f32ca63414efddbd443c15287c510.

## Capacidades

- Generacion de texto conversacional en ingles.
- Llamada a herramientas (tool calling): el autor reporta 11 llamadas validas de Pi frente a 12 del modelo denso de partida, y confirma que el build MLX paso una comprobacion de carga y de tool-call en Apple silicon.
- Razonamiento multi-paso orientado a tareas de tipo Pi, con rollouts sobre entornos de software aislados.
- Modo de razonamiento oculto (etiquetas think): la model card indica que en las mediciones de cuestionario no se desactivo el razonamiento, lo que consumio el presupuesto de 128 tokens en respuestas vacias.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio ni generacion de codigo especifica mas alla de las tareas Pi evaluadas.

## Casos de uso

- Evaluacion de tecnicas de ajuste fino con LoRA: el modelo sirve como referencia reproducible de un experimento que no supero su puerta de calidad, util para estudiar por que un ajuste con pocos datos (11 turnos Pi, 896 ejemplos Arete) degrada metricas de cuestionario y respuestas directas.
- Pruebas de tool calling en local sobre Apple Silicon: con `mlx_lm.server` y el proveedor de `pi-models.json` se puede verificar el comportamiento de llamadas a herramientas en un entorno de escritorio sin GPU dedicada.
- Analisis de cuantizacion MLX 4-bit: el autor publica metricas de divergencia KL frente al modelo BF16 (KLD medio 0,1538, percentil 99 de 0,878, 77,8% de mismo token top) que permiten comparar la perdida de fidelidad de MLX 4-bit frente a OpenVINO int8/int4 y GGUF Q4_K_M.
- Estudio de efectos de la ablacion de rechazo (heretic/abliterated): al derivar de un modelo abliterated, puede usarse para analizar como interactua ese ajuste previo con un fine-tuning posterior en tareas de obediencia y formato forzado.
- Benchmarking de rendimiento en hardware consumer: el autor reporta 72,9 tok/s en MLX 4-bit sobre Apple M4 con 16 GB (128 tokens nuevos, greedy), frente a 13,4-13,7 tok/s en OpenVINO CPU, lo que lo hace util para comparar backends en el mismo equipo.
- Docencia y divulgacion sobre higiene de publicacion de modelos: la model card incluye una tabla explicita de reglas fallidas (1/3 tareas Pi, 4/14 en cuestionario civico, 4/14 en respuestas directas), util como ejemplo de trazabilidad de resultados negativos.

## Benchmarks y rendimiento

El autor publica mediciones piloto locales (sobre el build Q4_K_M GGUF servido con llama-server, salvo donde se indique):

| Medicion piloto local | Denso (base) | Esta release |
|---|---:|---:|
| Tareas Pi superadas / 3 | 1 | 1 |
| Cuestionario civico correcto / 14 | 9 | 4 |
| Respuestas directas por letra / 14 | 9 | 4 |
| Llamadas validas de Pi | 12 | 11 |

Nota del autor: las filas de cuestionario subestiman porque no se desactivo el razonamiento; 5 de 14 respuestas (denso) y 10 de 14 (esta release) volvieron vacias porque el presupuesto de 128 tokens se consumio en razonamiento oculto. La fila de tareas Pi no se ve afectada.

Divergencia KL frente al modelo BF16 (MiniCPM5-2B-Pi-Arete-f04bd1bc, commit 5f1df22, en PyTorch) sobre el texto retenido de `calibration/heldout.txt`, 32 fragmentos de 512 tokens puntuando la segunda mitad (8.160 tokens):

| Variante | KLD media | Percentil 99 | Mismo token top | tok/s |
|---|---:|---:|---:|---:|
| MLX 4bit (este repo) | 0,1538 | 0,878 | 77,8% | 72,9 |
| OpenVINO int8 (CPU) | 0,0056 | 0,028 | 94,6% | 13,4 |
| OpenVINO int4 (CPU) | 0,1149 | 0,726 | 81,4% | 13,7 |

Referencia del autor para GGUF con llama.cpp sobre el mismo texto: Q4_K_M 0,0548 en modo plano y 0,0373 en modo dinamico. La velocidad se midio con 128 tokens nuevos, decodificacion greedy, en Apple M4 con 16 GB (MLX en GPU, OpenVINO en CPU). El rendimiento end-to-end observado en respuestas civicas abiertas fue de 17,72 tokens generados por segundo, en un entorno Linux x86_64 con la version 1.0.0-dev (build 1, commit ad9d9e8).

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el repositorio ocupa 1,4 GB en disco en formato MLX 4-bit, lo que da una cota inferior orientativa del espacio de pesos en memoria, pero no se infiere VRAM a partir del recuento de parametros no verificado.
- GPU recomendadas: no disponibles; el autor solo documenta ejecucion en Apple Silicon (M4 con 16 GB) mediante MLX y en CPU x86_64 mediante OpenVINO.
- Cabe en GPU consumer: si, segun la evidencia del autor, en un Apple M4 con 16 GB de memoria unificada, con 72,9 tok/s en MLX 4-bit.
- Opciones de despliegue: `mlx_lm.server` (comando documentado: `python -m mlx_lm.server --model Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc-MLX-4bit --port 8080`), integracion con Pi mediante el proveedor de `pi-models.json`; el autor referencia tambien builds GGUF servidos con llama-server y variantes OpenVINO para CPU.
- Latencia y throughput: 72,9 tok/s en MLX 4-bit sobre M4 16 GB; 13,4 tok/s (OpenVINO int8 CPU) y 13,7 tok/s (OpenVINO int4 CPU); 17,72 tok/s end-to-end en respuestas civicas abiertas sobre Linux x86_64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-Pi-Arete-f04bd1bc-MLX-4bit (este) | no disponible (base MiniCPM5-2B) | no disponible | 1/3 tareas Pi, 4/14 cuestionario, KLD 0,1538 vs BF16 | Apache 2.0 | Hugging Face, 193 descargas |
| insraq/MiniCPM5-2B-heretic-abliterated (modelo base) | no disponible | no disponible | 1/3 tareas Pi, 9/14 cuestionario, 12 llamadas validas Pi | no disponible en la informacion | Hugging Face (referenciado como base) |
| MiniCPM5-2B-Pi-Arete-f04bd1bc (BF16, commit 5f1df22) | no disponible | no disponible | Referencia de fidelidad (KLD 0) | no disponible en la informacion | Hugging Face |
| MiniCPM5-2B-Pi-Arete-f04bd1bc-GGUF | no disponible | no disponible | Q4_K_M KLD 0,0548 plano / 0,0373 dinamico | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks estandar (MMLU, HumanEval, GSM8K) ni de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La puerta de publicacion fallo: el entrenamiento no mejoro las tareas Pi retenidas (1/3 antes y despues), no resolvio ninguna tarea editando y probando (0), y degradó el cuestionario civico (9 a 4 sobre 14) y las respuestas directas (9 a 4 sobre 14). El autor recomienda el modelo base como opcion mas segura.
- Las mediciones de cuestionario estan subestimadas porque el razonamiento oculto consumio el presupuesto de 128 tokens (10 de 14 respuestas vacias en esta release).
- Las evaluaciones son pilotos pequenos: no establecen neutralidad politica general, capacidad de programacion amplia ni comportamiento de rechazo uniforme.
- Idioma: solo ingles segun la model card; el resto de idiomas no esta soportado de forma declarada.
- Longitud de contexto no documentada; no se debe asumir una ventana concreta en produccion.
- El modelo deriva de una variante abliterated (heretic), lo que puede afectar a su comportamiento en solicitudes sensibles; no hay evaluacion de seguridad publicada.
- La cuantizacion MLX 4-bit introduce una divergencia notable frente al BF16 (KLD media 0,1538, percentil 99 de 0,878, 77,8% de mismo token top), mayor que la de OpenVINO int8 (0,0056) y que la del GGUF Q4_K_M (0,0548 plano).
- Licencia Apache 2.0 en este repositorio, pero el autor remite a las fichas del modelo base y de los datasets para licencia y procedencia; conviene verificar esas condiciones antes de uso comercial.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse requisitos de VRAM a partir de el.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc-MLX-4bit
- Modelo base: https://huggingface.co/insraq/MiniCPM5-2B-heretic-abliterated
- Version BF16 de referencia: https://huggingface.co/Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc
- Version GGUF: https://huggingface.co/Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc-GGUF
- Script de benchmark KLD: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Dataset Arete: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- Dataset Termgrade (entrenamiento): https://huggingface.co/datasets/harness-hub/termgrade-train-harbor
- Dataset Termgrade (entornos): https://huggingface.co/datasets/ai-and/termgrade-environments
