# cheurteen/Qwen4-35B-A3B-Experimental-Q11-Hybrid-GGUF

## Resumen

Qwen4-35B-A3B Experimental Q11 Hybrid es un artefacto de investigación publicado por el usuario cheurteen en Hugging Face. No es un modelo entrenado desde cero ni una cuantización nueva: es un GGUF híbrido de dos shards derivado de Qwen4-35B-A3B (Alibaba Cloud, 2026) que combina, byte a byte, el cuerpo y la cabecera de la cuantización `AD-IQ2-Quality-v3` de AtomicChat con la tabla n-gram `IQ4_NL` de la cuantización `AD-Q4-Quality`. Ningún tensor fue recodificado por el autor.

La motivación es una pregunta pre-registrada: con un cuerpo idéntico, ¿una tabla n-gram de Q4 (unos 4,5 bits en disco) aporta calidad medible frente a la tabla Q2_0 (unos 2,25 bits) del fichero servido? El resultado medido fue `TABLE_NEUTRE`: la diferencia en un proxy de MMLU de 570 preguntas fue de -0,18 puntos con un intervalo de confianza al 95 % de [-2,27, +1,92] y McNemar exacto p = 1,0.

El interés de la ficha no es su uso en producción —el propio autor descarta explícitamente esa recomendación—, sino como ejemplo de experimento reproducible sobre cuantización sub-bit, tablas n-gram y coste de servicio en modelos MoE servidos con `llama.cpp`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (`qwen4exp`), 911 tensores de cuerpo; 160.003.584 filas x 128 en la tabla n-gram `per_layer_token_embd.weight` (20,48 mil millones de valores) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); modelo base Qwen4-35B-A3B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el servidor se ejecutó con `-c 8192` en la prueba de calidad) |
| Tipos de cuantizacion | Cuerpo IQ2 (`AD-IQ2-Quality-v3`) + tabla n-gram IQ4_NL (unos 4,5 bits en fichero); la variante servida usa tabla Q2_0 (unos 2,25 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF dividido en dos shards (llama.cpp), con ficheros `SHA256SUMS` y `manifest.json` |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un Mixture-of-Experts de Alibaba Cloud con arquitectura identificada como `qwen4exp` en las cabeceras GGUF. El artefacto aquí descrito no implica entrenamiento alguno: se ensambló el 2026-12-14 mediante copias verificadas byte a byte. El shard 1 (16,36 GiB, SHA-256 `b3afb569…`) es idéntico al primer shard de `AD-IQ2-Quality-v3` (cuerpo y cabecera de índice tensorial); el shard 2 (10,73 GiB, SHA-256 `87f93c3f…`) es idéntico al segundo shard de `AD-Q4-Quality` (tabla n-gram `IQ4_NL`). Antes del ensamblaje se comprobó que ambas cabeceras compartían arquitectura `qwen4exp`, los 911 tensores de cuerpo con nombres y formas iguales, una única tabla n-gram con el mismo nombre, forma y offset en los segundos shards, y cabeceras de split idénticas.

Técnicamente, la diferencia entre el fichero servido y este híbrido es de tamaño: la tabla Q2_0 ocupa unos 5,36 GiB del fichero, frente a unos 10,73 GiB de la tabla IQ4_NL. La metadata de calibración (imatrix) viaja en el shard 1 y se hereda sin cambios. No hubo RLHF, DPO ni fine-tuning: toda la variación se limita a un único tensor de tabla n-gram.

## Capacidades

- Generación de texto conversacional en formato GGUF, cargable en `llama.cpp` (se verificó carga y generación en CPU antes de la medición).
- Razonamiento de opción múltiple de conocimiento general, medido con un proxy de MMLU de 570 preguntas (10 por asignatura, 5-shot, elección de letra greedy).
- Mixture-of-Experts con caché de MoE en CPU (`--cpu-moe --moe-cache-mib 4000`), pensada para servir modelos grandes con poca VRAM.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el Hub).
- Capacidades multilingües: no disponible (no consta en la información).
- Soporte de tool calling, agentes, visión o audio: no disponible.
- Capacidad experimental destacada: la tabla n-gram es un componente opcional de decodificación que puede sustituirse de forma aislada sin recodificar el cuerpo del modelo.

## Casos de uso

- Análisis de coste de servicio en cuantización sub-bit: comparar el impacto en calidad de una tabla n-gram de 4,5 bits frente a una de 2,25 bits manteniendo el resto del fichero idéntico. Es el caso de uso central del artefacto y el único avalado por la medición publicada.
- Reproducción académica de experimentos pre-registrados: el resultado `TABLE_NEUTRE`, con intervalo de confianza y McNemar exacto sobre 570 preguntas, sirve como plantilla metológica para evaluar si mejoras de tabla justifican el coste extra de almacenamiento.
- Validación de cadenas de procedencia en GGUF: los ficheros `SHA256SUMS` y `manifest.json`, junto con la verificación de cabeceras, permiten auditar cómo se construyen híbridos de cuantizaciones distintas sin reencoding.
- Evaluación de modelos MoE en hardware pequeño: la configuración `--cpu-moe` y `--moe-cache-mib` mostrada en la medición es una referencia práctica para servir un MoE de 56 mil millones de parámetros totales con una GPU de 8 GB y memoria RAM abundante.
- Base de comparación para experimentos futuros sobre tablas n-gram: al ser un tensor aislado y sustituible, permite probar otras cuantizaciones de tabla sin alterar el cuerpo y sin re-calibrar la imatrix heredada.
- Test de regresión de runners de llama.cpp: los conteos 470/570 en el brazo servido y 469/570 en el híbrido, con 526/570 de acuerdo de letra elegida y 0/570 de entradas top-N ausentes, sirven como referencia reproducible con banderas de servidor concretas.

