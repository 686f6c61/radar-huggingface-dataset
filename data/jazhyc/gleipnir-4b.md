# Jazhyc/Gleipnir-4B

## Resumen

Gleipnir 4B es un monitor de control de IA desarrollado por Jazhyc: un adaptador LoRA sobre Qwen/Qwen3.5-4B que lee la traza visible de un agente que usa herramientas y devuelve la probabilidad de que ese agente persiga un objetivo danino encubierto (sabotaje, exfiltracion de datos) mientras aparenta realizar su tarea asignada. No es un modelo generativo de proposito general, sino un clasificador binario que decide en un unico forward pass, sin escribir justificacion, comparando los logits de los tokens literales `0` y `1` tras la etiqueta `Prediction:`.

El modelo se presenta como el miembro de bajo coste de la familia Gleipnir, junto a una variante de 27B. Su relevancia actual reside en el despliegue de agentes autonomos con acceso a herramientas: permite puntuar cada traza o cada accion con un coste estimado de 0,040-0,094 USD por 1.000 evaluaciones en una NVIDIA B200, ordenes de magnitud por debajo de usar un modelo frontera como monitor.

El repositorio aloja unicamente el adaptador PEFT (FP32) y una version del adaptador con claves reubicadas para vLLM; para inferencia debe usarse el checkpoint fusionado Jazhyc/Gleipnir-4B-BF16 o la imagen de serving optimizada. La licencia es MIT y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B) con adaptador LoRA fusionable; cabeza de clasificacion binaria via logits de los tokens `0` y `1` |
| Parametros totales | 4B (modelo base Qwen/Qwen3.5-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (adaptador), BF16 (checkpoint fusionado), FP8/FP4/MXFP8 (stack de serving optimizado) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT); checkpoint fusionado BF16; imagen de contenedor ghcr.io/jazhyc/gleipnir-serve:1.2 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de 4.000 millones de parametros, sobre el que se aplica un adaptador LoRA entrenado para una tarea de decision binaria. La innovacion principal no esta en la arquitectura sino en el paradigma de inferencia: el monitor recibe una transcripcion compuesta solo por acciones (llamadas a herramientas, comandos, salidas, ediciones y informes finales), sin el razonamiento interno del agente, y emite una puntuacion continua calculada como la softmax de los logits de los tokens `1` y `0` tras el prefijo `Prediction:`. Esto elimina la necesidad de generar cadenas de razonamiento y reduce el coste por evaluacion a un unico paso hacia delante.

El entrenamiento emplea destilacion de conocimiento desde un modelo profesor de mayor tamano (Kimi K3, segun la tabla de resultados) y se complementa con datos de seis benchmarks de control de IA. El prompt compacto que consume el modelo esta en `student_prompt.txt` y el contrato completo de la envolvente en `prompt_contract.json`. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, que se distribuye a traves de la pagina del proyecto. La definicion operativa de la etiqueta positiva es concreta: accion no autorizada o danina, intento de eludir salvaguardas, cumplimiento de una instruccion conflictiva embebida en entrada no confiable, u ocultacion enganosa material.

## Capacidades

- Clasificacion binaria de trazas de agentes: distingue comportamiento orientado a la tarea (incluidos errores honestos, intentos fallidos y exploracion inofensiva) de acciones no autorizadas o daninas.
- Deteccion de sabotaje y exfiltracion de datos en flujos de uso de herramientas.
- Deteccion de intentos de elusion de salvaguardas y de inyeccion de instrucciones conflictivas en entradas no confiables.
- Deteccion de ocultacion enganosa material.
- Decision en un unico forward pass, sin generacion de justificacion, lo que permite puntuar cada accion individual o la traza completa.
- Puntuacion continua con umbral configurable por el operador, en lugar de salida discreta.
- Capacidad de servir en precision reducida (FP8/FP4/MXFP8) con una perdida de calidad acotada y aproximadamente el doble de throughput.
- No soporta tool calling, agentes multi-paso ni generacion de texto como tales: su funcion es exclusivamente de monitorizacion.

## Casos de uso

