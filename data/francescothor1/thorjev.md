# francescothor1/thorjev

## Resumen

ThorJev es un ajuste fino mediante LoRA de los modelos Spark-X2.5-4B y Spark-X2.5-1.7B de XHToken, publicado por el usuario francescothor1. No es un modelo conversacional: convierte un estado no estructurado en decisiones tipadas (`boolean`, `choice`, `score`) con distribuciones de probabilidad asociadas, y no genera texto. El modelo realiza un único forward pass por pregunta y la respuesta se obtiene aplicando softmax sobre los logits de las letras de respuesta (`A`, `B`, ...) en la última posición del prompt.

El ajuste se integra en el proyecto ThorJev, un motor de decisiones tipadas inspirado en TypeSafe Jev. El adaptador LoRA (r 16, alpha 32) se entrena con entropía cruzada suave entre la distribución objetivo y el softmax sobre las letras de respuesta, sin objetivo de texto. Se distribuyen pesos fusionados en BF16 safetensors (8,2 GB) y en GGUF (Q8_0, BF16, Q4_K_M), además de los adaptadores PEFT aislados.

Su relevancia radica en que ofrece una alternativa abierta (licencia Apache 2.0) a sistemas propietarios de decisiones tipadas, con mejoras medibles frente al modelo base: +0,074 de accuracy en el benchmark LocalLLaMA/typed-decisions y una reducción drástica de la divergencia KL (de 2,899 a 0,452). El contexto máximo no está especificado en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Spark-X2.5, arquitectura GGUF `spark2_5`); ajuste mediante LoRA |
| Parametros totales | 4.112.079.360 (variante 4B fusionada); variante 1.7B disponible por separado |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF (Q8_0, BF16, Q4_K_M), adaptadores PEFT (LoRA r 16, alpha 32) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Spark-X2.5 (arquitectura `spark2_5` en GGUF), cargado con código propio de XHToken (`modeling_spark.py`, sin modificar) mediante `trust_remote_code=True`. El ajuste consiste en adaptadores LoRA con rango 16 y alpha 32 aplicados sobre el checkpoint BF16. No se entrena ningún objetivo de texto: la pérdida es una entropía cruzada suave entre la distribución objetivo de las decisiones y el softmax sobre los logits de las letras de respuesta (`A`, `B`, ...) en la última posición del prompt. Solo se entrenan los adaptadores.

El adaptador se entrenó con los prompts exactos de `PROMPT_VERSION = "spark-decisions-v3"` (commit `c30cc63` del proyecto ThorJev), y cualquier otro formato de prompt puede inutilizarlo. El conjunto de entrenamiento excluyó la configuración `workflow-controls-v1` de Open-Jev que comparte flujos con el conjunto de test, así como cualquier estado de entrenamiento que contuviera texto del test. Existen dos ejecuciones documentadas (4B y 1.7B) con sus historiales en `training/history.json` y `training/history-1.7b.json`. No se especifica el número de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Clasificación de estados en decisiones tipadas: `boolean`, `choice` y `score`, con distribución de probabilidad sobre las opciones.
- Una única pasada forward por pregunta; no genera texto.
- Salida probabilística calibrada (softmax sobre letras de respuesta), adecuada para umbrales y agregación.
- Soporte de cuatro flujos evaluados: atención al cliente, procesamiento de facturas, incidentes de seguridad y observabilidad de trazas de agentes.
- Capacidad multilingüe limitada al inglés.
- No soporta tool calling, agentes multi-paso ni modos de razonamiento extendido (thinking) en el sentido conversacional; su función es la lectura de logits.
- Compatible con llama.cpp (release b11081), MLX (Apple Silicon y MLX-CUDA) y transformers.
- En una aplicación de chat se comporta como un Spark-X2.5 ligeramente modificado; el ajuste no aporta nada en ese uso.

## Casos de uso

- Atención al cliente automatizada: clasificar cada turno en decisiones tipadas (por ejemplo, escalar o no, o elegir categoría de incidencia) leyendo los logits de las letras de respuesta; el flujo `customer_service` obtiene 0,710 de accuracy y 0,350 de KL en el benchmark.
- Procesamiento de facturas: decidir campos booleanos y de elección (aprobación, tipo de gasto, anomalía) sobre estados no estructurados; el flujo `invoice_processing` alcanza 0,714 de accuracy.
- Triaje de incidentes de seguridad: asignar severidad y categoría como `choice`/`score` con probabilidades para priorizar alertas; el flujo `security_incidents` logra 0,674 de accuracy.
- Observabilidad de trazas de agentes: clasificar trazas de ejecución de agentes en decisiones tipadas; el flujo `agent_trace_observability` obtiene 0,500 frente a 0,366 del modelo base.
- Enrutamiento determinista en pipelines: usar la decisión `choice` con su probabilidad para dirigir peticiones a distintos servicios sin generación de texto, con latencia p50 de 195 ms en RTX 5060 Ti (Q8_0).
- Validación y control de calidad: emplear la decisión `boolean` con umbral de confianza para aceptar o rechazar registros automáticamente, apoyándose en la calibración medida (ECE 0,112).
- Despliegue en GPUs de poca memoria: usar la cuantización Q4_K_M (2,6 GB) para entornos con VRAM limitada; en el benchmark empató con Q8_0 (0,650 de accuracy).

