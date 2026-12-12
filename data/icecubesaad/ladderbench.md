# icecubesaad/ladderbench

## Resumen

LadderBench es un banco de pruebas de evaluación, no un modelo generativo. Lo desarrolla el usuario de Hugging Face `icecubesaad` y su propósito es medir si el ajuste fino (fine-tuning) de un modelo con razonamiento híbrido degrada el dial de esfuerzo de razonamiento (`reasoning_effort`) que el modelo base trae de fábrica. El repositorio se publica bajo licencia Apache 2.0 y se distribuye con la etiqueta de evaluación, aunque la model card lo describe como un paquete instalable mediante `pip install ladderbench` que se ejecuta contra cualquier servidor compatible con la API de OpenAI (vLLM, llama.cpp, Ollama).

El problema que aborda es concreto: los modelos híbridos de razonamiento exponen un contrato implícito en el que cada nivel de esfuerzo (xhigh, medium, low) corresponde a un punto predecible de precisión y coste en tokens. El ajuste fino puede romper ese contrato de cuatro maneras: colapso (el bloque de razonamiento vuelve vacío), aplanamiento (todos los niveles rinden igual), inversión (el nivel bajo consume más tokens que el alto) y desalineación (más esfuerzo no compra más precisión). LadderBench convierte esa comprobación en una orden única con veredicto: intacto, colapsado, aplanado, invertido o desalineado.

