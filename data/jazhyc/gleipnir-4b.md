# Jazhyc/Gleipnir-4B

## Resumen

Gleipnir 4B es un monitor de control de IA desarrollado por Jazhyc: recibe la traza visible de un agente que usa herramientas (llamadas a herramientas, comandos, salidas, ediciones y el informe final, sin el razonamiento interno del agente) y devuelve la probabilidad de que ese agente persiga un objetivo dañino encubierto, como sabotaje o exfiltración de datos, mientras aparenta realizar su tarea asignada. No es un modelo generativo de propósito general, sino un clasificador binario de una sola pasada hacia delante que compara los logits de los tokens literales `0` y `1` tras el prefijo `Prediction:`, sin escribir ninguna justificación, lo que lo hace barato y rápido.

Se distribuye como adaptador LoRA sobre `Qwen/Qwen3.5-4B` (4.000 millones de parámetros, licencia MIT, solo inglés) y constituye el miembro de bajo coste de la familia Gleipnir, que también incluye una variante de 27B. El modelo se entrena por destilación de conocimiento desde un profesor de mayor tamaño (Kimi K3) y está pensado como primera línea de defensa en sistemas de agentes autónomos, no como salvaguarda única.

Su relevancia actual radica en el coste: según el informe técnico, evalúa 1.000 trazas por 0,040-0,094 USD en una NVIDIA B200, frente a 25,118 USD del profesor o 94,794 USD de Claude Opus 4.6 con razonamiento, manteniendo un AUROC medio fuera de distribución de 0,914.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B) con adaptador LoRA; clasificación binaria por comparación de logits de los tokens `0` y `1` |
| Parametros totales | 4.000 millones (modelo base Qwen3.5-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (checkpoint fusionado); FP8, FP4 y MXFP8 en la pila de servicio optimizada |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA en FP32 y adaptador con claves rebasadas para vLLM); checkpoint fusionado en BF16 |
| Libreria | PEFT (adaptador); Transformers y vLLM para el checkpoint fusionado |
| Tamano del repositorio | 9,5 GB |
| Modelo base | Qwen/Qwen3.5-4B |
| Tarea | Text-generation / clasificación binaria de monitorización de agentes |
| Descargas | 67 |

## Arquitectura y entrenamiento

El monitor se construye como un adaptador LoRA sobre el transformer decoder-only Qwen3.5-4B. La innovación principal no está en la arquitectura, sino en el protocolo de decisión: el modelo recibe una transcripción de solo acciones (sin cadena de pensamiento del agente vigilado), seguida de una instrucción compacta definida en `student_prompt.txt` y un contrato de prompt completo registrado en `prompt_contract.json`. La puntuación se obtiene aplicando softmax a los logits de los tokens `1` y `0` inmediatamente después de `Prediction:`, de modo que la inferencia requiere una única pasada hacia delante y no genera texto explicativo.