## Benchmarks y rendimiento

Test split de `LocalLLaMA/typed-decisions` (config `all`, 400 casos, 2.000 decisiones), medido en llama.cpp b11081 con CUDA sobre RTX 5060 Ti:

| Modelo | Accuracy ↑ | KL from gold ↓ | Brier ↓ | ECE ↓ | p50 por caso |
|---|---:|---:|---:|---:|---:|
| Spark-X2.5-4B Q8_0, base | 0,574 | 2,899 | 0,480 | 0,349 | 201 ms |
| ThorJev 4B Q8_0 | 0,648 | 0,452 | 0,205 | 0,112 | 195 ms |
| TypeSafe Jev 1.13.0 (de su dataset card, no re-medido) | 0,727 | 1,442 | 0,148 | – | – |

Mejora de accuracy: +0,074, intervalo del 95 % [+0,050, +0,101] (bootstrap emparejado por casos). En RTX PRO 6000 el mismo archivo obtiene 0,650 / 0,454 / 0,205 / 0,111 (diferencia entre GPUs inferior a 0,002). Q4_K_M obtiene 0,650 / 0,436 / 0,201 / 0,093 con p50 de 198 ms, empatado con Q8_0 (+0,002 [−0,011, +0,015]).

Por flujo (accuracy / KL): `customer_service` 0,710 / 0,350; `invoice_processing` 0,714 / 0,506; `security_incidents` 0,674 / 0,434; `agent_trace_observability` 0,500 / 0,526 (base: 0,366). Por tipo de decisión: noul 0,738, choice 0,637, score 0,593.

## Requisitos de hardware

- VRAM estimada: Q4_K_M 2,6 GB; Q8_0 4,4 GB; BF16 8,2 GB (variante 4B). Variante 1.7B: Q8_0 1,8 GB y BF16 3,4 GB.
- GPU recomendadas: RTX 5060 Ti (medida de referencia), RTX PRO 6000 (verificada), y en general cualquier GPU con al menos 3-9 GB de VRAM según cuantización; MLX-CUDA probado en RTX 5060 Ti.
- Cabe en GPU de consumo: sí, la variante 4B en Q4_K_M y Q8_0, y la 1.7B en todas sus cuantizaciones.
- Opciones de despliegue: llama.cpp (release b11081), servidor `thorjev serve` (puerto 8017), MLX (Apple Silicon y MLX-CUDA) y transformers con `trust_remote_code=True`. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: p50 de 195 ms por caso con Q8_0 en RTX 5060 Ti y 198 ms con Q4_K_M; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy (typed-decisions) | KL | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ThorJev 4B (este) | 4,1B | no disponible | 0,648 | 0,452 | Apache 2.0 | Hugging Face (GGUF, safetensors, LoRA) |
| Spark-X2.5-4B (base) | 4B | no disponible | 0,574 | 2,899 | no disponible en la informacion | Hugging Face (XHToken) |
| TypeSafe Jev 1.13.0 | no disponible | no disponible | 0,727 | 1,442 | propietaria (no afiliado) | sistema cerrado |

## Limitaciones y advertencias

- No genera texto: usarlo en una aplicación de chat equivale a un Spark-X2.5 apenas modificado y el ajuste no aporta valor.
- El adaptador solo funciona con los prompts exactos de `spark-decisions-v3` (commit `c30cc63`); otro formato puede inutilizarlo.
- Solo soporta inglés.
- Riesgo de alucinación en el sentido de decisiones incorrectas: la accuracy global es 0,648, con el flujo de observabilidad de agentes en 0,500.
- La cuantización Q4_K_M no se validó sobre los fixtures de SemIf; el autor advierte que en los pesos originales costó 4 puntos y recomienda verificarla con datos propios.
- El modelo no está afiliado a TypeSafe ni es Jev; la comparación con Jev 1.13.0 procede de su dataset card y no fue re-medida.
- El resultado no es zero-shot (hay ajuste específico para decisiones tipadas), aunque el entrenamiento excluyó datos de los cuatro flujos de test.
- Licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre el modelo base Spark-X2.5.
- La longitud de contexto no está documentada, lo que limita la planificación de estados largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/francescothor1/thorjev
- Variante 1.7B: https://huggingface.co/francescothor1/thorjev-1.7b
- Modelo base 4B: https://huggingface.co/XHToken/Spark-X2.5-4B
- Modelo base 1.7B: https://huggingface.co/XHToken/Spark-X2.5-1.7B
- Repositorio ThorJev: https://github.com/francescofusano72-creator/ThorJev
- Dataset de benchmark: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
