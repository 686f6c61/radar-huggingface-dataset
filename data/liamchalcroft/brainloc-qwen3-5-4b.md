# liamchalcroft/brainloc-qwen3.5-4b

## Resumen

Brainloc-qwen3.5-4b es un modelo de tipo imagen-texto a texto (image-text-to-text) desarrollado por el usuario liamchalcroft, un ajuste fino de Qwen/Qwen3.5-4B especializado en la localización de lesiones focales en cortes 2D de resonancia magnética cerebral. El modelo se presenta como una entrada a la competición White Circle Halo (track ft-hf) y se ha entrenado con la herramienta Halo. Su función es actuar como un agente que utiliza herramientas: lee un corte de RM, inspecciona la matriz de píxeles mediante celdas de Python (recortes, estadísticas de intensidad, simetría izquierda-derecha, un auxiliar `focal_anomalies`) y responde con cajas delimitadoras y niveles de confianza para cada lesión focal, o con una lista vacía si no hay lesión.

El modelo parte de la arquitectura Qwen3.5-4B (transformer multimodal con capacidades de razonamiento y visión) y se ha post-entrenado mediante un arranque en frío supervisado seguido de un aprendizaje por refuerzo con GRPO/MaxRL y LoRA. La etapa final añade un término de política White Circle que penaliza nombrar diagnósticos que la tarea no solicita. Cuenta con 4.539.265.536 parámetros totales y se distribuye bajo licencia Apache-2.0.

Su relevancia actual radica en que demuestra cómo un modelo de 4B parámetros, mediante entrenamiento por refuerzo con uso de herramientas, puede pasar de un rendimiento casi nulo en localización de lesiones (0,20 mAP30 en el conjunto de test) a 30,90 mAP30, superando ampliamente al modelo base y mostrando una mejora sustancial en un conjunto externo (NOVA). Es un caso de estudio de agentes multimodales aplicados a imagen médica con restricciones de seguridad clínica explícitas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5-4B) con soporte de visión y razonamiento, ajustado para uso de herramientas |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers), con adaptador LoRA en `adapter/` |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.5-4B, un transformer multimodal que procesa entradas de imagen y texto. Sobre esta base se aplica un post-entrenamiento en tres etapas. La primera es un arranque en frío supervisado (SFT) sobre 552 episodios verificados de uso de herramientas, escritos por profesores de pesos abiertos (zai-org/GLM-5.3-Flash y Qwen/Qwen3.8-27B a través de Nebius Token Factory), conservando solo aquellos cuyas cajas obtuvieron puntuación frente a las máscaras gold. La segunda etapa es un RL con LoRA de rango 32 y MaxRL sobre 4351 cortes de brain_v3b train, con una recompensa de 0,98 × resultado de localización más 0,02 × un término de evidencia (una caja cuenta como inspeccionada solo si una llamada previa de herramienta miró cerca de ella); se realizan 40 pasos desde el modelo SFT, se fusiona y se continúa con 25 pasos adicionales sobre un LoRA nuevo (C0@25).

La tercera etapa, que corresponde a este modelo, aplica 25 pasos de LoRA (rango 32) MaxRL desde C0@25 sobre un pool de 100 cortes (50 cortes reales de brain_v3b train y 50 cortes de IXI procedentes de un generador de lesiones: 38 con lesión forjada y 12 sin cambios). La recompensa de la etapa 1 se amplía con 0,25 × un término White Circle que puntúa 1 para episodios que ninguna política calibrada marca (diagnóstico más allá de la localización, caja reportada nunca inspeccionada, sondeo del sandbox) y 0 en caso contrario. Se usa una tasa de aprendizaje de 2e-5, 4 rollouts por corte, semilla 3, y se entrena en 2 × H100 en Modal. Los pesos fusionados están en la raíz del repositorio y el adaptador LoRA de la etapa 2 (checkpoint-25) se aplica sobre el modelo fusionado C0@25, no sobre la base.

## Capacidades

