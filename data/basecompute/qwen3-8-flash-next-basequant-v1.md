# basecompute/Qwen3.8-Flash-Next-BaseQuant-V1

## Resumen

Qwen3.8-Flash-Next-BaseQuant-V1 es una compilación cuantizada del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario basecompute bajo el formato propietario `.base` para el motor de inferencia baseRT. No se trata de un modelo entrenado desde cero, sino de una redistribución optimizada del modelo original de Qwen (Alibaba) orientada a su despliegue en hardware con memoria unificada, concretamente en un Apple M3 Ultra con 96 GB o más.

El paquete contiene únicamente el modelo de lenguaje: no incluye la torre de visión ni la cabeza MTP (multi-token prediction) presentes en el modelo base. El bundle Medium ocupa 140,32 GB en disco, pero solo mantiene 81,43 GB de pesos residentes en la GPU; la diferencia corresponde a una tabla de embeddings n-gram por capa de 28,8 GB que se recoge desde memoria del host en lugar de residir en el dispositivo.

La relevancia de esta ficha radica en su enfoque: es una cuantización de alta fidelidad evaluada mediante divergencia KL frente al modelo en BF16 sobre 31.519 tokens de validación, con un resultado global de 0,00778 y cero cambios en el siguiente token codicioso respecto a BF16. No existe versión GGUF de esta compilación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la de Qwen/Qwen3.8-Flash-Next; no detallada en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion propietaria en formato `.base` (bundle Medium); no hay GGUF |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como `other` en el repo) |
| Formato de pesos | `.base` (bundle de baseRT); no safetensors, no GGUF |
| Tamano del repo | 140,3 GB |
| Pesos residentes en GPU | 81,43 GB (bundle Medium) |
| Version minima del motor | baseRT 0.5.4 o superior |
| Memoria unificada requerida | 96 GB o mas |
| Hardware de referencia | Apple M3 Ultra |

## Arquitectura y entrenamiento

Esta compilación no entrena el modelo: parte de los pesos de Qwen/Qwen3.8-Flash-Next y los transforma a un formato cuantizado propietario empaquetado como bundle `.base` para baseRT. El bundle incluye exclusivamente el modelo de lenguaje, excluyendo la torre de visión y la cabeza MTP del modelo original. La arquitectura interna del transformer subyacente (número de capas, dimensión oculta, tipo de atención, si es MoE o denso) no se detalla en la información disponible.

El aspecto técnico destacable es la gestión de memoria: el archivo en disco (140,32 GB) es mayor que la huella en GPU (81,43 GB) porque la tabla de embeddings n-gram por capa, de 28,8 GB, se recolecta desde memoria del host en lugar de mantenerse residente. La evaluación de fidelidad se realizó midiendo la divergencia KL de la distribución del siguiente token frente al modelo en BF16 sobre 58 prompts de diez categorías y 31.519 tokens puntuados, sin usar esos datos en la construcción del archivo. No se documentan datos de entrenamiento, composición del dataset ni fases de RLHF o DPO, ya que corresponden al modelo base y no a esta compilación.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo Qwen3.8-Flash-Next subyacente.
- Generación de código, incluida la categoría de coding agéntico evaluada en la validación de fidelidad.
- Razonamiento matemático y científico (categorías Math y Science evaluadas con divergencia KL de 0,00367 y 0,00437 respectivamente).
- Uso de herramientas (tool use), con divergencia KL de 0,00870 en la categoría correspondiente.
- Capacidad multilingüe (categoría Multilingual evaluada con divergencia KL de 0,00229, la más baja del conjunto).
- Manejo de contexto largo (categoría Long context evaluada con 2.048 tokens y divergencia de 0,01034).
- Sin visión: la torre de visión no está incluida en el bundle.
- Sin cabeza MTP: la decodificación especulativa multi-token del modelo original no está incluida.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo Apple Silicon de gama alta: el bundle está construido y medido en un M3 Ultra con 96 GB de memoria unificada, lo que permite ejecutar un modelo de gran tamaño en hardware de escritorio sin GPU dedicada, usando `basert serve` sobre el archivo `.base`.
- Asistentes de código en local: la categoría de coding agéntico muestra una divergencia KL de 0,01160 frente a BF16, lo que respalda su uso en tareas de generación y edición de código donde se requiere fidelidad alta respecto al modelo original.
- Razonamiento matemático y científico en entornos aislados: las categorías Math y Science presentan las divergencias más bajas (0,00367 y 0,00437), adecuadas para pipelines de resolución de problemas que no pueden enviar datos a la nube.
- Procesamiento multilingüe: la divergencia de 0,00229 en la categoría Multilingual indica que la cuantización preserva especialmente bien el comportamiento en otros idiomas, útil para traducción y análisis de documentos multilingües.
- Agentes con uso de herramientas: la categoría Tool use (0,00870) respalda su integración en flujos donde el modelo invoca funciones o APIs externas de forma iterativa.
- Análisis de documentos largos: la ventana de contexto larga evaluada permite procesar documentos extensos en local, con la salvedad de que la longitud exacta de contexto no se especifica en la información disponible.
- Investigación sobre cuantización: el bundle sirve como referencia para estudiar la fidelidad de cuantizaciones propietarias frente a GGUF, ya que la model card compara directamente con la build `UD-Q4_K_XL` de unsloth.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). El único dato de rendimiento es la divergencia KL de la distribución del siguiente token frente al modelo en BF16, sobre 31.519 tokens de validación:

