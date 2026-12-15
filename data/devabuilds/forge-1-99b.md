# devabuilds/forge-1.99B

## Resumen

Forge 1.99B es un modelo de clasificación de texto derivado de Torchcast Decision 4B (a su vez un fine-tune de decisión sobre Qwen3.5-4B), desarrollado por el usuario devabuilds. No es un modelo generativo: recibe un registro de texto junto con una pregunta y devuelve una distribución de probabilidad sobre un conjunto de respuestas permitidas, cubriendo decisiones binarias (sí/no), categóricas y ordenadas. El checkpoint contiene 1.990.677.184 parámetros aprendidos y se distribuye bajo licencia Apache 2.0.

El modelo se ha obtenido mediante poda estructural del padre: se eliminaron 8 de los 32 bloques del transformer, se redujo el ancho de las capas feed-forward con compuertas (de 9.216 a 4.608 canales por bloque superviviente) y se omitieron la torre de visión y la cabeza de salida sobre todo el vocabulario. El resultado es un artefacto especializado en "decisiones tipadas" con una ventana de contexto de 16.384 tokens y un presupuesto de inferencia muy reducido (26,32 ms de media en A100 PCIe 40 GB).

Su relevancia radica en el nicho: enrutamiento de peticiones, clasificación con umbral de confianza calibrado y decisiones estructuradas donde no se necesita generación libre. El autor advierte explícitamente de que las métricas publicadas son in-sample y de que la transferencia a datos nuevos (OpenDecisions) es peor de lo que sugiere el resultado en JevBench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención completa bidireccional y atención lineal direccional; 24 bloques (8 de 32 eliminados por poda) |
| Parametros totales | 1.990.677.184 (1.990.610.624 en BF16 + 66.560 en FP32 de readout) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | No disponible (el autor indica que no hay cuantización entera de pesos; pesos BF16 y readout FP32) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 para el decoder, FP32 para el readout) |

## Arquitectura y entrenamiento

El modelo parte de Torchcast Decision 4B, un fine-tune de decisión sobre Qwen3.5-4B. Sobre ese padre se aplicó una poda estructural en dos fases. Primero se midió la deriva de bloques en 32 ejemplos de entrenamiento y se eliminaron 8 de los 32 bloques. Después se entrenaron dos actualizaciones LoRA de rango 16 sobre los cuatro bloques supervivientes finales, cada una con 1.982.464 valores entrenables: una con 2.048 ejemplos y un 25% de muestreo sintético, y otra con 2.560 ejemplos de DecisionBank. Los cambios efectivos de peso se promediaron y se plegaron en el decoder BF16.

La segunda poda reduce el ancho de las capas feed-forward con compuertas a 4.608 de 9.216 canales en cada bloque superviviente, clasificando canales por varianza de activación multiplicada por la norma al cuadrado de la columna de salida. La contribución eliminada se reconstruyó mediante regresión ridge sobre tokens válidos de 96 prompts de entrenamiento, con penalización de 0,08 veces la diagonal media de la matriz de Gram. El tokenizador conserva 65.536 tokens BPE ordinarios más 33 tokens añadidos. No hubo actualización de gradiente después del recorte de ancho. La exportación omite la torre de visión y la cabeza de salida de vocabulario completo; la capa final optimizada calcula únicamente la consulta de decisión.

## Capacidades

- Clasificación de texto con salida probabilística sobre opciones permitidas.
- Decisiones binarias (sí/no), categóricas (selección entre criterios) y ordenadas.
- Lectura bidireccional del prompt en las capas de atención completa, lo que permite condicionar la decisión por el contexto completo del registro.
- Soporte de menús de opciones: las decisiones ordinarias requieren una sola pasada; los menús de más de 26 opciones pueden necesitar varias pasadas.
- Política de confianza integrada: temperatura 0,9, umbral de confianza sí/no de 0,801, exponente 0,4 y bonus logarítmico de 0,5 sobre la opción líder.
- No genera explicaciones, no procesa imágenes y no produce representaciones de tokens de propósito general utilizables.

## Casos de uso

- Enrutamiento de peticiones de soporte: el modelo recibe el texto del cliente y una pregunta de tipo "choice" con criterios (por ejemplo, devoluciones frente a envíos) y devuelve el mapa de probabilidades por equipo, integrándose en un pipeline de triaje sin necesidad de un LLM generativo.
- Moderación y filtrado binario: con la decisión sí/no y el umbral de confianza de 0,801, se puede construir un clasificador de aceptación/rechazo de contenido donde las peticiones por debajo del umbral se escalan a revisión humana.
- Clasificación de tickets con etiquetas ordenadas: para prioridades (baja, media, alta, crítica) el soporte de decisiones ordenadas permite mapear la probabilidad acumulada a un nivel de severidad.
- Enrutamiento de consultas en un asistente multi-herramienta: dado un mensaje y un menú de herramientas, el modelo selecciona la herramienta adecuada antes de invocar un modelo generativo, reduciendo coste y latencia en la primera etapa del pipeline.
- Validación de formularios y extracción de campos categóricos: a partir de un registro de texto libre, decidir entre valores permitidos de un campo (por ejemplo, tipo de incidencia) con una medida de confianza calibrada (ECE10 de 0,01441 en JevBench).
- Control de calidad en pipelines de datos: clasificar registros de entrenamiento o anotaciones según criterios predefinidos, aprovechando la ventana de 16.384 tokens para documentos largos y la lectura bidireccional del prompt.
- Evaluación de decisiones en entornos offline: el paquete incluye un script `standalone.py` que lee JSON Lines y emite un ID con el mapa de probabilidades, adecuado para procesos batch sin conexión.

