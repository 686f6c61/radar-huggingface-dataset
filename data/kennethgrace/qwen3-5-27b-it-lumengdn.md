# kennethgrace/Qwen3.5-27B-IT-LumenGDN

## Resumen

Qwen3.5-27B-IT-LumenGDN es un experimento de cirugía de modelos publicado por el usuario kennethgrace que transforma el modelo instruct Qwen/Qwen3.5-27B en una arquitectura completamente recurrente: las 16 capas de atención del híbrido original se pliegan en capas Gated DeltaNet, de modo que ninguna de las 64 capas conserva atención clásica ni caché KV. El resultado es un estado recursivo de tamaño fijo, 253,50 MiB en fp32, con actualización O(1) independientemente de la longitud de contexto, a cambio de perder la capacidad de copia exacta en contexto.

El modelo no ha sido entrenado tras la intervención: las 48 capas que el donante ya tenía como DeltaNet conservan sus pesos, mientras que las 16 capas plegadas provienen de una trasplante inicializado a partir de las proyecciones de atención y nunca han recibido un paso de gradiente. El propio autor lo declara explícitamente como material de partida para un futuro entrenamiento de reparación y no como un modelo para desplegar.

La relevancia es doble: por un lado documenta de forma verificable una técnica de sustitución de atención por memoria asociativa lineal a escala de 27 mil millones de parámetros; por otro, cuantifica el coste de esa cirugía, con una perplejidad 2,31 veces mayor que la del donante sobre 512 tokens reservados. El modelo solo publica la ruta de texto, sin torre de visión ni cabeza de predicción multitoken, y sus pesos ocupan 61,5 GB en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con todas las capas convertidas en Gated DeltaNet (atención lineal recurrente); 64 capas, 48 nativas DeltaNet y 16 de atención plegadas |
| Parametros totales | 29.754.809.216 (29,755 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el estado recursivo es constante en longitud; no se declara ventana máxima) |
| Tipos de cuantizacion | no disponible en el repositorio; el autor probó int8 con escalas por cada 128 entradas fuera del cargador publicado (+0,0010 nats sobre 512 tokens) |
| Idiomas soportados | no disponibles (hereda el comportamiento del donante Qwen3.5-27B, no declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El donante Qwen3.5-27B es un híbrido 3:1 cuyos `layer_types` repiten el patrón `lllA` dieciséis veces: 48 de sus 64 capas ya eran Gated DeltaNet y solo 16 eran capas de atención. La intervención pliega esas 16 capas de atención en capas DeltaNet, manteniendo la geometría de cabezas original (24 cabezas de dimensión 256) y usando convoluciones cortas de identidad causal para que la capa reproduca exactamente las proyecciones trasplantadas. Cada capa plegada se calibra frente a la salida que el donante alimentaba a `o_proj` sobre 2.048 tokens, escribiendo a la mitad de esa amplitud; las amplitudes del donante crecen con la profundidad (de 0,019 a 0,934).

Las 48 capas nativas DeltaNet trasplantan exactamente: comprobadas a tamaño completo con todos los pesos en fp64 sobre una sonda de 64 tokens con semilla 0, el error mediano por capa es 4,24e-6 y el máximo 3,40e-5 (capa 40), con 1 − cos de 3,5e-11 como máximo. La novedad a este tamaño es el emparejamiento de claves y valores: cada par q/k de DeltaNet sirve a tres cabezas de valor (16 sirven a 48), duplicando las filas enlazadas para conservar la compuerta de escritura por estado que usa el donante. La salida se desenlaza: `lm_head` tiene 1,271 B de parámetros declarados con `"tie_word_embeddings": false` en `qwen35.json`. Se excluyen la torre de visión (460,7 M) y la cabeza de predicción multitoken (424,7 M); el recorte es idéntico en logits a la ruta de texto del donante (diferencia máxima 0,000e+00 en 512 tokens).

No hubo entrenamiento posterior a la cirugía. El recuento de parámetros sube 2,859 B respecto al donante intacto (27,781 B) y a la ruta de texto recortada (26,896 B), pero todo ese aumento procede de duplicar filas enlazadas de q/k y de ensanchar las cuatro cabezas clave-valor de atención a 24, con copias exactas en la inicialización. No se aplicó RLHF, DPO ni ajuste alguno tras la intervención.

## Capacidades

- Generación de texto, razonamiento básico y redacción: responde correctamente que la capital de Francia es París y produce un poema coherente de cuatro líneas sobre el océano.
- Memoria asociativa de tamaño fijo: el estado recursivo ocupa 253,50 MiB en fp32 con actualización O(1) en cualquier longitud de contexto, sin caché KV.
- Razonamiento aritmético elemental, degradado: ante 17 × 23 calcula 17 × 20.
- Multilingüe: no disponible (no declarado en la model card).
- Tool calling y function calling: no disponible; no hay declaración de soporte.
- Soporte de agentes y razonamiento multipaso: no disponible; el modelo ni siquiera sostiene con fiabilidad el contexto de un único turno.
- Modo de razonamiento extenso: la model card indica que las conversaciones de prueba se ejecutaron con el modo de pensamiento desactivado y decodificación voraz; no se documenta el comportamiento con las etiquetas think activas.
- Visión y audio: no disponibles; la torre de visión fue eliminada del repositorio.
- Copia en contexto: no soportada. El modelo no puede reproducir información proporcionada en el propio contexto, ni dentro de un mismo turno.

## Casos de uso

- Punto de partida para entrenamiento de reparación: el uso previsto por el autor es servir de inicialización para una futura fase de ajuste que restaure la copia en contexto; el resultado esperado se publicaría como `Qwen3.5-27B-IT-LumenGDN-Healed`.
- Registro verificable de una técnica de cirugía: investigadores de arquitecturas lineales pueden reproducir las comparaciones publicadas (donante, modelo plegado y atención eliminada) para validar el procedimiento de plegado a escala de 27 B.
- Estudio de la dinámica de sustitución de atención por Gated DeltaNet: permite analizar qué capacidades residen en los pesos de atención y no sobreviven al trasplante sin gradientes, con un caso controlado de 16 capas sobre 64.
- Experimentos de inferencia en estado fijo: el estado recursivo constante de 253,50 MiB hace del modelo un banco de pruebas para pipelines que necesitan memoria acotada independiente del contexto, aunque no sea desplegable.
- Investigación sobre emparejamiento de cabezas q/k en DeltaNet: el caso 16:48 con duplicación de filas es un objeto de estudio útil para quienes diseñan esquemas de cabezas en atención lineal.
- Validación de cuantización en arquitecturas recurrentes: el autor midió el efecto de un esquema int8 de solo pesos con una escala por cada 128 entradas (+0,0010 nats sobre 512 tokens) fuera del cargador del repositorio, lo que sirve como referencia para estudiar cuantización post-entrenamiento en este tipo de red.

## Benchmarks y rendimiento

Los únicos datos publicados son medidas de perplejidad sobre los primeros 512 tokens de un documento técnico reservado, con aritmética fp32 (un solo documento, sin significación estadística):

| Modelo | Perplejidad (nats) | Diferencia frente al donante |
|---|---|---|
| Qwen3.5-9B-IT-LumenGDN | 3,6688 | +0,92 |
| 9B donante | 2,7526 | — |
| 9B con atención eliminada | 4,9595 | +2,21 |
| Qwen3.5-27B-IT-LumenGDN (este modelo) | 3,3645 | +0,84 |
| 27B donante | 2,5286 | — |
| 27B con atención eliminada | 3,8726 | +1,34 |

La relación de perplejidad de este modelo frente a su donante es 2,31×. El plegado aporta 0,51 nats sobre el escenario de eliminación de atención, frente a los 1,29 nats que aportaba a 9B. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Tampoco hay datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: 61,5 GB de pesos en el repositorio, en la práctica alrededor de 30 GB en bf16/fp16 y aproximadamente 15 GB en int8 con escalas.
- Estado recursivo: 253,50 MiB en fp32, constante en cualquier longitud de contexto, más la memoria de activaciones.
- GPU recomendadas: el autor ejecutó las pruebas de conversación en int8 sobre dos Tesla P40 de 24 GB. Para bf16 completo se requiere hardware con al menos 64 GB, como A100 80 GB, H100 o un par de RTX 4090 mediante paralelismo.
- Cabe en GPU de consumo: en int8 sí cabe en una RTX 4090 de 24 GB si se deja espacio para activaciones y escalas; en bf16 no cabe en una única GPU de consumo.
- Opciones de despliegue: la model card marca `inference: false` y el esquema int8 usado por el autor no forma parte del cargador del repositorio. No hay soporte declarado de vLLM, llama.cpp, Ollama ni TGI para las capas Gated DeltaNet con el emparejamiento 16:48.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (512 tokens) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-27B intacto | 27,781 B | no disponible | 2,5286 | Apache 2.0 | Hugging Face |
| Qwen3.5-27B ruta de texto recortada | 26,896 B | no disponible | no disponible | Apache 2.0 | derivado |
| Qwen3.5-27B-IT-LumenGDN | 29,755 B | no disponible | 3,3645 | Apache 2.0 | Hugging Face |
| Qwen3.5-9B-IT-LumenGDN | no disponible | no disponible | 3,6688 | no disponible | Hugging Face |

La comparación con Qwen3.5-9B-IT-LumenGDN es directa del autor: a igual procedimiento sobre un donante tres veces menor, el modelo pequeño obtiene una perplejidad absoluta mayor (3,6688 frente a 3,3645) pero la brecha relativa frente a su donante es peor (0,92 nats frente a 0,84). En el escenario de atención eliminada, el 9B pierde 2,21 nats y el 27B solo 1,34, lo que indica que el plegado aporta menos al modelo grande.

## Limitaciones y advertencias

- El modelo no ha sido entrenado tras la cirugía. Las 16 capas plegadas nunca han recibido un paso de gradiente y pierden la posición rotatoria en el plegado; su salida esperada es degradada por diseño y el autor recomienda no desplegarlo.
- Perplejidad de 3,3645 nats frente a 2,5286 del donante sobre 512 tokens reservados: 2,31 veces más perplejidad.
- Incapacidad de copia exacta en contexto, incluso dentro de un mismo turno. Told que las tres gatas de su usuario se llaman Pip, Moss y Juniper, responde con una gata llamada «Puss»; en un turno posterior las repite como «Pip y Pip» y luego «Barnaby», con bucles de «espera, déjame releer».
- Razonamiento aritmético incompleto: para 17 × 23 calcula 17 × 20.
- Fin de turno incorrecto: cierra con `<|endoftext|>` en lugar de `<|im_end|>`, lo que puede romper plantillas de chat que esperan el token de Qwen.
- Se eliminaron la torre de visión (460,7 M) y la cabeza de predicción multitoken (424,7 M); el modelo es solo texto y no admite entrada multimodal.
- La licencia Apache 2.0 se remite a la del donante Qwen/Qwen3.5-27B; conviene revisar los términos del modelo base antes de cualquier uso derivado.
- El cargador publicado no incluye el esquema int8 con escalas que usó el autor; desplegarlo en precisión reducida requiere implementación externa.
- Los datos de perplejidad proceden de un único documento de 512 tokens, sin cálculo de significación estadística.
- El estado recursivo no crece con el contexto, pero eso no implica capacidad de aprovechar contextos largos: el modelo falla en la tarea más elemental de retención.
- No hay resultados de benchmarks estándar ni evaluación multilingüe que permitan estimar su calidad fuera de las pruebas cualitativas descritas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kennethgrace/Qwen3.5-27B-IT-LumenGDN
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-27B/blob/main/LICENSE
- Modelo hermano de 9B: https://huggingface.co/kennethgrace/Qwen3.5-9B-IT-LumenGDN
