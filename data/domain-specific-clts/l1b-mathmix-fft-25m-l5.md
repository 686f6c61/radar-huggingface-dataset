# domain-specific-clts/l1b-mathmix-fft-25m-l5

## Resumen

`l1b-mathmix-fft-25m-l5` es un cross-layer transcoder (CLT) entrenado sobre `meta-llama/Llama-3.2-1B` mediante ajuste fino completo del CLT base `mntss/clt-llama-3.2-1b-524k` en el dominio **mathmix** (run `XS25L5`). No es un modelo generativo en sentido estricto, sino un artefacto de interpretabilidad mecanicista: sustituye los componentes internos del LLM por un diccionario disperso de 16 capas x 32.768 características con decodificadores entre capas, de modo que se pueda trazar cómo fluye la información del modelo original.

La relevancia actual es doble. Por un lado, permite construir grafos de atribución sobre Llama-3.2-1B especializados en razonamiento matemático, una tarea donde la interpretabilidad de circuitos internos resulta especialmente interesante. Por otro, demuestra que un CLT base de propósito general puede especializarse con un presupuesto de entrenamiento modesto (24,98 M tokens, una época) y mejorar de forma clara la fidelidad de la sustitución: el explained variance medio sube de 0,6198 a 0,7557 y el KL baja de 2,4660 a 1,0211 frente al baseline.

