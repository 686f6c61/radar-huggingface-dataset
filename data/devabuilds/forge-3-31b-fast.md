# devabuilds/forge-3.31B-fast

## Resumen

Forge 3.31B es un modelo de clasificación de texto y decisión tipada, desarrollado por el usuario devabuilds como un fine-tune con poda estructural de Torchcast Decision 4B, que a su vez deriva de Qwen3.5-4B. El modelo lee un registro de texto junto con una pregunta y devuelve una distribución de probabilidad sobre las respuestas permitidas: decisiones binarias (sí/no), categóricas y ordenadas. Cuenta con 3.307.866.304 parámetros aprendidos y se distribuye en formato safetensors (BF16 para los pesos del decodificador y FP32 para la capa de lectura), con un tamaño de repositorio de 6,6 GB.

Su relevancia reside en el enfoque de compresión: se eliminaron 8 de 32 bloques del modelo base mediante medición de deriva por bloques, se omitieron la visión y la cabeza de salida de vocabulario completo, y se aplicaron dos adaptadores LoRA de rango 16 sobre los cuatro bloques supervivientes, promediados y fusionados en el decodificador BF16. El resultado es un modelo de decisión especializado con latencia media de 36,08 ms y p95 de 130,29 ms en una A100 PCIe de 40 GB, orientado a aplicaciones de enrutamiento y clasificación con salida calibrada.

La arquitectura combina atención completa bidireccional sobre el prompt con atención lineal direccional, y la capa final optimizada calcula únicamente la consulta de decisión. La licencia es Apache 2.0, aunque el modelo base impone atribuciones adicionales a Qwen y Torchcast AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención completa bidireccional y atención lineal direccional; decodificador BF16 con capa de lectura de decisión optimizada |
| Parametros totales | 3.307.866.304 parámetros aprendidos (3.307.799.744 valores BF16 + 66.560 valores FP32 de lectura) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | No disponible (sin cuantización entera; pesos en BF16 y lectura en FP32) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (con avisos adicionales de Qwen y Torchcast) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Torchcast Decision 4B, un fine-tune de decisión de Qwen3.5-4B. Se midió la deriva por bloques sobre 32 ejemplos de entrenamiento y se eliminaron 8 de los 32 bloques del modelo base. La exportación omite la torre de visión y la cabeza de salida de vocabulario completo, reteniendo la tabla de embeddings de entrada de texto completa y todos los canales feed-forward de las capas supervivientes.

Sobre los cuatro bloques finales supervivientes se entrenaron dos actualizaciones LoRA de rango 16, cada una con 1.982.464 valores entrenables. Una utilizó 2.048 ejemplos con una tasa de muestreo sintético del 25%; la otra utilizó 2.560 ejemplos de DecisionBank. Los cambios efectivos de pesos se promediaron y se fusionaron en el decodificador BF16. Como innovación destacable, la atención completa lee el prompt en ambas direcciones mientras que la atención lineal permanece direccional, y la capa final optimizada calcula solo la consulta de decisión, reduciendo el coste de inferencia.

## Capacidades

- Clasificación y decisión tipada: devuelve una probabilidad por cada opción permitida en decisiones sí/no, categóricas y ordenadas.
- Enrutamiento de consultas: asigna un registro de texto a una categoría de un menú de opciones (por ejemplo, equipo de atención al cliente).
- Salida calibrada: proporciona mapas de probabilidad utilizables para umbrales de confianza.
- Procesamiento de registros largos: ventana de 16.384 tokens, aunque con pérdida de evidencia en el centro en registros muy largos.
- Menús grandes: soporta menús de más de 26 opciones mediante varias pasadas.
- Relectura con reordenación: la política de servicio por defecto reordena el menú y agrupa probabilidades con media geométrica normalizada cuando la confianza es inferior a 0,70.
- No soporta generación de explicaciones, procesamiento de imágenes ni representaciones de tokens de propósito general.
- No es compatible con pipelines de generación genéricos ni con servidores solo causales.

## Casos de uso

- Enrutamiento de tickets de atención al cliente: el modelo recibe el texto del ticket y un menú de equipos (devoluciones, envíos, facturación) y devuelve la probabilidad de cada destino, permitiendo automatizar la asignación con umbrales de confianza.
- Moderación de contenido binaria: con decisiones sí/no y un piso de confianza de 0,801, se usa para filtrar publicaciones o comentarios según políticas definidas.
- Clasificación de documentos en pipelines de back office: categorización de correos, formularios o solicitudes en un conjunto cerrado de etiquetas con salida probabilística para revisión humana de los casos dudosos.
- Evaluación de riesgo ordenada: las decisiones ordenadas permiten asignar niveles (bajo, medio, alto) a solicitudes o transacciones, aprovechando la naturaleza ordinal de la salida.
- Control de calidad en producción: al devolver probabilidades calibradas (Brier 0,09536, ECE10 0,01739 en JevBench), se puede monitorizar la calibración y derivar alertas cuando la confianza cae por debajo de umbrales.
- Enrutamiento de consultas en asistentes con herramientas: el modelo decide qué herramienta o flujo activar antes de invocar un LLM generativo, reduciendo coste y latencia en la fase de decisión.
- Clasificación de soporte técnico multietiqueta mediante menús amplios: con menús de más de 26 opciones el modelo realiza varias pasadas, adecuado para taxonomías extensas de incidencias.

## Benchmarks y rendimiento

