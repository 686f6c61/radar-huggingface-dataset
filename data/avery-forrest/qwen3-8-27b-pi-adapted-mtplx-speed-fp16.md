# avery-forrest/Qwen3.8-27B-pi-adapted-MTPLX-Speed-FP16

## Resumen

Qwen3.8-27B-pi-adapted-MTPLX-Speed-FP16 es una adaptacion comunitaria del modelo Qwen/Qwen3.8-27B publicada por avery-forrest, orientada a la ejecucion en Apple Silicon (M1/M2/M2 Ultra) mediante la libreria MLX y el stack de decodificacion especulativa MTPLX. El modelo combina el modelo base de Qwen con un adaptador LoRA de rango 32 (alpha 64, escala 2.0) entrenado por harness-hub para el harness `pi`, fusionado a nivel de safetensors en float32 y convertido a float16 para evitar la sobrecarga de prefill en BF16 en chips M1/M2.

Sobre esa fusion se aplica una receta de precision mixta del repositorio Youssofal/Qwen3.8-27B-MTPLX-Optimized-Speed-FP16: cuerpo cuantizado a 4 bits con grupo de 32, capas de recurrencia, embedding y head a 8 bits con grupo de 64, y cabeza MTP (multi-token prediction) sin cuantizar en FP16. Se preservan los 15 tensores nativos `mtp.*` de decodificacion especulativa, lo que permite acelerar la generacion respecto a la decodificacion autoregresiva estandar.

La relevancia de esta ficha radica en que es un ejemplo de distribucion especializada para hardware consumer de Apple: el autor reporta 51,7 tok/s en un M2 Ultra de 128 GB con profundidad de especulacion 2, frente a 27,3 tok/s en modo autoregresivo. El repositorio ocupa 21,3 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cabeza MTP (multi-token prediction) para decodificacion especulativa; derivada de Qwen3.8-27B |
| Parametros totales | No disponible (el recuento de parametros del repositorio no esta verificado; no inferir tamano de pesos ni VRAM a partir de el) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Precision mixta: 4 bits g32 en el cuerpo, 8 bits g64 en recurrencia/embedding/head, FP16 sin cuantizar en la cabeza MTP; pesos y escalas nativos en float16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Libreria | mlx |
| Tamano del repositorio | 21,3 GB |
| Modelo base | Qwen/Qwen3.8-27B; harness-hub/Qwen3.8-27B-pi-adapted |
| Adaptador | LoRA r=32, alpha=64, escala 2.0, fusionado en float32 y convertido a float16 |
| Herramienta de forja | mtplx forge build --dtype fp16 --verification full-load (mtplx 2.12.3) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer de la familia Qwen3.5 segun los tags del repositorio. Sobre el modelo base se fusiona el adaptador LoRA de harness-hub/Qwen3.8-27B-pi-adapted (r=32, alpha=64, escala 2.0) a nivel de safetensors en float32, y el resultado se convierte a float16 para reducir la sobrecarga de prefill en chips M1/M2, donde el uso de BF16 penaliza el rendimiento. Durante la fusion se preservan los 15 tensores nativos `mtp.*` del modelo base, que implementan la cabeza de prediccion multi-token empleada para decodificacion especulativa.

La forja con `mtplx forge build --dtype fp16 --verification full-load` aplica la receta de precision mixta de Youssofal/Qwen3.8-27B-MTPLX-Optimized-Speed-FP16: cuerpo en 4 bits con grupo de 32, capas de recurrencia, embedding y head en 8 bits con grupo de 64, y cabeza MTP sin cuantizar en FP16. El autor indica que el adaptador `pi` fue entrenado con RL sin modo de razonamiento (thinking), por lo que recomienda mantener el razonamiento desactivado en inferencia. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto autoregresiva con soporte de decodificacion especulativa mediante la cabeza MTP nativa (profundidad configurable, por defecto 2).
- Ejecucion en Apple Silicon mediante MLX, con pesos en precision mixta optimizados para M1/M2/M2 Ultra.
- Adaptacion al harness `pi` mediante el adaptador LoRA fusionado, orientada a sesiones interactivas de ese harness.
- Modo de razonamiento (thinking) disponible en el modelo base, aunque el autor recomienda desactivarlo (`--reasoning off`) porque el adaptador `pi` se entreno sin thinking.
- Capacidades de codigo, matematicas y tool calling: no disponibles en la informacion proporcionada para esta adaptacion concreta.
- Capacidades multilingues: no disponibles (idiomas no especificados en el repositorio).
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo esta forjado especificamente para MLX y precision mixta FP16/4-bit/8-bit, lo que permite ejecutar un modelo de la clase 27B en equipos M1/M2 con memoria unificada, evitando la sobrecarga de BF16 en prefill.
- Sesiones interactivas con el harness `pi`: el adaptador fusionado esta entrenado para ese harness, por lo que el caso natural es servir el modelo con `mtplx serve --model ... --depth 2 --reasoning off` como backend de conversaciones multi-turno en ese entorno.
- Aceleracion de generacion en produccion local: la cabeza MTP preservada permite decodificacion especulativa con profundidad 2, reportandose 51,7 tok/s frente a 27,3 tok/s en modo autoregresivo en un M2 Ultra de 128 GB, lo que reduce la latencia percibida en aplicaciones interactivas.
- Prototipado de pipelines de agentes en local: al integrarse con el stack MTPLX y el harness `pi`, sirve para probar flujos de agente y razonamiento multi-paso en estaciones de trabajo Apple sin depender de GPU dedicadas.
- Evaluacion comparativa de tecnicas de cuantizacion: la receta mixta (4-bit g32 en cuerpo, 8-bit g64 en capas sensibles, FP16 en MTP) es un caso de estudio reproducible para medir el impacto de la precision mixta en calidad y velocidad.
- Despliegue en entornos con requisitos de licencia permisiva: al distribuirse bajo Apache 2.0, puede integrarse en productos comerciales internos siempre que se respeten las obligaciones de atribucion y aviso de licencia.
- Reproduccion de forjas MTPLX: el repositorio documenta el comando exacto de forja y la receta de precision, lo que permite replicar el proceso sobre otros adaptadores o modelos base de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de rendimiento reportado por el autor es de velocidad de inferencia:

