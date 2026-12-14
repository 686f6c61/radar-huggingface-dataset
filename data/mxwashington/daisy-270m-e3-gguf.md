# mxwashington/daisy-270m-e3-gguf

## Resumen

Daisy 270M E3 es un ajuste fino del modelo base google/gemma-3-270m-it, distribuido en formato GGUF por el usuario mxwashington. Se trata de un artefacto de investigación orientado a roleplay conversacional, no de un modelo listo para producción, y forma parte de un estudio de tres niveles (270M, E2B y E4B) que compara checkpoints ajustados frente a sus versiones stock. El autor lo publica para hacer inspeccionables las mejoras y regresiones del ajuste, con advertencias explícitas sobre fallos en el seguimiento de estado, la instrucción y la agencia del jugador.

El modelo conserva la arquitectura del Gemma 3 270M instruct original, con 268.098.176 parámetros, y se ofrece en dos cuantizaciones GGUF verificadas: Q8_0 (291.545.216 bytes) y Q4_K_M (253.114.720 bytes, con embeddings de tokens en Q8_0). Según la model card, este es el único de los tres niveles donde el ajuste mejoró la puntuación de calidad emparejada: en el estudio BF16 upstream, la calidad media de escritura Sol subió de 31,10 a 41,18, con +9,58 puntos emparejados en 19 pares.

La relevancia del artefacto es metodológica: documenta con detalle las métricas de evaluación, la verificación de cuantización (perplejidad y comprobaciones de EOT nativo) y los compromisos del ajuste (aumento de flags de agencia y continuidad). No obstante, el propio autor recomienda Q8_0 como el artefacto de referencia para 270M y advierte de que el modelo puede entrar en bucles o equivocarse con objetos, estado y elecciones del jugador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/gemma-3-270m-it; detalles internos no disponibles) |
| Parametros totales | 268.098.176 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (según los comandos de ejemplo de la model card con `-c 8192`; no se confirma como máximo oficial del modelo) |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (imatrix, con embeddings de tokens en Q8_0) |
| Idiomas soportados | No disponible |
| Licencia | Gemma (licencia de Google asociada a Gemma) |
| Formato de pesos | GGUF (solo texto; no se seleccionó formato de respaldo adicional) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-270m-it, un transformer decoder-only de 270M de parámetros. La model card no detalla la composición del dataset de ajuste ni el número de tokens utilizados; solo indica que las matrices de importancia (imatrix) se ajustaron sobre texto de entrenamiento únicamente y que no se usó el paquete de desarrollo bloqueado. No se menciona el uso de RLHF, DPO u otras técnicas de alineación en el ajuste.

La conversión a GGUF se realizó desde el checkpoint aprobado con SHA-256 `e13b680688264aa90e182f62274691abbc16ca00e24277cb955bac18d822a793`, usando `ggml-org/llama.cpp` en el commit `88405c1afe4557e6e90e078650d94d61a3a568aa` (runtime oficial b13171 y conversor correspondiente). Cada GGUF incluido se probó en una GPU L4 con contexto de 8.192 y un límite de 1.024 tokens generados; las ocho respuestas verificadas por GGUF terminaron con el EOT nativo ID 106 sin fugas detectadas de pensamiento, protocolo o `unused49`. La perplejidad se midió sobre una porción de validación privada de cuatro fragmentos de 256 tokens, relativa al BF16 GGUF de cada nivel.

## Capacidades

- Generación de texto conversacional en inglés, orientada a roleplay con personajes.
- Escritura de diálogo con longitudes medias mayores que el modelo stock (mediana de 36 palabras en Adaptive frente a 12,5 en Stock, según el estudio BF16).
- Reducción de aperturas genéricas tipo "Okay" en el primer turno: de 18/20 en Stock a 0/24 en Daisy, incluyendo el corte seguro.
- Finalización de turnos con EOT nativo en las pruebas de humo (8/8 por GGUF).
- Compatibilidad con endpoints y con el ecosistema llama.cpp/Ollama.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación sobre ajuste fino de modelos pequeños para roleplay: el artefacto permite comparar el checkpoint ajustado con el stock en las mismas condiciones de muestreo, gracias a la tabla de evaluación de seis brazos incluida en la model card.
- Prototipado de personajes conversacionales en local: con Q8_0 y llama.cpp en una GPU consumer, se puede levantar un servidor de chat para probar diálogos de dos turnos con contexto de 8.192 tokens.
- Evaluación de cuantizaciones: los dos GGUF publicados (Q8_0 y Q4_K_M) permiten medir el impacto de la cuantización en perplejidad (+0,85% y +3,80% respectivamente) sobre una porción de validación concreta.
- Docencia y demostraciones de LLM: el tamaño de 270M y el formato GGUF facilitan ejecutar el modelo en portátiles o entornos con recursos limitados para ilustrar conceptos de cuantización y ajuste.
- Pruebas de regresión de pipelines de inferencia: los comandos de ejemplo con `llama-server` y `llama-cli` sirven como smoke tests reproducibles de versiones de llama.cpp y Ollama (verificado en Ollama 0.40.22).
- Estudio de fallos en modelos pequeños: la model card documenta bucles de 4 gramos, flags de agencia y continuidad, lo que permite usar el modelo como caso de estudio de los límites de los modelos de 270M en tareas de rol.
- No se recomienda su uso en producción, atención al cliente real ni aplicaciones donde la precisión de estado o la agencia del usuario sean críticas.

