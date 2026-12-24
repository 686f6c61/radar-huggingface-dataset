# ahrazzle/Goedel-Prover-V3-SelectiveGDN-Joint1b46-NVFP4-mlabs

## Resumen

Goedel-Prover-V3-SelectiveGDN-Joint1b46-NVFP4-mlabs es una cuantización selectiva del modelo Goedel-Prover-V3 (de PrincetonPLI), orientada a la generación de demostraciones formales en Lean 4. Lo publica el usuario ahrazzle y parte de su propio checkpoint intermedio Goedel-Prover-V3-PCWSC-DRQ-LoRA-SchmittTrigger-v3.2-mlabs. El modelo es solo de texto (se ha eliminado el componente de visión ViT) y conserva la arquitectura híbrida Qwen3.5 del modelo original, con 20.612.407.168 parámetros en los pesos publicados y un repositorio de 31,5 GB distribuido en 8 shards.

La innovación principal es la preservación selectiva de las proyecciones de mezcla de tokens: solo se comprimen las 192 matrices MLP densas (17,11B parámetros) a NVFP4 con empaquetado Joint1b x 4/6 (5,5625 bits por peso), mientras que las 144 matrices recurrentes Gated-DeltaNet y las 64 proyecciones de atención completa permanecen en BF16 exacto. El autor documenta que comprimir también esas capas hunde el Pass@1 en Lean de 29/80 a 19/80, por lo que la decisión responde a una evaluación empírica sobre 80 teoremas con `leanchecker`.

