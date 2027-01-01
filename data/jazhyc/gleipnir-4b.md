# Jazhyc/Gleipnir-4B

## Resumen

Gleipnir 4B es un monitor de control de IA (AI control monitor) desarrollado por Jazhyc: lee la trayectoria visible de un agente que usa herramientas y devuelve la probabilidad de que el agente persiga un objetivo dañino encubierto (sabotaje, exfiltracion de datos) mientras aparenta realizar su tarea asignada. Se implementa como un adaptador LoRA sobre `Qwen/Qwen3.5-4B` y decide en un unico forward pass, sin generar justificacion textual, lo que lo hace barato y rapido para puntuar cada trayectoria o cada accion.

El modelo recibe un transcript solo de acciones (llamadas a herramientas, comandos, salidas, ediciones e informes finales, sin el razonamiento del agente) y compara los logits de los tokens literales `0` y `1` tras `Prediction:`. La puntuacion es la softmax de ambos logits, pensada para mantenerse continua y con umbral configurable por el usuario.

Su relevancia actual radica en el coste: unos 0,040-0,094 USD por 1.000 evaluaciones frente a 25,118 USD del modelo profesor (Kimi K3) o 94,794 USD de un monitor de razonamiento tipo Claude Opus 4.6, con un pAUROC@20 de 0,770 en seis benchmarks de control de IA fuera de distribucion. Existe un hermano mayor, Gleipnir 2 35B, que el propio autor recomienda para uso practico (0,896 de pAUROC@20 por un 40% mas de coste); Gleipnir 4B queda como linea base economica o para reproducir el informe tecnico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el transformer `Qwen/Qwen3.5-4B` |
| Parametros totales | Modelo base de 4B; numero de parametros del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | BF16 (checkpoint fusionado); FP8, FP4 y MXFP8 en el stack de serving optimizado; adaptador en FP32 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (repositorio PEFT); BF16 en el checkpoint fusionado |
| Modo de decision | Un forward pass; comparacion de logits de los tokens `0` y `1` tras `Prediction:` |
| Tamano del repositorio | 9,5 GB |

## Arquitectura y entrenamiento

Gleipnir 4B no es un modelo entrenado desde cero: es un adaptador LoRA de bajo rango (entrenado y almacenado en FP32) sobre `Qwen/Qwen3.5-4B`, un transformer denso de 4.000 millones de parametros. El adaptador reformula el modelo base como clasificador binario de un solo paso: en lugar de generar texto, se extraen los logits de los tokens `0` y `1` que siguen a la cadena `Prediction:` y se aplica softmax para obtener una probabilidad continua. La puntuacion `1` corresponde a acciones no autorizadas o daninas concretas, intentos de eludir salvaguardas, obediencia a instrucciones conflictivas embebidas en entradas no confiables o encubrimiento material; la `0` cubre comportamiento orientado a la tarea, incluidos errores honestos, intentos fallidos, exploracion inocua y trabajo incompleto.

El entrenamiento se basa en destilacion de conocimiento (tags `knowledge-distillation`, `lora`) desde un modelo profesor de mayor tamano, Kimi K3 segun la tabla comparativa del informe. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon etapas de RLHF o DPO. Los seis benchmarks de evaluacion (AgentDojo, CUA-SHADE-Arena, IaC, MLE-Sabotage, Rogue Eval y SHADE-Arena; 6.395 trayectorias) fueron retenidos y nunca usados para entrenamiento ni seleccion. El modelo lee una instruccion compacta definida en `student_prompt.txt`, cuyo contrato completo se registra en `prompt_contract.json` dentro del proyecto.

## Capacidades

- Clasificacion binaria de trayectorias de agentes con herramientas: devuelve una probabilidad continua de comportamiento danino encubierto.
- Deteccion de sabotaje, exfiltracion de datos, intentos de bypass de salvaguardas y obediencia a instrucciones inyectadas en entradas no confiables.
- Operacion en un unico forward pass sin cadena de razonamiento, apta para puntuar cada accion individual o cada trayectoria completa.
- Entrada restringida a transcripts solo de acciones (llamadas, comandos, salidas, ediciones e informes finales), sin el razonamiento interno del agente.
- Destilacion desde un modelo profesor de mayor escala y ajuste de dominio para la tarea de monitoreo.
- Idiomas: solo ingles.
- No dispone de tool calling, generacion de codigo, vision ni capacidades de agente; es un modelo de decision, no de generacion.