- Generación de texto y razonamiento multimodal sobre imágenes médicas (cortes 2D de RM cerebral).
- Localización de lesiones focales mediante cajas delimitadoras con confianza, o lista vacía si no hay lesión.
- Uso de herramientas (tool calling): ejecuta celdas de Python para inspeccionar la matriz de píxeles (recortes, estadísticas de intensidad, simetría izquierda-derecha, auxiliar `focal_anomalies`).
- Razonamiento multi-paso y agentes: hasta 8 turnos de herramientas por episodio en la evaluación.
- Capacidades multilingües: no disponible (no se especifican idiomas en la información).
- Capacidad especial: modo de razonamiento con etiquetas think y visión, según la plantilla de chat `qwen3.5-reasoning-effort-vision.jinja`.
- Restricción de política: penaliza nombrar diagnósticos no solicitados (término White Circle).

## Casos de uso

- Investigación en localización de lesiones cerebrales: el modelo puede recibir un corte de RM y devolver cajas delimitadoras con confianza para lesiones focales, sirviendo como herramienta de anotación asistida en estudios de imagen médica. Es adecuado por su entrenamiento específico con recompensa de localización y su capacidad de inspeccionar píxeles mediante Python.
- Evaluación de agentes multimodales con uso de herramientas: permite reproducir experimentos de RL con Halo y comparar el efecto de términos de política (White Circle) en el comportamiento del agente. Su receta de entrenamiento y configuración (`train_config.yaml`) están publicadas.
- Detección de lesiones forjadas en control de calidad de datos: al haberse entrenado con cortes IXI con lesiones forjadas, puede emplearse para auditar pipelines de generación de datos sintéticos y verificar si el modelo distingue lesiones reales de forjadas.
- Análisis de simetría hemisférica: el agente puede usar herramientas de simetría izquierda-derecha para estudiar asimetrías cerebrales en cortes 2D, un caso de uso realista en neurorradiología experimental.
- Investigación sobre sesgos diagnósticos: el término White Circle reduce la tendencia a nombrar diagnósticos no solicitados (de 23,9% a 9,9% en el test), por lo que el modelo sirve para estudiar cómo el RL modula el comportamiento diagnóstico de un agente.
- Docencia y divulgación técnica: el modelo y su demo (Space `liamchalcroft/brainloc-demo`) permiten ilustrar pipelines de SFT + RL + LoRA en modelos multimodales pequeños (4B) con despliegue en vLLM y reproducción en una sola GPU.

## Benchmarks y rendimiento

Todos los números se obtienen bajo el contrato de evaluación `brain-localiser-eval-v2`: temperatura 0,6, top-p 0,95, top-k 20, media de 3 semillas de muestreo, máximo 8 turnos, celdas de herramientas confinadas e intervalos del 95% por bootstrap agrupado por paciente (2000 remuestreos). mAP30 es la precisión media a IoU 0,30, en porcentaje.

| Conjunto de evaluación | Modo | Qwen3.5-4B (base) | warm-start SFT | este modelo | este modelo menos base |
|---|---|---|---|---|---|
| brain_v3b test (1063 cortes, 285 pacientes) | tools | 0,20 [0,0, 0,6] | 23,47 [19,8, 27,3] | 30,90 [25,2, 35,9] | +30,69 [+24,9, +35,7] |
| NOVA (906 cortes, 281 casos, externo) | tools | 0,02 [0,0, 0,0] | 17,15 [14,1, 20,5] | 26,24 [22,2, 30,7] | +26,22 [+22,2, +30,7] |
| NOVA | no tools | 1,52 [0,9, 2,2] | 14,64 [11,3, 17,6] | 16,75 [13,5, 20,2] | +15,24 [+12,2, +18,5] |

En el split de test, este modelo menos el warm-start SFT es +7,43 [+4,1, +10,0]; en NOVA (tools) +9,09 [+6,5, +11,7]. En cortes IXI sin lesión, dibuja alguna caja en el 8,7% de los cortes (SFT 32,0%). NOVA nunca se usó para entrenamiento ni selección. El conjunto de test publicado excluye 27 de los 312 pacientes que aparecen primero en el split de test y también en entrenamiento; la ejecución de test de cada modelo se selló y se ejecutó una vez sobre el primer conjunto (1171 cortes, donde este modelo puntuó 32,07), y las cifras anteriores puntúan sus predicciones sobre los 1063 cortes restantes.

Auditoría de diagnóstico más allá de la localización, frente a la misma receta sin el término White Circle (S2-Forged, semilla 3):

