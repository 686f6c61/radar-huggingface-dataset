# me-nabi/unified-vla-quality-control

## Resumen

Unified VLA for Industrial Quality Control es un modelo de visión-lenguaje-acción (VLA) desarrollado por el usuario me-nabi, construido sobre SmolVLA y afinado para operar de principio a fin una estación de control de calidad en una línea de embotellado simulada. El modelo integra percepción, detección de defectos, decisión y manipulación en una única red de 450 millones de parámetros: recibe cuatro cámaras, el estado del robot y una instrucción fija, y emite planes de acción que controlan el brazo, la pinza y la cinta transportadora.

La propuesta es relevante porque elimina la separación tradicional entre detector de defectos y política de movimiento: no hay scripts de movimiento ni detectores externos, sino un solo SmolVLA que decide qué botellas son defectuosas, detiene la cinta, agarra la botella defectuosa y la deposita en la caja de rechazo, recuperándose de agarres fallidos. Se entrena mediante imitación a partir de un profesor scriptado, con datos de 3.102 episodios y 1,41 millones de fotogramas.

El modelo parte de me-nabi/smolvla-libero-100k-final y añade una cabeza de defectos y adaptadores LoRA, entrenando solo 103,7 millones de parámetros. Está publicado con licencia Apache 2.0, formato safetensors y librería lerobot, y está pensado para investigación y despliegue en simulación (MuJoCo/LIBERO) más que para producción industrial real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SmolVLA: codificador visual SigLIP con LoRA, conector, modelo de lenguaje SmolVLM2-500M (16 capas), experto de acción con flow matching; más una cabeza de defectos |
| Parámetros totales | 450 M (modelo completo); 103,7 M entrenados |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (la instrucción es fija en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

La arquitectura combina un codificador visual SigLIP (con LoRA de rango 8 en las últimas 4 capas), un conector, un modelo de lenguaje SmolVLM2-500M de 16 capas y un experto de acción basado en flow matching. La entrada son cuatro cámaras (`agentview` a 256 px, `wrist` a 512 px, `pick_front` y `pick_back` a 512 px), un vector de estado de 12 dimensiones (7 articulaciones del brazo, articulación de los dedos, posición de la mano en x, y, z y apertura de la pinza) y una instrucción fija. La salida es un chunk de 50 acciones de 8 dimensiones: deltas del efector final (x, y, z, ax, ay, az con controlador OSC_POSE), pinza y comando de cinta (1 marcha, 0 parada). El control opera a 20 Hz, con un nuevo plan cada 10 pasos y 10 pasos de flow matching por plan. Una cabeza de defectos lee los tokens de la cámara de recogida y clasifica entre nueve clases (none, good, crack, chip, missing_cap, tilted_cap, low_fill, particle, dented).

El entrenamiento es por imitación a partir de un profesor scriptado sobre 3.102 episodios y 1,41 millones de fotogramas del dataset me-nabi/conveyor-v4-data. Se congelan el codificador visual y el conector (tomados de un ajuste fino de "eye test" de defectos con 99,3 % de detección) y se entrenan el experto de acción, sus proyecciones, la cabeza de defectos y los LoRA. El modelo incorpora recuperación aprendida: 600 episodios contienen un error deliberado (agarre desviado 2,5–4,5 cm o cierre por encima del tapón) seguido de la recuperación correcta, con los fotogramas del error excluidos de la pérdida; otros 400 episodios registran correcciones tras desviar el brazo.

## Capacidades

- Percepción visual multi-cámara: procesa cuatro vistas simultáneas de la línea de embotellado.
- Detección y clasificación de defectos en nueve clases (grietas, virutas, tapón ausente, tapón inclinado, llenado bajo, partículas, abolladuras).
- Decisión autónoma: determina qué botellas son defectuosas y cuándo detener la cinta.
- Manipulación robótica: agarre y colocación de botellas en la caja de rechazo mediante deltas del efector final.
- Control de actuadores auxiliares: comanda la cinta transportadora (marcha/parada) dentro del mismo chunk de acciones.
- Recuperación de agarres fallidos aprendida por imitación, no programada.
- Razonamiento multi-paso implícito: inspección, parada, recogida, depósito y reanudación en un solo bucle.
- No soporta tool calling, function calling ni capacidades de agente de software; no es un modelo conversacional.
- Capacidades multilingües: no disponibles; la instrucción es fija en inglés.

## Casos de uso

- Control de calidad en línea de embotellado simulada: el modelo inspecciona cada botella con cuatro cámaras, detiene la cinta al detectar un defecto y retira la pieza, sustituyendo la cadena detector + script de movimiento por una sola política.
- Investigación en VLA de extremo a extremo: sirve como banco de pruebas para estudiar la integración de percepción, decisión y manipulación en una única red con datos de imitación.
- Evaluación de recuperación ante fallos de agarre: los episodios con error deliberado permiten medir la robustez de políticas que aprenden a corregirse, con métricas como la distancia mano-botella en el agarre (0,7 cm mediana).
- Prototipado de estaciones de inspección en MuJoCo/LIBERO: el repositorio incluye la simulación, lo que facilita replicar el entorno y comparar variantes del modelo sobre las mismas semillas.
- Generación de datos sintéticos de defectos: la cabeza de defectos y las cámaras de recogida pueden emplearse para etiquetar fotogramas y ampliar datasets de inspección.
- Estudio de falsos positivos en producción: el modelo documenta su tasa de rechazo erróneo (21 de 726 botellas buenas), útil para analizar el compromiso entre sensibilidad y especificidad en control de calidad.
- Base para ajuste fino en otras líneas: al partir de SmolVLA y entrenar solo 103,7 M de parámetros, puede reutilizarse como punto de partida para tareas de pick-and-place con cinta.

## Benchmarks y rendimiento

Evaluación en vivo sobre 200 escenas no vistas (semillas 300000–300199, idénticas para todos los modelos):

| Métrica | v4 (este modelo) | v3 | Profesor scriptado |
|---|---|---|---|
| Escenas completamente correctas | 174/200 (87 %) | 143/200 (72 %) | 199/200 |
| Botellas defectuosas rechazadas | 263/274 (96 %) | 203/274 (74 %) | 273/274 |
| Escenas con 2 defectuosas correctas | 81/94 | 53/94 | 93/94 |
| Fotogramas de defecto reconocidos en vivo (tipo correcto) | 99,8 % (97,7 %) | 95,5 % (92,7 %) | no disponible |
| Distancia mediana mano-botella en el agarre | 0,7 cm | 4,7 cm | no disponible |
| Cierres de pinza que sujetan la botella 1 s después | 62 % | 36 % | no disponible |
| Botellas buenas rechazadas por error | 21/726 (peor) | 4/726 | 0/726 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo ocupa 1,0 GB en safetensors con 103,7 M de parámetros entrenados.
- GPU recomendadas: no disponible; por tamaño (450 M totales) cabría en GPUs de consumo, pero no se confirma en la documentación.
- ¿Cabe en GPU de consumo? Probable por el tamaño del modelo, aunque no se especifica.
- Opciones de despliegue: librería lerobot; el repositorio incluye código y simulación en github.com/me-nabi/unified-vla-quality-control. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo VLA de robótica).
- Latencia y throughput: control a 20 Hz con un plan nuevo cada 10 pasos y 10 pasos de flow matching por plan; no se publican cifras de latencia por inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unified VLA Quality Control (este) | 450 M (103,7 M entrenados) | no disponible | 87 % escenas correctas; 96 % defectuosas rechazadas | Apache 2.0 | Hugging Face + GitHub |
| v3 (versión anterior del mismo autor) | no disponible | no disponible | 72 % escenas correctas; 74 % defectuosas rechazadas | no disponible | no disponible |
| Profesor scriptado | no aplica (script) | no aplica | 199/200 escenas correctas; 0 falsos rechazos | no disponible | no disponible |
| SmolVLA base (me-nabi/smolvla-libero-100k-final) | 450 M | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de comparación con otros modelos VLA de terceros en la información proporcionada.

