# Ayaka157/SWA-RetNet-v2-0.5B-Tide

## Resumen

SWA-RetNet-v2-0.5B-Tide (汐 / Tide, version SFT v4) es un modelo de lenguaje conversacional bilingue chino-ingles de 513 millones de parametros desarrollado por Ayaka157. Se trata de un ajuste fino supervisado (SFT) sobre el modelo base SWA-RetNet-v2-0.5B-Base, que a su vez fue entrenado desde cero sobre 11.330 millones de tokens. El modelo emplea una arquitectura hibrida poco habitual: combina capas de retencion delta con puertas multiescala (Multi-Scale Gated Delta-Retention) y capas de atencion local con ventana deslizante (SWA) y GQA, en lugar del transformer clasico con atencion global.

La relevancia del modelo reside en su mecanica de decodificacion: mantiene un estado recurrente de memoria constante O(1) (14,93 MiB por secuencia en BF16) sin cache KV global, lo que permite generar texto con contexto largo a coste de memoria fijo. Ademas incorpora un sistema de control de razonamiento en cinco modos mediante la etiqueta think, que permite ajustar la profundidad del razonamiento (desde respuesta directa hasta derivacion extensa) desde el prompt de sistema.

El modelo esta pensado para experimentacion en investigacion de arquitecturas eficientes y para despliegue en hardware de consumo (se han reportado unas 23,5-23,9 tok/s en una RTX 3070 en BF16). Su licencia MIT facilita el uso comercial, aunque sus capacidades a escala 0,5B son limitadas en tareas de razonamiento aritmetico y logica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 24 capas (19 Multi-Scale Gated Delta-Retention + 5 Local SWA GQA en capas [4, 9, 14, 19, 23], W=512) |
| Parametros totales | 513.081.852 (embeddings atados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens entrenados (ganancia zero-shot positiva a 8k) |
| Tipos de cuantizacion | no disponible (pesos en fp32, recomendado cargar en bf16) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (fp32 en repo, bf16 para inferencia) |
| Ancho / atencion | d_model=1280, 10 cabezas (head_dim=128, kv_heads=2), SwiGLU 3200, conv depthwise k=4 |
| Vocabulario | 32.768 BPE bilingue (tokenizer_32k.json) |
| Cache de decodificacion | Estado O(1) constante + ring buffer W=512 (14,93 MiB/secuencia en BF16) |
| SHA-256 (model.safetensors) | 305a3ff7b8c3f39ef7734b9cc5799bf677ea1fb4d1a610a130acd22715fa2386 |

## Arquitectura y entrenamiento

La arquitectura se aleja del transformer convencional. De las 24 capas, 19 son de retencion delta con puertas multiescala, un mecanismo recurrente que sustituye la atencion global por un estado comprimido que se actualiza secuencialmente. Las 5 capas restantes aplican atencion local con ventana deslizante (W=512) y atencion de consultas agrupadas (GQA con 2 cabezas KV). Esta combinacion busca capturar dependencias de largo alcance mediante el estado recurrente y dependencias locales precisas mediante la ventana deslizante, manteniendo un coste de decodificacion constante independientemente de la longitud del contexto.

El entrenamiento parte del modelo base SWA-RetNet-v2-0.5B-Base (4k val CE 2,50684, entrenado sobre 11,33B tokens) y aplica SFT durante 7.200 pasos (64 secuencias por paso, DDP en 2x RTX 5090, autocast BF16 con AdamW en FP32 maestro y gradient checkpointing) sobre 187.194 conversaciones de entrenamiento y 3.356 de validacion. La mezcla incluye 23.678 ejemplos bilingues equilibrados de cadena de pensamiento sobre los tokens reservados 8 y 9 (etiquetas think), packs de autoconocimiento y alineacion de estilo, trayectorias bilingues de sobrescritura de hechos y correccion mas alla de la ventana SWA (con turnos de relleno enmascarados a perdida cero, wcode=2) y replay de preentrenamiento a 4k. La validacion held-out muestra una reduccion de la perdida ponderada de 2,51067 a 1,56691 entre el paso 0 y el 7.200.

## Capacidades

- Generacion de texto conversacional multi-turno en chino e ingles.
- Razonamiento con profundidad controlable mediante cinco modos de la etiqueta think: off (respuesta directa), auto (conciso en razonamiento), low (hasta 160 tokens), medium (hasta 420 tokens) y high (hasta 1.024 tokens).
- Seguimiento de contexto largo con memoria recurrente de coste constante, con ganancia marginal de contexto demostrada a 4k y en zero-shot a 8k.
- Tareas de sobrescritura de hechos (fact overwrite) y correccion de usuario dentro del contexto: 4/4 en sobrescritura corta, 2/2 en recall diferido a ~1k y 2/2 en reformulacion de correcciones.
- Capacidades bilingues equilibradas zh/en, con mejor retencion en chino a distancias largas (~2,5k tokens).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo declara que la logica multi-paso con tarjetas falla (0/10).
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion de arquitecturas eficientes: el modelo sirve como banco de pruebas reproducible para estudiar retencion delta y atencion local SWA, con codigo de modelado incluido (modeling_retnet_v2.py y delta_kernel.py) y un informe tecnico de 6 paginas en ingles y chino.
- Despliegue en hardware de consumo: con 513M parametros y 14,93 MiB de cache recurrente, cabe en GPUs de gama media; se han medido 23,5-23,9 tok/s en una RTX 3070 en BF16, lo que lo hace adecuado para prototipos locales de chat.
- Chat bilingue de baja latencia en dispositivos: el estado O(1) evita el crecimiento de memoria con el contexto, util para asistentes embebidos o entornos con VRAM limitada donde un transformer con cache KV no cabria.
- Servicio compatible con OpenAI: el repositorio incluye un directorio serve/ con endpoint /v1/chat/completions, control de los cinco modos de pensamiento y cierre automatico de la etiqueta think ante EOS prematuro, lo que facilita integrarlo en aplicaciones existentes.
- Experimentos de razonamiento controlado: los cinco modos permiten comparar coste y calidad de razonamiento en un mismo modelo, util para estudiar trade-offs entre latencia y precision en tareas de derivacion.
- Tareas de memoria conversacional: la capacidad de sobrescritura de hechos y recall diferido (4/4 y 2/2 en las pruebas del autor) lo hace apto para prototipos de asistentes que deben recordar y actualizar datos del usuario dentro de una sesion.
- Educacion e investigacion docente: su tamano y su licencia MIT permiten usarlo en cursos y talleres sobre arquitecturas no transformer sin restricciones comerciales.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (no son benchmarks estandar como MMLU o HumanEval, sino metricas internas de validacion y pruebas pareadas):

| Metrica | Resultado |
|---|---|
| Perdida validacion SFT v4 (paso 0 -> 7.200) | weighted 2,51067 -> 1,56691; dialogue 2,25732 -> 1,70904; tide 2,54843 -> 1,64322; memory 3,14347 -> 0,00709; lm 2,51543 -> 2,54620 (+0,03077 nat de deriva) |
| Ganancia de contexto mas alla de SWA, 4k (EN) | Delta marginal +0,05605 (IC 95% [+0,02226, +0,10492]) |
| Ganancia de contexto mas alla de SWA, 4k (ZH) | Delta marginal +0,03770 (IC 95% [+0,01051, +0,08337]) |
| Ganancia de contexto zero-shot, 8k (EN) | Delta marginal +0,08777 (IC 95% [+0,03360, +0,16008]) |
| Ganancia de contexto zero-shot, 8k (ZH) | Delta marginal +0,05925 (IC 95% [+0,02234, +0,11858]) |
| Sobrescritura de hechos ~1k vs Tide v3 | 4/4 (EN 2/2, ZH 2/2) vs 2/4 de v3 |
| Sobrescritura de hechos ~2,5k | 2/4 (ZH 2/2, EN 0/2) |
| Recall diferido ~1k | 2/2 vs 1/2 de v3 |
| Reformulacion de correccion de usuario | 2/2 vs 1/2 de v3 |
| Disparadores de los 5 modos think (off/auto/low/medium/high) | 0/2/3/4/4 (13/13 cerrados) vs 0/2/3/3/3 (11/11) de v3 |
| Inferencia RTX 3070 BF16, batch 1, prefill block-512 | 23,89 / 23,77 tok/s a 4k / 8k |
| Inferencia RTX 3070 BF16, batch 1, prefill one-shot | 23,51 / 23,50 tok/s a 4k / 8k |
| Pico de memoria en decodificacion | 1.101,31 MiB con prefill block-512 a 4k y 8k |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo ocupa aproximadamente 1 GB en BF16 (513M parametros); el autor reporta un pico de decodificacion de 1.101,31 MiB con prefill block-512 a 4k y 8k, incluyendo el cache recurrente de 14,93 MiB.
- GPU recomendadas: RTX 3070 (medida por el autor), RTX 5090 (usadas para entrenamiento). Cualquier GPU con al menos 2-3 GB de VRAM libre deberia poder ejecutarlo en BF16.
- Cabe en GPU de consumo: si, en tarjetas de gama media y baja con suficiente VRAM (por encima de 2 GB).
- Opciones de despliegue: el repositorio incluye codigo de modelado propio (modeling_retnet_v2.py, delta_kernel.py) y un directorio serve/ con endpoint compatible con OpenAI /v1/chat/completions. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: 23,5-23,9 tok/s en RTX 3070 en BF16, batch 1, tanto con prefill block-512 como one-shot, a 4k y 8k de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| SWA-RetNet-v2-0.5B-Tide (v4) | 513M | 4k entrenado (8k zero-shot) | Hibrida retencion delta + SWA GQA | MIT | Estado O(1), 5 modos think, bilingue zh/en |
| SWA-RetNet-v2-0.5B-Tide (v3, rama sft-v3) | 513M | 4k | Hibrida retencion delta + SWA GQA | MIT | Version anterior; peor en sobrescritura (2/4 vs 4/4) y recall (1/2 vs 2/2) |
| SWA-RetNet-v2-0.5B-Base | 513M | 4k | Hibrida retencion delta + SWA GQA | MIT (presumible) | Modelo base pre-SFT, 11,33B tokens, CE 2,50684 |
| Alternativas transformer de ~0,5B (p. ej. Qwen2.5-0.5B, SmolLM2-360M) | ~0,4-0,5B | 4k-32k | Transformer con atencion global | Apache 2.0 / otras | No comparadas en la informacion disponible; no se aportan datos de rendimiento cruzado |

No se dispone de comparaciones directas con modelos de la misma categoria en la informacion proporcionada; la unica comparacion interna es con la version v3 del propio modelo.

## Limitaciones y advertencias

- Frontera de conocimiento web: el modelo falla en 0/8 sondas de rechazo ante preguntas que requieren busqueda web en vivo; las respuestas siguen afirmando o implicando consulta web.
- Extraccion de agujas exactas de 5 digitos mas alla de W=512: 0/20 en distancias de 128 a 1.792 tokens.
- La sobrescritura de hechos en ingles se degrada a ~2,5k tokens de relleno (0/2), mientras que en chino se mantiene (2/2): asimetria entre idiomas.
- Aritmetica sin herramientas poco fiable: 6/10 en la suma 7+5 a traves de los modos de pensamiento.
- Logica multi-paso con tarjetas: 0/10.
- Adherencia a prompts informales abiertos poco fiable.
- Deriva de la perdida de lenguaje (lm) de +0,03077 nat durante el SFT, lo que sugiere un ligero olvido catastrofico en la modelizacion de lenguaje general.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: elevado en dominios factuales y en afirmaciones sobre acceso a web; el autor lo documenta explicitamente.
- Restricciones de licencia: licencia MIT, permite uso comercial sin restricciones adicionales conocidas, pero el modelo no esta validado para produccion.
- Caveat de produccion: requiere codigo personalizado (custom-code) para cargar el modelo; no es compatible directamente con frameworks de inferencia estandar como vLLM o llama.cpp segun la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ayaka157/SWA-RetNet-v2-0.5B-Tide
- Modelo base: https://huggingface.co/Ayaka157/SWA-RetNet-v2-0.5B-Base
- Rama con la version anterior SFT v3: https://huggingface.co/Ayaka157/SWA-RetNet-v2-0.5B-Tide/tree/sft-v3
- Repositorio GitHub: https://github.com/Ayaka157/RetNet
- Informe tecnico en ingles: SWA-RetNet-v2-Tide-v4-Technical-Report-EN-US.pdf (en el repositorio del modelo, 6 paginas)
- Informe tecnico en chino: SWA-RetNet-v2-Tide-v4-Technical-Report-ZH-CN.pdf (en el repositorio del modelo, 6 paginas)