El modelo se distribuye en formato `circuit-tracer`, pesos en bfloat16, y ocupa 20,4 GB en el repositorio de Hugging Face. No tiene pipeline declarado ni licencia especificada en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-layer transcoder (CLT) sobre Llama-3.2-1B: 16 capas x 32.768 caracteristicas, activacion JumpReLU, decodificadores entre capas; lee `hook_resid_mid` y escribe `hook_mlp_out` |
| Parametros totales | no disponible (el identificador sugiere 25 M de parametros entrenables, no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como contexto de inferencia; el entrenamiento usa ventanas de 64 tokens |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | formato `circuit-tracer`, bfloat16 (repositorio de 20,4 GB) |

## Arquitectura y entrenamiento

El CLT replica la arquitectura del base `mntss/clt-llama-3.2-1b-524k`: 16 capas, 32.768 características por capa, activación JumpReLU y decodificadores entre capas, leyendo la activación residual intermedia (`hook_resid_mid`) y escribiendo en la salida del MLP (`hook_mlp_out`). El ajuste fino es completo: todos los parámetros son entrenables (`W_enc`, `b_enc`, `log_threshold`, `W_dec`, `b_dec`) en fp32, con learning rate 2e-05, coeficiente de dispersión L0 de 5, ventanas de 64 tokens y el trainer CLT-Forge.

El dataset es una mezcla por cuota de tokens de documentos completos muestreados aleatoriamente: `orca-math-word-problems-200k` 46 %, `OpenMathInstruct-2` 36 %, `fineweb-edu` 15 % y `gsm8k` 3 % (gsm8k quedó 11,1 M tokens por debajo de su cuota del 25 %). El entrenamiento consumió 24.985.600 tokens en una época. La innovación destacable no está en la arquitectura sino en el procedimiento: especializar un CLT ya preentrenado con un presupuesto de cómputo reducido y medir la ganancia en fidelidad de sustitución y en calidad de grafos de atribución.

## Capacidades

- Sustitución de componentes internos de Llama-3.2-1B para análisis de circuitos: al cargarse con `ReplacementModel`, permite reemplazar la computación del LLM por el diccionario disperso del CLT.
- Construcción de grafos de atribución sobre prompts: la model card reporta métricas de graph replacement y graph completion calculadas sobre grafos de atribución de 200 prompts.
- Extracción de características dispersas por capa (32.768 por capa, 16 capas) con activación JumpReLU y umbral aprendido (`log_threshold`).
- Evaluación de fidelidad de la sustitución: explained variance, KL y top-1 entre la distribución del modelo original y la del modelo con el CLT insertado.
- Especialización en el dominio matemático (mathmix): el entrenamiento se concentra en problemas de matemáticas, con una pequeña fracción de texto educativo general.
- No es un modelo de generación de texto, ni soporta tool calling, agentes, visión, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Interpretabilidad de razonamiento matemático en Llama-3.2-1B: cargar el CLT con `ReplacementModel.from_pretrained("meta-llama/Llama-3.2-1B", "domain-specific-clts/l1b-mathmix-fft-25m-l5")` y generar grafos de atribución sobre problemas de GSM8K u orca-math para localizar qué características contribuyen a cada paso de la solución.
- Auditoría de mecanismos de cálculo: comparar los grafos de atribución del CLT especializado en mathmix frente al CLT base para identificar características que se activan de forma diferencial en aritmética y álgebra.
- Investigación en diccionarios dispersos: usar las 16 x 32.768 características como banco de features para estudiar dispersión (L0 ≈ 273 sumado entre capas) y selectividad de características en un dominio concreto.
- Validación de metodología de especialización de CLT: el par baseline/XS25L5 sirve como caso controlado para medir cuánto mejora la fidelidad de sustitución (EV +0,136, KL -1,445) al ajustar un CLT con ~25 M de tokens de un dominio.
- Detección de características asociadas a errores: analizar qué features del CLT se activan en prompts de mathmix donde Llama-3.2-1B falla, para estudiar patrones de error en aritmética multi-paso.
- Docencia y divulgación de interpretabilidad mecanicista: el tamaño del modelo subyacente (1B) y la disponibilidad del CLT permiten reproducir experimentos de circuit tracing en hardware modesto.

## Benchmarks y rendimiento

Evaluación sobre `mathmix/val` (2.048 documentos reservados). El baseline es el CLT base `mntss/clt-llama-3.2-1b-524k`. L0 se suma entre capas; EV es explained variance; KL y top-1 comparan la distribución del siguiente token con el CLT insertado; las puntuaciones de grafo provienen de grafos de atribución de 200 prompts.

| CLT | L0 sum | EV mean ↑ | KL ↓ | top-1 ↑ | output repl. score ↑ | graph repl. score ↑ | paired diff vs baseline | graph compl. ↑ |
|---|---|---|---|---|---|---|---|---|
| baseline | 270 | 0,6198 | 2,4660 | 0,3926 | 0,8094 | 0,6920 | - | 0,9073 |
| XS25L5 | 273 | 0,7557 | 1,0211 | 0,6015 | 0,9235 | 0,7486 | +0,0566 ± 0,0038 (181 / 200 ahead) | 0,9273 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el artefacto no es un modelo generativo sino un CLT de interpretabilidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 20,4 GB en bfloat16; cargar el CLT junto con Llama-3.2-1B para análisis de circuitos requiere previsiblemente del orden de 20-25 GB de VRAM, aunque la cifra exacta no está confirmada en la model card.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del artefacto, GPUs con 24 GB o más (RTX 4090, A6000, L4) o GPUs de centro de datos (A100, H100) son las candidatas razonables, pero el autor no lo especifica.
- Cabe en consumer GPU: no confirmado; el tamaño del repositorio (20,4 GB) sugiere que una GPU de 24 GB podría ser el mínimo práctico, sin datos del autor.
- Opciones de despliegue: la librería `circuit-tracer` mediante `ReplacementModel.from_pretrained(...)`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en mathmix/val | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `domain-specific-clts/l1b-mathmix-fft-25m-l5` | CLT sobre Llama-3.2-1B | no disponible (repo 20,4 GB) | ventanas de 64 tokens en entrenamiento | EV 0,7557; KL 1,0211; top-1 0,6015 | no disponible | Hugging Face, 0 descargas |
| `mntss/clt-llama-3.2-1b-524k` | CLT base sobre Llama-3.2-1B | no disponible | no disponible | EV 0,6198; KL 2,4660; top-1 0,3926 | no disponible | Hugging Face |
| `meta-llama/Llama-3.2-1B` | LLM generativo base | 1,24 B (aprox., no confirmado en la ficha) | no disponible en la informacion | no aplica (no es CLT) | Llama 3.2 Community License | Hugging Face |

La comparativa se limita al CLT base y al LLM subyacente porque no se han identificado otros CLT especializados en mathmix en la información disponible.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para producir texto, código ni respuestas; su función es sustituir componentes internos de Llama-3.2-1B para análisis.
- La licencia no está declarada en la ficha de Hugging Face; antes de cualquier uso, especialmente comercial o en publicaciones, conviene verificar la licencia del CLT base (`mntss/clt-llama-3.2-1b-524k`) y la de Llama-3.2-1B, que condicionan el uso derivado.
- El entrenamiento se hizo con una sola época y 24,98 M tokens; la mezcla tiene un sesgo claro hacia matemáticas (82 % entre orca-math y OpenMathInstruct-2) y solo un 15 % de fineweb-edu, por lo que la especialización fuera de ese dominio no está garantizada.
- La cuota de gsm8k quedó 11,1 M tokens por debajo de su objetivo del 25 %, lo que puede infrarrepresentar ese estilo de problema en las características aprendidas.
- El L0 sumado es 273 frente a 270 del baseline: la mejora de fidelidad no viene acompañada de una reducción de dispersión, sino de un ligero aumento.
- Las métricas de grafo se calculan sobre 200 prompts; el intervalo de confianza de la diferencia pareada es ±0,0038, pero la cobertura de dominios es limitada.
- Riesgo de alucinación: no aplica en el sentido habitual, pero sí existe riesgo de interpretaciones erróneas si se leen las características del CLT como explicaciones causales sin validación adicional.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso ni de reproducibilidad independiente.
- El identificador sugiere 25 M de parámetros entrenables, pero la model card no lo confirma; no debe asumirse ese tamaño sin verificación.

## Enlaces

- Hugging Face: https://huggingface.co/domain-specific-clts/l1b-mathmix-fft-25m-l5
- CLT base: https://huggingface.co/mntss/clt-llama-3.2-1b-524k
- Modelo subyacente: https://huggingface.co/meta-llama/Llama-3.2-1B
- Librería `circuit-tracer`: no se proporciona URL en la información disponible.
- Paper, blog o demo: no disponibles en la información proporcionada.