## Benchmarks y rendimiento

Los resultados publicados son in-sample sobre el panel público de JevBench (231 ítems, más de 273 configuraciones exploradas) y sobre 331 ítems de transferencia de OpenDecisions. El autor advierte de que no hay puntuación sellada ni reclamación de leaderboard.

| Modelo | JevBench in-sample | Brier | ECE10 | Media ms | p95 ms | OpenDecisions |
|---|---:|---:|---:|---:|---:|---:|
| Forge 3.31B | 217/231 | 0,09536 | 0,01739 | 36,08 | 130,29 | 284/331 |
| Forge 1.99B | 213/231 | 0,12707 | 0,01441 | 26,32 | 92,62 | 264/331 |

Las latencias incluyen preprocesamiento e inferencia sincronizada para una petición en caliente sobre una NVIDIA A100 PCIe 40 GB, excluyendo inicialización y acceso a disco. Los registros de ejecución son 65181847_0 y 65181847_2.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB en BF16 para los pesos (1.990.610.624 valores BF16 más 66.560 valores FP32 de readout), más overhead de activaciones y buffers de atención lineal.
- GPU recomendadas: el entorno medido usa NVIDIA A100 PCIe 40 GB; por tamaño de pesos, cualquier GPU con 6-8 GB de VRAM en BF16 debería poder cargar el modelo.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 6-8 GB de VRAM en BF16 (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090). No se han publicado medidas en estas tarjetas.
- Opciones de despliegue: el autor indica que las pipelines genéricas de generación y los servidores solo causales no reproducen este readout; el despliegue previsto es el paquete `torchcast_decision` con `standalone.py` y el entorno medido (Python 3.12, PyTorch 2.5.1 con CUDA 12.1, Transformers 5.18.0, Accelerate 1.15.0, safetensors, tokenizers, Triton, flash-linear-attention, causal-conv1d). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 26,32 ms de media y 92,62 ms de p95 por petición en caliente en A100 PCIe 40 GB para el panel JevBench in-sample.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | JevBench in-sample | OpenDecisions | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Forge 1.99B | 1,99B | 16.384 | 213/231 | 264/331 | Apache 2.0 | Hugging Face (devabuilds/forge-1.99B) |
| Forge 3.31B | 3,31B | No disponible | 217/231 | 284/331 | No disponible | Referenciado en la model card de Forge 1.99B |
| Torchcast Decision 4B | 4B (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face (torchcast-ai/torchcast-decision-4b) |
| Qwen3.5-4B | 4B (base original) | No disponible | No disponible | No disponible | Apache 2.0 (según LICENSE-qwen) | Hugging Face (Qwen/Qwen3.5-4B) |

Forge 1.99B sacrifica 4 puntos de acierto en JevBench y 20 puntos en OpenDecisions frente a Forge 3.31B a cambio de menor latencia (26,32 ms frente a 36,08 ms de media) y menor huella de memoria. Frente a sus ancestros (Torchcast Decision 4B y Qwen3.5-4B) no hay métricas comparables publicadas en la información disponible.

## Limitaciones y advertencias

- Las métricas de JevBench son in-sample: más de 273 configuraciones se exploraron sobre los mismos 231 ítems, por lo que reflejan rendimiento de desarrollo y no generalización.
- Los 331 ítems de transferencia de OpenDecisions también fueron inspeccionados; el modelo pierde más precisión allí de lo que sugiere JevBench (264/331 frente a 284/331 de la variante 3.31B).
- El modelo invierte el orden de las opciones de elección; el orden de las opciones, los cambios de dominio y las transformaciones de confianza afectan materialmente a los resultados.
- No puede generar explicaciones, procesar imágenes ni proporcionar representaciones de tokens fiables de propósito general.
- Los registros muy largos pueden perder evidencia en la parte central del estado bajo el presupuesto de 16.384 tokens.
- Los menús de más de 26 opciones pueden requerir varias pasadas, con el coste de latencia asociado.
- Solo soporta inglés.
- El autor recomienda validar precisión y calibración en ejemplos nuevos del dominio previsto antes de usar en producción.
- Los datos de entrenamiento no se distribuyen; los datasets de origen tienen sus propios términos.
- Torchcast AI, Qwen y Alibaba Cloud no respaldan este derivado.
- El repositorio incluye código Python; el autor recomienda descargar el repositorio completo, verificar SHA256SUMS y revisar el código antes de ejecutarlo. La inferencia se ejecuta offline.
- No hay cuantización entera de pesos publicada, por lo que no se dispone de variantes GGUF o de menor precisión listas para usar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/devabuilds/forge-1.99B
- Modelo base Torchcast Decision 4B: https://huggingface.co/torchcast-ai/torchcast-decision-4b/tree/492bfb19662f3c6e601cc9c4bd2911ac95609ed4
- Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Dataset DecisionBank: https://huggingface.co/datasets/jgeuter/DecisionBank/tree/fbeee67758966fe78bfb008b28fc771924c0bc71
- Panel público JevBench: https://github.com/fstandhartinger/jevbench/tree/609a664e81f46e03731600bd7bd9f1b7a61257c5/datasets/public
