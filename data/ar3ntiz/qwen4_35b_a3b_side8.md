# Ar3ntiz/qwen4_35b_a3b_side8

## Resumen

Qwen4-35B-A3B-SUC1-side8 es una version cuantizada del modelo Qwen/Qwen4-35B-A3B (revision `c93e56b8`) publicada por el usuario Ar3ntiz, que aplica SUC (Semantic Universal Compression) para reducir los pesos originales en BF16 de 111,04 GB a un unico fichero SUC1 de 31,49 GB (4,54 bits por parametro, todo el overhead incluido), es decir, 3,5 veces mas pequeno. El modelo base es un transformer hibrido MoE con 55,5 B de parametros totales (35 B del modelo mas 20 B en tablas de embeddings de n-gramas), 256 expertos con 8 activos, 30 capas Gated DeltaNet y 10 capas de atencion QSA con gated attention, ademas de hyper-connections.

La relevancia de esta publicacion es que el formato SUC1 se ejecuta directamente desde los codigos comprimidos en Apple Silicon mediante un runtime C++/Metal propio, sin reconstruir los pesos a FP16, con un consumo en tiempo de ejecucion de 22,22 GB. Esto permite ejecutar un modelo de 55,5 B en Macs de 32 GB o mas, algo fuera del alcance de las cuantizaciones convencionales en ese rango de memoria. Es un proyecto experimental con 0 descargas y 1 like en el momento de la consulta, orientado a inferencia local en macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: hyper-connections, 30 capas Gated DeltaNet + 10 capas de atencion QSA, 256 expertos (8 activos), embeddings de n-gramas |
| Parametros totales | 55,5 B (35 B del modelo + 20 B de tablas de embeddings de n-gramas) |
| Parametros activos | 8 de 256 expertos enrutados (el numero exacto de parametros activos no esta disponible) |
| Longitud de contexto | 32.768 tokens (limite configurado en el servidor de ejemplo `--max-context 32768`) |
| Tipos de cuantizacion | SUC1: codebook vectorial 2-D para expertos enrutados (VQ, G=2, K=256, codebook de 1 KB), rotacion Hadamard aleatorizada unilateral en la entrada, residuos de columnas INT8 seleccionados por activacion (0,5 %), codebook por pila de expertos; atencion, atencion lineal, experto compartido, proyecciones PLE y LM head en 8 bits afines con grupos de 64; embeddings de tokens en BF16; tablas de n-gramas en 4 bits afines por fila; routers, mixers de hyper-connection, indexador QSA y normas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (derivada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | SUC1 (fichero unico `.suc1`), no compatible con safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer hibrido MoE que combina 30 capas de Gated DeltaNet (atencion lineal con estado recurrente) y 10 capas de atencion QSA (gated attention) con hyper-connections, 256 expertos con 8 activos por token y tablas de embeddings de n-gramas de 20 B de parametros. Esta ficha corresponde a una compresion post-entrenamiento del modelo original, no a un modelo entrenado desde cero: los pesos se comprimen bloque a bloque del transformer a partir de los pesos originales, con datos de calibracion disjuntos de todos los conjuntos de evaluacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

La innovacion tecnica destacable es el esquema de compresion SUC1: cuantizacion vectorial con codebooks de 1 KB por pila de expertos, rotacion Hadamard para reducir valores atipicos, residuos INT8 seleccionados por activacion y cuantizacion afin de 8 bits para las capas densas. El runtime SUC C++/Metal ejecuta la inferencia directamente sobre los codigos comprimidos, sin descomprimir a FP16, lo que reduce el pico de memoria a 22,22 GB (las tablas de n-gramas de 10,9 GB se leen fila a fila desde disco). Se incluye la receta de reproduccion (`suc compress experiments/configs/compress_qwen4_35b_a3b_side8.yaml`).

## Capacidades

- Generacion de texto en modo chat y completado, con soporte de plantilla de chat mediante `tokenizer.json`.
- Razonamiento y matematicas: evaluado en GSM8K (18/20), MATH (16/20) y BBH (20/20) con respuestas codiciosas.
- Conocimiento general y cientifico: evaluado en MMLU-Pro (12/20) y ARC-C (19/20).
- Contexto largo: 20/20 en la prueba de contexto largo del conjunto de evaluacion de 120 preguntas.
- Servidor compatible con OpenAI (`/v1/chat/completions`, `/v1/completions`, streaming) mediante `suc1-server`.
- Herramientas de busqueda web integradas en la aplicacion SUC Studio para macOS.
- Modo texto unicamente: la torre de vision y la cabeza de prediccion multi-token del modelo original no estan incluidas.
- No se menciona soporte explicito de tool calling ni de razonamiento multi-paso con etiquetas think en la informacion disponible.

## Casos de uso

- Inferencia local en Mac con memoria limitada: el modelo ocupa 22,22 GB en tiempo de ejecucion y cabe en Macs de 32 GB o mas, permitiendo ejecutar un MoE de 55,5 B en un portatil o sobremesa Apple Silicon sin GPU dedicada.
- Asistente de chat privado en macOS: mediante SUC Studio o `suc1-server` en localhost, con contexto de hasta 32.768 tokens, adecuado para conversaciones multi-turno con documentos largos sin enviar datos a la nube.
- Procesamiento de documentos largos: la ventana de 32k tokens y el rendimiento medido en prefill de 32k (589 tok/s, TTFT de 55,6 s en Mac Studio M1 Ultra) permiten resumir o analizar contratos, informes o articulos extensos en una sola pasada.
- Servidor OpenAI-compatible para prototipos: `suc1-server` expone endpoints `/v1/chat/completions` y `/v1/completions` con streaming, lo que permite conectar clientes y frameworks existentes sin modificar el codigo de la aplicacion.
- Razonamiento matematico y logico en local: los resultados de GSM8K (18/20), MATH (16/20) y BBH (20/20) lo hacen util para asistencia en ejercicios y verificacion de razonamientos en entornos sin conexion.
- Evaluacion de tecnicas de compresion: el fichero incluye metricas de KL (0,061) y top-1 (0,910) frente al BF16 original, lo que sirve como referencia reproducible para investigar cuantizacion vectorial y formatos de ejecucion directa sobre codigos.
- Despliegue en MacBook Air de 16 GB con streaming de expertos desde SSD: con `--expert-budget 4G` se obtienen 9-11 tok/s con 10,1 GB de memoria GPU en prompts de 2.048 tokens, util para uso personal aunque lento.

## Benchmarks y rendimiento

Calidad frente al BF16 original (KL y top-1 sobre 16 x 512 tokens reservados, 8176 posiciones evaluadas; perplejidad en WikiText-2):

| Metrica | Valor |
|---|---|
| KL (menor es mejor) | 0,061 |
| Top-1 | 0,910 |
| PPL original → SUC1 | 7,54 → 7,59 |
| KL del fichero tcq22_e8 (22,24 GB) | 0,212 |

Evaluacion a nivel de respuesta, 120 preguntas (20 por subconjunto), decodificacion codiciosa:

| Sistema | Total | GSM8K | MATH | MMLU-Pro | ARC-C | BBH | Contexto largo |
|---|---:|---:|---:|---:|---:|---:|---:|
| SUC1 side8 (chunk 64) | 105/120 | 18 | 16 | 12 | 19 | 20 | 20 |
| SUC1 tcq22_e8 (chunk 1024) | 98/120 | 18 | 12 | 12 | 19 | 20 | 17 |

El modelo BF16 original no fue ejecutado en esta bateria, por lo que no hay comparacion directa con el modelo sin comprimir a nivel de respuesta.

Rendimiento en Mac Studio M1 Ultra (128 GB), batch 1, decodificacion codiciosa:

| Decode tok/s | Prefill tok/s · TTFT, prompt corto | Prefill tok/s · TTFT, 2k tokens | Prefill tok/s · TTFT, 32k tokens |
|---:|---:|---:|---:|
| 53,9 | 91 · 0,16 s | 658 · 3,1 s | 589 · 55,6 s |

En MacBook Air M3 de 16 GB con expertos en streaming desde SSD y arranque en frio, con prompt de 2.048 tokens: 9-11 tok/s con 10,1 GB de memoria GPU y 5,6 tok/s con 7,9 GB.

## Requisitos de hardware

- VRAM/memoria unificada: 22,22 GB en tiempo de ejecucion con el modelo completamente residente; el fichero en disco ocupa 31,49 GB.
- Macs recomendados: Mac con 32 GB o mas de memoria unificada (las mediciones se hicieron en un Mac Studio M1 Ultra de 128 GB).
- Macs con menos memoria: opcion de streaming de expertos desde SSD con `--expert-budget 4G`; medido en MacBook Air M3 de 16 GB a 9-11 tok/s (10,1 GB de GPU) o 5,6 tok/s (7,9 GB).
- GPU dedicadas (A100, H100, RTX 4090): no soportadas; el runtime SUC es exclusivo de Apple Silicon con Metal.
- Opciones de despliegue: runtime SUC C++ (`suc1-generate`, `suc1-server`), aplicacion SUC Studio para macOS. No es cargable por transformers, llama.cpp, Ollama, vLLM, TGI ni MLX.
- Latencia y throughput: 53,9 tok/s de decodificacion y 658 tok/s de prefill en 2k tokens en Mac Studio M1 Ultra; TTFT de 55,6 s para 32k tokens. Solo batch 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SUC1-side8 (este) | 55,5 B totales (MoE, 8 activos) | 32.768 tokens | KL 0,061; 105/120 en suite propia | Apache-2.0 | Fichero SUC1, solo Apple Silicon |
| Qwen4-35B-A3B (BF16 original) | 55,5 B totales | no disponible en la informacion | Referencia de KL y PPL (7,54) | Apache-2.0 | Pesos BF16 de 111,04 GB |
| Qwen4-35B-A3B-SUC1-tcq22_e8 (misma familia) | 55,5 B totales | no disponible | KL 0,212; 98/120 en suite propia | Apache-2.0 | Fichero SUC1 de 22,24 GB, solo Apple Silicon |

No se dispone de datos de otros modelos de la misma categoria (MoE de ~35 B activos) en la informacion proporcionada, por lo que no se incluye comparacion con alternativas externas.

## Limitaciones y advertencias

- Compresion con perdida: las salidas difieren del modelo original (KL 0,061 y top-1 0,910); hay que validar el comportamiento en las tareas propias antes de usarlo en produccion.
- Exclusivo de Apple Silicon con Metal: no se puede cargar con transformers, llama.cpp, MLX ni otros runtimes habituales; requiere compilar el runtime SUC C++ o usar SUC Studio.
- Solo batch 1: no apto para servir a multiples usuarios concurrentes; el prefill de prompts largos es mas lento que llama.cpp o ds4 segun el propio autor.
- Solo texto: la torre de vision y la cabeza de prediccion multi-token del modelo original no estan incluidas.
- Mediciones de un solo seed y en una sola maquina (Mac Studio M1 Ultra), por lo que el rendimiento en otros equipos puede variar.
- El prefill por lotes no es bit-identico al prefill token a token, con diferencias pequenas pero medidas.
- Licencia Apache-2.0 con atribucion: los derechos de los pesos originales pertenecen a sus autores (Qwen).
- Proyecto experimental con 0 descargas y 1 like en el momento de la consulta; sin garantia de mantenimiento ni soporte de la comunidad.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingue sin validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ar3ntiz/qwen4_35b_a3b_side8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del runtime SUC: https://github.com/Ar3ntiz/SUC-LM/
- Aplicacion SUC Studio para macOS: https://github.com/Ar3ntiz/SUC-LM/tree/main/SUCStudio
- Perfil del autor en Hugging Face: https://huggingface.co/Ar3ntiz
