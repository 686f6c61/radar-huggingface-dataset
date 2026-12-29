# dongnhdev/Qwen4-35B-A3B-DFlash2-vi-code-GGUF

## Resumen

Qwen4-35B-A3B-DFlash2-vi-code-GGUF es un fine-tune del drafter DFlash2 de cinco capas para el modelo objetivo Qwen4-35B-A3B, publicado por el usuario dongnhdev (autor del motor ds4-metal) y orientado a decodificación especulativa en vietnamita, código y llamadas a herramientas. No es un modelo de lenguaje autónomo: propone bloques de siete tokens que el modelo objetivo verifica, y depende de las embeddings, la cabeza de salida y los estados ocultos de Qwen4-35B-A3B.

El principal valor práctico es el aumento de velocidad de generación sin degradar la precisión del objetivo: con el binario Q8_0 `vi-code-tools` en ds4 sobre Metal se midió un paso de 88 a 102 tokens/s en turnos de agente con tool calls, y el sistema completo con DFlash2 frente a la capa MTP integrada pasó de 72 a 117 tokens/s en cargas mixtas. Se publica bajo Apache-2.0 en formatos GGUF y safetensors BF16, con 292 descargas y un repositorio de 2,7 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Drafter DFlash2 de cinco capas para decodificación especulativa (depende de Qwen4-35B-A3B) |
| Parámetros totales | No disponible (el recuento de parámetros del repo está sin verificar; el nombre del base indica 35B totales en el modelo objetivo, no en el drafter) |
| Parámetros activos | No disponible (la etiqueta A3B del base sugiere 3B activos en el objetivo, no en el drafter) |
| Longitud de contexto | No disponible (evaluado con 12.000 tokens de contexto en turnos de agente) |
| Tipos de cuantización | Q8_0 (GGUF) y BF16 (safetensors) |
| Idiomas soportados | Vietnamita (vi), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF y safetensors |

## Arquitectura y entrenamiento

El modelo es un drafter especulativo de cinco capas que propone siete tokens por ciclo de verificación y utiliza la embeddings, la cabeza de salida y los estados ocultos de Qwen4-35B-A3B. Incorpora un vocabulario de borrador opcional de 72.258 IDs (`draft-vocab.txt`) para abaratar el coste de la propuesta. La versión `vi-code-tools` añade además conocimiento de la sintaxis de tool calls de Qwen.

El entrenamiento partió de un conjunto de unas 1,4 millones de tokens generados por el propio objetivo (Qwen4-35B-A3B en UD-Q4_K_M) sobre prompts generados: aproximadamente 1.400 en vietnamita, 540 de programación y 410 de otros temas, con un tercio de los prompts de programación citando fragmentos de código abierto. La pérdida combina los tokens del objetivo y su distribución suave a temperatura 0,6 sobre bloques de ocho. El proceso consistió en un fine-tune centrado en respuestas vietnamitas, promediado un 20% hacia los pesos publicados, seguido de 1.200 pasos con la mitad de los bloques procedentes de programación. La versión `vi-code-tools` añadió 1.000 pasos sobre 485 respuestas del objetivo con thinking activado (466.000 tokens de razonamiento a temperatura 1,0, incluidas 170 interacciones de agente con tool calls), promediando los pesos previos y posteriores.

## Capacidades

- Borrador especulativo de siete tokens por ciclo para Qwen4-35B-A3B.
- Gestión de la sintaxis de tool calls de Qwen en la versión `vi-code-tools`.
- Soporte de turnos de agente con llamadas a herramientas (evaluado en dos harness no vistos).
- Optimización específica para vietnamita y para código de programación.
- Vocabulario de borrador reducido opcional para abaratar las propuestas.
- Integración con el motor ds4 sobre Metal.
- No es un modelo autónomo: no genera texto final por sí mismo.

## Casos de uso

- Despliegue de Qwen4-35B-A3B con ds4 sobre Apple Silicon: cargar `vi-code-tools` junto al modelo objetivo UD-Q4_K_M para elevar el throughput en servidor local. Se midió de 72 a 117 tokens/s en un M5 Pro (GPU de 20 núcleos, 64 GB).
- Asistentes de programación sobre Metal: con respuestas de código en vietnamita y ejercicios de programación, el sistema completo pasó de 79 tokens/s (MTP integrado) a 199 tokens/s.
- Agentes con tool calls: la versión `vi-code-tools` mejoró aproximadamente un 45% los tokens aceptados por verificación en turnos de agente con herramientas, con 117 tokens/s a 12.000 tokens de contexto y temperatura 0,6.
- Atención al cliente en vietnamita: la mejora medida en vietnamita es de un 10% en tokens aceptados por ciclo, útil para servicios que ya ejecutan Qwen4-35B-A3B en Metal.
- Evaluación y benchmarking de sistemática especulativa: sirve para comparar DFlash2 frente a MTP integrado y frente al drafter publicado en canal de código (cambio de +1 a +1,5%).
- Despliegues con presupuesto de memoria ajustado: el vocabulario de borrador reducido (72.258 tokens) abarata el coste de confirmación de propuestas en entornos locales.
- No recomendado en vLLM ni SGLang: el autor no ha probado los safetensors en esos motores.