Los resultados publicados corresponden al panel público de JevBench, que el autor advierte que es in-sample (más de 273 configuraciones exploradas sobre los mismos 231 ítems). No hay puntuación sellada ni reclamación de leaderboard.

| Modelo | JevBench in-sample | Brier | ECE10 | Media ms | p95 ms | OpenDecisions |
|---|---:|---:|---:|---:|---:|---:|
| Forge 3.31B | 217/231 | 0.09536 | 0.01739 | 36.08 | 130.29 | 284/331 |
| Forge 1.99B | 213/231 | 0.12707 | 0.01441 | 26.32 | 92.62 | 264/331 |

Los recuentos de aciertos usan decisiones exactas en el panel público de JevBench. Brier es la media de la suma de errores cuadrados sobre todas las opciones. ECE usa la confianza de la etiqueta superior con diez bins. Las métricas de probabilidad y los tiempos corresponden al panel in-sample de JevBench. La latencia incluye preprocesamiento e inferencia sincronizada de una petición en caliente en una NVIDIA A100 PCIe de 40 GB, excluyendo inicialización y acceso a disco. Los registros de ejecución son 65181847_0 y 65181847_2.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 6,6 GB en BF16; se estima un consumo de VRAM en torno a 7-8 GB para pesos más overhead de activaciones y kernels, aunque no se publica una cifra oficial.
- GPU recomendadas: NVIDIA A100 PCIe de 40 GB es el entorno medido (latencia media 36,08 ms, p95 130,29 ms). No se publican mediciones en H100 ni en GPUs consumer.
- Cabe en GPU consumer: no disponible de forma explícita; por tamaño de pesos (6,6 GB) sería viable en GPUs con 8-12 GB de VRAM, pero no hay datos medidos.
- Opciones de despliegue: inferencia offline mediante el script `standalone.py` incluido en el repositorio, que lee JSON Lines y emite un ID y un mapa de probabilidades por registro. Requiere Python 3.12, PyTorch 2.5.1 con CUDA 12.1, Transformers 5.18.0, Accelerate 1.15.0, safetensors, tokenizers, Triton, flash-linear-attention y causal-conv1d. No es compatible con vLLM, llama.cpp, Ollama, TGI ni servidores causales genéricos.
- Latencia y throughput: latencia media de 36,08 ms y p95 de 130,29 ms por petición en caliente en A100 PCIe 40 GB; el throughput no está publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | JevBench in-sample | OpenDecisions | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Forge 3.31B | 3.307.866.304 | 16.384 | 217/231 | 284/331 | Apache 2.0 | Hugging Face (devabuilds/forge-3.31B-fast) |
| Forge 1.99B | No disponible | No disponible | 213/231 | 264/331 | No disponible | Referenciado en la model card de Forge 3.31B |
| Torchcast Decision 4B | No disponible | No disponible | No disponible | No disponible | No disponible | Hugging Face (torchcast-ai/torchcast-decision-4b) |
| Qwen3.5-4B | No disponible | No disponible | No disponible | No disponible | Apache 2.0 (según aviso del modelo) | Hugging Face (Qwen/Qwen3.5-4B) |

Los datos de Forge 1.99B, Torchcast Decision 4B y Qwen3.5-4B no están publicados en la información disponible salvo los resultados de Forge 1.99B en JevBench y OpenDecisions.

## Limitaciones y advertencias

- Los resultados de JevBench son in-sample: más de 273 configuraciones se exploraron sobre los mismos 231 ítems, por lo que describen rendimiento de desarrollo y no una evaluación sellada.
- Los 331 ítems de transferencia de OpenDecisions también fueron inspeccionados; el modelo más pequeño pierde más precisión allí de lo que sugiere JevBench.
- El modelo invierte el orden de las opciones de elección y aplica temperatura 0,9, piso de confianza sí/no de 0,801, potencia 0,4 y bonus logarítmico de 0,5 sobre la opción líder para remodelar las probabilidades.
- La política por defecto relee con otro orden de menú y agrupa probabilidades por media geométrica normalizada cuando la confianza es inferior a 0,70; esto ocurrió en 11 de las 231 preguntas de desarrollo.
- Los menús de más de 26 opciones pueden requerir varias pasadas.
- Los registros muy largos pueden perder evidencia en el centro del estado bajo el presupuesto de 16.384 tokens.
- El orden de las opciones, los cambios de dominio y las transformaciones de confianza pueden afectar materialmente a los resultados; se recomienda validar precisión y calibración en ejemplos nuevos del dominio previsto.
- No puede generar explicaciones, procesar imágenes ni proporcionar representaciones de tokens de propósito general.
- Los datos de entrenamiento no se incluyen; los conjuntos de datos fuente tienen sus propios términos.
- Torchcast AI, Qwen y Alibaba Cloud no respaldan esta obra derivada.
- El modelo es solo en inglés.
- Requiere revisar el código Python incluido antes de ejecutarlo; la inferencia se ejecuta offline.

## Enlaces

- Hugging Face: https://huggingface.co/devabuilds/forge-3.31B-fast
- Modelo base Torchcast Decision 4B: https://huggingface.co/torchcast-ai/torchcast-decision-4b/tree/492bfb19662f3c6e601cc9c4bd2911ac95609ed4
- Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Dataset DecisionBank: https://huggingface.co/datasets/jgeuter/DecisionBank/tree/fbeee67758966fe78bfb008b28fc771924c0bc71
- JevBench (panel público): https://github.com/fstandhartinger/jevbench/tree/609a664e81f46e03731600bd7bd9f1b7a61257c5/datasets/public