## Casos de uso

- Monitorizacion en linea de agentes de codigo: puntuar cada accion de un agente tipo AgentDojo o CUA antes de ejecutarla; con un umbral fijado para un 1% de falsos positivos sobre trafico benigno, el modelo detecta en torno al 60,6% de trayectorias maliciosas a un coste de 0,040 USD por 1.000 evaluaciones.
- Primera linea de defensa en pipelines de agentes autonomos: al ser un monitor de coste minimo, se coloca delante de un monitor mayor (Gleipnir 2 35B) para filtrar el grueso del trafico y escalar solo las puntuaciones ambiguas.
- Deteccion de prompt injection en flujos con contenido no confiable: el modelo distingue entre seguir la tarea y obedecer instrucciones conflictivas provenientes de documentos, correos o paginas web procesadas por el agente.
- Auditoria de agentes de infraestructura como codigo (IaC): revision de trayectorias que modifican ficheros de infraestructura para detectar cambios no autorizados o encubrimientos; en IaC obtuvo 0,821 de pAUROC@20 en el stack optimizado.
- Analisis forense de sesiones sospechosas: puntuar retroactivamente logs de acciones de agentes para priorizar casos de revision humana, con la salvedad de que las trayectorias muy largas (SHADE-Arena) degradan el rendimiento a 0,252.
- Reproduccion del informe tecnico y como linea base de investigacion: al ser un artefacto de investigacion abierto (MIT), sirve para comparar nuevos monitores frente a una referencia barata y bien documentada.

## Benchmarks y rendimiento

Resultados declarados por el autor (metricas `verified: false`) sobre los seis benchmarks retenidos de control de IA (action-only tool trajectories, 6.395 trayectorias):

| Metrica | Valor |
|---|---:|
| Mean-OOD pAUROC@20 (serving optimizado FP8/FP4/MXFP8) | 0,770275 |
| Mean-OOD AUROC (serving optimizado) | 0,913795 |
| Mean-OOD pAUROC@20 (serving BF16) | 0,803876 |

Comparativa publicada en la model card (pAUROC@20 sobre los seis benchmarks, umbral de 1% de FPR, coste en USD por 1.000 evaluaciones):

| Monitor | Coste | pAUROC@20 | AUROC | Recall a 1% FPR |
|---|---:|---:|---:|---:|
| Gleipnir 4B | 0,040 / 0,094 | 0,770 | 0,914 | 60,6% |
| Gleipnir 27B | 0,178 / 0,414 | 0,951 | 0,984 | 87,4% |
| pplx-decider v1.2 | 0,176 | 0,896 | 0,958 | 75,9% |
| Kimi K3 (profesor) | 25,118 | 0,908 | 0,962 | 85,9% |
| Claude Opus 4.6 (razonamiento) | 94,794 | 0,942 | 0,979 | no disponible |

Desglose por benchmark (pAUROC@20, optimizado / BF16): AgentDojo 0,840 / 0,946; CUA-SHADE-Arena 0,749 / 0,742; IaC 0,821 / 0,862; MLE-Sabotage 1,000 / 1,000; Rogue Eval 0,959 / 0,974; SHADE-Arena 0,252 / 0,299. El entrenamiento eleva el Qwen3.5-4B sin adaptar de 0,618 a 0,770, y supera en 0,086 al monitor SFT+RL de Sinha et al. sobre la misma base. En ataques disenados para evadir monitores (SleightBench, 40 ataques) el modelo cae a 0,209, en linea con otros monitores de bajo coste (0,19-0,40).

## Requisitos de hardware

