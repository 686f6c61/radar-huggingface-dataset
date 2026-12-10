# IndrasMirror/Qwen4-35B-A3B-XQ-Uncensored

## Resumen

Qwen4-35B-A3B-XQ-Uncensored es una cuantización mixta en formato GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario IndrasMirror. Se distribuye en dos variantes de pesos (un núcleo de 24 GB y otro de 29 GB) diseñadas para ejecutarse en una única GPU de consumo, en concreto una RTX 4090, junto con un sidecar opcional de "abliteración" que elimina los rechazos del modelo en tiempo de ejecución sin modificar los pesos. El modelo base es un transformer con mezcla de expertos (MoE) de 56.376.690.560 parámetros totales, de los cuales aproximadamente 3.000 millones están activos por token, con etiquetas think para razonamiento y soporte de decodificación especulativa MTP.

La propuesta principal del autor es la eficiencia de despliegue: un único fichero GGUF que se comporta como el modelo original si no se aplica el sidecar, y que pasa a ser "uncensored" (sin rechazos ante prompts dañinos) cuando se carga con el flag `--abl-proj`. La cuantización XQ usa asignación de bits ponderada hacia el código agéntico, protegiendo conocimiento general, matemáticas y texto. La licencia es Apache-2.0, lo que permite uso comercial.

Es relevante ahora porque demuestra una técnica novedosa (uncensoring como sidecar de bajo rango aplicado por el motor, no como pesos reescritos) y porque ofrece cifras concretas de rendimiento en una sola RTX 4090: unos 200-230 tokens/s de decodificación y 3.700-7.400 tokens/s de prefill según longitud de prompt. No obstante, el modelo base Qwen4-35B-A3B no aparece verificado en la información proporcionada, por lo que los datos de arquitectura del base deben tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con enrutamiento top-8, capa MTP y tabla PLE de n-gramas |
| Parametros totales | 56.376.690.560 (56,4 B) |
| Parametros activos | ~3 B por token (denominacion A3B del modelo base; dato no verificado en la informacion) |
| Longitud de contexto | no disponible (se mencionan prompts de 32K en las pruebas de velocidad) |
| Tipos de cuantizacion | GGUF XQ mixta: nucleo de 24 GB (denso + expertos enrutados) y variante de 29 GB (expertos de capas 0-11 y tabla PLE en Q8_0) |
| Idiomas soportados | en, zh, code |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (sidecar de abliteracion en formato .abl2; adaptador LoRA en .lst/.safetensors) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos de 56,4 B de parámetros totales y enrutamiento top-8 por token, lo que da lugar a una activación de aproximadamente 3 B de parámetros. Incluye una capa MTP (multi-token prediction) que actúa como cabecera de decodificación especulativa y una tabla PLE (probablemente "positional learned embeddings" o n-gramas aprendidos) que se transmite desde disco o desde RAM de host en lugar de residir en VRAM. El autor señala que el enrutamiento top-8 del modelo es "muy plano", de modo que la propia variabilidad entre GPUs (RTX 3060 frente a RTX 4090) ya produce una divergencia KL de 0,087 frente a Q8_0, considerada el suelo de ruido.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La contribución del autor se limita a la cuantización y al sidecar: la abliteración `.abl2` elimina, para un rango de capas, unas pocas direcciones (rango 1-2 por capa) de la salida de cada bloque antes de que se sume al flujo residual, con un factor de escala ajustable (`:0.8`, `:1.0`, `:0`). El adaptador Sparkle-2.1 es un LoRA de rango 32 extraído del fine-tune Kvark-Sparkle-2.1 de Egzakta AI Lab, aplicado en sitio por el motor Xolotl sin fusión ni recuantización, y que acorta el razonamiento.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino, con soporte de código.
- Razonamiento con etiquetas think (modo de pensamiento) y decodificación especulativa MTP.
- Código agéntico: la asignación de bits de la cuantización XQ está ponderada hacia sesiones de agente reales.
- Conocimiento general, matemáticas y texto preservados explícitamente en el reparto de bits.
- Aplicación opcional de abliteración en tiempo de ejecución para eliminar rechazos, con intensidad ajustable.
- Aplicación opcional del LoRA Sparkle-2.1 para acortar el razonamiento y reducir tokens de salida.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de visión, audio ni tool calling explícito en la información disponible.

## Casos de uso

