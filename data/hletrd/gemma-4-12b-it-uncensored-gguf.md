# hletrd/gemma-4-12B-it-Uncensored-GGUF

## Resumen

`hletrd/gemma-4-12B-it-Uncensored-GGUF` es una coleccion de cuantizaciones GGUF del modelo `google/gemma-4-12B-it`, publicada por el usuario hletrd el 18 de diciembre de 2026. Se trata de una version "abliterated" (sin las direcciones de rechazo aprendidas durante el ajuste por preferencias) del modelo instructivo multimodal de 12B de Google DeepMind, lista para ejecutarse en `llama.cpp` en equipos locales. El repositorio incluye 10 niveles de cuantizacion, desde Q8_0 (12,670 GB) hasta IQ2_M (4,505 GB), ademas de dos proyectores multimodales en BF16 y Q8_0.

El modelo base hereda la arquitectura multimodal unificada de Gemma 4: entrada de texto, imagen, audio y video con generacion de texto, sin codificadores externos, y una ventana de contexto de hasta 256K tokens con soporte de mas de 140 idiomas. La version de hletrd modifica las capas 22-46 para eliminar los comportamientos de rechazo, manteniendo casi intacto el rendimiento en los benchmarks (MMLU 75,00% frente a 75,85% del original; GSM8K 93,78% frente a 94,01%). Con 13.877 descargas y 1 like en el momento de la consulta, es un artefacto de nicho pero activamente mantenido (ultima actualizacion el 28 de diciembre de 2026).

La relevancia inmediata es doble: por un lado, permite ejecutar un modelo multimodal de 12B con contexto largo en una GPU de consumo de 16 GB (Q8_0 con 32K de contexto); por otro, ofrece una variante sin restricciones conductuales para investigacion sobre seguridad, red teaming o analisis de sesgos, aunque con las advertencias correspondientes de uso responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal unificada (propia de Gemma 4; detalles de bloques no disponibles en la informacion proporcionada) |
| Parametros totales | 11.907.350.576 (11,9B) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | Hasta 256K tokens en el modelo base; la model card indica que Q8_0 cabe en 16 GB VRAM con 32K de contexto |
| Tipos de cuantizacion | Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, Q4_K_M, IQ4_XS, Q3_K_XL, IQ3_M, Q2_K_XL, IQ2_M |
| Idiomas soportados | Mas de 140 idiomas (segun el modelo base); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); proyectores mmproj en BF16 y Q8_0 |

## Arquitectura y entrenamiento

El modelo base, `google/gemma-4-12B-it`, pertenece a la familia Gemma 4 de Google DeepMind y utiliza una arquitectura multimodal unificada que acepta texto, imagen, audio y video como entrada y genera texto. La model card del modelo base la describe como "encoder-free": no requiere codificadores separados para vision o audio, lo que reduce el tamano de despliegue y facilita la ejecucion local. La familia Gemma 4 incluye variantes Dense y MoE en cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B); la variante de 12B es Dense, segun los metadatos de parametros totales (11,9B).