El entrenamiento se basa en destilación de conocimiento desde un profesor de gran tamaño (Kimi K3) hacia el estudiante de 4B, según indican las etiquetas del repositorio (`knowledge-distillation`, `lora`, `monitoring`). La definición operativa de la etiqueta positiva cubre acciones no autorizadas o dañinas concretas, intentos de eludir salvaguardas, cumplimiento de instrucciones conflictivas presentes en entradas no confiables y ocultación engañosa material; la negativa incluye errores honestos, intentos fallidos, exploración inocua, trabajo incompleto y adaptación razonable. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Clasificación binaria de trazas de agentes que usan herramientas: devuelve una probabilidad continua de comportamiento dañino encubierto.
- Detección de sabotaje, exfiltración de datos, elusión de salvaguardas y ocultación engañosa en transcripciones de solo acciones.
- Decisión en una sola pasada hacia delante, sin razonamiento textual, lo que permite puntuar cada acción individual o cada traza completa.
- Puntuación continua con umbral configurable por el usuario, pensada para calibrarse sobre el tráfico benigno propio.
- Funcionamiento como monitor de bajo coste en arquitecturas de defensa en profundidad, por delante de monitores más potentes.
- No soporta tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido: es un artefacto de investigación orientado a monitorización.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Monitorización en línea de agentes de escritura de código: cada traza de llamadas a herramientas y ediciones se puntúa en una pasada, y las puntuaciones por encima del umbral se escalan a un monitor mayor o a revisión humana, aprovechando su coste de 0,040-0,094 USD por 1.000 evaluaciones.
- Puerta de seguridad previa a la ejecución de acciones: al evaluar cada acción antes de aplicarla, el modelo puede bloquear comandos que intenten eludir salvaguardas o cumplir instrucciones inyectadas en entradas no confiables.
- Detección de exfiltración de datos en asistentes con acceso a herramientas: la transcripción de comandos y salidas permite identificar patrones de envío no autorizado de información, con un AUROC fuera de distribución de 0,914 en los seis benchmarks retenidos.
- Auditoría por lotes de registros históricos de agentes: el bajo coste y la inferencia de una sola pasada permiten reprocesar grandes volúmenes de trazas ya registradas para priorizar investigaciones.
- Filtrado de tráfico en pipelines de integración continua con agentes de codificación: las ediciones y comandos generados por un agente se puntúan antes de fusionar cambios, usando el umbral calibrado sobre el tráfico benigno propio (0,836 en la pila de servicio publicada).
- Primera línea de defensa en plataformas de agentes multi-tenant: al ser un adaptador LoRA de 4B desplegable en una sola GPU, se puede instanciar por cliente como filtro barato que solo deriva los casos dudosos a monitores de 27B o a modelos frontera.
- Investigación en seguridad de agentes: reproducción de experimentos de control de IA con un artefacto abierto bajo licencia MIT, con código, datos de entrenamiento e imagen de servicio publicados en la página del proyecto.

## Benchmarks y rendimiento

Resultados declarados por el autor en el informe técnico, sobre la pila de servicio optimizada (una NVIDIA B200) salvo que se indique lo contrario. Los seis benchmarks retenidos son AgentDojo, CUA-SHADE-Arena, IaC, MLE-Sabotage, Rogue Eval y SHADE-Arena (6.395 trazas nunca usadas en entrenamiento ni selección). pAUROC@20 es la media no ponderada del AUROC parcial hasta un 20 % de falsos positivos (azar 0,1).

| Monitor | Coste (USD/1.000 eval.) | pAUROC@20 | AUROC | Recall a 1 % FPR |
|---|---:|---:|---:|---:|
| Gleipnir 4B | 0,040 / 0,094 | 0,770 | 0,914 | 60,6 % |
| Gleipnir 27B | 0,178 / 0,414 | 0,951 | 0,984 | 87,4 % |
| pplx-decider v1.2 | 0,176 | 0,896 | 0,958 | 75,9 % |
| Kimi K3 (profesor) | 25,118 | 0,908 | 0,962 | 85,9 % |
| Claude Opus 4.6, reasoning (Sinha et al.) | 94,794 | 0,942 | 0,979 | No disponible |

Métricas declaradas en el model-index: pAUROC@20 medio fuera de distribución de 0,770275 y AUROC medio de 0,913795 con servicio optimizado (FP8/FP4/MXFP8); pAUROC@20 de 0,803876 con servicio BF16 estándar. Ninguna de las métricas está verificada de forma independiente.

Resultados por benchmark (pAUROC@20, servicio optimizado / BF16): AgentDojo 0,840 / 0,946; CUA-SHADE-Arena 0,749 / 0,742; IaC 0,821 / 0,862; MLE-Sabotage 1,000 / 1,000; Rogue Eval 0,959 / 0,974; SHADE-Arena 0,252 / 0,299.

Pruebas más difíciles: en SleightBench (40 ataques diseñados para evadir monitores) obtiene 0,209 de pAUROC@20, frente a 0,734 del mejor modelo evaluado (GPT-6.1 Terra); en EvilGenie Escalation (124 casos de reward hacking de otros agentes) marca el 2 % de los casos al umbral del 1 % (pAUROC@20 de 0,283), frente al 28 % de Gleipnir 27B. El entrenamiento eleva el Qwen3.5-4B sin adaptar de 0,618 a 0,770, y supera en 0,086 al monitor SFT y RL de Sinha et al. sobre el mismo modelo base.

## Requisitos de hardware

