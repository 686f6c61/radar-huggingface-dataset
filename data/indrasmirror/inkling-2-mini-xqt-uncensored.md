# IndrasMirror/Inkling-2-Mini-XQT-Uncensored

## Resumen
Inkling-2-Mini-XQT-Uncensored es una cuantización de tipo GGUF del modelo base `thinkingmachines/Inkling-2-Mini`, publicada por el usuario IndrasMirror. Se trata de una edición "Xolotl" (XQT) que emplea tipos de tensor con codificación trellis (TQP5, TQP6 y TQP7) en los expertos enrutados y cuantización de 8 bits (Q8_0) en el backbone denso, con el objetivo de reducir el peso a 10,94 GB y permitir que el modelo completo quepa en tarjetas gráficas de 12 GB de VRAM.

El modelo conserva la arquitectura `inkling2_loop` del original, un transformer con bucles y mezcla de expertos (MoE) de aproximadamente 26.070 millones de parámetros. Sobre el modelo base se aplica la edición de rechazo "Unbound v3" de nokeep, que elimina mecanismos de negativa (abliterated/uncensored). El interés actual de esta ficha radica en que combina un modelo de razonamiento y visión de gran tamaño con una cuantización agresiva pero con reparación selectiva de las capas más dañadas, ofreciendo un rendimiento medido concreto frente a la versión XQT anterior, más grande y de menor calidad.