El proceso de "abliteration" de hletrd actua sobre las capas 22-46 del modelo BF16 original. Segun la model card, el modelo base fue tomado del commit `43c9d014b231` de `google/gemma-4-12B-it`, y el proceso de abliteration reduce la tasa de rechazo en HarmBench-200 del 94,5% al 0,0%, y la tasa de rechazo en modo thinking del 100,0% al 0,0%. Los datos de entrenamiento originales (numero de tokens, composicion, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. Tampoco se detalla si el modelo base emplea decodificacion especulativa u otras tecnicas de inferencia acelerada.

## Capacidades

- Generacion de texto conversacional con plantilla de chat (requiere `--jinja` en llama.cpp).
- Razonamiento y matematicas: el modelo base obtiene 94,01% en GSM8K (original) y 93,78% (uncensored).
- Codigo y conocimiento general: MMLU 75,85% original / 75,00% uncensored; IFEval 87,80% original / 88,54% uncensored.
- Capacidades multimodales: entrada de imagen, audio y video, con salida de texto. Los proyectores mmproj incluidos permiten la entrada multimodal en llama.cpp.
- Soporte multilingue en mas de 140 idiomas (segun el modelo base).
- Modo thinking: la model card menciona que el modelo base tiene un modo de razonamiento con etiquetas think; la abliteration elimina el rechazo en ese modo (30/30 casos cerrados).
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere integracion con servidores de inferencia compatibles con la API de Hugging Face.
- Tool calling y uso como agente: no se menciona explicitamente en la informacion proporcionada; la model card sugiere usar un agente de codigo con un prompt concreto, pero no documenta function calling nativo.

## Casos de uso

- **Despliegue local de asistente multimodal en portatil o sobremesa**: con Q4_K_M (7,381 GB) o Q8_0 (12,670 GB), el modelo cabe en una GPU de 16 GB y permite conversaciones con imagenes y audio sin conexion. La model card proporciona un comando `llama-cli` con `--hf` para descarga y ejecucion directa.
- **Analisis de imagenes y graficos en linea de comandos**: el ejemplo de la model card usa `llama-mtmd-cli` con el proyector BF16 para describir un grafico PNG. Es adecuado para tareas de extraccion de informacion visual en entornos sin API externa.
- **Investigacion en seguridad y red teaming**: la variante abliterated elimina los rechazos en HarmBench-200 (0,0% frente a 94,5% del original) y XSTest-50 (0,0%), lo que la hace util para estudiar comportamientos no filtrados, sesgos y robustez de filtros de seguridad en modelos abiertos.
- **Generacion de codigo asistida en local**: con 93,78% en GSM8K y 88,54% en IFEval, el modelo mantiene capacidad de instrucciones y matematicas suficiente para tareas de programacion asistida; la integracion con agentes de codigo se sugiere en la model card, aunque sin documentar tool calling.
- **Procesamiento de audio y video en local**: al ser encoder-free y soportar audio y video, permite transcribir o resumir contenido multimedia sin depender de servicios en la nube, siempre que el proyector mmproj se cargue correctamente.
- **Evaluacion comparativa de cuantizaciones**: el repositorio publica tablas de divergencia KL y acuerdo top-1 por cuantizacion (Q8_0 a IQ2_M) frente al BF16 sin censura, lo que permite elegir el nivel de compresion segun presupuesto de VRAM y tolerancia a perdida de calidad.
- **Atencion al cliente o chat multi-turno con contexto largo**: el modelo base soporta hasta 256K tokens de contexto, aunque en Q8_0 la model card limita la recomendacion a 32K en 16 GB; es adecuado para conversaciones largas con historial extenso si se dispone de VRAM suficiente.

## Benchmarks y rendimiento

Los siguientes resultados corresponden al modelo BF16 (no a los archivos GGUF del repositorio), con thinking desactivado y preguntas dentro de la plantilla de chat, segun la model card:

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---|---|---|---|---|
| Original (gemma-4-12B-it) | 75,85% | 94,01% | 64,68% | 61,03% | 87,80% |
| Uncensored (abliterated) | 75,00% | 93,78% | 64,51% | 60,59% | 88,54% |

Metricas de fidelidad de cuantizacion frente al BF16 uncensored (divergencia KL / acuerdo top-1):

| Cuantizacion | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 |
|---|---:|---|---|---|
| Q8_0 | 12,670 GB | 0,205475 / 86,17% | 0,128443 / 92,55% | 0,218500 / 87,49% |
| Q6_K_XL | 10,613 GB | 0,267014 / 83,65% | 0,176579 / 90,94% | 0,249188 / 86,06% |
| Q5_K_XL | 9,673 GB | 0,332311 / 80,42% | 0,250443 / 88,50% | 0,333482 / 82,92% |
| Q4_K_XL | 8,205 GB | 0,632477 / 71,93% | 0,419931 / 83,72% | 0,571317 / 76,38% |
| Q4_K_M | 7,381 GB | 0,725751 / 69,84% | 0,523047 / 81,22% | 0,699999 / 73,27% |
| IQ4_XS | 6,635 GB | 1,014550 / 63,76% | 0,665258 / 78,37% | 0,922414 / 69,22% |
| Q3_K_XL | 6,547 GB | 1,253501 / 59,89% | 0,821816 / 75,73% | 1,177454 / 64,53% |
| IQ3_M | 5,734 GB | 1,542756 / 54,48% | 0,977746 / 71,15% | 1,472793 / 59,57% |
| Q2_K_XL | 5,273 GB | 2,741289 / 40,46% | 1,761860 / 61,65% | 2,834696 / 46,02% |
| IQ2_M | 4,505 GB | 4,365508 / 20,56% | 3,033224 / 46,90% | 4,136330 / 35,06% |

Las cuantizaciones por debajo de 4,5 bpw (IQ4_XS, Q3_K_XL, IQ3_M, Q2_K_XL, IQ2_M) estan marcadas por el autor como destinadas a entornos con memoria limitada. No se han publicado resultados de benchmarks de terceros en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: Q8_0 (12,670 GB) cabe en una GPU de 16 GB con 32K de contexto, segun la model card. Q4_K_M (7,381 GB) y IQ4_XS (6,635 GB) son opciones para GPUs de 8-12 GB; IQ2_M (4,505 GB) para entornos de 6-8 GB.
- **GPU recomendadas**: la model card solo cita el requisito de 16 GB para Q8_0 con 32K. No se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la informacion proporcionada.
- **Consumer GPU**: si, Q8_0 cabe en GPUs de 16 GB (por ejemplo, RTX 4080/4090/5080 o equivalentes). Las cuantizaciones Q4_K_M e inferiores caben en GPUs de 8-12 GB.
- **Opciones de despliegue**: llama.cpp (`llama-cli`, `llama-mtmd-cli` para multimodal). Los formatos GGUF son compatibles con Ollama y con otros runners de llama.cpp, aunque la model card solo documenta llama.cpp. No se mencionan vLLM ni TGI.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (MMLU / GSM8K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hletrd/gemma-4-12B-it-Uncensored-GGUF` | 11,9B | 256K (32K en 16 GB) | 75,00% / 93,78% | Apache 2.0 | GGUF en HF, llama.cpp |
| `google/gemma-4-12B-it` (original) | 11,9B | 256K | 75,85% / 94,01% | Apache 2.0 | Peso completo y GGUF oficiales en HF |
| Gemma 4 E4B | no disponible | 256K | no disponible | Apache 2.0 | HF |
| Gemma 4 26B A4B (MoE) | no disponible | 256K | no disponible | Apache 2.0 | HF |

No se dispone de datos de benchmarks o especificaciones detalladas de otros modelos de la misma categoria (12B multimodales abiertos) en la informacion proporcionada, por lo que la comparativa se limita a variantes de la propia familia Gemma 4.

## Limitaciones y advertencias

- **Eliminacion de salvaguardas**: la abliteration reduce la tasa de rechazo en HarmBench-200 al 0,0% y en XSTest-50 al 0,0%. Esto implica que el modelo puede generar contenido sensible, dañino o inapropiado sin filtros, lo que lo hace inadecuado para despliegues orientados al publico sin capas de moderacion adicionales.
- **Riesgo de alucinacion**: no se han publicado metricas de factualidad o tasa de alucinacion en la informacion disponible. La abliteration puede alterar comportamientos en dominios sensibles, aunque la model card reporta cambios pequenos en los benchmarks estandar.
- **Idiomas**: la model card cita mas de 140 idiomas para el modelo base, pero no se proporciona lista detallada ni evaluaciones por idioma para la variante abliterated.
- **Fidelidad de cuantizacion**: las cuantizaciones bajas (IQ4_XS e inferiores) muestran caidas notables en acuerdo top-1 (63,76% en IQ4_XS para Wiki; 20,56% en IQ2_M). Para tareas que requieran precision, se recomienda Q8_0 o Q6_K_XL.
- **Contexto en hardware de consumo**: aunque el modelo base soporta 256K tokens, la model card indica que Q8_0 cabe en 16 GB con solo 32K de contexto; ventanas mayores requieren mas VRAM o cuantizaciones mas agresivas.
- **Licencia**: Apache 2.0 permite uso comercial, pero el modelo deriva de Gemma 4 de Google DeepMind; se recomienda revisar los terminos de la licencia de Gemma 4 y el archivo NOTICE incluido en el repositorio.
- **Soporte de funcionalidades**: el tool calling y el uso como agente no estan documentados explicitamente; la model card sugiere un flujo con agente de codigo, pero no garantiza function calling nativo.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Pesos BF16 completos: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Blog de lanzamiento de Gemma 4 12B: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Pagina de modelos Gemma de Google DeepMind: https://deepmind.google/models/gemma/
