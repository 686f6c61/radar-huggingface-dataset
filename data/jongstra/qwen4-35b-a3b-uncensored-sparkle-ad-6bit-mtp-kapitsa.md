# jongstra/Qwen4-35B-A3B-Uncensored-Sparkle-AD-6bit-mtp-kapitsa

## Resumen

Este repositorio es un repack cuantizado en formato MLX de 6 bits del modelo Qwen4-35B-A3B (arquitectura MoE de Qwen) en su variante "uncensored" de AtomicChat, con el LoRA Kvark-Sparkle 2.1 de Egzakta fusionado y un cabezal MTP (multi-token prediction) para decodificación especulativa. Lo publica el usuario jongstra y está pensado para cargarse en Kapitsa 0.2.45 sobre Apple Silicon. No es un modelo entrenado desde cero: es un ensamblaje de pesos ajenos con un proceso de fusión documentado.

El objetivo del LoRA Sparkle es reducir el número de tokens de razonamiento (thinking) sin perder precisión. Según la model card de Sparkle, sobre el modelo base BF16 se reporta un 78,6 % frente a un 78,4 % de precisión en 1.632 problemas con un 32 % menos de tokens de thinking. En este repack, la fusión se hizo después de la cuantización, porque los pesos BF16 de origen no están publicados.

Es relevante ahora porque ejemplifica una práctica creciente en el ecosistema open source: modelos derivados que combinan abliteration (eliminación del comportamiento de rechazo), LoRA de eficiencia y cuantización para hardware de consumo, con trazabilidad explícita de qué tensores cambian y qué no. El repositorio ocupa 47,7 GB y tiene 63 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer con cabezal MTP para decodificación especulativa |
| Parametros totales | 35B (según nomenclatura del modelo base; recuento no verificado) |
| Parametros activos | 3B (según nomenclatura A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX AD-6bit (6 bits, cuantización mixta por módulo con escalas y sesgos) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), librería mlx |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen4-35B-A3B, AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-6bit, Egzakta/Kvark-Sparkle-2.1-35B-A3B-LoRA |
| Tamano del repo | 47,7 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos por token. Sobre esa base, AtomicChat aplicó una edición de abliteration para eliminar el comportamiento de rechazo, y Egzakta entrenó el LoRA Kvark-Sparkle 2.1 para reducir la verbosidad del modo thinking. Este repositorio no entrena nada: fusiona el LoRA sobre el pack cuantizado de AtomicChat y añade el cabezal MTP de Qwen (versión del 8 de diciembre) para decodificación especulativa en Kapitsa.

El detalle técnico interesante es cómo se hizo la fusión del LoRA sin pesos BF16 publicados. De los 106 módulos afectados, 74 (q/k/v_proj, in_proj_qkv, in_proj_z) no fueron editados por AtomicChat y su copia BF16 publicada coincide con el pack dentro del redondeo de 8 bits, así que se calculó W + 2·B·A desde ese BF16 exacto y se redondeó una sola vez sobre la rejilla de 8 bits existente. Los otros 32 módulos (o_proj, out_proj) llevan la edición de rechazo de AtomicChat en una versión sin BF16 publicado, así que el cambio del LoRA se sumó directamente sobre los valores cuantizados moviendo cada código por round(ΔW / scale). Solo esos 106 tensores de códigos difieren del repack sin LoRA; escalas, sesgos y los otros 3.071 tensores son idénticos byte a byte. El cambio del LoRA es pequeño (0,89 % de la norma de un peso de media, aproximadamente medio paso de 8 bits), por lo que llega con ruido de redondeo comparable al error de cuantización ordinario. El informe por módulo está en `sparkle_merge_report.json` y el resto de cambios en `CHANGES.md`.

## Capacidades