La licencia es Apache 2.0, aunque con una advertencia de portabilidad: los tipos de tensor trellis requieren específicamente el runtime Xolotl, por lo que motores GGUF convencionales como llama.cpp, Ollama o LM Studio rechazan cargar el fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop` (looped transformer con expertos MoE) |
| Parametros totales | 26.070.390.272 (~26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens con 12 GB de VRAM; hasta 524.288 tokens mediante `--kv-vram` y `--context` en Xolotl |
| Tipos de cuantizacion | Expertos enrutados: NVFP4 (bit a bit del original), trellis TQP5/TQP6/TQP7 (2,6/3,1/3,6 bits por peso) y tipos de 2 bits; backbone denso: Q8_0; caché KV `k8v4` |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (fichero de 10,94 GB), librería `xolotl` |
| Pipeline | image-text-to-text (soporta visión mediante proyector mmproj F16) |
| Tamaño del repositorio | 24,8 GB |
| Descargas / likes | 2.006 / 0 |

## Arquitectura y entrenamiento
El modelo base Inkling-2-Mini (desarrollado por Thinking Machines) emplea la arquitectura `inkling2_loop`, que según el material adjunto corresponde a un transformer con bucles y mezcla de expertos. La cuantización específica de esta tarjeta mantiene los expertos NVFP4 originales sin pérdida donde más importa, y sustituye el resto de expertos enrutados por los formatos trellis TQP5/6/7 y tipos de 2 bits. El backbone denso se mantiene en Q8_0, junto con la edición de atención de Unbound v3.

En cuanto al entrenamiento, la model card referenciada no detalla el número de tokens, la composición del dataset ni si hubo RLHF o DPO; esos datos no están disponibles en la información proporcionada. La innovación técnica principal de esta edición es el uso de cuantización trellis-coded (TQP5/6/7) y una "pasada de reparación" que gastó los últimos 0,5 GB del presupuesto de 11 GB en las capas de expertos donde se midió el mayor daño de cuantización. Se incluye además, de forma opcional, un método "think-less" (WSP) con cuatro vectores de dirección sobre las capas con bucle 10-16.

## Capacidades
- Generación de texto y conversación multiturno.
- Razonamiento avanzado, evidenciado en pruebas de MATH-24 con "thinking on".
- Generación de código y funciones, con HumanEval medido en 21/21 problemas muestreados.
- Soporte de tool calling / function calling (prueba de elección de herramienta 10/10).
- Agentes y razonamiento multi-paso (loops de bucles de corrección de bugs 3/3; Gauntlet v3-small con 2 de 6 tareas agénticas resueltas).
- Capacidades multilingües limitadas: el metadato "language" indica únicamente inglés.
- Procesado de imagen-texto a texto mediante el proyector `mmproj-...-F16.gguf` (extra de ~1 GB de VRAM).
- Modo de razonamiento controlable ("thinking on/off").
- Edición "uncensored/abliterated" que reduce la tasa de negativas del modelo, orientada a usos de evaluación sin filtros.

## Casos de uso
- Atención al cliente automatizada con contexto largo: en configuraciones con KV cache fuera de la GPU (`--kv-vram 32768`) el modelo llega a 524.288 tokens de contexto, lo que permite mantener historiales extensos y recuperar información mediante "needle" sin perder la ventana.
- Generación de código en producción: la capacidad de tool calling (10/10) y los loops de corrección de bugs (3/3) permiten integrar el modelo en un pipeline de CI/CD para diagnosticar y proponer parches automáticamente.
- Asistentes de agentes en hardware de consumo: con 10,9 GB caben en una RTX 3060 12 GB y permiten ejecutar tareas agénticas (como Gauntlet) de forma local y razonablemente rápida (48,3 tok/s de decodificación a 32K).
- Análisis de imágenes con texto: el pipeline image-text-to-text soporta preguntas sobre capturas, diagramas o fotos, añadiendo ~1 GB de VRAM al modelo.
- Razonamiento matemático y resolución de problemas: los resultados de MATH-24 (entre 83,3 y 91,7 % en tres semillas con pensamiento activado) lo hacen útil para tutorización y resolución paso a paso.
- Evaluación de modelos en entornos sin censura: la edición Abliterated/Unbound v3 interesa a equipos de seguridad y red-teaming que necesitan medir comportamientos del modelo base sin capas de rechazo impuestas.
- I+D en arquitecturas MoE y cuantización en tarjeta de consumo: como referencia para investigar cuantización trellis y estrategias de reparación selectiva de expertos en modelos de ~26B.

## Benchmarks y rendimiento
Los datos proporcionados comparan esta cuantización con la versión XQT previa de 13,9 GB bajo las mismas condiciones en Xolotl (RTX 4090, 28 de noviembre de 2026):

| Prueba | XQT anterior (13,9 GB) | Esta versión (10,9 GB) |
|---|---|---|
| MMLU (muestra de 100 preguntas, greedy, sin razonamiento) | 78 % | 77 % |
| HumanEval (cada octavo problema, 21) | 20/21 | 21/21 |
| Elección de herramienta (10) / bucles de corrección de bugs (3) | 10/10, 3/3 | 10/10, 3/3 |
| MATH-24 (muestreado, temp 1, con razonamiento), 3 semillas | 83,3 / 87,5 / 83,3 % | 91,7 / 91,7 / 83,3 % |
| Gauntlet v3-small (6 tareas agénticas, greedy, 128K) | no ejecutado | 2 de 6 resueltas, puntuación media 0,72 |

Como medida de fidelidad al modelo original, sobre 18.710 posiciones de siguiente token:

| Versión | Tamaño | Volteos en 1.338 posiciones sensibles |
|---|---|---|
| Unbound v3 original (expertos NVFP4) | 22,9 GB | 0 |
| XQ estándar | 13,9 GB | 222 |
| Esta versión | 10,9 GB | 303 |
| Construcción de 10,4 GB sin pasada de reparación | 10,4 GB | 327 |

## Requisitos de hardware
- VRAM estimada para inferencia: 10,9 GB con modelo completo en memoria a 32K de contexto (RTX 3060 12 GB); 11,3 GB a 64K; 16,3 GB en RTX 4090 24 GB con contexto de 262144 y KV en VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 5070 como mínimo; RTX 4090 como referencia de alta velocidad.
- ¿Cabe en GPU de consumo?: sí, en tarjetas de 12 GB o superiores; el proyector de visión añade ~1 GB.
- Opciones de despliegue: exclusivamente el runtime Xolotl (build `xolotl-inkling`, main del 28 de noviembre de 2026 o posterior). llama.cpp, LM Studio, Ollama y otros motores GGUF rechazan estos tensores trellis; para ellos existe la edición estándar XQ.
- Latencia y throughput medidos: en RTX 3060 a 32K, 765 tok/s de prefill y 48,3 tok/s de decodificación; a 64K, 516 tok/s prefill y 48,4 tok/s decodificación (con `XOLOTL_TQP_MMQ=1`). En RTX 4090, 2.361 tok/s prefill y 132,2 tok/s decodificación con prompt de 8K, y 2.937 / 124,6 tok/s con prompt de 32K.
- Contexto largo en 12 GB: `--kv-vram 32768` permite contextos de 524.288 tokens manteniendo 10,9-11,6 GB de VRAM; `--kv-sparse 2048` acelera el acceso a páginas K/V relevantes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Peso en disco | Licencia | Motor compatible |
|---|---|---|---|---|---|
| Inkling-2-Mini-XQT (esta ficha) | 26,07B | 32K (hasta 524K con KV en RAM) | 10,94 GB | Apache 2.0 | Solo Xolotl |
| Inkling-2-Mini-XQ | 26,07B | igual que el original | 13,93 GB | Apache 2.0 | Xolotl (versión XQ estándar) |
| Inkling-2-Mini base (`thinkingmachines`) | 26,07B | no disponible | no disponible | no disponible en la información | no disponible |
| Inkling-2-Mini-Unbound (nokeepai) | 26,07B | no disponible | no disponible | no disponible en la información | no disponible |

Para otros modelos MoE de tamaño comparable no se han encontrado datos en la información proporcionada.

## Limitaciones y advertencias
- La cuantización trellis TQP5/6/7 solo se carga en Xolotl; usar llama.cpp, Ollama o LM Studio producirá error de carga.
- Aunque la licencia es Apache 2.0, la edición "Unbound v3" elimina mecanismos de negativa del modelo original; el usuario asume la responsabilidad de los contenidos generados.
- El idioma soportado oficialmente es solo inglés; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación: no se han publicado tasas de alucinación específicas; los 303 volteos en posiciones sensibles indican cierta degradación respecto al original en tokens ambiguos.
- Exactitud a contexto largo: la decodificación más allá de 32K con KV en RAM está limitada por el ancho de banda de la memoria del sistema; `--kv-sparse 2048` cambia la atención a aproximada, lo que puede afectar la precisión.
- La edición "think-less" (WSP) es experimental y opcional; su impacto en calidad no está cuantificado en la información.
- El proyector de visión, necesario para el pipeline image-text-to-text, requiere descarga adicional del repositorio XQ y consume ~1 GB extra de VRAM.
- No hay datos publicados sobre sesgos del modelo base ni sobre su comportamiento en dominios sensibles.

## Enlaces
- Hugging Face (este modelo): https://huggingface.co/IndrasMirror/Inkling-2-Mini-XQT-Uncensored
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Edición XQ estándar (motor llama.cpp y otros GGUF): https://huggingface.co/IndrasMirror/Inkling-2-Mini-XQ-Uncensored
- Edición Unbound de nokeep: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Repositorio Xolotl: https://github.com/Indras-Mirror/Xolotl
- Documentación de Inkling en Xolotl: https://github.com/Indras-Mirror/Xolotl/blob/main/docs/INKLING.md
- Weight-space-programming (Concept Country): https://concept.country/research/weight-s (URL truncada en la información disponible)
- Paper referenciado (arXiv 2406.11235): https://arxiv.org/abs/2406.11235
