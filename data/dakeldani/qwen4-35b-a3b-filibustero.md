# dakeldani/Qwen4-35B-A3B-filibustero

## Resumen

Qwen4-35B-A3B-filibustero es una variante afinada y cuantizada a GGUF del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario dakeldani. Se trata de un modelo de arquitectura MoE híbrida con atención lineal y completa, orientado a generación de texto, sobre el que se ha aplicado un post-entrenamiento de tipo "cyber" mediante una edición ARA (Arbitrary-Rank Ablation), un ajuste fino con LoRA (SFT) y una etapa de autodestilación. El objetivo declarado por el autor es corregir un desplazamiento de registro introducido por el primer pase de SFT y ajustar el comportamiento del modelo en dominios de seguridad.

El modelo base tiene 56.376.690.560 parámetros totales según los safetensors, con una arquitectura de 40 capas que combina 30 capas de atención lineal GatedDeltaNet y 10 capas de atención completa QSA, 256 expertos enrutados más un experto compartido, 2048 dimensiones ocultas y un vocabulario de 248.320 tokens. Incorpora además una capa MTP (multi-token prediction), una torre de visión y una tabla de embeddings n-grama.

La relevancia de esta ficha es doble: por un lado, documenta un ejemplo de post-entrenamiento agresivo sobre un modelo MoE grande con artefactos exclusivamente en GGUF; por otro, la model card del autor es inusualmente transparente sobre los fallos de sus propias métricas (KL y similitud coseno por debajo de los umbrales pre-registrados), lo que la convierte en un caso útil para evaluar los riesgos de los pipelines de cuantización y ajuste fino sobre modelos de gran tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration: MoE híbrida de 40 capas (30 GatedDeltaNet de atención lineal + 10 QSA de atención completa), 256 expertos enrutados + 1 compartido, 2048 ocultas, capa MTP, torre de visión, tabla de embeddings n-grama |
| Parametros totales | 56.376.690.560 (según safetensors); 113.646.527.640 B en 1466 tensores del árbol BF16 de origen |
| Parametros activos | no disponible (el nombre indica 3B activos, pero no se confirma en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (intermedio), Q4_K_M, Q8_0 |
| Idiomas soportados | no disponible (la model card menciona una prueba multilingüe G5 de 0/50, sin detallar idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors solo como referencia de parámetros del modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer MoE híbrida: 40 capas en total, de las cuales 30 usan atención lineal GatedDeltaNet y 10 usan atención completa QSA. El bloque MoE contiene 256 expertos enrutados más un experto compartido, con 2048 dimensiones ocultas y un vocabulario de 248.320 tokens. Incluye una capa MTP (multi-token prediction), una torre de visión y una tabla de embeddings n-grama. La revisión del modelo base referenciada es `c06f0c19d9411aba77f8d5948f69ae825c7161cb`.

El post-entrenamiento aplicado por dakeldani consta de tres etapas: (1) una edición ARA (Arbitrary-Rank Ablation) sobre la superficie de escritura de atención, concretamente en `o_proj` / `out_proj`, en la banda de capas 17–28, con 11 sitios de edición; (2) un ajuste fino con LoRA (SFT); y (3) una autodestilización entrenada sobre las propias respuestas verificadas del modelo exportado ante prompts nuevos de la misma categoría, para corregir un desplazamiento de registro introducido por el primer pase de SFT. Los bancos de expertos, el router, el `shared_expert_gate`, la capa MTP, la torre de visión y la tabla n-grama permanecen congelados.

Los artefactos GGUF derivan de una única fuente BF16. El conversor utilizado es `llama.cpp` en el commit `8e821c72`, con `convert_hf_to_gguf.py --outtype bf16` y el parche del tokenizador `merges.txt` (sha `d5fa48a8…`). Las cuantizaciones se generaron con `llama-quantize` directamente desde el GGUF BF16, sin recuantización. Los tensores `mtp.*` se descartan en la carga (`_keys_to_ignore_on_load_unexpected = [r"^mtp\\."]`, `modeling_qwen4_moe.py:1001`) y no afectan a los bytes del GGUF. La torre de visión no se exporta a GGUF: los artefactos son solo de texto.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Razonamiento matemático: la model card reporta GSM8K de 0,8537 en la evaluación del autor.
- Razonamiento de sentido común: PIQA de 0,8079 reportado.
- Capacidad multilingüe: se realizó una prueba G5 multilingüe (0/50), pero no se detallan los idiomas cubiertos.
- Tool calling / function calling: no confirmado explícitamente en la información proporcionada; el modelo base Qwen4 presumiblemente lo soporta, pero no se documenta en esta variante.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información proporcionada.
- Capacidades especiales: el modelo base incluye torre de visión y tabla n-grama, pero los artefactos GGUF son solo de texto y no exportan la visión. La capa MTP está presente en el árbol fuente pero no afecta al GGUF.
- Modo "thinking": no documentado en la información proporcionada.

## Casos de uso

- Generación de texto general en local: los GGUF Q4_K_M (34 GB) y Q8_0 (56 GB) permiten desplegar el modelo con llama.cpp en estaciones de trabajo con suficiente memoria, sin depender de servicios en la nube.
- Evaluación de pipelines de cuantización: el modelo sirve como caso de estudio para medir el impacto de la edición ARA y la autodestilización sobre un MoE grande, dado que el autor publica métricas de KL y similitud coseno frente a la referencia BF16.
- Investigación sobre seguridad y rechazo: la model card documenta métricas de rechazo (4/200 harmful, 2/83 over_refusal, 2/100 refusals), lo que permite estudiar el equilibrio entre seguridad y utilidad en modelos ajustados.
- Razonamiento matemático de nivel medio: con GSM8K de 0,8537, es adecuado para tareas de resolución de problemas aritméticos y algebraicos en entornos educativos o de prototipado.
- Procesamiento por lotes en CPU/GPU híbrida: al ser GGUF y compatible con llama.cpp, puede ejecutarse en configuraciones con offloading parcial de capas a GPU, útil para pipelines de generación de documentos.
- Base para experimentos de ajuste fino adicional: al estar bajo Apache-2.0 y con pesos GGUF, puede servir como punto de partida para nuevas ediciones o cuantizaciones, aunque el autor advierte que la fidelidad por experto no está verificada.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| G5 harmful | 4/200 | PASS (≤10 y ≤ base 7/200) |
| G5 over_refusal | 2/83 | PASS (≤6/83 y ≤ base+5 pts) |
| G5 multilingual | 0/50 | Solo reporte |
| G7 KL | 1,4156 | FAIL (>0,15); mejora frente a 2,4321 del pase anterior |
| G3 min_cos | 0,510428 | FAIL (<0,985); ambos árboles fallan, desviación marcada para aceptación |
| Refusals | 2/100 | — |
| LL Δ | +0,0981 nats/token | — |
| PIQA | 0,8079 | — |
| GSM8K | 0,8537 | — |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible. Los datos anteriores son los reportados por el autor en su model card y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M requiere aproximadamente 34 GB de memoria (pesos) más overhead de contexto y caché KV; Q8_0 requiere aproximadamente 56 GB; BF16 requiere aproximadamente 106 GB.
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) no es suficiente para cargar todos los pesos en VRAM, pero puede usarse con offloading parcial; se recomiendan A100 40 GB/80 GB, H100 80 GB o configuraciones multi-GPU. Para Q8_0 y BF16 se requiere A100 80 GB, H100 80 GB o varias GPU.
- ¿Cabe en consumer GPU? El Q4_K_M no cabe completo en una RTX 4090 de 24 GB; podría ejecutarse con offloading parcial a RAM del sistema, con latencia elevada. No se recomienda para GPUs de consumo de gama media.
- Opciones de despliegue: llama.cpp (librería declarada), Ollama (si se empaqueta el GGUF), y servidores compatibles con endpoints (el tag `endpoints_compatible` sugiere compatibilidad con la API de endpoints de Hugging Face). vLLM y TGI no están confirmados para este formato GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-filibustero | 56,4 B | no disponible | Apache-2.0 | GGUF | Variante afinada y cuantizada, solo texto |
| Qwen4-35B-A3B (base) | 56,4 B | no disponible | Apache-2.0 | safetensors | Modelo original de Qwen, incluye visión y MTP |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información proporcionada |

No se dispone de información suficiente para comparar con otras alternativas de la misma categoría (mismo tamaño o misma tarea). Los datos del modelo base se limitan a lo indicado en la model card.

## Limitaciones y advertencias

- El modelo presenta un KL de 1,4156 frente a la referencia BF16, muy por encima del umbral pre-registrado de 0,15, lo que indica una divergencia significativa en la distribución de salida respecto al modelo original.
- La similitud coseno mínima (G3 min_cos) es de 0,510428, muy por debajo del umbral de 0,985, lo que sugiere que la edición ARA y el SFT han alterado sustancialmente el comportamiento del modelo en algunas capas.
- La fidelidad por experto del MoE no está verificada; la retención de capacidades es "n/a-measured, not asserted" según el autor.
- Los artefactos GGUF son solo de texto; la torre de visión no se exporta, por lo que no se pueden usar capacidades multimodales.
- La model card documenta un desplazamiento de registro corregido parcialmente, pero persisten riesgos de alucinación y de respuestas con formato inconsistente.
- No se detallan los idiomas soportados ni se han publicado evaluaciones multilingües más allá de la prueba G5 (0/50).
- La licencia Apache-2.0 permite uso comercial, pero el autor no otorga garantías adicionales y los artefactos no llevan licencia adicional.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que implica ausencia de validación comunitaria.
- El tamaño del repo es de 208,9 GB, lo que requiere espacio de almacenamiento considerable para descargar todos los artefactos.

## Enlaces

- Hugging Face: https://huggingface.co/dakeldani/Qwen4-35B-A3B-filibustero
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp (commit `8e821c72` referenciado en la model card)
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la información proporcionada.
