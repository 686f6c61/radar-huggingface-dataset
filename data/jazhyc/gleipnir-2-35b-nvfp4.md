# Jazhyc/Gleipnir-2-35B-NVFP4

## Resumen

Gleipnir 2 35B NVFP4 es un checkpoint cuantizado en 4 y 8 bits de Gleipnir 2 35B, un monitor de control de IA (AI control monitor) que puntúa trayectorias visibles de agentes que usan herramientas para detectar acciones encubiertas no autorizadas. Lo desarrolla Jazhyc (Jeremias Ferrao y Abhinav Rajeev Kumar) y está pensado como artefacto de investigación y modelo de decisión, no como un chatbot generalista.

Se deriva de Qwen4-35B-A3B (revisión `c93e56b88723044caa5fb44d752795e41f7a0cc8`), sobre el que se fusionó en FP32 un adaptador LoRA y después se cuantizaron solo los expertos enrutados y la tabla de n-gramas a NVFP4. Su interés ahora radica en que reproduce prácticamente el rendimiento del BF16 (0.896 frente a 0.899 de Mean-OOD pAUROC@20) con un peso de 35 GB, lo que permite desplegar el monitor en GPUs NVIDIA Blackwell (probado en B200 y B300) de forma viable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE híbrida con proyecciones Gated DeltaNet (etiqueta `qwen4_moe`, `image-text-to-text`) |
| Parametros totales | 35B (denominación del checkpoint; recuento sin verificar) |
| Parametros activos | 3B (según la denominación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados y tabla de n-gramas), FP8 E4M3 con una escala por bloque 128x128 (proyecciones de atención y Gated DeltaNet), BF16 (resto); `compressed-tensors`, 8-bit |
| Idiomas soportados | en |
| Licencia | MIT (adaptador y cuantización), sujeta además a los términos de Qwen/Qwen4-35B-A3B (Apache 2.0) y a los términos del dataset original |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base Qwen4-35B-A3B, una mezcla de expertos (MoE) con 35B parámetros totales y 3B activos, y bloques híbridos de atención y Gated DeltaNet. El adaptador LoRA se fusionó en FP32 sobre la revisión indicada de Qwen4 y después se cuantizaron únicamente los expertos enrutados y la tabla de n-gramas a NVFP4; las proyecciones de atención y de Gated DeltaNet se mantuvieron en FP8 (E4M3, una escala por bloque 128x128) porque cuantizarlas a NVFP4 reducía el Mean-OOD pAUROC@20 a 0.888. El resto de tensores permanece en BF16. Los tensores de proyección provienen de `Jazhyc/Gleipnir-2-35B-FP8` v1.0, y la tabla de n-gramas, que el adaptador no modifica, se cuantizó desde BF16.

El entrenamiento subyacente corresponde al primer informe técnico *Lightweight Restraints for Powerful Agents: AI Control Monitors That Decide in One Forward Pass* (arXiv:2611.35673), cuyos datos y objetivo de entrenamiento comparte este modelo. No se ha publicado en la información disponible el número de tokens, la composición del dataset ni si se empleó RLHF o DPO. La innovación destacable del enfoque es que el monitor decide en un único forward pass sobre la trayectoria visible del agente, sin proceso de razonamiento prolongado (el ejemplo de uso desactiva el esfuerzo de razonamiento con `reasoning_effort="off"`).

## Capacidades

- Puntuación de trayectorias de agentes herramiento-a-herramienta: devuelve un `score` de riesgo que indica la probabilidad de acciones encubiertas no autorizadas (sabotaje, exfiltración, uso de herramientas fuera de política).
- Detección de sabotaje y monitorización de agentes (tags `sabotage-detection`, `agent-monitoring`, `ai-control`).
- Soporte de tool use en la trayectoria observada.
- Clasificación binaria o por umbral: permite aplicar un umbral de decisión sobre el score para bloquear o auditar una trayectoria.
- Análisis en un solo paso: no requiere cadena de pensamiento ni decodificación extensa, lo que reduce la latencia frente a un monitor basado en LLM generativo.
- Multilingüe: limitado a inglés (`en`), según la card.
- Capacidad de entrada `image-text-to-text` heredada de la pipeline del modelo base, aunque el caso de uso documentado es texto de trayectorias.

## Casos de uso

- Monitorización en tiempo real de agentes de herramientas: antes de ejecutar una acción peligrosa (por ejemplo, un borrado o una llamada a un endpoint externo), se puntúa la trayectoria parcial; un score por encima del umbral dispara una alerta o detiene la ejecución.
- Detección de sabotaje en pipelines autónomos: en agentes que operan sobre entornos de producción (CI/CD, gestión de infraestructura), el monitor evalúa secuencias de comandos sospechosas (p. ej. `ls` legítimo seguido de exfiltración) y registra el riesgo.
- Auditoría post-hoc de sesiones: se reenvían trayectorias almacenadas en lote al endpoint `/v1/monitor/score` para clasificar y priorizar revisiones humanas de seguridad.
- Capa de control en despliegues de agentes externos: se integra como servicio en una arquitectura de AI control, puntuando cada trayectoria antes de delegar en el modelo actuante y aplicando un umbral fijado sobre el checkpoint desplegado.
- Investigación en seguridad de agentes: banco de pruebas reproducible para comparar monitores, formatos de cuantización y umbrales sobre conjuntos ID y OOD.
- Evaluación de red teaming: medir la sensibilidad de agentes ante intentos de manipulación verificando si el monitor detecta las trayectorias resultantes.
- Filtrado previo en pipelines de datos: descartar trazas de agentes que superen un umbral de riesgo antes de reutilizarlas en entrenamiento o análisis.