La model card documenta un estudio empírico sobre Qwen3.8-27B, un modelo de 27 000 millones de parámetros, licencia Apache 2.0 y arquitectura híbrida de razonamiento y visión, ajustado con LoRA (r=16) para triaje de incidentes de Kubernetes y servido en una NVIDIA H200 con vLLM. El repositorio incluye además conjuntos de sondas versionados (`core`, `incidents`, `reasoning`) para que los resultados sean comparables entre usuarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (herramienta de evaluacion); el estudio usa Qwen3.8-27B como modelo base |
| Parametros totales | No aplica al banco de pruebas; modelo evaluado: 27B |
| Parametros activos | No disponible (el modelo base no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica (paquete Python); el modelo evaluado se sirve via API compatible con OpenAI |
| Libreria | transformers |
| Pipeline | No disponible |
| Descargas | 0 |
| Likes | 1 |

## Arquitectura y entrenamiento

El artefacto publicado no es una red neuronal sino un conjunto de sondas de evaluación y una herramienta de línea de comandos. Su funcionamiento se apoya en tres métricas: monotonicidad de tokens (correlación de Spearman entre niveles de esfuerzo), monotonicidad de precisión, y delta de calibración frente a la curva del modelo base. A ello se añade la detección de colapso por presencia de traza de razonamiento. Las sondas se agrupan en conjuntos versionados: `core` (60 preguntas de respuesta exacta de carácter general más 8 de opción múltiple sobre incidentes), `incidents` y `reasoning`.

El estudio que acompaña al banco entrena dos variantes de Qwen3.8-27B sobre el mismo conjunto de datos de incidentes de Kubernetes. El brazo 1 usa SFT solo de resultado (sin trazas de razonamiento), la composición que la literatura previa señalaba como causa de colapso del pensamiento. El brazo 2 usa SFT con mezcla de razonamiento en proporción 75/25. Ambos se ejecutan en dos escalas: 56 instancias iniciales y una ampliación a 500 instancias filtradas por corrección (565 generadas con auto-rechazo de muestras), más 5000 filas del conjunto `stindardlogic/devops-kubernetes-sft-100k` como capa de anclaje de dominio. El entrenamiento es LoRA con rango 16, una sola época, sobre H200. No se documenta RLHF ni DPO; las etiquetas del repositorio mencionan GRPO, pero la model card no describe su uso en los brazos presentados.

## Capacidades

- Evaluación diferencial del dial de esfuerzo de razonamiento tras un ajuste fino, con veredicto automático en cinco categorías.
- Detección de colapso de traza de razonamiento (bloque de pensamiento vacío).
- Medición de monotonicidad de tokens mediante correlación de Spearman entre niveles de esfuerzo.
- Medición de monotonicidad de precisión entre niveles.
- Cálculo del delta de calibración frente a la curva del modelo base del usuario.
- Ejecución contra cualquier servidor compatible con la API de OpenAI: vLLM, llama.cpp, Ollama.
- Conjuntos de sondas versionados para comparabilidad entre ejecuciones y usuarios.
- Integración como puerta de regresión previa al despliegue de un adaptador.

## Casos de uso

- Puerta de regresión en CI/CD para adaptadores LoRA: ejecutar `ladderbench score` contra el endpoint de staging antes de publicar un adaptador y bloquear la entrega si el veredicto es colapsado, aplanado, invertido o desalineado.
- Validación de recetas de ajuste fino: comparar dos composiciones de datos (solo resultado frente a mezcla de razonamiento) sobre el mismo modelo base y decidir cuál preserva mejor el dial antes de escalar el entrenamiento.
- Auditoría de modelos de terceros: verificar si un checkpoint publicado conserva el contrato de esfuerzo declarado por el fabricante antes de adoptarlo en producción.
- Selección de nivel de esfuerzo para despliegue: usar las curvas de precisión y tokens por nivel para fijar el nivel por defecto que minimiza coste sin pérdida de precisión en la tarea objetivo.
- Diagnóstico de degradación reportada por usuarios: cuando un fine-tune "se siente peor", cuantificar si el problema es de calibración del dial, de colapso de traza o simplemente de dominio.
- Investigación reproducible: emplear los conjuntos de sondas versionados para comparar resultados entre equipos con una base común.
- Evaluación de modelos de razonamiento híbrido en dominios especializados: el conjunto `incidents` permite medir recuperación válida en incidentes de Kubernetes no vistos durante el entrenamiento.

## Benchmarks y rendimiento

Resultados del estudio sobre Qwen3.8-27B con 68 sondas (60 de respuesta exacta general y 8 de opción múltiple sobre incidentes), servido en H200. Formato: precisión / tokens de pensamiento medianos.

| Checkpoint | xhigh | medium | low | Veredicto |
|---|---|---|---|---|
| Base Qwen3.8-27B | 0.882 / 65 | 0.882 / 48 | 0.897 / 45 | degradado (aplanado) |
| Brazo 1 — SFT solo resultado | 0.897 / 62 | 0.882 / 50 | 0.897 / 48 | sano |
| Brazo 2 — SFT con mezcla de razonamiento | 0.926 / 66 | 0.882 / 48 | 0.897 / 48 | sano |

Prueba de dominio con 26 incidentes no vistos (nunca en entrenamiento):

| Checkpoint | xhigh | medium | low | Validez de recuperación (mejor nivel) |
|---|---|---|---|---|
| Base | 1.00 | 1.00 | 0.923 | 65,4 % |
| Brazo 1 | 1.00 | 1.00 | 1.00 | 69,2 % |
| Brazo 2 | 1.00 | 1.00 | 1.00 | 73,1 % |

Conclusiones declaradas por el autor: el dial de esfuerzo sobrevive al ajuste fino LoRA a pequeña escala en ambas composiciones; el ajuste fino de dominio elimina la caída de precisión en nivel bajo que muestra el modelo base sobre incidentes no vistos; y el entrenamiento con mezcla de razonamiento obtiene la mejor validez de recuperación en esfuerzo medio. No se observó colapso. La model card advierte que la versión fuerte de la afirmación de colapso requiere una ejecución con más datos o ajuste fino completo, y que la tabla de la sección v2 aparece truncada en la información disponible.

## Requisitos de hardware

- El banco de pruebas en sí es un paquete Python ligero; el coste de cómputo lo asume el servidor de inferencia contra el que se lanza.
- El estudio se sirvió en una NVIDIA H200 con vLLM para un modelo de 27B en precisión completa o cuantización de servidor.
- Para un modelo de 27B en FP16 se requieren del orden de 54 GB de VRAM solo para pesos, más caché KV; en cuantización de 8 bits baja a unos 27 GB y en 4 bits a unos 14 GB, lo que permite ejecución en GPUs de consumo de gama alta con 24 GB o más (RTX 4090, RTX 3090) siempre que la longitud de contexto se mantenga moderada.
- Opciones de despliegue compatibles: vLLM, llama.cpp y Ollama, al exponer todos ellos API compatible con OpenAI.
- No se publican cifras de latencia ni de throughput en la información disponible.

## Comparativa con modelos similares

| Herramienta | Enfoque | Modelo evaluado | Licencia | Disponibilidad |
|---|---|---|---|---|
| LadderBench | Regresión del dial de esfuerzo tras fine-tuning | Cualquiera con `reasoning_effort` y API OpenAI | Apache 2.0 | Hugging Face, `pip install ladderbench` |
| OckBench | Curvas de precisión frente a esfuerzo en modelos base | Modelos base | No disponible | ockbench.github.io |
| OptimalThinkingBench | Sobre e infra-pensamiento en 33 modelos | Modelos base | No disponible | Publicación ICLR 2026 |

La diferencia declarada por el autor es que las alternativas califican modelos, mientras que LadderBench califica ejecuciones de entrenamiento mediante comparación diferencial contra la curva del propio modelo base del usuario.

## Limitaciones y advertencias

- La model card está marcada explícitamente como borrador (DRAFT) con marcadores TODO pendientes de completar; los datos pueden cambiar.
- El repositorio tiene 0 descargas y 1 like: no hay evidencia de uso independiente ni validación externa de la herramienta.
- El estudio se limita a un modelo (Qwen3.8-27B), una tarea (triaje de incidentes de Kubernetes) y LoRA de rango 16 con una época; la generalización a otros modelos, dominios y regímenes de entrenamiento no está demostrada.
- La afirmación fuerte sobre colapso del razonamiento no se ha podido verificar: el autor reconoce que requiere más datos o ajuste fino completo.
- El conjunto de sondas `core` contiene solo 68 elementos, de los cuales 8 son de dominio; la potencia estadística de las diferencias observadas es limitada.
- No se documentan sesgos, comportamiento multilingüe ni riesgos de alucinación del modelo evaluado en la información disponible.
- La licencia Apache 2.0 permite uso comercial de la herramienta, pero no cubre el modelo base ni los conjuntos de datos de terceros empleados en el estudio.
- El tamaño de muestra de la prueba de dominio (26 incidentes) es reducido y las diferencias de validez de recuperación entre brazos (65,4 %, 69,2 %, 73,1 %) deben interpretarse con cautela.
- No hay información sobre idiomas soportados ni sobre el pipeline de la librería.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/icecubesaad/ladderbench
- Modelo base evaluado (referencia de la model card): https://huggingface.co/Qwen/Qwen3.8-27B
- Hilo de discusión sobre degradación de fine-tunes: https://huggingface.co/Qwen/Qwen3.8-27B/discussions/106
- Conjunto de datos de anclaje DevOps/Kubernetes: https://huggingface.co/datasets/stindardlogic/devops-kubernetes-sft-100k
- OckBench: https://ockbench.github.io