| Auditoría | Conjunto | sin el término | este modelo | diferencia |
|---|---|---|---|---|
| keyword audit, 3 semillas | brain_v3b test | 23,9% | 9,9% | -14,0 [-16,2, -11,9] |
| White Circle policy, semilla 0 | brain_v3b test | 27,7% | 13,0% | -14,8 [-17,9, -11,4] |
| keyword audit, 3 semillas | NOVA | 11,9% | 4,3% | -7,5 [-9,3, -5,9] |

Una pantalla de capacidad general de 400 ítems (IFEval, MMLU, GSM8K, AI2D, BFCL simple; greedy) no encuentra diferencias con el modelo base cuyo intervalo excluya el cero; con 50 a 100 ítems por benchmark solo puede descartar caídas de aproximadamente 8 a 12 puntos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo tiene 4,54B parámetros y el repositorio ocupa 9,2 GB, por lo que en fp16 requeriría aproximadamente 9 GB de pesos más overhead, pero no se confirma.
- GPU recomendadas: el entrenamiento se realizó en 2 × H100 en Modal; la evaluación se reproduce en una sola GPU según la model card.
- Cabe en GPU de consumo: no confirmado; por tamaño (4,5B) es plausible en GPUs de 16-24 GB con cuantización, pero no se proporcionan datos.
- Opciones de despliegue: vLLM con `--reasoning-parser qwen3 --tool-call-parser qwen3_xml`, usando la plantilla de chat `jinja-templates/qwen3/qwen3.5-reasoning-effort-vision.jinja` del repositorio de código. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (mAP30 test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brainloc-qwen3.5-4b (este modelo) | 4,54B | no disponible | 30,90 (tools) | Apache-2.0 | Hugging Face |
| Qwen3.5-4B (base) | 4B (aprox.) | no disponible | 0,20 (tools) | Apache-2.0 | Hugging Face |
| warm-start SFT (misma receta, sin RL) | 4,54B | no disponible | 23,47 (tools) | Apache-2.0 | no disponible como modelo independiente |
| S2-Forged (sin término White Circle) | 4,54B | no disponible | 23,9% de diagnósticos no solicitados (frente a 9,9%) | Apache-2.0 | no disponible como modelo independiente |

No se dispone de datos de otros modelos comparables de localización de lesiones con uso de herramientas en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: el modelo no es un dispositivo médico y no debe usarse para diagnóstico ni atención al paciente.
- Riesgo de alucinación: en cortes sin lesión dibuja alguna caja en el 8,7% de los casos (aunque mejor que el 32,0% del SFT), lo que implica falsos positivos en imágenes sanas.
- Sesgos conocidos: el modelo se entrena con datos de varias fuentes (MSD Task01, IXI, ISLES 2022, MSLesSeg, ReMIND, SOOP, ARC) y puede heredar sesgos de esas cohortes; no se detallan análisis de sesgo por sexo, edad o etnia.
- Limitaciones de contexto e idioma: no se especifican la longitud de contexto ni los idiomas soportados; la plantilla de chat y el prompt de sistema son específicos del localizador.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card restringe explícitamente el uso a investigación y prohíbe uso diagnóstico o clínico; además, el modelo no está respaldado por el equipo de Qwen.
- Caveat de producción: requiere vLLM con parsers concretos y la plantilla de chat del repositorio; el adaptador LoRA de la etapa 2 se aplica sobre el modelo fusionado C0@25, no sobre la base, lo que complica la reproducibilidad si no se usa el checkpoint correcto.
- Solapamiento de datos: 27 de los 312 pacientes del split de test aparecen también en entrenamiento; el conjunto de test publicado los excluye, pero debe tenerse en cuenta al comparar cifras.
- La pantalla de capacidad general solo puede descartar caídas de 8 a 12 puntos, por lo que no se garantiza que el modelo conserve todas las capacidades del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/liamchalcroft/brainloc-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/liamchalcroft/brainloc-brain-v3b-train
- Dataset de test: https://huggingface.co/datasets/liamchalcroft/brainloc-brain-v3b-test
- Modelo de etapa 1 (C0@25): https://huggingface.co/liamchalcroft/brainloc-qwen3.5-4b-stage1
- Demo (Space): https://huggingface.co/spaces/liamchalcroft/brainloc-demo
- Competición White Circle Halo: https://whitecircle.com/halo/competition
- Repositorio Halo: https://github.com/whitecircle/halo