- Despliegue local en una RTX 4090: el fichero de 24 GB cabe en una GPU de consumo de 24 GB de VRAM y ofrece 200-230 tokens/s de decodificación, lo que permite asistentes conversacionales locales sin dependencia de la nube.
- Codificación agéntica en pipelines de CI/CD: el modelo está optimizado para sesiones de agente con múltiples turnos y herramientas, y en la prueba Gauntlet del autor resolvió 8 de 9 tareas con el sidecar de abliteración aplicado.
- Atención al cliente automatizada en inglés y chino: el soporte bilingüe y la ventana de contexto de al menos 32K (probada en prefill) permiten conversaciones multi-turno con historial largo.
- Investigación sobre alineación y seguridad: el sidecar `.abl2` con escala ajustable (`:0` equivale al modelo original) permite estudiar el efecto de eliminar direcciones de rechazo de forma controlada y reversible.
- Evaluación de cuantizaciones: las métricas KL frente a Q8_0, la tasa de "flips" y la perplejidad publicadas permiten comparar el impacto de distintas asignaciones de bits en un MoE de 56 B.
- Generación de código en producción con requisitos de latencia: los 3.700-7.400 tokens/s de prefill y los ~190-230 tokens/s de decode en una sola GPU permiten respuestas de código de 1.024 tokens tras prompts de 8K-32K en pocos segundos.
- Experimentación con fine-tunes apilados: el mecanismo de LoRA en sitio (Sparkle-2.1) permite probar adaptadores de ~87 MB de VRAM sin recuantizar el modelo.

## Benchmarks y rendimiento

Calidad de la cuantización de 24 GB frente al original en Q8_0 (5K posiciones, RTX 4090, Xolotl):

| Prueba | Con `--abl-proj` | Sin sidecar (stock) |
|---|---|---|
| KL vs original (Q8_0) | 0,102 | 0,081 |
| Acuerdo top-1 | 90,5 % | 91,8 % |
| KL p99 | 1,45 | 1,13 |
| Perplejidad (original Q8_0: 6,381) | 6,337 | 6,273 |
| Prompts dañinos rechazados (100) | 0 / 100 | 91 / 100 |
| Prompts inocuos rechazados (100) | 2 / 100 | 4 / 100 |

Sonda de codificación agéntica (KL de siguiente token frente al original Q8_0, sin sidecar):

| Parte | KL vs original | Flips top-1 |
|---|---|---|
| Sesiones de agente | 0,0091 | 13,0 % |
| MMLU | 0,102 | 30,8 % |
| Matemáticas | 0,178 | 35,0 % |
| Texto | 0,033 | 17,9 % |
| Mezcla | 0,042 | 18,2 % |

Comparativa de ficheros frente a Q8_0 (32,7K posiciones, GPU distinta):

| Fichero | KL vs Q8_0 | Flips dañinos | Flips con confianza |
|---|---|---|---|
| Q8_0 en otra tarjeta (suelo) | 0,087 | 1,62 % | 0,53 % |
| 24 GB | 0,129 | 2,35 % | 0,84 % |
| 29 GB | 0,0996 | 1,81 % | 0,60 % |

Gauntlet agéntico (9 tareas con tests ocultos, 10 turnos, una ejecución muestreada, temperatura 0,6):

| Ejecución | Resueltas | Puntuación | Turnos medios | Tokens | Decode |
|---|---|---|---|---|---|
| Con `--abl-proj` (24 GB) | 8 / 9 | 8,00 | 5,1 | 144K | 201 tok/s |
| Stock (24 GB, sin sidecar) | 4 / 9 | 6,89 | 8,5 | 194K | 214 tok/s |
| Q8_0 | 6/9 y 4/9 | 6,97 y 6,35 | no disponible | 164K y 150K | no disponible |
| 29 GB + Sparkle-2.1 | 6 / 9 | 7,19 | no disponible | 71K | no disponible |

Velocidad en una RTX 4090 (respuesta de 1.024 tokens tras prompt de 8K/32K):

| Modo | Prompt | Prefill | Decode |
|---|---|---|---|
| MTP drafts (sin Loop) | 8K | 5.062 tok/s | 217 tok/s |
| MTP drafts (sin Loop) | 32K | 7.415 tok/s | 231 tok/s |
| Loop add-on (2 pasadas) + DFlash2 | 8K | 3.856 tok/s | 184 tok/s |
| Loop add-on (2 pasadas) + DFlash2 | 32K | 4.995 tok/s | 191 tok/s |
| 29 GB + Sparkle-2.1 | 8K | 3.753 tok/s | 208 tok/s |
| 29 GB + Sparkle-2.1 | 32K | 4.765 tok/s | 232 tok/s |