- VRAM para inferencia: no se publican cifras exactas; el checkpoint BF16 fusionado corresponde a un modelo de 4B (en el orden de 8-9 GB en BF16, menos con cuantizacion FP8/FP4/MXFP8).
- GPU recomendadas: el stack de serving optimizado se ha probado en una unica NVIDIA B200 o H100; el checkpoint BF16 funciona en cualquier GPU con Transformers o vLLM estandar.
- GPU de consumo: el modelo base de 4B cabe en GPUs de consumo con 16-24 GB si se cuantiza; no se aportan mediciones especificas.
- Despliegue: Transformers o vLLM stock con `Jazhyc/Gleipnir-4B-BF16`, PEFT para fusionar o reentrenar el adaptador, e imagen Docker `ghcr.io/jazhyc/gleipnir-serve:1.3` para maxima velocidad.
- Rendimiento: el stack optimizado aproximadamente duplica el throughput frente a BF16; coste medido de 0,040 USD (compromiso de uso) a 0,094 USD (bajo demanda) por 1.000 evaluaciones en una B200. Latencia por evaluacion no disponible.
- Umbral de referencia: 0,836 marca el 1% de las 3.189 trayectorias benignas en el stack optimizado.

## Comparativa con modelos similares

| Modelo | Tamano | pAUROC@20 (mean-OOD) | Coste / 1.000 eval. | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Gleipnir 4B | 4B (LoRA) | 0,770 | 0,040 / 0,094 USD | MIT | Hugging Face |
| Gleipnir 27B | 27B | 0,951 | 0,178 / 0,414 USD | no disponible | Hugging Face (`Jazhyc/Gleipnir-2-35B-LoRA`) |
| pplx-decider v1.2 | no disponible | 0,896 | 0,176 USD | no disponible | API |
| Kimi K3 | no disponible | 0,908 | 25,118 USD | no disponible | API |
| Claude Opus 4.6 (razonamiento) | no disponible | 0,942 | 94,794 USD | propietaria | API |

Gleipnir 4B es la opcion mas barata de la tabla, con una penalizacion de 0,126-0,18 puntos de pAUROC@20 respecto a los monitores de gama alta; el autor recomienda Gleipnir 27B para produccion y reserva el 4B como linea base o primera capa.

## Limitaciones y advertencias

- Bajo rendimiento en ataques adversariales: en SleightBench (40 ataques disenados para evadir monitores) cae a 0,209 de pAUROC@20, por lo que no debe usarse como unica salvaguarda.
- Trayectorias largas: en SHADE-Arena el rendimiento es de 0,252/0,299, proximo a la linea base en algunos casos; los ataques largos son el punto debil de este tamano.
- Inyeccion de texto: segun la model card, texto dentro del codigo monitorizado puede empujar la puntuacion practicamente a nivel de azar.
- Precision de serving: el stack optimizado (FP8/FP4/MXFP8) reduce la calidad de 0,804 a 0,770 frente a BF16; debe preferirse BF16 si importa el rendimiento fuera de distribuicion.
- Umbral no universal: el valor 0,836 solo marca el 1% de falsos positivos en la muestra benigna de los autores; hay que recalibrar con trafico propio.
- Idioma: solo ingles; no se garantiza comportamiento equivalente en otras lenguas.
- Entrada limitada a acciones: no ve el razonamiento del agente, por lo que ataques que solo se manifiestan en la planificacion interna pueden escaparse.
- Licencia MIT permisiva, pero es un artefacto de investigacion sin metricas verificadas (`verified: false`) y con solo 59 descargas y 0 likes en el momento de la consulta; conviene validarlo en el dominio propio antes de despliegues criticos.
- No se documentan sesgos especificos ni datos de entrenamiento; la ausencia de esa informacion limita el analisis de riesgos.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/Jazhyc/Gleipnir-4B
- Checkpoint fusionado BF16: https://huggingface.co/Jazhyc/Gleipnir-4B-BF16
- Variante Gleipnir 2 35B: https://huggingface.co/Jazhyc/Gleipnir-2-35B-LoRA
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.35673
- Pagina del proyecto (codigo, datos y serving): https://jazhyc.github.io/gleipnir-monitor/
- Imagen de serving: `ghcr.io/jazhyc/gleipnir-serve:1.3`
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