## Benchmarks y rendimiento

Los datos disponibles provienen del estudio upstream en BF16 (no de los GGUF) y de la verificación de cuantización. Se presentan a continuación.

| Metrica | 270M Stock | 270M Daisy E3 |
|---|---|---|
| Hard complete Adaptive / Fixed | 20/24 / 22/24 | 23/24 / 24/24 |
| Cutoffs Adaptive / Fixed | 0 / 0 | 1 / 0 |
| Empty Adaptive / Fixed | 3 / 2 | 0 / 0 |
| Bucles de 4 gramos Adaptive / Fixed | 5 / 6 | 3 / 3 |
| Agencia mecánica Adaptive / Fixed | 1 / 1 | 9 / 13 |
| Soft 40–100w Adaptive / Fixed | 14/100 / 9/110 | 43/115 / 56/120 |
| Mediana de palabras Adaptive / Fixed | 12,5 / 10,5 | 36 / 39,0 |
| Sol válidos / elegibles | 20/20 | 22/23 |
| Sol mean (válidos) | 31,10 | 41,18 |
| Delta de calidad emparejada | referencia | +9,58 (19 pares) |
| Sol agencia | 1/20 (5,0%) | 9/22 (40,9%) |
| Sol continuidad | 12/20 (60,0%) | 19/22 (86,4%) |

Verificación de cuantización (perplejidad relativa al BF16 GGUF del mismo nivel, cuatro fragmentos de 256 tokens):

| GGUF | Bytes exactos | PPL BF16 | PPL quant | Delta PPL / relativo | Smoke verificado |
|---|---:|---:|---:|---:|---|
| daisy-270m-e3-Q4_K_M.gguf | 253.114.720 | 103,9066 | 107,8588 | +3,9522 / +3,80% | 8/8 EOT nativo |
| daisy-270m-e3-Q8_0.gguf | 291.545.216 | 103,9066 | 104,7937 | +0,8871 / +0,85% | 8/8 EOT nativo |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q8_0 ocupa 291.545.216 bytes (unos 0,29 GB) y el Q4_K_M 253.114.720 bytes (unos 0,25 GB); el consumo real de memoria no está caracterizado en la model card.
- GPU recomendadas: la verificación se realizó en una NVIDIA L4; no se especifican otras GPU recomendadas.
- Cabe en GPU consumer: por tamaño de pesos, sí es viable en cualquier GPU consumer moderna, aunque el autor no confirma velocidad ni uso de memoria en dispositivos móviles.
- Opciones de despliegue: llama.cpp (runtime b13171 o posterior compatible), `llama-server`, `llama-cli` y Ollama (verificado en 0.40.22).
- Parámetros de muestreo de paridad con la evaluación: temperature 0,7, top-p 0,9, min-p 0,05, top-k desactivado. También se probó temperature 1,0, top-p 0,95, top-k 64, min-p 0,0.
- Latencia y throughput: no caracterizados en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Daisy 270M E3 (este) | 268.098.176 | 8.192 (en ejemplos) | Sol mean 41,18 en estudio BF16; PPL Q8_0 104,79 | Gemma | GGUF en Hugging Face |
| google/gemma-3-270m-it (stock) | 268.098.176 | No disponible | Sol mean 31,10 en el mismo estudio | Gemma | Hugging Face |
| Daisy-E2B | 10.246.621.918 (stock) / 10.208.852.910 (ajustado) | No disponible | Sol mean 53,29 (ajustado) frente a 57,74 (stock) | Gemma | No disponible en esta búsqueda |
| Daisy-E4B | 15.992.595.884 (stock) / 15.882.477.500 (ajustado) | No disponible | Sol mean 58,21 (ajustado) frente a 67,22 (stock) | Gemma | No disponible en esta búsqueda |

La comparativa se limita a los brazos del mismo estudio; no se dispone de datos de modelos externos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: el autor lo declara explícitamente no listo para producción y advierte de fallos en el estado del roleplay, el seguimiento de instrucciones y la agencia del jugador.
- Bucles y errores de estado: el modelo puede entrar en bucles o equivocarse con objetos, estado y elecciones del jugador.
- Aumento de flags: la agencia pasó del 5,0% al 40,9% y la continuidad del 60,0% al 86,4%, lo que indica más problemas detectados en esos aspectos frente al stock.
- Riesgo de alucinación: no cuantificado en la información disponible, pero plausible en un modelo de 270M.
- Idiomas: no se documentan; el estudio y los ejemplos están en inglés.
- Contexto: los 8.192 tokens aparecen en los comandos de ejemplo, no como límite oficial confirmado; el autor no garantiza comportamiento fiable en horizontes largos.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia de Google para Gemma; no se detallan restricciones adicionales en la información disponible.
- Solo texto: los GGUF exportados son text-only; no hay soporte de visión ni audio.
- Sin datos de latencia, throughput ni uso de memoria en producción; las pruebas de humo son sanity checks, no garantías sobre prompts arbitrarios.

## Enlaces

- Hugging Face: https://huggingface.co/mxwashington/daisy-270m-e3-gguf
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp (commit de conversión `88405c1afe4557e6e90e078650d94d61a3a568aa`)
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