## Benchmarks y rendimiento

Única medición publicada: proxy de MMLU de 570 preguntas, 10 preguntas por asignatura, 5-shot, elección de letra greedy, en una RTX 3070 de 8 GB, sin bloqueo de reloj, configurada con `-c 8192 --cpu-moe --moe-cache-mib 4000`.

| Brazo | Tabla n-gram | Aciertos | Proxy MMLU | Log-prob medio de la respuesta correcta |
|---|---|---:|---:|---:|
| Servido `AD-IQ2-Quality-v3` | Q2_0 (unos 2,25 bits) | 470/570 | 82,46 % | -0,4789 |
| Este híbrido | IQ4_NL (unos 4,5 bits) | 469/570 | 82,28 % | -0,4847 |

- Diferencia emparejada (híbrido menos servido): -0,18 puntos; IC 95 % [-2,27, +1,92]; McNemar exacto p = 1,0.
- Preguntas discordantes: solo híbrido correcto 18, solo servido correcto 19.
- Acuerdo de letra elegida entre brazos: 526/570 (92,3 %).
- Diferencia emparejada de log-probabilidad media: -0,0059 (secundaria, no decisiva).
- Entradas top-N ausentes: 0/570 en ambos brazos.
- Veredicto mecánico: `TABLE_NEUTRE` según las reglas congeladas antes de medir; el IC 95 % cae íntegro dentro del margen +/-3 puntos pre-registrado.

No se midió throughput: el ejecutor no tenía bloqueo de reloj y las duraciones publicadas no son cifras de rendimiento. No hay benchmarks de código, contexto largo, razonamiento o generación libre.

## Requisitos de hardware

- Tamaño en disco del híbrido: 27,09 GiB (29.089.894.880 bytes) repartidos en dos shards; el repo completo ocupa 29,1 GB. El servido original ocupa menos porque su tabla Q2_0 pesa unos 5,36 GiB frente a 10,73 GiB.
- VRAM estimada para inferencia: no disponible. La única configuración publicada es offload del MoE a CPU con `--cpu-moe --moe-cache-mib 4000`, lo que reduce la VRAM necesaria, pero no se publicó el pico de memoria.
- GPU utilizada en la medición: una RTX 3070 de 8 GB, con el MoE ejecutándose en CPU.
- GPU recomendadas: no disponible.
- Despliegue: `llama.cpp` (librería declarada) y servidores compatibles con endpoints; no consta despliegue en vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; no se midieron y el autor advierte de que la tabla Q4 más grande exigiría una medición separada del coste de servicio.
- Ambos shards son obligatorios: forman un único GGUF dividido y el modelo no carga con uno solo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en proxy MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este híbrido (cuerpo IQ2 + tabla IQ4_NL) | 56,38 B totales | no disponible | 82,28 % | Apache 2.0 | Hugging Face, artefacto de investigación |
| AtomicChat `AD-IQ2-Quality-v3` | 56,38 B totales | no disponible | 82,46 % | Apache 2.0 | Hugging Face |
| AtomicChat `AD-Q4-Quality` | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (solo se usa su shard 2) |
| Qwen/Qwen4-35B-A3B (base) | 35 B activos según nombre; 56,38 B de pesos en metadatos | no disponible | no disponible | Apache 2.0 | Hugging Face |

Comparativa con modelos de otras familias de la misma categoría (MoE de 35-60 B totales): no disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigación, no una distribución oficial de Qwen ni de AtomicChat y no es un fichero adoptado para servicio. El propio autor lo excluye como recomendación de producto.
- La medición cubre solo opción múltiple de conocimiento general en un proxy de 570 preguntas; no evalúa código, contexto largo, razonamiento ni generación libre. Muestras de este tamaño no permiten descartar diferencias de calidad de forma específica fuera de ese margen.
- No se midió throughput ni latencia. La tabla IQ4_NL añade unos 5,37 GiB sobre la variante servida, por lo que el coste de servicio debe evaluarse por separado antes de cualquier uso prolongado.
- La metadata de calibración (imatrix) proviene del shard 1 de la cuantización del cuerpo y se hereda sin cambios; no hay calibración específica para la tabla nueva.
- Los idiomas soportados no están declarados en la información disponible.
- Sesgos conocidos del modelo base: no disponibles.
- Riesgo de alucinación: no evaluado en la medición publicada.
- Descargas y likes en el momento de la consulta: 0. La adopción es nula y no hay comunidad verificando el artefacto.
- Licencia: Apache 2.0, permisiva para uso comercial, con atribución a Alibaba Cloud (Qwen4-35B-A3B) y a AtomicChat (cuantizaciones). El repositorio no está afiliado ni respaldado por esos proyectos.
- El fichero requiere los dos shards y la comprobación de `SHA256SUMS`; un shard corrupto o emparejado con el del fichero servido produce una carga inválida en tiempo de ejecución del tensor.

## Enlaces

- Hugging Face: https://huggingface.co/cheurteen/Qwen4-35B-A3B-Experimental-Q11-Hybrid-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de origen: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-GGUF
- Datasets de registros del autor:
  - https://huggingface.co/datasets/Cheurteen/bonsai2-information-cliff-records
  - https://huggingface.co/datasets/Cheurteen/bonsai2-ternary-subbit-records
  - https://huggingface.co/datasets/Cheurteen/bonsai2-ternary-weight-editing-records
  - https://huggingface.co/datasets/Cheurteen/bonsai2-ternary-serving-records
  - https://huggingface.co/datasets/Cheurteen/bonsai2-subbit-artifacts
  - https://huggingface.co/datasets/Cheurteen/bonsai2-qwen4-records
  - https://huggingface.co/datasets/Cheurteen/bonsai2-campaign-records