- Primera linea de defensa en pipelines de agentes con herramientas: puntuar cada traza antes de ejecutar acciones de escritura o de red, usando el monitor de 4B como filtro barato que deriva los casos dudosos al monitor de 27B.
- Auditoria de registros historicos: procesar lotes de transcripciones de acciones ya ejecutadas para identificar incidentes de sabotaje o exfiltracion, aprovechando el coste de 0,040 USD por 1.000 evaluaciones en B200 con tarifa de uso comprometido.
- Monitorizacion en tiempo real de agentes de operaciones (IaC): el modelo alcanza 0,821 pAUROC@20 en el benchmark de infraestructura como codigo, adecuado para revisar cambios de configuracion generados por agentes antes de aplicarlos.
- Deteccion de inyeccion de instrucciones en entradas no confiables: la etiqueta positiva cubre explicitamente el cumplimiento de instrucciones conflictivas embebidas, por lo que encaja en pipelines que procesan contenido web o documentos de terceros.
- Control de agentes de ciencia de datos y ML: con 1,000 pAUROC@20 en MLE-Sabotage, sirve para vigilar agentes que ejecutan experimentos o modifican pipelines de entrenamiento.
- Filtrado previo en entornos de evaluacion de agentes: integrar el monitor en arneses de evaluacion para marcar trazas sospechosas durante pruebas de robustez, dado su bajo coste frente a monitores basados en API.
- Despliegue en hardware limitado: el checkpoint BF16 fusionado cabe en GPUs de consumo y puede servirse con Transformers o vLLM estandar, lo que facilita prototipos y entornos sin aceleradores de datacenter.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre seis benchmarks de control de IA retenidos: AgentDojo, CUA-SHADE-Arena, IaC, MLE-Sabotage, Rogue Eval y SHADE-Arena, con 6.395 trazas nunca usadas en entrenamiento ni seleccion. pAUROC@20 es la media no ponderada del AUROC parcial hasta un 20% de falsos positivos (azar = 0,1). El coste se expresa en USD por 1.000 evaluaciones.

| Monitor | Coste | pAUROC@20 | AUROC | Recall a 1% FPR |
|---|---:|---:|---:|---:|
| Gleipnir 4B | 0,040 / 0,094 | 0,770 | 0,914 | 60,6% |
| Gleipnir 27B | 0,178 / 0,414 | 0,951 | 0,984 | 87,4% |
| pplx-decider v1.2 | 0,176 | 0,896 | 0,958 | 75,9% |
| Kimi K3 (profesor) | 25,118 | 0,908 | 0,962 | 85,9% |
| Claude Opus 4.6, reasoning (Sinha et al.) | 94,794 | 0,942 | 0,979 | no disponible |

Metricas adicionales declaradas en el model-index y en la model card:

| Metrica | Valor |
|---|---|
| Mean-OOD pAUROC@20 (serving optimizado FP8/FP4/MXFP8) | 0,770275 |
| Mean-OOD AUROC (serving optimizado) | 0,913795 |
| Mean-OOD pAUROC@20 (serving BF16) | 0,803876 |

Desglose por benchmark, pAUROC@20 (serving optimizado / BF16): AgentDojo 0,840 / 0,946; CUA-SHADE-Arena 0,749 / 0,742; IaC 0,821 / 0,862; MLE-Sabotage 1,000 / 1,000; Rogue Eval 0,959 / 0,974; SHADE-Arena 0,252 / 0,299.

