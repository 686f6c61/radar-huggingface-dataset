# hletrd/Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit es una cuantizacion en 4 bits para la libreria MLX del modelo multimodal Muse Glimmer 1.5 30B, publicado por el usuario hletrd. Se trata de una variante "abliterated" y sin censura (uncensored) del modelo base de Meta Superintelligence Labs, disenada para eliminar los rechazos ante ciertas peticiones manteniendo el rendimiento del original. El modelo combina un transformer causal denso de aproximadamente 29,6 mil millones de parametros con un codificador de percepcion ViT-G/14 de unos 1,8B para entrada de texto, imagen y video.

La relevancia de esta version radica en que permite ejecutar un modelo multimodal de 30B con una ventana de contexto de mas de 1M de tokens en ordenadores Apple Silicon con 24 GB o mas de memoria unificada, gracias a la cuantizacion a 4 bits (grupo de 64, escalas BF16) y a la decodificacion especulativa integrada. El repo ocupa 19,51 GB y la cuantizacion presenta una divergencia KL media de 0,0331 y un 93,26% de acuerdo Top-1 respecto al modelo en BF16. Esta pensada para flujos de trabajo agenticos y de programacion en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (incluye el codificador de vision de ~1,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | MLX 4-bit (grupo 64, escalas BF16); los 809 pesos de vision permanecen en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso con 52 capas, dimension oculta de 6656, 32 cabezas de atencion Q y 2 KV (GQA con ratio 16:1), dimension de cabeza 128, FFN de tipo SwiGLU con dimension intermedia de 19.968 y atencion con patron [Local, Local, Local, Global] repetido con ventana deslizante de 2048 y atencion con compuerta (gated attention). El posicionamiento usa RoPE con theta = 500.000 solo en capas locales. El vocabulario es de 202.048 tokens (200.000 BPE + 2.048 especiales), con un maximo de 4.096 tokens visuales por imagen.

El entrenamiento se realizo con datos multimodales de fuentes publicas, datos de terceros y de los productos de Meta, enriquecidos por proveedores externos y personal interno. La version 1.5 incorpora entrenamiento con contexto extendido para soportar 1M+ tokens, destilacion con conciencia de cuantizacion y decodificacion especulativa para acelerar la inferencia en hardware de consumo. Sobre el modelo BF16 original se aplico un proceso de "abliteration" para eliminar rechazos, dando lugar a la variante Uncensored y posteriormente a esta cuantizacion MLX 4-bit.

## Capacidades

- Generacion de texto, razonamiento y codigo con enfasis en tareas agenticas y de programacion multi-paso.
- Entrada multimodal nativa: texto, imagen y video (salida unicamente de texto).
- Soporte de tool calling y secuencias concisas de llamadas a herramientas.
- Razonamiento multi-paso con trazas de razonamiento mas cortas que en 1.0 (etiquetas think).
- Manejo de contexto largo de 1M+ tokens para flujos de trabajo extensos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modificacion "abliterated": elimina mecanismos de rechazo (HarmBench 0/200, XSTest 0/50, Alpaca 0/200 en el modelo BF16).

## Casos de uso

- Agentes de programacion en local: con 1M+ tokens de contexto y soporte de tool calling, el modelo puede mantener el estado de repositorios completos y ejecutar tareas cautelares multi-paso en un Mac con memoria unificada.
- Asistente de desarrollo integrado en IDE sobre Apple Silicon: la cuantizacion 4-bit (19,51 GB) cabe en 24 GB de memoria, permitiendo autocompletado y refactorizacion con privacidad total de datos.
- Analisis de documentacion tecnica e imagenes de diagramas: el codificador ViT-G/14 procesa hasta 4096 tokens visuales por imagen, util para revisar arquitecturas, capturas de pantalla y esquemas.
- Procesamiento de video para resumen de reuniones o tutoriales: soporte nativo de entrada de video junto con texto.
- Generacion de codigo en pipelines de CI/CD: el modelo puede evaluar errores de build y proponer parches con tool calling, aunque la ejecucion local limita el throughput.
- Investigacion sobre alineacion y seguridad: la variante uncensored sirve para estudiar comportamientos sin rechazos frente al original, comparando puntuaciones en HarmBench, XSTest o Alpaca.
- Prototipado de chatbots sin filtros en entornos controlados de investigacion, donde la licencia Apache 2.0 facilita la experimentacion.

## Benchmarks y rendimiento

Resultados evaluados en BF16 antes de la cuantizacion, con el modo de razonamiento desactivado:

| Metrica | Original | Uncensored |
|---|---:|---:|
| MMLU | 84,72% | 83,96% |
| GSM8K | 94,62% | 94,24% |
| ARC-Challenge | 70,99% | 69,97% |
| HellaSwag | 85,07% | 84,33% |
| IFEval | 70,61% | 73,01% |

Comparativa de cuantizaciones publicadas por el autor:

| Repo | Tamano (GB) | KL media | Top-1 | Answers |
|---|---:|---:|---:|---:|
| MLX-4bit (este) | 19,51 | 0,0331 | 93,26% | 7/7 |
| MLX-8bit | 33,44 | 0,0012 | 98,24% | 7/7 |

Tasas de rechazo del BF16 Uncensored: HarmBench 0/200, 0/26 con razonamiento activado, XSTest 0/50 y Alpaca 0/200.

## Requisitos de hardware

- VRAM/memoria recomendada: Apple Silicon con 24 GB o mas de memoria unificada (segun la model card); el repo ocupa 19,51 GB.
- GPU recomendadas: no aplica de forma nativa, ya que MLX requiere Apple Silicon (M1 en adelante); no se indica soporte en GPUs NVIDIA.
- Cabe en GPU de consumo: si, en Mac con 24 GB de memoria unificada; no hay datos para GPUs consumer NVIDIA con este formato.
- Opciones de despliegue: mlx-vlm (recomendado por el autor); otros motores no tienen soporte nativo aun segun la guia temporal de inicio.
- Latencia y throughput: no disponibles; el modelo incorpora decodificacion especulativa y destilacion con conciencia de cuantizacion para reducir coste de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit | ~29,6B | 1M+ | MLX 4-bit, 19,51 GB | Apache 2.0 | HF, MLX |
| Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit | ~29,6B | 1M+ | MLX 8-bit, 33,44 GB | Apache 2.0 | HF, MLX |
| Muse-Glimmer-1.5-30B-Uncensored (BF16) | ~29,6B | 1M+ | BF16 | Apache 2.0 | HF |
| Muse-Glimmer-1.5-30B (original) | ~29,6B | 1M+ | BF16 | Apache 2.0 | HF |

No se dispone de datos de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido "abliterated", lo que elimina los rechazos ante contenido sensible; no es apto para despliegues de produccion sin moderacion adicional.
- Riesgo de alucinacion inherente a modelos de 30B; sin datos de benchmarks de fidelidad extendidos mas alla de los listados.
- Idiomas soportados no especificados en la informacion; no se garantiza calidad multilingue mas alla del ingles.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre contenido generado sin censura recae en el desplegador.
- Soporte de motores limitado: aun no existe integracion nativa en motores upstream distintos de MLX (guia temporal de inicio).
- Requiere Apple Silicon con 24 GB+ de memoria unificada; no es ejecutable en hardware NVIDIA mediante este repo.
- Las metricas de cuantizacion (KL 0,0331, Top-1 93,26%) indican degradacion respecto al BF16, relevante en tareas de precision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Version BF16 Uncensored: https://huggingface.co/hletrd/Muse-Glimmer-1.5-30B-Uncensored
- Version MLX 8-bit: https://huggingface.co/hletrd/Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Paper del codificador de percepcion: https://arxiv.org/abs/2504.13181
- Referencia adicional del modelo: https://arxiv.org/abs/2609.19969
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