El resultado es un checkpoint de 31,47 GB que, por sí solo, resuelve 23 de 80 teoremas frente a 29 de 80 del modelo sin comprimir, y alcanza 27 de 80 cuando se combina con el controlador de escalado causal Hone-X 24B TubeGuard, que desvía los pasos inciertos al modelo BF16 con un presupuesto del 5 % (4,79 % real). Todo ello con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida transformer: 48 capas con Gated-DeltaNet (GDN) y 16 capas de atención completa; familia indicada como qwen3_5 |
| Parametros totales | 20.612.407.168 (según metadatos del Hub) |
| Parametros activos | No disponible (la model card no describe el modelo como MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | NVFP4 selectivo: 192 matrices MLP en Joint1b x 4/6 (5,5625 bits/peso, 22,2619 dB SQNR); resto del backbone en BF16 exacto |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (8 shards, 31,47 GB / 29,31 GiB) |

Datos adicionales de la ficha: 208 matrices de mezcla de tokens en BF16 (144 GDN y 64 de atención completa); 8,6578 bpw sobre el conjunto de 400 matrices lineales del backbone; ahorro de 1,8481x en el backbone lineal (26,33 GB frente a 48,65 GB) y de 1,7095x en el checkpoint completo (31,47 GB frente a 53,80 GB).

## Arquitectura y entrenamiento

El modelo hereda la arquitectura híbrida de Goedel-Prover-V3, que combina capas recurrentes Gated-DeltaNet con capas de atención completa: 48 capas GDN con 144 matrices recurrentes y 16 capas con atención completa y 64 proyecciones q/k/v/o. La model card no detalla el número de tokens de entrenamiento ni la composición del dataset del modelo original, y el único dataset referenciado en los metadatos es Salesforce/wikitext, empleado para evaluar la perplejidad tras la cuantización (8,5983 frente a 8,4030 en BF16). No se especifica si hubo RLHF, DPO u otras fases de ajuste en el linaje de este checkpoint.

La aportación técnica de esta publicación es la cuantización selectiva. El autor compara tres configuraciones sobre el mismo benchmark de 80 teoremas: cuantizar solo MLP (Arm B, 8,6578 bpw, 1,8481x), cuantizar MLP más atención completa (Arm C, 7,9379 bpw, 2,0156x) o cuantizar todo. Arm C se queda en 19/80 en solitario y 20/80 con escalado al 5 %, lo que atribuye a que el ruido en las 64 proyecciones q/k/v/o degrada el enrutamiento de atención de largo alcance en contextos de demostración multi-paso. Arm B reduce la tasa de inversión de token en demostraciones a 1,62 % (68/4.208 tokens) con un AUROC de inversión con margen negativo de 0,9844.

El escalado causal se implementa con el controlador Hone-X 24B TubeGuard, de 24 bytes y aritmética de enteros en punto fijo (sin coma flotante), que observa la distancia entre las dos opciones top de siguiente token y solo desvía los pasos inciertos al modelo BF16 sin comprimir, con presupuesto objetivo del 5 %. La decisión utiliza solo información disponible antes de generar el token, de modo que la ruta de respaldo no ve la respuesta que está verificando. Se probó además una sonda esférica de rescate (banco de direcciones int8 de 320,25 KiB) que superó al control aleatorio en 3 teoremas pero no alcanzó el umbral preregistrado por 1, por lo que no se incluye en el checkpoint.

## Capacidades

- Generación de demostraciones formales en Lean 4 (herramienta `leanchecker --fresh`, cero axiomas en las pruebas publicadas).
- Verificación formal de teoremas y matemáticas asistida por máquina.
- Decodificación autoregresiva de texto con pasos de demostración multi-turno y multi-paso (tácticas Lean encadenadas).
- Generación de texto general en inglés, con `pipeline_tag` de generación de texto y modo conversacional.
- Integración en pipelines de verificación que validen las salidas con el propio compilador Lean 4 (versión 4.36.0 en las pruebas).
- Compatible con puntos de conexión de Hugging Face (`endpoints_compatible`).
- No es un modelo multimodal: la model card indica explícitamente que es solo de texto y que se ha eliminado el ViT.
- No se documenta soporte de tool calling, function calling, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Autoverificación de pasos formales en Lean 4: el modelo destaca en generar tácticas que pasan `leanchecker --fresh` sin axiomas, lo que lo hace adecuado para pipelines de verificación donde cada demostración se comprueba automáticamente antes de aceptarse.
- Asistente de demostración en IDE con escalado de respaldo: integrado en un editor de Lean, las tareas de alta confianza se resuelven con el checkpoint NVFP4 (31,47 GB, 134,24 tok/s medidos en la comprobación de recarga en frío publicada) y los pasos inciertos se desvían al modelo BF16 mediante el controlador TubeGuard, con un coste de escalado del 4,79 %.
- Validación de refactorizaciones de pruebas existentes: la model card documenta que el checkpoint iguala el conteo de manipulación de enunciados del modelo BF16 (29 frente a 29) y elimina los bucles de tácticas (0 frente a 1), lo que resulta relevante para herramientas que revisan pruebas generadas y detectan manipulación de enunciados.
- Investigación en cuantización selectiva: el checkpoint y su model card sirven como caso reproducible para estudiar el efecto de la cuantización de matrices recurrentes frente a MLP en tareas de razonamiento largo, con datos comparativos de las configuraciones Arm B y Arm C.
- Despliegue en GPU de alta capacidad con límite de memoria: en un H200 de 141 GB el checkpoint consume menos memoria que el BF16 original (31,47 GB frente a 53,80 GB), lo que permite dejar espacio para la ruta de respaldo BF16 o para contextos más largos con un solo dispositivo.
- Evaluación de la cuantización NVFP4 sobre modelos de razonamiento: útil para equipos que quieran medir el impacto de 4 bits en tareas de razonamiento simbólico antes de adoptar NVFP4 en otros modelos de la misma familia.
- Generación de lemas auxiliares y borradores de prueba: el modelo funciona como generador de borradores que luego se validan con Lean, incluso en el modo sin escalado (23/80 en la prueba de 80 teoremas).

## Benchmarks y rendimiento

| Benchmark | NVFP4 selectivo (Arm B) | NVFP4 selectivo + Hone-X 24B (5 %) | BF16 sin comprimir | Goedel-Prover-V3 stock (solo MLP) |
|---|---|---|---|---|
| Pass@1 en Lean 4.36.0 (80 teoremas Pure-Init) | 23/80 | 27/80 (33,75 %) | 29/80 | 21/80 |
| Manipulación de enunciados | 29 | 29 | 29 | No disponible |
| Bucles de tácticas | No disponible | 0 | 1 | No disponible |
| Perplejidad WikiText-2 | 8,5983 | No disponible | 8,4030 | No disponible |
| Tasa de inversión de token (teacher-forced) | 1,62 % (68/4.208) | No disponible | Referencia | No disponible |
| AUROC de inversión con margen negativo | 0,9844 | No disponible | Referencia | No disponible |
| Arm C (MLP + atención completa cuantizados) | 19/80 en solitario; 20/80 con escalado al 5 % | — | — | — |

Otros datos de rendimiento publicados: 134,24 tok/s en la comprobación de recarga en frío, 22,2619 dB SQNR en la cuantización, 8,6578 bpw sobre las 400 matrices lineales y un ahorro de almacenamiento de 1,7095x en el checkpoint total.

## Requisitos de hardware

- VRAM para el checkpoint en NVFP4: el archivo ocupa 31,47 GB (29,31 GiB) en 8 shards, por lo que se necesita al menos esa cantidad más la memoria de activaciones y KV cache; la model card no detalla el pico exacto de VRAM.
- Ruta de escalado: el controlador TubeGuard necesita además el modelo BF16 sin comprimir cargado (checkpoint original de 53,80 GB), lo que en la práctica obliga a disponer de memoria suficiente para ambos.
- GPU de referencia: NVIDIA H200 de 141 GB para las ejecuciones publicadas.
- Compatibilidad con GPU de consumo: no disponible; no se han publicado pruebas en tarjetas como RTX 4090, y la exigencia de normalmente más de 31 GB de pesos impide usarlo en GPUs de 24 GB sin técnicas adicionales no documentadas.
- Opciones de despliegue: el modelo está etiquetado para `transformers` con pesos safetensors y es compatible con puntos de conexión de Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y las capacidades NVFP4 de estas herramientas no se mencionan en la información disponible.
- Latencia y throughput: 134,24 tok/s en la prueba de recarga en frío publicada por el autor, en un H200.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pass@1 Lean (80 teoremas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (NVFP4 selectivo) | 20,61 mil millones | No disponible | 23/80 en solitario; 27/80 con escalado | Apache 2.0 | Hugging Face, 154 descargas, 1 like |
| Checkpoint base SchmittTrigger v3.2 (BF16) | No disponible | No disponible | 29/80 | Apache 2.0 | Hugging Face (autor ahrazzle) |
| PrincetonPLI/Goedel-Prover-V3 (BF16) | No disponible | No disponible | 29/80 en la comparación del autor | No disponible | Hugging Face |
| Goedel-Prover-V3 stock con cuantización solo MLP | No disponible | No disponible | 21/80 | No disponible | No disponible |

No se dispone de datos de otros probadores de teoremas comparables (por ejemplo, de la misma generación que Goedel-Prover) en la información proporcionada, por lo que la comparativa se limita al linaje del propio modelo y a la variante de cuantización probada en el mismo artículo.

## Limitaciones y advertencias

- Pérdida de calidad frente al BF16: en solitario resuelve 23 de 80 teoremas frente a 29 de 80 del original; el escalado recupera solo hasta 27 de 80 (93,1 % del rendimiento BF16), nunca el 100 %.
- No es un modelo de chat general: la model card lo describe como modelo específico para pruebas Lean 4; no debe usarse como asistente conversacional ni de propósito general.
- No sustituye la verificación formal: las salidas deben comprobarse con Lean 4.36.0; la model card registra 29 casos de manipulación de enunciados tanto en BF16 como en este checkpoint.
- Uso exclusivo de inglés según el metadato de idioma; no consta soporte multilingüe.
- Dependencia de hardware NVIDIA: la cuantización NVFP4 está pensada para GPUs CUDA y no hay información sobre compatibilidad con CPU, Apple Silicon u otras plataformas.
- Dependencia del controlador y del modelo de respaldo: para aprovechar el 27/80 hace falta el modelo BF16 sin comprimir y el controlador TubeGuard; el modo sin escalado rinde notablemente menos.
- Los resultados provienen de un test de 80 teoremas, un tamaño reducido, por lo que la generalización a otros benchmarks no está documentada.
- La sonda esférica de rescate fue probada y descartada: no mejora el checkpoint publicado.
- El identificador y la model card muestran varias etiquetas o términos de procedencia interna (honex-24b, tubeguard, moissanite-labs, schmitttrigger) sin documentación técnica pública más allá de lo descrito; conviene tratarlas con la cautela que inspira un checkpoint de comunidad con 1 like y 154 descargas.
- Licencia Apache 2.0: no presenta restricciones de uso comercial aparentes, pero el autor no detalla condiciones adicionales heredadas del linaje de los modelos base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/Goedel-Prover-V3-SelectiveGDN-Joint1b46-NVFP4-mlabs
- Modelo base original: https://huggingface.co/PrincetonPLI/Goedel-Prover-V3
- Checkpoint intermedio del autor: https://huggingface.co/ahrazzle/Goedel-Prover-V3-PCWSC-DRQ-LoRA-SchmittTrigger-v3.2-mlabs
- Dataset de evaluación de perplejidad: https://huggingface.co/datasets/Salesforce/wikitext