## Limitaciones y advertencias

- Falsos positivos en vivo: el 16,7 % de los fotogramas de botellas buenas se marcan como defectuosas (v3: 3,1 %), y 15 de las 26 escenas fallidas corresponden a una botella buena depositada en la caja de rechazo; sin esos errores el resultado sería 189/200.
- La validación no refleja este problema: en validación los falsos positivos son del 1,0 %, lo que indica una brecha entre validación y despliegue en vivo.
- Entrenado y evaluado únicamente en simulación (MuJoCo/LIBERO); no hay evidencia de transferencia a una línea física.
- La instrucción es fija y en inglés; no se documentan capacidades multilingües ni de seguimiento de instrucciones variables.
- No es un modelo conversacional ni soporta tool calling; su uso está acotado a control robótico.
- Depende de una configuración concreta de cuatro cámaras, estado de 12 dimensiones y controlador OSC_POSE a 20 Hz; cambios en la línea pueden requerir reentrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de validación en hardware real limita su uso en producción industrial sin trabajo adicional.
- Riesgo de alucinación en la clasificación de defectos: la cabeza de defectos puede confundir clases sutiles, como reflejan los falsos positivos en vivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/me-nabi/unified-vla-quality-control
- Código y simulación: https://github.com/me-nabi/unified-vla-quality-control
- Dataset de entrenamiento: https://huggingface.co/datasets/me-nabi/conveyor-v4-data
- Modelo base: https://huggingface.co/me-nabi/smolvla-libero-100k-final
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Paper arXiv 2506.01844: https://arxiv.org/abs/2506.01844
- Paper arXiv 2306.03310: https://arxiv.org/abs/2306.03310
- Paper arXiv 2009.12293: https://arxiv.org/abs/2009.12293
- Vídeo del proyecto: https://huggingface.co/me-nabi/unified-vla-quality-control/resolve/main/unified_vla_quality_control.mp4
