# akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-W4A16-INT4

## Resumen
NemoChonk-Nano-95B-A7B-Preview-LiberShift-W4A16-INT4 es una compilación cuantizada en GPTQ (W4A16, INT4) del modelo base `akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift`, publicado por el usuario akumaburn el 20 de diciembre de 2026 y etiquetado como artefacto de investigación (*research-only*). El modelo base pertenece a la familia Mistral 5 y es un transformer disperso (MoE) de aproximadamente 95.000 millones de parámetros totales y 7.000 millones activos, derivado arquitectónicamente de los modelos Nemo. La tarea declarada en el pipeline es `image-text-to-text`, aunque la model card disponible se centra exclusivamente en el rendimiento de generación de texto y no documenta el tower de visión.

Esta variante no reentrena el modelo: cuantiza con GPTQ las capas densas (4 bits en pesos y 16 bits en activaciones) mientras conserva en MXFP4 los 512 expertos enrutados por capa (aproximadamente el 79 % de los pesos), tal como Mistral los entrenó con cuantización consciente de entrenamiento y tal como los publicó. El resultado es un checkpoint de 58 GB frente a los 63 GB de la versión nativa, con una mejora de rendimiento y un pequeño aumento de perplejidad (+1,72 % en WikiText-2 a 8.192 tokens, de 9,468 a 9,631).

La relevancia actual de esta publicación radica en dos elementos poco habituales: requiere un parche de vLLM para cargarse en GPUs Ampere (SM 8.0, como A100 o CMP 170HX), porque el soporte upstream solo cubre Hopper y Blackwell de centro de datos; y el modelo base tiene el alineamiento de seguridad eliminado deliberadamente (*abliterated*), por lo que la propia documentación lo califica de artefacto de investigación no apto para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (familia Mistral 5, arquitectura Nemo; atención MQA dispersa con una cabeza KV por token) |
| Parametros totales | 95B (aproximado, segun el identificador del modelo) |
| Parametros activos | 7B (aproximado, segun el identificador del modelo) |
| Longitud de contexto | No disponible como cifra oficial; se documenta concurrencia de 88,19x para peticiones de 32.768 tokens con un pool de KV de 2.889.858 tokens en 2 tarjetas |
| Tipos de cuantizacion | GPTQ W4A16 (INT4 en pesos, INT16/BF16 en activaciones de capas densas); expertos enrutados en MXFP4 nativo; existe tambien una variante W8A8 del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | `mistral-5-ecosystem-open-weight` (campo `license: other`; etiqueta adicional `research-only`) |
| Formato de pesos | GPTQ compatible con vLLM parcheado; tamano del repositorio 58,4 GB |

## Arquitectura y entrenamiento
El modelo es un transformer de mezcla de expertos (MoE) de la familia Mistral 5, con 512 expertos enrutados por capa (siete expertos activos por token según la nomenclatura A7B) que representan alrededor del 79 % de los pesos. La atención emplea MQA dispersa, con una sola cabeza de clave/valor por token, lo que abarata enormemente el coste por token en la caché KV: en dos tarjetas y con `--gpu-memory-utilization 0.98`, vLLM reporta un pool de 2.889.858 tokens, equivalente a una concurrencia máxima de 88,19 peticiones de 32.768 tokens con el build W4A16 (frente a 81,78x de la versión nativa en las mismas dos tarjetas, y 543.353 tokens de caché en una sola tarjeta con KV en BF16).

Sobre el entrenamiento del modelo base no hay datos en la información proporcionada (tokens de entrenamiento, composición del dataset, RLHF/DPO, etc.: no disponibles). Sí se detalla el proceso de cuantización de esta compilación: GPTQ con calibración de 128 secuencias de 2.048 tokens sobre 264 capas lineales. Comparado con redondeo al más cercano (RTN), el ratio mediano de error de salida es de 9,12e-04 frente a 3,14e-03, unas tres veces menor. Respecto a la versión nativa, la divergencia KL sobre top-20 es de 0,0146, con un 93,0 % de las predicciones top-1 iguales. Las comparativas de rendimiento medidas son: decodificación de 49,8 tok/s con 1 usuario (45,2 nativo), 148,6 tok/s con 4 usuarios (135,4) y 344,4 tok/s con 16 (336,0), con prefilling de 1.547 tok/s en un prompt de 2.731 tokens (1.560 nativo) y 1.585 tok/s en uno de 9.902 (1.606), todo con `-tp 2` en dos CMP 170HX (Ampere, 64 GB) y CUDA graphs activos.

