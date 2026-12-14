# Daemons-Q/qsh-finance-aml-gnn-causal

## Resumen

`qsh-finance-aml-gnn-causal` es un modelo de clasificación tabular sobre grafos dirigidos multiborde, orientado a la detección de blanqueo de capitales (AML) en el conjunto de datos `finance_aml`. Lo desarrolla el autor Daemons-Q como parte del proyecto de demostración QSMPC-QKD-QHE-AI-Hybrid, un ejercicio de orquestación "quantum-safe". El modelo no es un transformer ni un modelo de lenguaje: es una red neuronal sobre grafos (GNN) de tipo PNA con paso de mensajes inverso, numeración de puertos multigrafo, ego IDs y actualizaciones de arista, correspondiente a la implementación oficial IBM/Multi-GNN (commit 252b025, Apache-2.0; Egressy et al., AAAI 2024, arXiv:2306.11586).

La relevancia práctica es acotada: se trata de una exportación ONNX (opset 18) de 2 capas de anchura 20, entrenada con un protocolo "causal" que no lee información más allá del horizonte de transferencia, y ejecutada en texto plano mediante onnxruntime-web sobre 16 transferencias retenidas. El autor declara explícitamente que nada del modelo se ejecuta bajo cifrado, pese a las etiquetas "quantum-safe" y "privacy-preserving". El repositorio ocupa 0,0 GB y no registra descargas ni interacciones en el momento de la consulta.

El interés técnico reside en la sustitución del timestamp absoluto de IBM por una codificación de retardo relativo al final del lote, motivada porque las marcas de tiempo del conjunto de test quedaban fuera del rango visto en entrenamiento (z de 2,9 a 9,7 frente a un máximo de 2,0 en el ajuste). Esa decisión, junto con la recomputación de las estadísticas de BatchNorm sobre la ventana de ajuste, es el núcleo de las modificaciones publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PNA con paso de mensajes inverso, numeración de puertos multigrafo, ego IDs y actualizaciones de arista (IBM/Multi-GNN); 2 capas de anchura 20 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo sobre grafos, sin ventana de tokens); lotes de 2.048 transferencias como referencia |
| Tipos de cuantizacion | no disponible (exportación ONNX de precisión nativa) |
| Idiomas soportados | no disponible (tarea tabular, sin procesamiento de lenguaje) |
| Licencia | CDLA-Sharing-1.0 (modelo); código base IBM/Multi-GNN bajo Apache-2.0 |
| Formato de pesos | ONNX (opset 18), ejecutable con onnxruntime-web |

## Arquitectura y entrenamiento

La arquitectura replica la Multi-PNA+EU de IBM: una GNN para multigrafos dirigidos que combina agregadores PNA con paso de mensajes inverso, numeración de puertos para distinguir aristas paralelas, identificadores de ego y actualizaciones explícitas de las características de arista. La profundidad es de 2 capas con anchura 20, una configuración muy compacta. El entrenamiento parte del código oficial de IBM (commit 252b025) con parches propios documentados en `scripts/train/ibm_multignn/`, conforme a la sección 4 de Apache-2.0, y se ejecuta bajo el protocolo causal descrito por el autor.

La innovación declarada afecta a la entrada temporal. En lugar de la marca de tiempo absoluta escalada con estadísticas de la ventana de ajuste, el modelo usa un retardo normalizado respecto al final del lote: `l = max(-1, (t - t_end) / s)`, con `s = 443.520 s`. Esta formulación se inspira en codificaciones temporales relativas al evento como TGAT (arXiv:2002.07962) y GraphMixer (arXiv:2302.11636), aunque aquí se lee la diferencia escalada directamente. Se compararon dos variantes (`lag` y `drop`) con cinco semillas cada una; se exportó `lag` por obtener mejor F1 de validación registrado (0,61748 frente a 0,5977). Además, el autor recomputó las estadísticas de BatchNorm sobre la ventana de ajuste, ya que el bucle de entrenamiento de IBM nunca invoca `model.eval()` y los checkpoints guardan estadísticas contaminadas por el pase de test. No se documenta uso de RLHF, DPO ni datos de preferencias.

## Capacidades

- Clasificación binaria de transferencias como sospechosas o no sospechosas de blanqueo de capitales sobre un grafo dirigido multiborde.
- Propagación de mensajes en ambas direcciones sobre aristas dirigidas, con distinción de aristas paralelas mediante numeración de puertos.
- Incorporación de características de arista, incluida una codificación temporal relativa al final del lote.
- Ejecución en navegador mediante onnxruntime-web, sin backend de servidor.
- Exportación a ONNX (opset 18) para su integración en pipelines de inferencia estándar.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Detección de blanqueo en lotes de transferencias: el modelo puntúa cada transferencia de un lote usando su vecindario en el grafo, adecuado para revisiones por ventanas temporales en un sistema de cumplimiento normativo.
- Triaje previo a revisión manual: con un umbral de decisión de 0,431105, el modelo puede priorizar alertas y reducir el volumen de casos que llegan a analistas, aunque la precisión observada exige validación adicional.
- Demostración de inferencia en cliente: al ejecutarse con onnxruntime-web, permite desplegar la puntuación dentro del navegador en entornos de demostración o prototipado sin infraestructura de servidor.
- Evaluación de protocolos causales: sirve como referencia reproducible para comparar entradas temporales absolutas frente a relativas en GNN sobre datos financieros con deriva temporal.
- Investigación sobre GNN en grafos financieros: su tamaño reducido (2 capas, anchura 20) lo hace útil como banco de pruebas para estudiar estabilidad entre semillas y calibración de umbrales.
- Integración en pipelines ONNX existentes: al exportarse a opset 18, puede encajarse en orquestadores que ya consuman modelos ONNX para clasificación tabular.