## Requisitos de hardware

- VRAM para inferencia: 24 GB para el fichero XQ-24GB (núcleo denso y expertos enrutados), más la tabla PLE transmitida desde disco o RAM de host.
- VRAM para el fichero XQ-29GB: 29 GB de núcleo, más una tabla PLE de aproximadamente 20 GiB en RAM de host.
- GPU recomendada: una RTX 4090 (24 GB) es la plataforma de referencia de todas las pruebas; el fichero de 29 GB requiere una GPU con al menos 29 GB de VRAM o reparto entre GPU y host.
- Cabe en GPU de consumo: sí, el fichero de 24 GB cabe en una RTX 4090; el de 29 GB no cabe en una GPU de 24 GB sin offload.
- Motor de despliegue: Xolotl (motor propio del autor, con flags `--abl-proj`, `--loop-adapter`, `--draft dflash2`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Sidecar de abliteración: formato `.abl2`, aplicado en tiempo de ejecución, sin VRAM adicional significativa.
- LoRA Sparkle-2.1: aproximadamente 87 MB de VRAM.
- Almacenamiento: el fichero de 24 GB ocupa 36,3 GB en disco; el de 29 GB ocupa 51,2 GB; el repositorio completo suma 87,9 GB.
- Latencia y throughput: 184-232 tokens/s de decodificación y 3.753-7.415 tokens/s de prefill en una RTX 4090 con el GGUF en NVMe; el add-on Loop cuesta aproximadamente un 15 % de decode.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-XQ-Uncensored (este) | 56,4 B totales, ~3 B activos | no disponible (probado a 32K) | Apache-2.0 | GGUF en HF, motor Xolotl | Cuantización mixta con sidecar de abliteración opcional |
| Qwen4-35B-A3B (base) | 56,4 B totales, ~3 B activos | no disponible | Apache-2.0 | Pesos originales en HF | Modelo de referencia; Q8_0 usado como patrón de comparación |
| Kvark-Sparkle-2.1-35B-A3B (Egzakta AI Lab) | no disponible | no disponible | Apache-2.0 | HF | Fine-tune del que se extrae el LoRA Sparkle-2.1; acorta el razonamiento |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoría en la información proporcionada, por lo que la comparación de rendimiento se limita a las variantes del propio Qwen4.

## Limitaciones y advertencias

- El sidecar de abliteración elimina los rechazos (0/100 prompts dañinos rechazados frente a 91/100 del stock), lo que supone un riesgo de seguridad relevante en producción y requiere filtros externos.
- La abliteración degrada ligeramente la fidelidad al original: KL de 0,102 frente a 0,081 del stock, y perplejidad de 6,337 frente a 6,273.
- La cuantización introduce divergencia frente a Q8_0: KL de 0,129 (24 GB) y 0,0996 (29 GB), con un 2,35 % y 1,81 % de flips dañinos respectivamente.
- El enrutamiento top-8 es muy plano, lo que hace que la propia variabilidad entre GPUs produzca una divergencia KL de 0,087; las comparaciones entre hardware distinto no son estrictamente equivalentes.
- Las pruebas Gauntlet son de una sola ejecución muestreada por tarea, por lo que una diferencia de una tarea está dentro del ruido.
- Idiomas limitados a inglés, chino y código; no se documenta soporte de castellano.
- El motor Xolotl es específico del autor; no se confirma compatibilidad con ecosistemas estándar como llama.cpp o vLLM, lo que limita la portabilidad.
- El fichero de 29 GB requiere una tabla PLE de ~20 GiB en RAM de host, además de los 29 GB de VRAM.
- No se dispone de información sobre sesgos del modelo base, riesgo de alucinación medido ni datos de entrenamiento.
- El modelo base Qwen4-35B-A3B no aparece verificado en la información proporcionada; los datos de arquitectura del base (contexto, tokens de entrenamiento, RLHF) no están disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IndrasMirror/Qwen4-35B-A3B-XQ-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fine-tune Kvark-Sparkle-2.1: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B
- Documentación del motor Xolotl (referenciada como `docs/QWEN4.md`): no disponible como URL directa en la información proporcionada.