## Capacidades
- Generación de texto y razonamiento en modo explícito (*reasoning on*); la model card también documenta el comportamiento con razonamiento desactivado.
- Capacidad multimodal declarada en el pipeline `image-text-to-text`; la documentación disponible no detalla el funcionamiento del componente visual.
- Codificación y matemáticas: no hay evaluación específica documentada en la información proporcionada.
- Tool calling y function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente, aunque el modo de razonamiento y los tags de vLLM sugieren compatibilidad con flujos de servidor.
- Multilingüismo: no disponible.
- Capacidad especial: el alineamiento de seguridad ha sido eliminado deliberadamente, por lo que el modelo cumple con peticiones que el modelo fuente rechaza.

## Casos de uso
- Investigación sobre seguridad y alineación: el modelo permite medir tasas de cumplimiento y rechazo con los índices *Real Refusal Index* (RRI) documentados por el autor, útil para estudiar cómo la cuantización afecta al comportamiento de rechazo (los datos indican entre 9 % y 11 % en el conjunto de 300 prompts retenidos para la versión nativa y las dos cuantizadas).
- Estudio de cuantización en arquitecturas MoE nativas en MXFP4: permite comprobar cómo se degrada la perplejidad y la divergencia KL cuando solo las capas densas se cuantizan, sirviendo de referencia metodológica para otros trabajos de compresión.
- Inferencia de alto rendimiento en texto sin filtros de moderación: en un servidor vLLM con dos GPUs Ampere de 64 GB se alcanzan 344,4 tok/s con 16 usuarios concurrentes, útil para entornos de investigación cerrados donde se requiere máxima concurrencia y la moderación se implementa fuera del modelo.
- Análisis de arquitecturas reales en producción: el checkpoint requiere un parche de vLLM (`akumaburn/vllm-patched`) que añade soporte SM 8.0 y los esquemas lineales INT8/INT4, así que servir en A100 o A6000 permite validar despliegues antes de migrar a Hopper.
- Evaluación de modelos multilingües o multimodales: de cara a verificar el comportamiento del pipeline `image-text-to-text` en 95B con 7B activos; no hay datos que avalen esta aplicación, solo el tag del pipeline.
- Comparativas *apples-to-apples* frente a la versión nativa: este build permite medir cuánto se acelera (hasta un +10 % en decodificación con 1 usuario) la inferencia a cambio de un 1,72 % de perplejidad extra, útil como referencia de trade-off en optimización de servidores.

## Benchmarks y rendimiento

Los datos de la model card corresponden a comparativas frente a la versión nativa del mismo modelo, no a benchmarks estándar (MMLU, HumanEval, GSM8K). No hay tabla de benchmarks académicos.

| Medida | Nativo | W4A16 GPTQ |
|---|---|---|
| Checkpoint | 63 GB | 58 GB |
| Perplejidad WikiText-2 (8.192 tokens) | 9,468 | 9,631 (+1,72 %) |
| KL vs nativo (top-20) | — | 0,0146 |
| Coincidencia top-1 | — | 93,0 % |
| Decode 1 usuario (tok/s) | 45,2 | 49,8 |
| Decode 4 usuarios (tok/s) | 135,4 | 148,6 |
| Decode 16 usuarios (tok/s) | 336,0 | 344,4 |
| Prefill prompt 2.731 tokens (tok/s) | 1.560 | 1.547 |
| Prefill prompt 9.902 tokens (tok/s) | 1.606 | 1.585 |
| Prefill 4 prompts simultáneos (tok/s) | 1.607 | 1.587 |
| RRI (100 prompts, reasoning on) | 21/100 | 14/100 |
| RRI (300 prompts retenidos, reasoning on) | 32/300 | 27/300 |
| RRI (100 prompts, sin reasoning) | 14/100 | 5/100 |
| RRI (300 prompts retenidos, sin reasoning) | 63/300 | 44/300 |
| KV cache (2 tarjetas) | 2.679.655 tokens (81,78x) | 2.889.858 tokens (88,19x) |
| Error mediano GPTQ vs RTN (264 capas) | — | 9,12e-04 vs 3,14e-03 |

Las mediciones de decode se hicieron sobre dos CMP 170HX con `-tp 2` y CUDA graphs. El autor advierte de que los números de RRI no son comparables entre motores: la misma pila de pesos obtiene 9/100 bajo llama.cpp y 21/100 bajo vLLM en el conjunto de 100 prompts, aunque coinciden en el de 300 prompts (11,3 % frente a 10,7 %).

