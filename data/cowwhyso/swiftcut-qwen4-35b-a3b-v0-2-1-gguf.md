# cowWhySo/SwiftCut-Qwen4-35B-A3B-v0.2.1-GGUF

## Resumen

SwiftCut-Qwen4-35B-A3B-v0.2.1-GGUF es un derivado experimental del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parametros nominales. Lo publica el usuario cowWhySo en Hugging Face, pero el trabajo tecnico procede del repositorio de investigacion qwen4-weight-lab. La modificacion consiste en una edicion de pesos: se extraen 107 direcciones del delta de pesos entre Swift-Qwen4 y Qwen4 mediante SVD aleatorizado y se aplican a 71 matrices de atencion, sin reentrenamiento por gradiente. No es un modelo podado: conserva la arquitectura y el numero de parametros del original.

El paquete se distribuye en formato GGUF con una mezcla de precision Q3_K_XL para el backbone y proyecciones de atencion en FP16 (130 proyecciones, 71 de ellas editadas). El objetivo declarado es reducir el numero de tokens generados en tareas de matematicas manteniendo la tasa de acierto. La evidencia publicada se limita a un experimento previo con Q3 fijo sobre 48 problemas de matematicas, donde ambos modelos resolvieron 48/48 y SwiftCut genero un 18,53% menos de tokens totales. No hay datos de rendimiento para este paquete exportado concreto.

