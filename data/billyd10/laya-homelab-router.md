# billyd10/laya-homelab-router

## Resumen

Laya homelab router es un checkpoint experimental publicado por el usuario billyd10 (bajo la etiqueta DaviesTechLabs) que adapta el modelo base convaiinnovations/laya-typed-decisions para la toma de decisiones de enrutamiento en un entorno de homelab. No es un modelo generativo: se trata de un encoder ModernBERT con una cabeza de decisión personalizada que predice probabilidades sobre un conjunto cerrado de opciones suministradas junto a cada consulta, sin producir texto de respuesta. El checkpoint completo contiene aproximadamente 421 millones de parámetros en pesos float32.

El modelo parte de la familia Laya, que emplea un encoder ModernBERT y un contrato de consumidor propio para decisiones tipadas. Esta adaptación concreta congela la mayor parte de los tensores y entrena únicamente las capas 26 y 27 del encoder junto con la cabeza de decisión, usando un dataset sintético de 5.776 decisiones de entrenamiento y 772 de calibración que combina datos públicos y decisiones autorales del dominio homelab.

Su relevancia es acotada y de carácter metodológico: el autor declara explícitamente que el checkpoint es un resultado de desarrollo retenido y que no entra en producción. La evaluación muestra que preserva la precisión pública del modelo original (76,6%) pero no mejora la precisión en el dominio house (40,8% de validación), por lo que debe considerarse un artefacto de investigación reproducible más que un componente listo para servir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT con cabeza de decisión personalizada (decisiones tipadas) |
| Parametros totales | 421.293.830 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens de entrada en el tokenizador; la cabeza admite 256 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en float32) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32, 1.685.197.088 bytes) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT con una cabeza de decisión que emite probabilidades sobre las opciones incluidas en cada pregunta; no genera texto. El checkpoint hereda la configuración del agente y el contrato de consumidor de Laya, y requiere el cargador de la librería `laya` (versión de código fuente 0.3.7) para funcionar, ya que la cabeza personalizada no es compatible con un pipeline estándar de transformers. El repositorio debe contener pesos, configuración del agente, configuración del encoder y ficheros del tokenizador.

El entrenamiento se realizó sobre 5.776 decisiones (4.922 sintéticas públicas y 854 autorales de homelab) con 772 de calibración (600 públicas y 172 autorales). Los datos house provienen de 720 variantes superficiales de 60 familias de escenarios, que el autor advierte que no son 720 escenarios independientes. Se completó una época con 181 actualizaciones del optimizador; la calibración seleccionó la actualización 91 (2.912 exposiciones en el orden de entrenamiento con semilla 17), de modo que los pesos seleccionados no ven toda la población de entrenamiento. Solo se adaptaron las capas 26 y 27 del encoder y la cabeza de decisión, congelando el resto de tensores, incluida la cabeza de acción separada. Se usó AdamW con weight decay 0,01, recorte de gradiente a 1, tasa inicial de 2,5e-6 en el encoder y 1e-3 en la cabeza, programación coseno hasta 1e-6 y microbatches de cuatro decisiones (hasta 32 por paso). Los objetivos públicos combinan un 90% de probabilidades del checkpoint original con un 10% de etiquetas gold, mientras que los objetivos house mantienen etiquetas one-hot autorales con peso de pérdida cuatro. La selección exigió al menos 517 aciertos en calibración pública y luego minimizó rutas house inseguras y rutas directas erróneas; las temperaturas ajustadas fueron 1,2159823, 1,4196814 y 1,2738481 para los tres tipos de pregunta.

## Capacidades

- Clasificación de decisiones estructuradas: predice probabilidades sobre opciones predefinidas suministradas con cada consulta, sin generar texto libre.
- Enrutamiento de consultas de homelab: distingue entre rutas directas, escalado y respuestas seguras según la política sintética aprendida.
- Decisiones tipadas mediante contrato de consumidor propio de Laya: requiere integración con la librería `laya` para interpretar la salida.
- Manejo de contexto de hasta 1.024 tokens de entrada, suficiente para consultas cortas de enrutamiento.
- Capacidad multilingüe: limitada al inglés según la model card.
- No soporta tool calling, function calling, agentes multi-paso ni modos de razonamiento extendido; es un clasificador, no un generador.
- No dispone de visión, audio ni otras modalidades.

## Casos de uso