## Benchmarks y rendimiento

Resultados declarados por el autor para la semilla exportada (semilla 1, época 16), en modo eval con BatchNorm recomputado y umbral ajustado en validación:

| Metrica | Valor |
|---|---|
| Accuracy | 0,998943 |
| AUPRC | 0,578913 |
| AUPRC baseline | 0,00152435 |
| AUROC | 0,981609 |
| Umbral de decision | 0,431105 |
| Epoca conservada | 16 |
| F1 de test registrado (modo entrenamiento) | 0,5474 |
| F1 de validacion registrado | 0,6258 |
| F1 de clase minoritaria | 0,625204 |
| n test | 1.522.612 |
| n validacion | 710.969 |

Resumen de cinco semillas (media y desviación típica muestral):

| Metrica | Media | sd muestral |
|---|---|---|
| F1 validacion registrado | 0,61748 | 0,005254 |
| F1 test registrado | 0,56284 | 0,031421 |
| F1 test, via exportada | 0,620808 | 0,032962 |
| AUPRC test | 0,555083 | 0,041644 |
| F1 test, lotes planos de 2.048 | 0,436594 | 0,029416 |

La variante `drop` obtiene una media de F1 de validación registrado de 0,5977 (sd 0,010167) y un F1 test por la vía exportada de 0,56125 (sd 0,033764). No se aportan comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo es muy pequeño (2 capas de anchura 20) y el repositorio ocupa 0,0 GB, por lo que la huella de memoria es mínima.
- GPU recomendadas: no se especifican; cualquier GPU consumer moderna es sobradamente suficiente para un modelo de este tamaño.
- Cabe en GPU consumer: sí, con margen amplio, aunque no se publican cifras concretas.
- Opciones de despliegue: onnxruntime-web (documentado por el autor), onnxruntime estándar y cualquier runtime compatible con ONNX opset 18.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qsh-finance-aml-gnn-causal | no disponible (2 capas, anchura 20) | no aplica | F1 test exportado 0,6208; AUROC 0,9816 | CDLA-Sharing-1.0 | Hugging Face, ONNX |
| IBM/Multi-GNN (implementación original) | configurable | no aplica | F1 test registrado 0,5474 en esta ejecución | Apache-2.0 | GitHub IBM |
| TGAT (arXiv:2002.07962) | no disponible | no aplica | no disponible | no disponible | paper |
| GraphMixer (arXiv:2302.11636) | no disponible | no aplica | no disponible | no disponible | paper |

No se dispone de resultados comparables de TGAT ni GraphMixer sobre el mismo conjunto `finance_aml` en la información proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo se ejecuta en texto plano en onnxruntime-web y que nada de él opera bajo cifrado; las etiquetas "quantum-safe" y "privacy-preserving" no deben interpretarse como garantías criptográficas del modelo.
- El AUPRC de 0,5789 frente a una línea base de 0,0015 indica una mejora clara, pero la tarea sigue siendo muy desbalanceada y el F1 de clase minoritaria (0,6252) no es suficiente para despliegues automáticos sin revisión humana.
- Alta varianza entre semillas: el F1 test exportado varía con una desviación típica de 0,033 y el F1 test registrado de 0,031, lo que obliga a fijar semilla y umbral en producción.
- El rendimiento cae de forma notable con lotes planos de 2.048 (F1 medio de 0,4366 frente a 0,6208), por lo que el protocolo de agrupación en lotes es parte crítica del sistema.
- Deriva temporal documentada: las marcas de tiempo del test quedaban fuera del rango de entrenamiento (z de 2,9 a 9,7), lo que motivó la sustitución de la entrada temporal; cualquier reutilización debe revisar este punto.
- El bucle de entrenamiento original de IBM no invoca `model.eval()`, lo que contamina las estadísticas de BatchNorm; el autor las recomputa, pero conviene verificar este extremo en reentrenamientos.
- Licencia CDLA-Sharing-1.0: es una licencia de compartición de datos, no una licencia de software permisiva; conviene revisar sus condiciones antes de uso comercial.
- No hay información sobre sesgos demográficos ni sobre el origen y composición del conjunto `finance_aml` más allá de lo indicado.
- Riesgo de alucinación no aplica en sentido estricto (no genera texto), pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación.
- El modelo no procesa lenguaje natural ni soporta instrucciones; no debe presentarse como un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/Daemons-Q/qsh-finance-aml-gnn-causal
- Repositorio del proyecto: https://github.com/Quantum-Daemons/QSMPC-QKD-QHE-AI-Hybrid
- IBM/Multi-GNN (commit 252b025): https://github.com/IBM/Multi-GNN
- Paper Multi-GNN (Egressy et al., AAAI 2024): https://arxiv.org/abs/2306.11586
- TGAT: https://arxiv.org/abs/2002.07962
- GraphMixer: https://arxiv.org/abs/2302.11636
