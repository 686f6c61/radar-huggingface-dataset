# ahrazzle/caelis-v1

## Resumen

Caelis v1 es un modelo de extracción de características de arquitectura original, desarrollado por Moissanite Labs / Foundation-0 (bajo el identificador de Hugging Face `ahrazzle`), diseñado específicamente para razonamiento relacional y matching estructural invariante a transformaciones gauge. A diferencia de los transformers convencionales, opera nativamente sobre la esfera unitaria S^(d-1) y compara relaciones de tres cuerpos mediante lifts de triángulo de Cayley-Menger, lo que lo hace robusto ante rotaciones, rescalados y cambios de notación que rompen a los modelos que memorizan la forma superficial de los problemas.

El modelo es extremadamente pequeño: 174.999 parámetros (0,175 M) y 771.604 bytes en `model.safetensors`, sin embeddings posicionales. A pesar de su tamaño, el autor reporta que resuelve el muro de expresividad de la atención por pares en leyes de tres cuerpos (como la asociatividad algebraica), alcanzando una precisión OOD media de 0,9906 en el checkpoint multi-tarea publicado. Está pensado como una arquitectura de investigación para tests de estructura y no como un modelo generativo de uso general.

La relevancia actual del modelo radica en su propuesta de invariancia gauge exacta SO(d) y de escala positiva, verificada empíricamente y respaldada por 177 teoremas Lean 4.36.0 con conjuntos de axiomas vacíos. Es una pieza de investigación sobre representación geométrica y razonamiento relacional, no un asistente conversacional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `CaelisModel` (original from-scratch, hyperspherical relational, 3 etapas de triángulo) |
| Parámetros totales | 174.999 (0,175 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada relacional `[B, L, 12]`; L no especificado) |
| Tipos de cuantización | no disponible (pesos en safetensors, presumiblemente FP32/BF16; no se documentan GGUF ni otras) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (771.604 bytes en `model.safetensors`) |

Otras especificaciones declaradas: `d_model = 64`, `d_edge = 32`, `n_layers = 2` (más el lift existencial de capa 0, total 3 etapas de triángulo), `n_heads = 4`, `d_ff = 128`, `cayley_rank = 4`. Sin embeddings posicionales.

## Arquitectura y entrenamiento

Caelis es una arquitectura relacional hiperesférica que opera sobre la esfera unitaria S^(d-1). Consta de tres etapas de triángulo: una capa 0 con un lift bilineal existencial de 2 saltos, agnóstico a la tarea y S_L-equivariante (con `tanh(2 * sum_k ...)` sobre contracciones salientes, de fuente compartida y de destino compartido, alimentando un stem de conjunción SwiGLU), seguida de dos bloques esféricos de Cayley-Menger de tres cuerpos que calculan el determinante factorizado exacto det G_ijk ≥ 0 y el producto triple cíclico p_ijk = g_ij · g_jk · g_ki sin materializar tensores de 5 dimensiones. Las representaciones de nodo se mantienen en S^(d-1) mediante transporte ortogonal skew-symmetric Woodbury-Cayley de rango 4, `y = x + α U (I - (α/2) V^T U)^(-1) V^T x`, y mezcla ortonormal de Walsh-Hadamard `H_d / sqrt(d)`.

La innovación clave es que cada término del determinante se separa en productos de funciones sobre pares (i,j), (i,k) y (k,j), de modo que la contracción ponderada de triángulo se ejecuta como cuatro multiplicaciones de matrices batched exactas sin asignación de tensores 5D. Esto permite resolver la asociatividad algebraica `(a * b) * c = a * (b * c)`, que la propagación de mensajes 1-WL no puede conjoinar al requerir dos caminos de 2 saltos a través de un testigo intermedio compartido.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO. El autor reporta verificación formal en Lean 4.36.0 (177/177 teoremas con axiomas vacíos) y evaluación empírica en NVIDIA A10.

## Capacidades

