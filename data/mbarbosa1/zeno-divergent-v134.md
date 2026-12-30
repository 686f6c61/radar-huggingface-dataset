# mbarbosa1/zeno-divergent-v134

## Resumen

Zeno v1.34 es un modelo de predicción (forecasting) publicado por el usuario mbarbosa1 en Hugging Face, con licencia Apache 2.0 y un repositorio de 0,2 GB. Se presenta como una "range-anchored network": la respuesta es un rango simple construido a partir de los errores pasados de cada lugar (o, en preguntas de sí/no, la media del panel) más un desplazamiento aprendido y acotado. Una red sin entrenar devuelve exactamente la referencia, lo que la convierte en una arquitectura de residuo controlado sobre una línea base estadística.

El modelo se enmarca en la categoría "model-of-models" y la ejecución de entrenamiento indicada es `v134/anchored-20261230T170223Z`, con tres semillas por tamaño y pesos bloqueados antes de calcular cualquier puntuación sobre datos reservados. Solo se sirve para las cohortes declaradas (markets, markets-multi y numinous); el resto de peticiones devuelve la referencia por decisión del propietario, no por evidencia de mejora general.

Su relevancia es acotada y experimental: las mejoras medidas son de entre +0,58 % y +9,92 % de loss frente a la referencia en datos reservados del mismo periodo, y el propio autor advierte de que se trata de una re-puntuación de resultados ya observados, no de una prueba prospectiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal "range-anchored" sobre linea base estadistica (referencia por errores pasados del lugar o media del panel, mas desplazamiento aprendido y acotado); topologia concreta no disponible |
| Parametros totales | No disponible (se mencionan dos tamanos, "small" y "big", sin cifras) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (tamano del repo: 0,2 GB) |

## Arquitectura y entrenamiento

La arquitectura es una red anclada a un rango de referencia: la salida parte de un rango construido con los errores históricos propios de cada lugar (o de la media del panel en preguntas binarias) y la red aplica un movimiento aprendido con cota. Un aspecto destacable es que una red sin entrenar reproduce la referencia de forma exacta, lo que permite medir la ganancia del aprendizaje como una diferencia limpia frente a la línea base.

El entrenamiento se documenta en la ejecución `v134/anchored-20261230T170223Z`, con tres semillas por cada tamano y con los pesos bloqueados antes de evaluar sobre datos reservados. La metrica de mejora es 1 − loss del modelo / loss de referencia: pinball loss frente al rango campeón en casos numéricos y log loss frente a la media del panel en casos de sí/no. No se proporcionan datos sobre numero de tokens, composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Prediccion de rangos numericos con pinball loss como metrica de evaluacion, orientada a cohortes de mercados.
- Prediccion binaria (sí/no) con log loss como metrica, orientada a cohortes como numinous.
- Ajuste por lugar: el modelo exige al menos 30 casos resueltos propios del lugar para responder a peticiones numericas.
- Funcionamiento con entradas solo de peticion (request-only inputs), con mejoras practicamente identicas a las que usan el historial completo.
- Rechazo controlado: cualquier cohorte no listada devuelve la referencia en lugar de una prediccion aprendida.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling, agentes ni multilingues.

## Casos de uso

- Prediccion de rangos en mercados financieros: para la cohorte markets (tamano small, 18.470 casos reservados) el modelo mejora un +0,58 % de pinball loss frente al rango campeón, por lo que tiene sentido usarlo como capa de ajuste fino sobre un sistema de rangos ya existente.
- Agregacion multi-mercado: la cohorte markets-multi (tamano big, 6.025 casos) obtiene +0,77 % de mejora, apropiada para paneles donde se combinan varios mercados y se quiere un ajuste ligeramente mayor que en el caso monomercado.
- Preguntas binarias de dominio numinous: con 1.418 casos reservados y una mejora de +9,92 % en log loss frente a la media del panel, es la cohorte con mayor ganancia documentada y el escenario mas favorable para desplegarlo.
- Servicio con entradas minimas: al mantener la mejora en modo request-only (+0,58 %, +0,77 % y +9,89 % en las tres cohortes), puede integrarse en servicios que no almacenan historial completo por privacidad o latencia.
- Moderacion de expectativas en produccion: como red sin entrenar devuelve la referencia exacta, se puede usar como un componente con degradacion garantizada: si la peticion no cumple los requisitos (cohorte no servida o menos de 30 casos propios), el sistema simplemente devuelve la linea base.
- Investigacion sobre anclaje de redes: el diseno permite estudiar cuanto gana una red neuronal sobre un estimador estadistico con cota de desplazamiento, util para validar metodologias de evaluacion con bloques e intervalos.