## Benchmarks y rendimiento

Tokens aceptados por ciclo de verificación en prompts reservados, evaluados offline frente al drafter publicado:

| Texto | Cambio |
|---|---:|
| Vietnamita | ≈ +10% |
| Programación | ≈ +1 a +1,5% |
| Otros temas | dentro del 1% |

Comparativa `vi-code-tools` frente a `vi-code`:

| Texto | Cambio |
|---|---:|
| Turnos de agente con tool calls (dos harness no vistos) | ≈ +45% |
| Vietnamita y programación | dentro del 0,2% |

Rendimiento en servidor ds4 con el sistema completo, M5 Pro (20 núcleos de GPU, 64 GB), una petición, mediana sobre unas 470 respuestas:

| Categoría | ds4 + MTP integrado | ds4 + DFlash2 |
|---|---:|---:|
| Global | 72 tokens/s | 117 tokens/s |
| Ejercicios de programación | 79 tokens/s | 199 tokens/s |
| Preguntas en vietnamita | 79 tokens/s | 123 tokens/s |
| Agentes con tool calls (12.000 tokens, T=0,6) | No disponible | ≈ 117 tokens/s |

Precisión sobre la misma evaluación: código 64/67 en ambos casos, razonamiento 42/44 en ambos, conocimiento en vietnamita 30/30 en ambos, seguimiento de instrucciones 163 frente a 166 sobre 200.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El drafter GGUF Q8_0 es pequeño y su coste de memoria es adicional al del modelo objetivo; el autor remite a su documentación de decodificación especulativa para los detalles del coste de memoria.
- VRAM estimada: no disponible. El recuento de parámetros del drafter no está verificado y el repositorio tiene 2,7 GB.
- GPU recomendadas: Apple Silicon con Metal. Se ha probado en un M5 Pro con GPU de 20 núcleos y 64 GB de memoria unificada.
- Despliegue: ds4-metal (`./ds4-server --metal --mtp --mtp-model ...`), commit `85753474` o posterior. Es posible que build anteriores dupliquen el token tras un bloque de borrador con `logit_bias`. El motor añadió de un 2 a un 7% adicional en texto muestreado desde el commit `5506b991`.
- vLLM y SGLang no han sido probados con los safetensors publicados.
- Latencia y throughput estimados: 72 a 117 tokens/s en carga mixta; hasta 199 tokens/s en ejercicios de programación; 117 tokens/s en agentes con tool calls a 12.000 tokens de contexto.

## Comparativa con modelos similares

| Modelo | Función | Idiomas | Licencia | Disposición | Rendimiento medido |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DFlash2-vi-code-tools-GGUF | Drafter de 5 capas | vi, en | Apache-2.0 | GGUF Q8_0 y safetensors BF16 | +10% en vietnamita, +45% en tool calls frente a la variante previa |
| Qwen4-35B-A3B-DFlash2-vi-code-GGUF | Drafter de 5 capas | vi, en | Apache-2.0 | GGUF Q8_0 y safetensors BF16 | Base de la versión `vi-code-tools` |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter original de 5 capas | No disponible | Apache-2.0 | safetensors BF16 | Referencia frente a la que se reporta la mejora |
| Capa MTP integrada de ds4 | MTP interno del motor | No disponible | No disponible | Incluida en ds4 | 72 tokens/s frente a 117 tokens/s |

## Limitaciones y advertencias

- No es un modelo de lenguaje: necesita las embeddings, la cabeza de salida y los estados ocultos del objetivo. No sirve de forma aislada.
- Las mediciones se hicieron únicamente con el build UD-Q4_K_M del objetivo y en Metal.
- La ganancia es menor en prosa con contexto largo (unas 1,2 a 1,3 veces en vez de 1,5).
- La salida greedy puede diferir en redacción de la decodificación token a token cuando dos tokens casi empatan, porque el redondeo del objetivo depende del número de filas calculadas a la vez.
- Thinking y respuestas simples no se han medido como más rápidos.
- Cobertura lingüística limitada a vietnamita e inglés.
- Los safetensors no han sido validados en vLLM ni en SGLang.
- Requiere ds4 en el commit `85753474` o posterior por el errore de duplicación de token con `logit_bias` presente en builds anteriores.
- Licencia Apache-2.0, sin restricciones comerciales conocidas. Las obligaciones del objetivo Qwen4-35B-A3B dependen de su propia licencia, que no se detalla en la información disponible.
- El recuento de parámetros del repositorio no está verificado; no conviene inferir de él ni el tamaño real de los pesos ni la VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dongnhdev/Qwen4-35B-A3B-DFlash2-vi-code-GGUF
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor ds4-metal: https://github.com/dongnh311/ds4-metal-qwen
- La búsqueda web solo devolvió un resultado no relacionado (ayuda de verificación de YouTube), por lo que no hay más enlaces relevantes.
