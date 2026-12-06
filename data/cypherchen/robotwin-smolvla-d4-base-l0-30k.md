# CypherChen/robotwin-smolvla-d4-base-l0-30k

## Resumen

SmolVLA D4_base_L0_30k es un checkpoint de un modelo de visión-lenguaje-acción (VLA) entrenado sobre el conjunto de datos `PlaceObjectBasket_mix400`, presumiblemente dentro del entorno de simulación RoboTwin 2.0. Lo publica el usuario CypherChen en Hugging Face y corresponde a la iteración 30.000 de un entrenamiento cuyo identificador interno era `mix400_base`. El modelo está pensado para control robótico: recibe observaciones visuales e instrucciones en lenguaje natural y emite acciones motrices, no texto libre.

La información disponible es muy limitada. La model card únicamente reporta una tasa de éxito del 50 % (5 de 10 episodios) en la tarea de colocar objetos en una cesta, y advierte de que la correspondencia entre el nombre del checkpoint y el modelo final es una inferencia que debe verificarse contra el `train_config.json`. No se documentan arquitectura, número de parámetros, contexto, licencia ni idiomas.

Por el nombre, el modelo se apoya en la familia SmolVLA, una propuesta de VLA ligera orientada a inferencia en hardware de consumo, pero esta ficha no puede confirmar esa correspondencia a partir de los datos aportados. El repositorio ocupa 0,9 GB en formato safetensors y no registra descargas ni interacciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente VLA basada en SmolVLA; no confirmado) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (las instrucciones de la tarea están en inglés según el nombre del dataset) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo. El nombre sugiere una variante de SmolVLA, un modelo de visión-lenguaje-acción compacto, pero la model card no lo confirma ni detalla la composición del backbone visual, del codificador de lenguaje ni del cabezal de acciones. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste fino supervisado, RLHF o DPO.

El checkpoint se entrenó sobre el dataset `PlaceObjectBasket_mix400`, asociado a la tarea de colocar un objeto en una cesta dentro de RoboTwin 2.0. La ruta de origen indica un entrenamiento ejecutado en el entorno `RoboTwin2.0-vla` y la evaluación se realizó en la máquina etiquetada como `lab-5070ti`. El autor advierte de que la asignación de nombre (`mix400_base` a `D4_base_L0_30k`) es una inferencia y debe contrastarse con el fichero `train_config.json`, que no se incluye en la información disponible.

## Capacidades

- Control robótico de manipulación: el modelo traduce observaciones visuales e instrucciones de tarea en acciones motrices, orientado a la tarea de colocar objetos en una cesta.
- Percepción visual: procesa imágenes del entorno de simulación como entrada.
- Comprensión de instrucciones en lenguaje natural: el nombre del dataset sugiere instrucciones en inglés, aunque no se confirma el idioma.
- Ejecución de políticas de imitación: el checkpoint corresponde a una política entrenada por imitación sobre demostraciones, no a un modelo generativo de texto.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y agentes: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito (thinking mode): no disponible.
- Visión general, audio u otras modalidades: no disponible.

## Casos de uso

- Evaluación de políticas VLA en simulación: el checkpoint sirve para reproducir la tarea `PlaceObjectBasket` en RoboTwin 2.0 y comparar la tasa de éxito del 50 % con otras iteraciones o configuraciones.
- Investigación en imitación robótica: útil como punto de partida para estudiar el efecto del número de pasos de entrenamiento (30.000) sobre el rendimiento en tareas de manipulación.
- Baseline para experimentos de mezcla de datos: el identificador `mix400` sugiere un entrenamiento con una mezcla de 400 episodios o configuraciones; el checkpoint permite comparar contra variantes con otras mezclas.
- Pruebas de transferencia sim-to-real: aunque no hay evidencia documentada, el modelo puede emplearse como candidato para experimentos de transferencia a un robot físico tras validación en simulación.
- Docencia y prototipado en robótica: al ocupar 0,9 GB, es manejable para entornos de laboratorio con GPUs de consumo, como la `lab-5070ti` citada por el autor.
- Auditoría de checkpoints publicados: sirve como caso práctico para verificar la trazabilidad entre nombres de checkpoint, configuraciones de entrenamiento y resultados de evaluación.
- Integración en pipelines de evaluación automática: puede incorporarse a un banco de pruebas que ejecute episodios en RoboTwin 2.0 y registre tasas de éxito.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| Tasa de éxito en `PlaceObjectBasket` | 50 % (5/10 episodios) | Evaluación propia del autor, sin detalles del protocolo |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,9 GB en safetensors, por lo que los pesos en precisión original caben holgadamente en GPUs de consumo.
- GPU recomendadas: no disponible. El autor menciona una máquina `lab-5070ti`, lo que sugiere que el entrenamiento o la evaluación se realizaron en una RTX 5070 Ti.
- Compatibilidad con GPU de consumo: probable dada la huella del repositorio, aunque no confirmada.
- Opciones de despliegue: no disponible. Al tratarse de un modelo de acciones y no de texto, no se aplican vLLM, llama.cpp u Ollama; el despliegue requeriría el entorno de RoboTwin 2.0 o un runtime compatible con SmolVLA.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolVLA D4_base_L0_30k | no disponible | no disponible | 50 % en `PlaceObjectBasket` | no disponible | Hugging Face |
| SmolVLA (original) | no disponible en esta ficha | no disponible | no disponible | no disponible | Hugging Face |
| OpenVLA | no disponible en esta ficha | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para establecer una comparativa rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Trazabilidad dudosa: el propio autor advierte de que la correspondencia entre `mix400_base` y `D4_base_L0_30k` es una inferencia y debe verificarse contra `train_config.json`.
- Muestra de evaluación mínima: la tasa de éxito del 50 % se calcula sobre solo 10 episodios, lo que implica un intervalo de confianza muy amplio y poca fiabilidad estadística.
- Licencia no especificada: no se puede confirmar el uso comercial ni la redistribución.
- Idiomas no documentados: no se puede garantizar el funcionamiento con instrucciones en castellano u otros idiomas.
- Ámbito restringido: es un checkpoint de política para una tarea concreta en simulación, no un modelo de propósito general; su uso fuera de `PlaceObjectBasket` no está validado.
- Riesgo de sobreajuste al simulador: no hay evidencia de robustez ante variaciones de iluminación, texturas u objetos del mundo real.
- Sin datos de sesgos, alucinación o seguridad: no disponibles.
- Repositorio sin descargas ni interacciones: no hay comunidad que haya validado el checkpoint de forma independiente.
- Ausencia de documentación técnica: no se incluyen arquitectura, hiperparámetros ni configuración de entrenamiento en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/CypherChen/robotwin-smolvla-d4-base-l0-30k
