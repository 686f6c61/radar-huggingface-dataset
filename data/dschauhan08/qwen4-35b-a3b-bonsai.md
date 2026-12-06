# dschauhan08/qwen4-35b-a3b-bonsai

## Resumen

Qwen4-35B-A3B-bonsai es una conversión cuantizada del modelo Qwen4-35B-A3B, publicada por el usuario dschauhan08 en Hugging Face. Se trata de un artefacto de cuantización PTQ (post-training quantization) que aplica una técnica propia denominada "Rotated Block-Hessian GPTQ" con calibración mediante imatrix, orientada a reducir drásticamente el peso del modelo original manteniendo un perfil de memoria controlado. El repositorio no contiene los pesos en BF16 originales, sino únicamente el resultado cuantizado junto con material de verificación.

El modelo base, Qwen4-35B-A3B, sigue la convención de nomenclatura de la familia Qwen para modelos Mixture-of-Experts: 35B indica los parámetros totales y A3B los parámetros activos por token, lo que lo sitúa en la categoría de MoE disperso de gran eficiencia. La cuantización apunta a un perfil denominado "sweet_spot_hybrid" con 2,034 bits por peso, un peso en RAM/VRAM de 8,9 GB y un componente PLE (probablemente "per-layer embedding" o módulo de expertos descargado a SSD) de 10,88 GB.

La relevancia de esta ficha es doble: por un lado documenta una técnica de cuantización agresiva (por debajo de 3 bits) sobre un MoE grande; por otro, advierte de que la información publicada es extremadamente escasa y de que el autor no ha facilitado licencia, idiomas ni pipeline. Cualquier evaluación de producción debe partir de esa base de incertidumbre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, segun nomenclatura del modelo base Qwen4-35B-A3B; detalles no disponibles |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | 3B (segun nombre del modelo base, sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PTQ1_0 con H_128 + imatrix Rotated Block-Hessian GPTQ + CD=2; 2,034 bpw |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 12,7 GB; el autor indica que no contiene pesos BF16 en bruto) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts con 35B parámetros totales y 3B activos por token, lo que implica enrutamiento disperso hacia un subconjunto de expertos en cada paso. La model card del artefacto cuantizado no describe la arquitectura interna del modelo original (número de capas, dimensión oculta, número de expertos, función de activación ni mecanismo de atención), por lo que esos datos deben consultarse en la ficha oficial de Qwen4-35B-A3B.

El proceso de conversión aplicado es una cuantización post-entrenamiento con las siguientes piezas declaradas por el autor: agrupación H_128 (bloques de 128), calibración con matriz de importancia (imatrix) de 633 entradas cargadas, GPTQ con rotación y Hessiano por bloques, y CD=2 (probablemente "column descent" o corrección de dos pasos). El resultado se empaqueta como PTQ1_0 a 2,034 bits por peso. El autor menciona además "pruebas formales SymPy/Lean 4" y "benchmarks 3D de expertos enrutados", pero no se aportan los resultados numéricos en la información disponible. No se documenta si el modelo base recibió RLHF, DPO u otro ajuste por preferencias.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, si bien la cuantización a 2,034 bpw puede degradar tareas de razonamiento de cadena larga.
- Capacidad de código y matemáticas: presumible en la familia Qwen, pero no verificada en esta conversión.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.
- Verificación formal: el autor incluye pruebas SymPy/Lean 4 como material de validación del proceso de cuantización, no como capacidad del modelo.

## Casos de uso

- Despliegue en hardware con VRAM limitada: el perfil "sweet_spot_hybrid" declara 8,9 GB en RAM/VRAM más 10,88 GB en SSD para el componente PLE, lo que permitiría ejecutar un MoE de 35B en una GPU de consumo de 12-16 GB con offload a disco, a costa de latencia.
- Experimentación en investigación sobre cuantización extrema: el artefacto sirve como referencia para estudiar el impacto de GPTQ rotado con imatrix a ~2 bits sobre un MoE, comparando con el modelo base en BF16.
- Prototipado de asistentes conversacionales en local: si el modelo base conserva sus capacidades, podría usarse para chat multi-turno en entornos sin conectividad, siempre que se valide la calidad tras la cuantización.
- Evaluación de pipelines de inferencia con offload: útil para probar configuraciones de llama.cpp, Ollama o vLLM con descarga de expertos a SSD y medir throughput real.
- Reproducibilidad de técnicas de PTQ: el repositorio incluye metadatos de calibración (633 entradas imatrix) que permiten reproducir o auditar el proceso de cuantización.
- Docencia sobre compresión de modelos: ejemplo práctico de cómo un MoE de 35B puede reducirse a un artefacto manejable para demostraciones en aula o laboratorio.
- No recomendado para producción crítica sin validación previa: la ausencia de licencia, benchmarks y pipeline hace inviable un despliegue comercial sin auditoría legal y técnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona "real 3D routed-expert benchmarks" y "ablation metrics" en la model card, pero no se incluyen cifras en el extracto proporcionado.

## Requisitos de hardware

- VRAM estimada: 8,9 GB para el núcleo en RAM/VRAM, más 10,88 GB en SSD para el componente PLE, según el perfil declarado por el autor.
- GPU recomendadas: no disponibles de forma oficial; por el perfil de memoria, una RTX 4090 (24 GB) o RTX 4080 (16 GB) podrían alojar el núcleo, con offload del PLE a NVMe.
- Cabe en GPU de consumo: sí, según el perfil declarado, en tarjetas de 12-16 GB o superiores con almacenamiento SSD rápido.
- Opciones de despliegue: no especificadas por el autor; el formato PTQ1_0 no es estándar, por lo que probablemente requiera el stack propio del cuantizador. No se confirma compatibilidad con llama.cpp, vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-bonsai (este) | 35B | 3B | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (base) | 35B | 3B | no disponible | no disponible | Referenciado en la model card |
| Alternativas MoE de ~30-40B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento del modelo base ni de alternativas en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución; requiere contacto con el autor o consulta de la ficha del modelo base.
- Idiomas no declarados: se desconoce si el modelo conserva el multilingüismo del base tras la cuantización.
- Cuantización a 2,034 bpw: pérdida de calidad esperable en razonamiento, matemáticas y código; el autor no publica métricas de degradación.
- Formato propietario PTQ1_0: probable incompatibilidad con herramientas estándar de inferencia; riesgo de dependencia del stack del autor.
- Sin benchmarks publicados: imposible validar el rendimiento real frente al modelo base.
- Riesgo de alucinación: inherente a los modelos generativos y potencialmente amplificado por la cuantización agresiva.
- Sesgos: no documentados; deben evaluarse empíricamente antes de cualquier uso en producción.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria; tratar como artefacto experimental.
- El autor declara explícitamente que no contiene pesos BF16, por lo que no sirve como fuente para recuantizar a otros formatos sin partir del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/dschauhan08/qwen4-35b-a3b-bonsai
- Modelo base referenciado: Qwen/Qwen4-35B-A3B (commit 849378c8db0d4537b7c6731738147378729d8920), sin URL directa en la información disponible.
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