- Generación de texto y razonamiento con modo thinking activado por defecto a esfuerzo `high`.
- Generación de código y resolución de problemas de programación, con el LoRA Sparkle reduciendo tokens de salida.
- Entrada de imagen (pipeline image-text-to-text), aunque la model card indica que la entrada de imagen no fue verificada en este repack.
- Tool calling / function calling: la model card confirma que se probó una llamada a herramienta cuyo resultado se usa en el turno siguiente.
- Decodificación especulativa mediante cabezal MTP, con aceptación de unos 2,1 tokens por ciclo en prosa y 2,6 en código.
- Comportamiento "uncensored": responde a peticiones que el Qwen4-35B-A3B original rechaza, mediante abliteration de AtomicChat.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Razonamiento multi-paso y uso agéntico: soportado por arquitectura, pero la model card advierte que no se verificó el uso agéntico y que Sparkle puede quedarse en bucle de edición.

## Casos de uso

- Generación de código en local sobre Apple Silicon: el pack está pensado para Kapitsa en un Mac con 64 GB de RAM unificada; con 29,7 GB de pesos y 32 GB asignados con cuatro slots, permite ejecutar un MoE de 35B con decodificación especulativa a unos 79-100 tok/s en un M2 Ultra.
- Asistentes de programación con thinking reducido: el LoRA Sparkle recorta el consumo de tokens de razonamiento (18 % menos en la prueba de 37 problemas de código), lo que abarata y acelera tareas de coding agent donde el presupuesto de tokens es el cuello de botella.
- Investigación sobre abliteration y alineación: el repositorio documenta tensor a tensor qué módulos llevan la edición de rechazo y cómo se fusionó el LoRA sobre pesos cuantizados, lo que lo convierte en material útil para estudiar efectos de la cuantización sobre ediciones de seguridad.
- Evaluación de decodificación especulativa con MTP: el cabezal MTP y las métricas de aceptación (2,1-2,6 tokens por ciclo) permiten medir el rendimiento de speculative decoding en hardware Apple con un modelo MoE grande.
- Prototipado de pipelines multimodal en local: el pipeline image-text-to-text permite experimentar con entrada de imagen sin depender de APIs, aunque el autor no verificó esta capacidad en este repack.
- Experimentos de fusión de LoRA post-cuantización: el método documentado (74 módulos fusionados desde BF16 exacto, 32 desde códigos cuantizados) sirve como referencia para otros casos donde los pesos BF16 de origen no están publicados.
- Despliegue de un modelo sin filtros de rechazo para investigación de seguridad o red-teaming: el modelo responde a peticiones que el original declina, lo que permite estudiar comportamientos no filtrados, con la responsabilidad de uso en manos del operador.

## Benchmarks y rendimiento

Datos proporcionados en la model card, medidos en un Mac Studio M2 Ultra (GPU de 60 núcleos, 64 GB) con Kapitsa 0.2.45, comparando este modelo con el mismo repack sin el LoRA ("base"):

| Metrica | Este modelo | Base |
|---|---:|---:|
| Velocidad prosa (tok/s) | 78,8 | 79,1 |
| Velocidad código (tok/s) | 99,8 | 96,5 |
| TACO medium-hard (25 problemas, resueltos) | 15 | 12 |
| LiveCodeBench hard (12 problemas, resueltos) | 7 | 4 |
| Total resueltos de 37 | 22 | 16 |
| Tokens de salida, todos los 37 | 516.530 | 632.076 |
| Respuestas cortadas por límite de tokens | 8 | 13 |
| Mediana de tokens por problema | 10.810 | 13.875 |

Condiciones: `--slots 1`, generaciones de 700 tokens, temperatura 0,3, thinking off para velocidad; para los problemas de código, un intento, effort `high`, temperatura 0,6, top-p 0,95, top-k 20, máximo 32.768 tokens de salida. La diferencia de precisión no es significativa en 37 problemas (10 resueltos solo por este modelo, 4 solo por el base; McNemar exacto p = 0,18); el autor indica que debe leerse como "no peor", no como "mejor". Reducción de tokens de salida: 21 % en TACO, 11 % en LiveCodeBench, 18 % en total.