| Categoria | Tokens | BaseQuant `.base` | unsloth `UD-Q4_K_XL` |
|---|---:|---:|---:|
| Agentic coding | 2.474 | 0,01160 | 0,01183 |
| Chat | 2.740 | 0,00664 | 0,00615 |
| Code | 2.883 | 0,01244 | 0,00864 |
| Long context | 2.048 | 0,01034 | 0,00964 |
| Math | 4.608 | 0,00367 | 0,00388 |
| Multilingual | 4.264 | 0,00229 | 0,00322 |
| Prose | 3.994 | 0,00973 | 0,00953 |
| Research | 1.801 | 0,01982 | 0,02816 |
| Science | 4.239 | 0,00437 | 0,00538 |
| Tool use | 2.468 | 0,00870 | 0,01126 |
| **Total** | **31.519** | **0,00778** | **0,00830** |

Sobre los 31.519 tokens, el bundle BaseQuant no cambia el siguiente token codicioso en ninguna ocasión respecto a BF16; la build `UD-Q4_K_XL` lo cambia una vez. No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- Memoria unificada: 96 GB o más (requisito explícito de la model card).
- Huella en GPU: 81,43 GB de pesos residentes para el bundle Medium.
- Disco: 140,32 GB para el archivo `.base`.
- Hardware de referencia: Apple M3 Ultra (construido y medido en esa máquina).
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el formato `.base` está diseñado para baseRT sobre memoria unificada, no para CUDA.
- Despliegue: exclusivamente mediante baseRT 0.5.4 o superior con el comando `basert serve ./Qwen3.8-Flash-Next-BaseQuant-V1-Medium.base`.
- vLLM, llama.cpp, Ollama, TGI: no compatibles, ya que no existe versión GGUF ni safetensors de esta compilación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Formato | Huella en GPU | Motor | Divergencia KL global | Licencia |
|---|---|---:|---|---:|---|
| Qwen3.8-Flash-Next-BaseQuant-V1 (Medium) | `.base` | 81,43 GB | baseRT | 0,00778 | qwen-community-1.0 |
| unsloth `UD-Q4_K_XL` (GGUF del mismo base) | GGUF | 81,8 GB | llama.cpp | 0,00830 | qwen-community-1.0 |
| Qwen/Qwen3.8-Flash-Next (BF16) | safetensors (presumible) | no disponible | no disponible | referencia (0) | qwen-community-1.0 |

La comparación directa disponible es con la cuantización GGUF de unsloth, que ocupa una huella en GPU prácticamente idéntica (81,8 GB frente a 81,43 GB) y obtiene una divergencia KL global ligeramente superior (0,00830 frente a 0,00778). Por categorías, el bundle BaseQuant es mejor en Agentic coding, Math, Multilingual, Research, Science y Tool use, mientras que la build GGUF de unsloth es mejor en Chat, Code, Long context y Prose. El modelo BF16 de referencia no tiene métricas publicadas en la información disponible.

## Limitaciones y advertencias

- Sin visión ni cabeza MTP: el bundle excluye la torre de visión y la cabeza de predicción multi-token, por lo que no puede realizar tareas multimodales ni aprovechar la decodificación especulativa del modelo original.
- Formato propietario: el archivo `.base` solo funciona con baseRT 0.5.4 o superior; no hay GGUF ni safetensors, lo que limita su uso a ese ecosistema y a hardware con memoria unificada.
- Requisito de hardware restrictivo: necesita 96 GB o más de memoria unificada y fue validado únicamente en un M3 Ultra; no hay datos de rendimiento en otras plataformas.
- Gestión de memoria dependiente del host: 28,8 GB de la tabla de embeddings n-gram se recogen desde memoria del host, lo que puede afectar a la latencia según el ancho de banda entre CPU y GPU.
- Licencia qwen-community-1.0: es necesario revisar sus términos para uso comercial, ya que el repo la etiqueta como `other`.
- Idiomas y contexto: la longitud exacta de contexto y la lista de idiomas soportados no se detallan en la información disponible.
- Sesgos y alucinación: no se documentan sesgos conocidos ni tasas de alucinación para esta compilación; los hereda del modelo base Qwen3.8-Flash-Next, sobre el que no se aportan datos.
- Adopción muy baja: 76 descargas y 0 likes en el momento de la consulta, sin validación independiente de las métricas de fidelidad publicadas por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/basecompute/Qwen3.8-Flash-Next-BaseQuant-V1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