- Extracción de características relacionales invariantes a rotaciones SO(d) y rescalados positivos.
- Razonamiento relacional de tres cuerpos mediante lifts de triángulo de Cayley-Menger.
- Matching estructural y detección de isomorfismos de operadores entre dominios (`caelis_interpose.py` con gating radial pre-norm zero-hit).
- Resolución de leyes algebraicas de tres cuerpos, incluida la asociatividad.
- Evaluación de si un sistema aprendió un patrón o solo memorizó su notación.
- Integración con `transformers` vía `AutoConfig`/`AutoModel` con `trust_remote_code=True` y `CaelisModel.from_pretrained`.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Test de invariancia de representaciones: usar el modelo para comprobar si un sistema mantiene sus predicciones cuando la misma estructura se rota, rescala o renombra, aprovechando la invariancia gauge SO(d) verificada con deriva máxima de logits de 1,07e-6.
- Matching de isomorfismos entre dominios: aplicar `caelis_interpose.py` para puntuar si dos operadores de dominios distintos comparten estructura algebraica, útil en verificación de software y análisis de especificaciones.
- Evaluación de razonamiento algebraico: emplear el modelo como sonda para medir si un pipeline aprende asociatividad y otras leyes de tres cuerpos en lugar de memorizar formas superficiales.
- Investigación en representación geométrica: usar la arquitectura como banco de pruebas de transporte ortogonal Woodbury-Cayley y mezcla Walsh-Hadamard en problemas de matching estructural.
- Verificación formal asistida: aprovechar la base de 177 teoremas Lean con axiomas vacíos como referencia para validar implementaciones de invariantes geométricos.
- Detección de drift de notación en datasets: aplicar el modelo para identificar ejemplos donde la etiqueta depende de la notación y no de la estructura subyacente.
- Benchmarking de eficiencia energética: usar el modelo como referencia de bajo coste (0,008093 J/query medido por NVML) frente a modelos grandes en tareas de matching estructural.

## Benchmarks y rendimiento

Datos reportados por el autor, medidos en NVIDIA A10:

| Modelo | Precisión OOD global | Energía por query |
|---|---|---|
| Caelis v1 (checkpoint multi-tarea) | 0,9906 | 0,008093 J |
| Caelis v1 (media 3 semillas) | 0,9861 | no disponible |
| Baseline B0 (discrete-token) | 0,3184 | no disponible |
| Baseline B1 (Euclidean) | 0,2549 | no disponible |
| `google/gemma-4-E2B-it` BF16 zero-shot (B2) | 0,2656 | 8,763784 J |

Desglose por tarea del checkpoint publicado: E1 = 0,9750; E2 = 1,0000; E3 = 0,9969. La media de 3 semillas en E1 sube de 0,6104 (baseline por pares) a 0,9583. El autor reporta +72,05 puntos porcentuales de precisión OOD y 1.082,9x menos energía por query frente a las baselines. No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB (pesos de 771.604 bytes más overhead del runtime).
- GPU recomendadas: cualquier GPU moderna; el autor midió en NVIDIA A10. Cabe en cualquier GPU consumer.
- Cabe en consumer GPU: sí, en todas las GPU con suficiente memoria para el runtime de PyTorch (prácticamente cualquiera).
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma agregada; el autor reporta 0,008093 J/query con polling NVML a ~49 Hz.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión OOD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Caelis v1 | 174.999 | no disponible | 0,9906 | Apache 2.0 | Hugging Face |
| `google/gemma-4-E2B-it` | no disponible | no disponible | 0,2656 (zero-shot) | no disponible | Hugging Face |
| Baseline B0 (discrete-token) | no disponible | no disponible | 0,3184 | no disponible | no disponible |
| Baseline B1 (Euclidean) | no disponible | no disponible | 0,2549 | no disponible | no disponible |

Las baselines B0 y B1 son referencias internas del autor, no modelos públicos comparables. No se dispone de comparativas con arquitecturas relacionales de terceros en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación de 0,175 M de parámetros: no es un modelo generativo de uso general ni un asistente conversacional.
- Solo soporta inglés según la model card.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado para una tarea estructural concreta, su generalización fuera de ese dominio es incierta.
- Riesgo de alucinación no evaluado; el pipeline es de extracción de características, no de generación.
- Longitud de contexto no especificada; la interfaz relacional `[B, L, 12]` limita el uso a grafos o conjuntos de tamaño acotado.
- Requiere `trust_remote_code=True` y código personalizado (`custom_code`), lo que implica revisar el código antes de ejecutarlo en producción.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está pensado para ello y no se ofrecen garantías.
- Los benchmarks reportados son del propio autor y no han sido replicados de forma independiente.
- Sin descargas ni likes en el momento de la ficha; madurez y soporte comunitario inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/caelis-v1
- Licencia: https://huggingface.co/ahrazzle/caelis-v1/blob/main/LICENSE
- Colección Aletheia Frontier Architectures: https://huggingface.co/collections/ahrazzle/aletheia-frontier-architectures-geometric-models-6b0780934b8ce0469f85e9b2
- GitHub (Foundation-0/continuum): https://github.com/Foundation-0/continuum
- Perfil del autor: https://huggingface.co/ahrazzle