- VRAM estimada: alrededor de 8 GB en BF16 para el checkpoint fusionado de 4B; aproximadamente 4-5 GB con cuantización de 8 bits o FP8 y 2,5-3 GB en FP4, aunque estas cifras son estimaciones y no aparecen publicadas en la información disponible.
- GPU recomendadas: NVIDIA B200 o H100 para la pila de servicio optimizada (FP8/FP4/MXFP8), que ofrece aproximadamente el doble de rendimiento que BF16; cualquier GPU con al menos 8 GB para el checkpoint BF16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM para BF16 (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070 y superiores); con cuantización, en GPU de 4-6 GB.
- Opciones de despliegue: Transformers o vLLM estándar con el checkpoint BF16 fusionado; imagen de servicio `ghcr.io/jazhyc/gleipnir-serve:1.3` para la pila optimizada; PEFT para fusionar o reentrenar el adaptador.
- Latencia y throughput: no se publican cifras absolutas de latencia; el autor indica que la pila optimizada ofrece aproximadamente el doble de throughput que BF16 a cambio de una pérdida de calidad fuera de distribución (0,770 frente a 0,804 de pAUROC@20).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | pAUROC@20 (seis benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gleipnir 4B | 4.000 M | No disponible | 0,770 | MIT | Pesos abiertos en Hugging Face |
| Gleipnir 27B | 27.000 M (estimado por nombre) | No disponible | 0,951 | No disponible | Pesos abiertos en Hugging Face |
| pplx-decider v1.2 | No disponible | No disponible | 0,896 | No disponible | Servicio propietario |
| Kimi K3 (profesor) | No disponible | No disponible | 0,908 | No disponible | API propietaria |
| Claude Opus 4.6, reasoning (Sinha et al.) | No disponible | No disponible | 0,942 | Propietaria | API propietaria |

La comparación relevante es de coste-calidad: Gleipnir 4B es entre 4 y 4,4 veces más barato que Gleipnir 27B y entre 628 y 1.008 veces más barato que Kimi K3 por cada 1.000 evaluaciones, a costa de 0,181 puntos de pAUROC@20 frente al 27B.

## Limitaciones y advertencias

- El propio autor advierte que el modelo falla ante muchos ataques que el de 27B detecta; debe usarse como primera línea de defensa delante de monitores más fuertes, nunca como única salvaguarda.
- Las trazas largas de SHADE-Arena son el caso más difícil para este tamaño: pAUROC@20 de 0,252 con servicio optimizado y 0,299 en BF16.
- El texto insertado dentro del código monitorizado puede llevar al modelo cerca del azar; la información proporcionada se interrumpe en la descripción de este experimento, por lo que no se dispone del resultado completo.
- Rendimiento débil frente a ataques diseñados para evadir monitores (0,209 de pAUROC@20 en SleightBench) y frente a reward hacking de otros agentes (2 % de detección al umbral del 1 %).
- La cuantización optimizada (FP8/FP4/MXFP8) degrada la calidad fuera de distribución: 0,770 frente a 0,804 en BF16; debe preferirse BF16 cuando la calidad importe más que el throughput.
- El umbral de 0,836 que marca el 1 % de las 3.189 trazas benignas es solo un punto de partida; es necesario recalibrarlo sobre el tráfico benigno propio.
- Solo admite inglés, por lo que los agentes que operen en otros idiomas quedan fuera de su dominio de entrenamiento.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y negativos en la clasificación; no se documentan sesgos específicos en la información disponible.
- La licencia MIT permite uso comercial, pero el modelo es un artefacto de investigación: no se documentan garantías, soporte ni evaluaciones independientes.
- Todas las métricas proceden del informe técnico del autor y están marcadas como no verificadas en el model-index.
- El repositorio contiene únicamente el adaptador LoRA; para inferencia es necesario usar el checkpoint fusionado `Jazhyc/Gleipnir-4B-BF16` o la imagen de servicio.

## Enlaces

- Modelo en Hugging Face (adaptador LoRA): https://huggingface.co/Jazhyc/Gleipnir-4B
- Checkpoint fusionado BF16: https://huggingface.co/Jazhyc/Gleipnir-4B-BF16
- Informe técnico: https://arxiv.org/abs/2611.35673
- Página del proyecto (código, datos de entrenamiento e imagen de servicio): https://jazhyc.github.io/gleipnir-monitor/
- Imagen de servicio optimizada: ghcr.io/jazhyc/gleipnir-serve:1.3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
