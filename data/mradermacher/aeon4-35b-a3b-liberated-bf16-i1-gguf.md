# mradermacher/AEON4-35B-A3B-LIBERATED-BF16-i1-GGUF

## Resumen

AEON4-35B-A3B-LIBERATED-BF16-i1-GGUF es un conjunto de cuantizaciones GGUF (generadas con imatrix por mradermacher) del modelo AEON4-35B-A3B-LIBERATED-BF16, un modelo MoE multimodal de la familia AEON-7/AEON4, con arquitectura derivada de Qwen4 MoE. El modelo tiene 56.376.690.560 parámetros totales según los metadatos del Hub (etiquetado comercialmente como "35B") y aproximadamente 3B parámetros activos por token, lo que lo sitúa en la categoría de MoE disperso de bajo coste de inferencia.

La variante "LIBERATED" indica que se ha aplicado una técnica de abliteration (eliminación de direcciones de rechazo) para retirar los mecanismos de negativa del modelo base, orientándolo a usos sin censura. El modelo declara soporte de razonamiento con etiquetas think, tool calling, capacidades multimodales (visión), contexto largo, decodificación especulativa con MTP (multi-token prediction) y despliegue en vLLM y hardware Blackwell (DGX Spark, GB10).

Es relevante ahora porque combina tres tendencias activas: MoE de bajo coste activo (~3B), multimodalidad con visión y un ecosistema de cuantizaciones GGUF listas para consumir en GPUs de consumo, con licencia Apache 2.0 y compatibilidad con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, derivada de Qwen4 MoE; multimodal con visión |
| Parametros totales | 56.376.690.560 (según metadatos del Hub; etiquetado como 35B) |
| Parametros activos | ~3B (según nomenclatura A3B) |
| Longitud de contexto | No disponible (etiqueta "long-context" sin cifra publicada) |
| Tipos de cuantizacion | GGUF i1/imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M (rango 20,1 GB a 41,6 GB); también cuantizaciones estáticas en repositorio hermano |
| Idiomas soportados | Inglés (en) según metadatos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); BF16 en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de la familia Qwen4 MoE, con 56.376.690.560 parámetros totales y aproximadamente 3B activos por token. La etiqueta "A3B" confirma la configuración de expertos dispersos. El modelo incorpora un componente de visión (mmproj) y etiquetas de "speculative-decoding", "mtp" (multi-token prediction) y "dflash", lo que indica soporte de decodificación especulativa para reducir latencia en generación autoregresiva. También se declara "blackwell" y "gb10", orientado a GPUs NVIDIA Blackwell.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. La variante "LIBERATED" implica una modificación post-entrenamiento mediante abliteration para eliminar direcciones de rechazo, sin que se publiquen detalles del procedimiento. La cuantización i1 de mradermacher usa imatrix (importance matrix) generada a partir del modelo BF16 base, lo que mejora la calidad de cuantizaciones de baja precisión frente a cuantizaciones estáticas.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think).
- Generación y análisis de código.
- Tool calling / function calling.
- Uso en agentes y razonamiento multi-paso (etiqueta "agentic").
- Capacidades multimodales con visión (entrada de imagen).
- Contexto largo (etiqueta "long-context", sin cifra publicada).
- Conversación multi-turno.
- Decodificación especulativa con MTP y dflash.
- Comportamiento sin censura (refusal-removed / uncensored).
- Idiomas: inglés (según metadatos; no hay datos de otros idiomas).

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto largo (etiqueta long-context) y tool calling para consultar sistemas internos, con la ventaja de que la variante liberada no rechaza peticiones legítimas de soporte.
- Generación de código en producción: el soporte de tool calling y modo agente permite integrarlo en pipelines de CI/CD para revisión de código, generación de tests y resolución de incidencias con acceso a herramientas.
- Agentes autónomos multi-paso: la combinación de razonamiento con etiquetas think, tool calling y comportamiento agentic lo hace adecuado para tareas que requieren planificación y ejecución iterativa.
- Análisis de documentos e imágenes: al ser multimodal con visión, puede extraer información de capturas, diagramas y documentos escaneados en flujos de automatización.
- Despliegue en hardware de consumo: las cuantizaciones GGUF desde 20,1 GB (IQ1_S) hasta 41,6 GB (Q5_K_M) permiten ejecutar el modelo en GPUs de consumo con llama.cpp u Ollama, algo inviable con el BF16 original.
- Investigación en seguridad y alineación: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin mecanismos de rechazo y evaluar riesgos de desalineación.
- Inferencia de bajo coste con MoE: con ~3B parámetros activos, el coste por token es bajo comparado con un denso de 35B, adecuado para servicios de alta concurrencia con vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre ~20 GB (IQ1_S, 20,1 GB) y ~42 GB (Q5_K_M, 41,6 GB) solo para pesos; añadir overhead de contexto KV y, si se usa visión, el mmproj.
- Cuantización recomendada por el autor: i1-Q4_K_M (36,7 GB, "fast, recommended") o i1-Q4_K_S (35,3 GB, "optimal size/speed/quality").
- GPUs recomendadas: A100 40/80 GB, H100, y hardware Blackwell (DGX Spark, GB10) según las etiquetas del modelo. En consumer, RTX 4090 (24 GB) solo admite las cuantizaciones más agresivas (IQ1/IQ2, ~20-24 GB) con contexto reducido; para Q4_K_M se necesita >36 GB, lo que exige dos GPUs o una GPU de 48 GB.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (etiqueta "vllm"), endpoints compatibles (etiqueta "endpoints_compatible").
- Latencia y throughput: no disponibles. La decodificación especulativa con MTP y dflash debería reducir latencia, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AEON4-35B-A3B-LIBERATED (este) | 56,4B (etiquetado 35B) | ~3B | no disponible | Apache 2.0 | GGUF en HF, BF16 base |
| Qwen4 MoE (familia base) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas MoE de ~30B activos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con modelos concretos; las alternativas de la misma categoría (MoE multimodal de ~35B con ~3B activos) no están identificadas en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored"/"refusal-removed": la abliteration elimina mecanismos de rechazo, lo que aumenta el riesgo de generar contenido dañino, ilegal o inseguro; no es apto para despliegues públicos sin filtros externos.
- Riesgo de alucinación: no hay benchmarks publicados que permitan estimar la fiabilidad; los modelos abliterated suelen degradar ligeramente la calidad en tareas de razonamiento.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está verificado.
- Longitud de contexto: la etiqueta "long-context" no especifica cifra; no se puede planificar capacidad de contexto sin datos adicionales.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y la modificación abliterated pueden implicar obligaciones de atribución y responsabilidad sobre el contenido generado.
- Tamaño real: los metadatos indican 56,4B parámetros, muy por encima de los 35B del nombre; los requisitos de VRAM deben calcularse sobre el tamaño real de los ficheros GGUF, no sobre la etiqueta comercial.
- Cuantizaciones IQ1/IQ2: el propio autor las marca como "for the desperate" o "very low quality"; no son adecuadas para producción.
- Visión: los ficheros mmproj están en el repositorio estático hermano, no en este; hay que descargarlos por separado.
- Fecha de creación (2026-12-16): modelo muy reciente, con escasa validación comunitaria (1 like, 3353 descargas).

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/mradermacher/AEON4-35B-A3B-LIBERATED-BF16-i1-GGUF
- Repositorio GGUF estático (incluye mmproj): https://huggingface.co/mradermacher/AEON4-35B-A3B-LIBERATED-BF16-GGUF
- Modelo base BF16: https://huggingface.co/AEON-7/AEON4-35B-A3B-LIBERATED-BF16
- Página de descargas del autor: https://hf.tst.eu/model#AEON4-35B-A3B-LIBERATED-BF16-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