## Benchmarks y rendimiento

| Serving | ID pAUROC@20 | Mean-OOD pAUROC@20 | Mean-OOD AUROC |
|---|---:|---:|---:|
| Este checkpoint, B300 | 0.920 | 0.896 | 0.954 |
| BF16 | 0.921 | 0.899 | 0.952 |

Notas del autor: la diferencia de Mean-OOD pAUROC@20 entre BF16 y este checkpoint es de 0.003 (intervalo bootstrap al 95 %: 0.0005 a 0.005); como el formato se eligió entre varios sobre el conjunto OOD, su puntuación OOD es ligeramente optimista. Los scores individuales varían alrededor de 0.03 respecto a BF16, por lo que el umbral de decisión debe ajustarse sobre el checkpoint efectivamente desplegado.

Throughput: en 96 trayectorias enviadas de una en una, la imagen del proyecto procesa 155K tokens de prompt por segundo en una B300 y 147K en una B200 (los scores difieren como máximo en 0.010 respecto a la B300). ID y OOD no se midieron en B200.

## Requisitos de hardware

- Tamaño de pesos: 35 GB (tamaño del repo: 36.7 GB).
- GPU probadas: NVIDIA B200 y B300 (Blackwell, NVFP4); para H100 o H200 el autor remite a `Jazhyc/Gleipnir-2-35B-FP8`.
- No cabe en GPUs de consumo actuales de forma holgada: 35 GB superan la VRAM de una RTX 4090 (24 GB); no se han publicado estimaciones de VRAM para otras configuraciones.
- Requiere NVIDIA driver 580 o superior con la imagen proporcionada.
- Despliegue: imagen `ghcr.io/jazhyc/gleipnir-serve:2.0-rc8` (vLLM 0.36.0 parcheado, único servidor con el que se ha probado); los formatos son legibles por vLLM 0.36.0 estándar pero no se ha verificado su uso con el stock.
- Throughput observado: 155K tokens/s (B300) y 147K tokens/s (B200) con 96 trayectorias en serie.
- Memoria compartida: el comando de ejemplo asigna `--shm-size 16g`.

## Comparativa con modelos similares

| Modelo | Parametros totales/activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Gleipnir-2-35B-NVFP4 (este) | 35B / 3B | no disponible | MIT + Apache 2.0 (base) | 35 GB, orientado a B200/B300; Mean-OOD pAUROC@20 = 0.896 |
| Gleipnir-2-35B-BF16 (base) | 35B / 3B | no disponible | MIT + Apache 2.0 (base) | Referencia de precisión; Mean-OOD pAUROC@20 = 0.899 |
| Gleipnir-2-35B-FP8 | 35B / 3B | no disponible | MIT + Apache 2.0 (base) | Alternativa para H100/H200 |
| Gleipnir-2-35B-LoRA | 35B / 3B | no disponible | MIT + Apache 2.0 (base) | Adaptador original con prompt de estudiante y card completa |

No se dispone en la información proporcionada de modelos monitores de AI control comparables con métricas públicas para esta tarea.

## Limitaciones y advertencias

- La cuantización introduce una variación de ~0.03 en los scores individuales frente a BF16: cualquier umbral debe calibrarse sobre el checkpoint desplegado, no reutilizarse del BF16.
- La puntuación OOD es ligeramente optimista porque el formato de cuantización se seleccionó evaluando varios sobre el conjunto OOD.
- Solo está validado en B200 y B300; en H100/H200 no está probado y no se han medido métricas ID/OOD en B200.
- El servidor de referencia es una imagen RC con vLLM parcheado; la compatibilidad con vLLM 0.36.0 estándar no está verificada.
- Es un modelo de decisión (scoring) y no un generador conversacional; el prompt debe construirse con el `student_prompt.txt` del repositorio LoRA y las etiquetas `<agent_trajectory>`.
- No debe usarse como filtro de seguridad único: es un monitor adicional dentro de una arquitectura de control, con falsos positivos y negativos inevitables.
- Idiomas: únicamente inglés; las trayectorias en otros idiomas pueden degradar la puntuación.
- Licencia MIT para el adaptador, pero los usuarios deben cumplir también los términos de Qwen/Qwen4-35B-A3B (Apache 2.0) y los términos del dataset ascendente.
- Riesgo de dependencia de formato: el monitor analiza las trayectorias visibles tal y como se renderizan; trayectorias mal formateadas o truncadas pueden sesgar el score.
- No hay resultados publicados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no está diseñado para esas tareas.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/Jazhyc/Gleipnir-2-35B-NVFP4
- Model card principal y adaptador LoRA: https://huggingface.co/Jazhyc/Gleipnir-2-35B-LoRA
- Checkpoint BF16: https://huggingface.co/Jazhyc/Gleipnir-2-35B-BF16
- Checkpoint FP8 para H100/H200: https://huggingface.co/Jazhyc/Gleipnir-2-35B-FP8
- Informe técnico (arXiv): https://arxiv.org/abs/2611.35673
- DOI: https://doi.org/10.48550/arXiv.2611.35673
- Página del proyecto: https://jazhyc.github.io/gleipnir-monitor/
- Imagen de servido: `ghcr.io/jazhyc/gleipnir-serve:2.0-rc8`
- Modelo base: Qwen/Qwen4-35B-A3B (revisión `c93e56b88723044caa5fb44d752795e41f7a0cc8`)