## Benchmarks y rendimiento

| Cohorte | Tamano | Casos reservados | Mejora | Intervalo de bloques al 95 % | Rango del 90 % retenido | Solo entradas de peticion |
|---|---|---:|---:|---|---:|---:|
| markets | small | 18.470 | +0,58 % | [+0,28 %, +0,90 %] (552 bloques) | n/a (sí/no) | +0,58 % [+0,28 %, +0,90 %] |
| markets-multi | big | 6.025 | +0,77 % | [+0,40 %, +1,23 %] (41 bloques) | n/a (sí/no) | +0,77 % [+0,40 %, +1,23 %] |
| numinous | big | 1.418 | +9,92 % | [+7,27 %, +14,49 %] (32 bloques) | n/a (sí/no) | +9,89 % [+7,24 %, +14,48 %] |

La mejora se define como 1 − loss del modelo / loss de referencia sobre casos reservados: pinball loss frente al rango campeón en casos numericos y log loss frente a la media del panel en sí/no. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,2 GB, lo que sugiere pesos pequenos, pero no se especifica el tamano de los modelos small y big ni su precision.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no confirmado; por el tamano del repositorio (0,2 GB) es plausible que quepa en GPU de consumo, pero no hay datos de arquitectura ni de memoria en inferencia.
- Opciones de despliegue: no disponible (no se documentan vLLM, llama.cpp, Ollama, TGI ni formatos de pesos).
- Latencia y throughput estimados: no disponible.
- Restriccion operativa relevante para el despliegue: solo se atienden peticiones cuyos forecaster coincidan con los de la cohorte evaluada y, en casos numericos, que lleven 30 o mas casos resueltos propios del lugar.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion disponible. La propuesta (red anclada a una referencia estadistica, con cohortes servidas de forma selectiva y evaluacion por bloques) no cuenta con alternativas documentadas en la model card ni en los metadatos proporcionados.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zeno v1.34 | no disponible (small y big sin cifras) | no disponible | +0,58 % a +9,92 % de mejora sobre referencia en 3 cohortes | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Re-puntuacion, no prueba prospectiva: las cohortes de ejemplos guardados retienen preguntas del mismo periodo; las cohortes `exam:*` son posteriores en el tiempo, pero la validacion presentada no constituye una prueba hacia adelante.
- Cobertura muy restringida: solo se sirven markets, markets-multi y numinous; cualquier otra peticion devuelve la referencia por decision del propietario del 30 de diciembre de 2026, no por evidencia de mejora.
- Requisitos de admision estrictos: la peticion solo se responde si sus forecasters coinciden con los de la cohorte evaluada y, en casos numericos, si aporta 30 o mas casos resueltos del lugar.
- Perdida en clima: la red grande perdio un 2,81 % en ensemble weather de tiempo posterior; esa cohorte y todas las no listadas mantienen la referencia.
- Cohortes descartadas: crypto, exam:sea y exam:weather-history se seleccionaron en validacion pero no se sirven porque la regla de retencion fallo al enviar cada caso como peticion en vivo (registro corto de casos propios, sin vecinos); los detalles estan en `served-path-check.json`.
- Historial de mar y clima con pocos bloques temporales: sus ganancias requieren confirmacion prospectiva.
- Las advertencias no se miden. El modelo no es un sistema de trading ni de seguridad.
- Sesgos conocidos: no disponible. Riesgo de alucinacion: no aplica en el sentido habitual al no ser un modelo generativo de texto, pero no hay informacion sobre calibracion fuera de las cohortes evaluadas.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso; no se indican restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mbarbosa1/zeno-divergent-v134
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