| Metrica | Valor | Entorno |
|---|---|---|
| Throughput con MTPLX (depth 2) | 51,7 tok/s | M2 Ultra, 128 GB |
| Throughput autoregresivo | 27,3 tok/s | M2 Ultra, 128 GB |
| Throughput en sesiones `pi` en vivo | ~34-45 tok/s | M2 Ultra, 128 GB |

## Requisitos de hardware

- VRAM/memoria unificada estimada: no disponible de forma verificada. El repositorio ocupa 21,3 GB en disco; el autor lo probo en un M2 Ultra con 128 GB de memoria unificada. No se debe inferir el requisito exacto de memoria a partir del recuento de parametros sin verificar.
- GPU recomendadas: Apple Silicon M1/M2/M2 Ultra (el modelo esta forjado para MLX y FP16, optimizado para M1/M2). No hay datos de ejecucion en GPU NVIDIA.
- Cabe en GPU consumer: si, en equipos Apple Silicon con memoria unificada suficiente; el autor lo ejecuta en un M2 Ultra de 128 GB. No hay datos para modelos con menos memoria.
- Opciones de despliegue: `mtplx serve` (version 2.12.3 o superior) con `--depth 2 --reasoning off`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 51,7 tok/s con decodificacion especulativa depth 2 y 27,3 tok/s en autoregresivo sobre M2 Ultra de 128 GB; ~34-45 tok/s en sesiones `pi` en vivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| avery-forrest/Qwen3.8-27B-pi-adapted-MTPLX-Speed-FP16 | No disponible (base 27B) | No disponible | 51,7 tok/s (M2 Ultra, MTPLX depth 2) | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen3.8-27B | 27B (segun nombre) | No disponible | No disponible | No disponible | Hugging Face |
| harness-hub/Qwen3.8-27B-pi-adapted | No disponible | No disponible | No disponible | No disponible | Hugging Face (GGUF) |
| Youssofal/Qwen3.8-27B-MTPLX-Optimized-Speed-FP16 | No disponible | No disponible | No disponible | No disponible | Hugging Face |

La comparativa se limita a los modelos referenciados en la model card; no se dispone de datos de benchmarks ni de contexto para establecer comparaciones cuantitativas con alternativas de otras familias.

## Limitaciones y advertencias

- El adaptador `pi` fue entrenado con RL sin modo de razonamiento; el autor recomienda explicitamente mantener el thinking desactivado (`--reasoning off`). Usarlo con razonamiento activado puede degradar la calidad.
- El modelo esta forjado para MLX y Apple Silicon; no hay evidencia de soporte en CUDA, vLLM, llama.cpp u otros runtimes.
- La cuantizacion mixta (4-bit en el cuerpo) puede introducir perdida de calidad frente al modelo base en FP16/BF16; no se han publicado evaluaciones de calidad que lo cuantifiquen.
- El recuento de parametros del repositorio no esta verificado; no se deben inferir requisitos de memoria ni tamano real de pesos a partir de el.
- No se especifican idiomas soportados ni longitud de contexto en la informacion disponible.
- Riesgo de alucinacion y sesgos: no disponibles para esta adaptacion concreta; deben evaluarse con pruebas propias antes de uso en produccion.
- La licencia Apache 2.0 permite uso comercial, pero exige conservar avisos de copyright y licencia, y documentar cambios; al ser una adaptacion comunitaria, conviene revisar tambien las condiciones del modelo base Qwen/Qwen3.8-27B y del adaptador harness-hub.
- El modelo tiene un uso muy especializado (harness `pi`, MTPLX, Apple Silicon); fuera de ese entorno su comportamiento no esta documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/avery-forrest/Qwen3.8-27B-pi-adapted-MTPLX-Speed-FP16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador base: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted-GGUF
- Receta de precision mixta: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Optimized-Speed-FP16
- Herramienta MTPLX: https://github.com/youssofal/MTPLX/releases/tag/v2.12.3