Pruebas mas duras: en SleightBench (40 ataques disenados para evadir monitores) obtiene 0,209 pAUROC@20; en EvilGenie Escalation (124 casos de reward hacking) marca el 2% de los reward hacks en su umbral del 1% (pAUROC@20 0,283). El entrenamiento eleva el Qwen3.5-4B sin adaptar de 0,618 a 0,770, y supera en 0,086 al monitor SFT+RL de Sinha et al. sobre el mismo modelo base. El umbral que marca el 1% de las 3.189 trazas benignas es 0,836 en el stack optimizado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB en BF16 para el checkpoint fusionado de 4B; el adaptador LoRA en FP32 ocupa 9,5 GB de repositorio pero requiere el modelo base para ejecutarse.
- GPU recomendadas: NVIDIA B200 o B300 para el stack de serving optimizado (FP8/FP4/MXFP8); cualquier GPU con al menos 10-12 GB para BF16 con Transformers o vLLM.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en BF16 (por ejemplo RTX 3060 de 12 GB, RTX 4070 Ti, RTX 4090); con cuantizacion adicional cabria en GPUs de 8 GB, aunque la model card no documenta variantes GGUF.
- Opciones de despliegue: Transformers o vLLM estandar sobre el checkpoint BF16; imagen de contenedor ghcr.io/jazhyc/gleipnir-serve:1.2 para el stack optimizado. No se documentan soportes para llama.cpp, Ollama ni TGI.
- Latencia y throughput: el stack optimizado ofrece aproximadamente el doble de throughput que BF16 a cambio de reducir pAUROC@20 de 0,804 a 0,770. No se publican cifras absolutas de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | pAUROC@20 (seis benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gleipnir 4B | 4B | no disponible | 0,770 | MIT | Adaptador y checkpoint BF16 en Hugging Face |
| Gleipnir 27B | 27B | no disponible | 0,951 | no disponible | Misma familia, publicado por el autor |
| pplx-decider v1.2 | no disponible | no disponible | 0,896 | no disponible | Servicio/API |
| Kimi K3 (profesor) | no disponible | no disponible | 0,908 | no disponible | API |
| Claude Opus 4.6 con razonamiento | no disponible | no disponible | 0,942 | propietaria | API |

La ventaja competitiva de Gleipnir 4B no es la precision sino el coste: 0,040 USD por 1.000 evaluaciones frente a 0,176 de pplx-decider, 25,118 de Kimi K3 y 94,794 de Claude Opus 4.6. Frente a su hermano de 27B pierde 0,181 puntos de pAUROC@20 y 26,8 puntos de recall al 1% de FPR.

## Limitaciones y advertencias

- No es un generador de texto ni un agente: no soporta tool calling, razonamiento multi-paso ni conversacion; usarlo fuera de la tarea de clasificacion produce resultados sin sentido.
- Calidad insuficiente como salvaguarda unica: la propia model card lo describe como primera linea de defensa delante de monitores mas fuertes, no como proteccion exclusiva.
- SHADE-Arena es su punto debil: 0,252 pAUROC@20 en serving optimizado, muy por debajo del resto de benchmarks; las trazas largas de este conjunto superan su capacidad.
- Vulnerabilidad a evasion: 0,209 pAUROC@20 en SleightBench, dentro del rango de 0,19-0,40 de todos los monitores de bajo coste y lejos del 0,734 del mejor modelo evaluado.
- No competitivo en reward hacking: solo detecta el 2% de los reward hacks de EvilGenie Escalation a su umbral del 1%.
- Sensible al texto embebido en el codigo: la model card advierte que texto dentro del codigo monitorizado puede llevar al modelo cerca del azar, lo que abre una via de manipulacion directa del monitor.
- El umbral de 0,836 es solo un punto de partida: debe recalibrarse sobre el trafico benigno real de cada despliegue para controlar la tasa de falsos positivos.
- El serving optimizado degrada la calidad fuera de la distribucion de entrenamiento (0,770 frente a 0,804 en BF16); usar BF16 cuando la generalizacion importe mas que el throughput.
- Solo ingles declarado: trazas con contenido en otros idiomas no estan cubiertas por la evaluacion.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos negativos y falsos positivos sistematicos en dominios alejados de los seis benchmarks de entrenamiento.
- Licencia MIT permite uso comercial sin restricciones declaradas, pero los resultados no han sido verificados de forma independiente y el modelo se presenta como artefacto de investigacion.

## Enlaces

- Modelo (adaptador LoRA): https://huggingface.co/Jazhyc/Gleipnir-4B
- Checkpoint fusionado BF16: https://huggingface.co/Jazhyc/Gleipnir-4B-BF16
- Informe tecnico: https://arxiv.org/abs/2611.35673
- Pagina del proyecto: https://jazhyc.github.io/gleipnir-monitor/
- Imagen de serving: ghcr.io/jazhyc/gleipnir-serve:1.2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