Es relevante como caso de estudio de edicion de pesos en modelos MoE de gran tamano y de evaluacion de eficiencia en tokens de razonamiento, pero debe tratarse como material de investigacion no validado en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivado de Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | no disponible (el nombre del modelo indica 3B activos, sin confirmacion en la model card) |
| Longitud de contexto | no disponible (el ejemplo de carga usa `-c 6144`) |
| Tipos de cuantizacion | Mezcla Q3_K_XL (backbone) y FP16 (130 proyecciones de atencion); usa matriz de importancia (imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen4-35B-A3B, un transformer con mezcla de expertos. La modificacion se aplica sobre el delta de pesos entre Swift-Qwen4 y Qwen4: con SVD aleatorizado se retienen como maximo dos direcciones por matriz seleccionada, se calcula `base + 1 × (B @ A)` en FP32 y se convierte directamente a FP16. El resultado son 130 proyecciones de atencion en FP16, 71 de ellas editadas, sobre un backbone GGUF Q3_K_XL fijado de Unsloth.

No se realizo entrenamiento por gradiente para este derivado. Los factores FP32 del delta ocupan 3,03 MiB. El identificador de investigacion del metodo es `first_2`. El paquete no incluye proyector de vision: es un modelo solo de texto.

## Capacidades

- Generacion de texto conversacional (la etiqueta del Hub indica `conversational`).
- Razonamiento matematico con modo de pensamiento: la model card menciona un marcador de cierre de pensamiento (etiquetas think) y mide tokens generados antes de ese marcador.
- Resolucion de problemas de matematicas de tipo GSM8K y MATH-500, segun la evidencia del experimento previo.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Vision: no incluida.
- Audio: no disponible.

## Casos de uso

- Evaluacion de edicion de pesos en modelos MoE: el paquete sirve para reproducir el metodo `first_2` y comparar el comportamiento de Qwen4 frente a SwiftCut en un mismo backbone Q3_K_XL, con los ficheros BUILD.json y SHA256SUMS como referencia de integridad.
- Investigacion sobre eficiencia de tokens de razonamiento: permite medir cuantos tokens consume el modelo antes del marcador de cierre de pensamiento en problemas de matematicas, replicando el protocolo de 24 preguntas GSM8K y 24 de MATH-500 del experimento previo.
- Generacion de codigo en produccion: no es un caso de uso recomendado, ya que la model card no aporta evidencia fuera del dominio matematico y advierte de que las salidas deben considerarse no fiables.
- Atencion al cliente automatizada: no es adecuado sin evaluacion previa, porque no hay datos de rendimiento conversacional ni de idiomas soportados para este paquete.
- Despliegue local en estacion de trabajo con llama.cpp: el ejemplo oficial usa `llama-server` con `-ngl 30` y offload de embeddings a CPU, util para pruebas en maquinas con memoria limitada.
- Banco de pruebas de cuantizacion mixta: el paquete combina Q3_K_XL con proyecciones FP16, lo que permite estudiar el impacto de mantener capas de atencion en precision alta sobre un backbone cuantizado.
- Analisis de derivados de modelos base: sirve para auditar como se construye un derivado sin entrenamiento y que documentacion de procedencia (BUILD.json, CHANGES.md, SHA256SUMS) acompana al release.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks para este paquete exportado en la informacion disponible. La model card indica explicitamente que el constructor del release no ha ejecutado ningun benchmark sobre estos ficheros.

Los unicos datos disponibles corresponden a un experimento previo con Q3 fijo:

| Metrica | Base | SwiftCut | Variacion |
|---|---|---|---|
| Problemas de matematicas resueltos (held-out) | 48/48 | 48/48 | 0 |
| Tokens totales generados | 27.884 | 22.717 | -18,53% |
| Tokens en 24 preguntas GSM8K | no disponible | no disponible | -10,68% |
| Tokens en 24 preguntas MATH-500 | no disponible | no disponible | -20,38% |
| Tokens antes del marcador de cierre de pensamiento | no disponible | no disponible | -26,07% |

Estas cifras no establecen ahorros en codigo, planificacion, redaccion, otros dominios, tiempo de reloj ni en este paquete exportado.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 32,1 GB en GGUF; con 56.376.690.560 parametros, la carga completa en GPU requiere del orden de 32 GB o mas, segun el reparto de capas.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o configuraciones multi-GPU. El ejemplo oficial descarga 30 capas a GPU (`-ngl 30`) y deja los embeddings en CPU, lo que sugiere un perfil de memoria moderado con offload parcial.
- GPU de consumo: no cabe completo en una RTX 4090 de 24 GB sin offload parcial a CPU; con `-ngl` reducido y `-ot per_layer_token_embd=CPU` puede ejecutarse de forma parcial.
- Opciones de despliegue: llama.cpp / llama-server, con la revision de llama.cpp registrada en BUILD.json. No hay indicacion de soporte para vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SwiftCut-Qwen4-35B-A3B-v0.2.1-GGUF | 56.376.690.560 | no disponible | 48/48 en matematicas (experimento previo Q3), -18,53% tokens | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales (3B activos segun nombre) | no disponible | referencia del experimento previo | Apache 2.0 | Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B | no disponible | no disponible | fuente del delta de pesos | no disponible | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | no disponible | no disponible | backbone Q3_K_XL utilizado | no disponible | Hugging Face |

## Limitaciones y advertencias

- La model card advierte de que las salidas deben tratarse como no fiables: el constructor del release no ha ejecutado benchmarks sobre estos ficheros.
- La evidencia de ahorro de tokens es exclusivamente matematica y procede de un experimento previo con Q3 fijo, no de este paquete.
- No hay datos de sesgos conocidos, alucinacion, idiomas soportados ni contexto maximo en la informacion disponible.
- El repositorio de investigacion en GitHub puede requerir acceso de colaborador, lo que limita la reproducibilidad publica.
- El modelo no incluye proyector de vision; cualquier uso multimodal no es posible.
- La carga requiere descargar todas las partes juntas y usar una revision concreta de llama.cpp; no se documentan alternativas de servidor.
- Licencia Apache 2.0 permite uso comercial, pero la procedencia del derivado y los cambios deben respetar los ficheros de atribucion del upstream.
- El paquete es un candidato experimental (v0.2.1); no hay garantia de estabilidad ni de soporte.

## Enlaces

- Hugging Face: https://huggingface.co/cowWhySo/SwiftCut-Qwen4-35B-A3B-v0.2.1-GGUF
- Modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Swift-Qwen4: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/tree/b4be5d497ee6c2ac6312aa32f88fdfead364422e
- Repositorio de investigacion: https://github.com/whit3rabbit/qwen4-weight-lab
- Evidencia: https://github.com/whit3rabbit/qwen4-weight-lab/tree/3636cd9e52dad887650e09f54b9e10fe5b2970b2/evidence
- Metodo: https://github.com/whit3rabbit/qwen4-weight-lab/blob/3636cd9e52dad887650e09f54b9e10fe5b2970b2/docs/04-holdout.md
- Notebook de construccion: https://github.com/whit3rabbit/qwen4-weight-lab/blob/main/notebooks/05_build_adaptive1.ipynb