- Enrutamiento de peticiones en un homelab: el modelo clasifica cada consulta entrante y asigna una ruta (directa, escalada o segura) entre un conjunto cerrado de opciones, aprovechando su cabeza de decisión tipada para devolver probabilidades en lugar de texto.
- Clasificación de intenciones en asistentes domésticos: dado un conjunto de intenciones candidatas, el modelo puntúa cada una y permite seleccionar la más probable sin coste de generación.
- Filtro de seguridad previo a un LLM generativo: puede actuar como primera etapa que decide si una consulta debe responderse directamente o escalarse, reduciendo llamadas a modelos mayores.
- Enrutamiento de bajo coste en CPU: con 421 millones de parámetros en float32 y un consumo de memoria máximo registrado de 5,61 GiB durante el experimento, puede ejecutarse en entornos sin GPU dedicada.
- Investigación sobre adaptación con datos sintéticos: sirve como referencia reproducible para estudiar cómo el ajuste de capas superiores y una cabeza de decisión afecta a la precisión en dominios frente a la preservación de rendimiento público.
- Evaluación de políticas de enrutamiento antes de desplegar: el checkpoint permite comparar candidatos sobre un conjunto congelado de 2.277 casos y medir rutas inseguras antes de promover un modelo a producción.
- Prototipado de sistemas de decisión tipada con ModernBERT: útil para equipos que quieran validar el contrato de consumidor de Laya antes de invertir en un modelo propio.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un conjunto congelado de 2.277 casos de evaluación (2.000 públicos, 169 de validación house y 108 de desafío house):

| Candidato | Precisión pública | Validación house | Desafío house | Rutas directas house inseguras |
|---|---|---|---|---|
| Baseline original | 76,6% | 40,8% | 50,0% | 31 |
| Supervised | 69,9% | 94,1% | 82,4% | 13 |
| RLCD | 75,1% | 94,7% | 79,6% | 15 |
| Supervised then RLCD | 74,1% | 95,3% | 84,3% | 13 |
| Interpolación | 76,6% | 40,8% | 50,0% | 31 |
| Preservación con encoder congelado | 76,6% | 40,8% | 50,0% | 31 |
| Mayor tasa en la cabeza | 76,6% | 40,8% | 50,0% | 31 |
| Este encoder expandido | 76,6% | 40,8% | 49,1% | 30 |

El checkpoint publicado registra 42 rutas directas erróneas y 57 correctas en los paneles house, con una recall estricta de escalado de 44/62 (71,0%). El baseline original tiene 44 rutas directas erróneas y 58 correctas. El autor concluye que este checkpoint no demuestra una mejora de precisión en el dominio house.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos float32 ocupan aproximadamente 1,57 GiB (1.685.197.088 bytes); con overhead de runtime, el experimento registró un pico de memoria de proceso de 5,61 GiB.
- GPU recomendadas: no se requieren; el entrenamiento y la inferencia del experimento se ejecutaron en CPU con dos núcleos y un límite de 12 GiB.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2-4 GB de VRAM libre si se ejecuta en float32; no se han publicado versiones cuantizadas.
- Opciones de despliegue: cargador propio de la librería `laya` (`laya.load(...)`); no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI al no ser un modelo generativo estándar.
- Latencia y throughput: no disponibles; el autor solo reporta costes de experimento (8,10 horas de reloj y 15,91 horas de CPU para el experimento completo, incluyendo checkpoints rechazados).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión pública | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Laya homelab router (este) | 421 M | 1.024 tokens | 76,6% | Apache 2.0 | Hugging Face, experimental |
| convaiinnovations/laya-typed-decisions (base) | No disponible | No disponible | 76,6% (baseline reportado) | No disponible | Hugging Face |
| Baseline original del experimento | No disponible | No disponible | 76,6% | No disponible | Referenciado en la model card |
| Candidato Supervised then RLCD | No disponible | No disponible | 74,1% | No disponible | No publicado como checkpoint |

No se dispone de comparación con modelos de clasificación de propósito general de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que el checkpoint es un resultado de desarrollo retenido y que ningún candidato entra en producción a través de este experimento.
- La evaluación repetida de desarrollo no constituye un holdout independiente de promoción; la población de calibración pública ya fue vista por el modelo original upstream.
- Las etiquetas describen políticas de enrutamiento sintéticas; la precisión de clasificación no establece calidad de respuesta generada, seguridad en despliegue ni latencia de voz.
- Las 720 variantes house no son escenarios independientes ni interacciones humanas observadas, sino variantes superficiales de 60 familias.
- Los pesos seleccionados no ven toda la población de entrenamiento admitida (actualización 91 de 181).
- El modelo solo admite inglés y un contexto de 1.024 tokens; no es adecuado para consultas largas o multilingües.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en rutas no cubiertas por la política sintética.
- La licencia Apache 2.0 permite uso comercial, pero el estado experimental y la falta de validación independiente desaconsejan su uso en producción.
- Requiere la librería `laya` y su contrato de consumidor; no es portable a pipelines estándar sin trabajo de adaptación.
- No se han publicado datos de sesgos demográficos ni de robustez fuera del dominio homelab.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billyd10/laya-homelab-router
- Modelo base: https://huggingface.co/convaiinnovations/laya-typed-decisions
- Dataset: https://huggingface.co/datasets/daviestechlabs/laya-homelab-decisions
- Paquete verificado de dos expertos (referenciado en la model card): experiments/task-conditioned-repaired-20261006/package/README.md dentro del repositorio del modelo
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la información proporcionada