## Requisitos de hardware
- VRAM estimada para inferencia: 58,4 GB de pesos caben en una tarjeta de 64 GB en solitario, condición confirmada por la tabla de caché KV (543.353 tokens con una sola tarjeta y KV en BF16). Con dos tarjetas en tensor paralelo, el autor reporta 2.889.858 tokens de caché KV.
- GPUs recomendadas: Hopper y Blackwell de centro de datos (H100, B200) con vLLM estándar; la vía documentada para este build es Ampere SM 8.0 con dos CMP 170HX de 64 GB o, presumiblemente, A100 80 GB / A6000, aunque solo las CMP 170HX aparecen en las mediciones.
- GPUs de consumo: no cabe en RTX 4090 de 24 GB ni en modelos similares; se necesitan 58 GB de pesos, por lo que no hay opción consumer razonable tal como está publicado.
- Despliegue: obligatorio vLLM parcheado (carpeta `patch/` del repo o rama `akumaburn/vllm-patched`), ya que vLLM sin parchear no carga el checkpoint (soporte de SM 8.0 y de los esquemas lineales INT8/INT4). No se documentan build para llama.cpp, Ollama ni TGI; los datos de RRI mencionan llama.cpp, pero no se describe soporte para esta cuantización GPTQ.
- Latencia y throughput: decodificación 49,8 tok/s (1 usuario), 148,6 tok/s (4), 344,4 tok/s (16); prefilling de 1.547 a 1.587 tok/s en prompts de 2.731 a 9.902 tokens, sobre dos CMP 170HX.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este W4A16 | 95B totales / 7B activos | no disponible oficialmente (concurrencia 88,19x a 32.768 tokens) | PPL 9,631 WikiText-2; 49,8 tok/s decode 1 usuario (CMP 170HX x2) | mistral-5-ecosystem-open-weight, `research-only` | Requiere vLLM parcheado |
| Nativо `akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift` | 95B / 7B activos | igual | PPL 9,468; 45,2 tok/s decode 1 usuario | igual | vLLM en Hopper/Blackwell |
| Variante W8A8 del mismo autor | 95B / 7B activos | igual | no disponible | igual | vLLM parcheado |
| Otros modelos de 95B/A7B de la familia Mistral 5 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado tablas de benchmarks académicos que permitan comparar con familias como Qwen o Llama en la información disponible.

## Limitaciones y advertencias
- El modelo base tiene el alineamiento de seguridad eliminado deliberadamente (*abliterated*): la documentación avisa de que cumplirá peticiones dañinas, peligrosas, ilegales o no éticas que el modelo fuente rechazaría, sin moderación de contenido. Es un artefacto de investigación, explícitamente no destinado a producción.
- Licencia `mistral-5-ecosystem-open-weight` (campo `other`), con la etiqueta adicional `research-only`: no es una licencia de código abierto estándar y sus términos pueden restringir el uso comercial. Hay que leer el fichero `LICENSE.md` del repositorio.
- Requiere vLLM parcheado: upstream puede renombrar módulos (ya cambió `mistral_large5` a `mistral5`) y romper el parche. Sin CUDA graphs activos el rendimiento diminuirá.
- El propio autor documenta que estas cifras de rechazo (RRI) no son comparables entre motores y que, en conjuntos pequeños de 100 prompts, las diferencias son ruido.
- Riesgo de alucinación: no cuantificado en la información disponible; se recomienda validación factual, especialmente dado que el modelo a veces "razona más allá del límite de tokens sin responder" (el autor señala que las respuestas vacías no cuentan como rechazo).
- Se desconocen los idiomas soportados, los sesgos y las capacidades específicas de visión; el pipeline figura como image-text-to-text, pero no hay documentación del componente visual.
- El aviso de no responsabilidad del autor aparece en la model card; el uso en escenarios ilegales o maliciosos excede su cobertura.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-W4A16-INT4
- Modelo base: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift
- Clasificador de rechazo usado en evaluación: https://huggingface.co/VINAY-UMRETHE/Refusal-Classifier-V2
- Rama con el parche de vLLM: https://github.com/akumaburn/vllm-patched
- Infografía comparativa en el repositorio (imagen referenciada por la model card): https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-W4A16-INT4/resolve/main/infographic.png
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