Dato de la model card de Sparkle (no medido en este repack): 78,6 % frente a 78,4 % de precisión en 1.632 problemas con 32 % menos tokens de thinking, sobre el modelo base BF16.

## Requisitos de hardware

- Apple Silicon con 64 GB de memoria unificada: 29,7 GB de pesos, 32 GB asignados con cuatro slots y una tabla de n-gramas de 16,6 GB mapeada desde el SSD.
- Kapitsa 0.2.45 como runtime; versiones anteriores no fueron probadas.
- No cabe en GPU de consumo convencionales (RTX 4090, etc.) en este formato: el pack es MLX y está orientado a Apple Silicon; para CUDA habría que buscar el modelo base en otro formato.
- Despliegue: Kapitsa (`kapitsa serve --model ...`); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Rendimiento medido en M2 Ultra: 78,8 tok/s en prosa y 99,8 tok/s en código con `--slots 1`, 700 tokens, temperatura 0,3, thinking off.
- Aceptación del cabezal MTP: ~2,1 tokens por ciclo en prosa, ~2,6 en código.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este repack (jongstra) | 35B totales / 3B activos (no verificado) | no disponible | Apache-2.0 | MLX safetensors 6-bit | Uncensored + Sparkle LoRA + MTP, solo Apple Silicon |
| AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-6bit | 35B / 3B (no verificado) | no disponible | Apache-2.0 | MLX safetensors 6-bit | Base de este repack, sin LoRA Sparkle, versión de rechazo del 5 de diciembre |
| Qwen/Qwen4-35B-A3B | 35B / 3B (no verificado) | no disponible | Apache-2.0 | safetensors BF16 | Modelo original con rechazo estándar |
| Egzakta/Kvark-Sparkle-2.1-35B-A3B-LoRA | LoRA sobre 35B-A3B | no disponible | no disponible | LoRA | Solo adaptador, requiere modelo base |

## Limitaciones y advertencias

- La edición de abliteration no fue evaluada ni reverificada en este repack; el autor declara explícitamente que el uso es responsabilidad del operador.
- La fusión del LoRA sobre pesos cuantizados introduce ruido de redondeo comparable al error de cuantización de 8 bits; el cambio del LoRA es de media 0,89 % de la norma de un peso.
- Sparkle puede quedarse en bucle de edición en uso agéntico, según la model card del LoRA.
- No se verificaron la entrada de imagen, el uso agéntico ni nada relacionado con la edición de rechazo en este repack.
- Los problemas de código se ejecutaron con el cabezal MTP del 4 de diciembre, mientras que el pack lleva el del 8 de diciembre; el cabezal solo redacta tokens que el modelo verifica, así que afecta a velocidad, no a respuestas.
- La edición de rechazo es la de la release MLX AD-6bit de AtomicChat del 5 de diciembre, que ya ha sido reemplazada.
- El recuento de parámetros no está verificado; no deben inferirse tamaño de pesos ni VRAM a partir de él.
- Licencia Apache-2.0, que permite uso comercial, pero el comportamiento sin filtros puede incumplir políticas de uso en productos orientados al público.
- Riesgo de alucinación: no hay datos específicos en la información disponible; aplica el riesgo general de los modelos de lenguaje.
- Idiomas soportados no disponibles; no hay garantía de cobertura multilingüe más allá de la del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/jongstra/Qwen4-35B-A3B-Uncensored-Sparkle-AD-6bit-mtp-kapitsa
- Modelo base AtomicChat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-6bit
- LoRA Sparkle: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B-LoRA
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Kapitsa: https://github.com/nace-ai/kapitsa
- Informe de fusión: `sparkle_merge_report.json` (en el repositorio)
- Registro de cambios: `CHANGES.md` (en el repositorio)
- Model cards de origen: `SOURCE_MODEL_CARD.md` y `SPARKLE_MODEL_CARD.md` (en el repositorio)
