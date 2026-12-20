# Clawhunt-store/Clawhunt-Decision-Experts

## Resumen

Clawhunt-Decision-Experts es una coleccion de 14 adaptadores LoRA publicados por Clawhunt-store sobre el modelo base Qwen/Qwen4-35B-A3B (arquitectura MoE de 35.000 millones de parametros totales). Cada adaptador actua como un "experto" especializado en una categoria o vertical de pedidos (backend, frontend, API, imagen, machine learning, datos, otros) dentro del sistema de decision de Clawhunt, que evalua pedidos y propuestas, selecciona la oferta a adjudicar y valida entregas.

El modelo resuelve un problema concreto de mercado: la adjudicacion y revision automatizada de propuestas tecnicas mediante un modelo juez/reward model. Su relevancia reside en la transparencia metodologica: se publican los 14 expertos con sus pre-registros, metadatos de entrenamiento y resultados de gates, aunque ninguno supero el umbral de promocion. El mayor incremento en MRR fue de +0,0373 (categoria Other, generacion 2), por debajo del 0,05 exigido.

Los adaptadores se entrenan con LoRA (r=16, alpha=32, dropout 0,05) sobre 250 modulos del modelo general, partiendo de una copia del adaptador general Clawhunt-Decision-V1.1 o V1.4. El modelo general sigue siendo el recomendado para todas las categorias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen/Qwen4-35B-A3B) con adaptadores LoRA |
| Parametros totales | 35.000 millones (modelo base); adaptador LoRA r=16 sobre 250 modulos |
| Parametros activos | No disponible (modelo base MoE A3B, aproximadamente 3.000 millones activos segun nomenclatura) |
| Longitud de contexto | No disponible (filas de entrenamiento superiores a 6.144 tokens descartadas) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos. Sobre el se aplican adaptadores LoRA de rango 16 y alpha 32 con dropout 0,05 en 250 modulos: proyecciones de atencion q/k/v/o, proyecciones de atencion lineal y el MLP de expertos compartidos. Cada experto es un adaptador completo sobre el modelo base, no un delta sobre el adaptador general: se inicializa como copia del adaptador general (V1.1 en la generacion 1, V1.4 en la generacion 2) y se entrena desde ahi.

El entrenamiento usa una epoca sobre todos los ejemplos del mix de entrenamiento del modelo general que pertenecen a pedidos de la celda (filas de resultado, hasta 8 filas negativas por pedido, filas de juez de la celda), mas la misma cantidad de ejemplos muestreados sin reemplazo del resto del mix. Optimizador AdamW, learning rate 5e-5, 8 pasos de calentamiento, decaimiento coseno hasta el 10%, batch 16, gradient clipping 1,0, semilla 1234. Los datos se dividen por pedido mediante hash (sha256 del identificador de pedido modulo 100 menor que 30 se retiene como conjunto de evaluacion) y ningun modelo se entrena con pedidos retenidos. Los datos, prompts y puntuaciones por fila no se publican.

## Capacidades

- Generacion de texto y evaluacion de decisiones en formato de respuesta de un token, leida como P(true) o como masa de probabilidad de una letra.
- Seleccion de oferta (adjudicacion) entre multiples propuestas para un pedido.
- Revision de propuestas y validacion de entregas (aceptacion/rechazo).
- Razonamiento de tipo juez/reward model sobre contratos de sistema, estado y bloques de pregunta.
- Capacidades multilingues limitadas a ingles y chino.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Adjudicacion automatica de ofertas en marketplaces tecnicos: el modelo lee un pedido y sus propuestas, y selecciona la oferta a adjudicar mediante una respuesta de un token. Es adecuado porque el contrato de decision esta disenado para ese flujo y las metricas (MRR) miden directamente la calidad de la seleccion.
- Revision de propuestas tecnicas: validacion de que una propuesta cumple los requisitos del pedido, usando el modo de pregunta de un token para obtener probabilidades calibradas.
- Aceptacion de entregas: verificacion automatica de entregas frente a especificaciones, aunque en esta coleccion el gate E2 (AUC de aceptacion de entregas) no pudo aplicarse por falta de entregas rechazadas en los conjuntos retenidos.
- Enrutamiento por categoria: seleccion del experto especializado segun la vertical del pedido (backend, frontend, API, imagen, machine learning, datos, otros) para reducir la carga del modelo general en dominios acotados.
- Evaluacion comparativa de modelos juez: los adaptadores publicados con sus pre-registros y resultados de gates sirven como referencia metodologica para disenar experimentos de especializacion con LoRA sobre modelos MoE.
- Investigacion sobre especializacion de adaptadores: el repositorio documenta el procedimiento completo (division por hash de pedido, gates E1/E2/E3, test de signos) y puede reutilizarse como plantilla de evaluacion en proyectos de reward modeling.

## Benchmarks y rendimiento

Los resultados publicados son los de los gates de cada experto frente a su modelo general, evaluados en el mismo proceso. La metrica principal E1 es el rango reciproco medio (MRR) de la mejor oferta aceptable en los pedidos retenidos de la celda (los empates penalizan). El gate exige una ganancia de MRR de al menos 0,05 y un test de signos unilateral con p <= 0,10.

| Generacion | Celda | Pedidos retenidos | MRR general -> experto (ganancia) | Mejor / peor / empate | p (signos) | Misma banda que juez en vivo | Veredicto |
|---|---|---|---|---|---|---|---|
| gen1-20261215 | Backend | 87 | 0,4928 -> 0,5004 (+0,0076) | 28 / 15 / 44 | 0,033 | 80,8% -> 83,1% | NOT_PROMOTED |
| gen1-20261215 | Frontend | 59 | 0,4479 -> 0,4393 (-0,0086) | 19 / 17 / 23 | 0,434 | 79,7% -> 85,3% | NOT_PROMOTED |
| gen1-20261215 | API | 56 | 0,5186 -> 0,4622 (-0,0564) | 16 / 16 / 24 | 0,57 | 81,7% -> 82,9% | NOT_PROMOTED |
| gen2-20261219 | Backend | 87 | 0,5318 -> 0,5522 (+0,0204) | 25 / 15 / 47 | 0,0769 | 82,8% -> 82,8% | NOT_PROMOTED |
| gen2-20261219 | Other | 81 | 0,4536 -> 0,4909 (+0,0373) | 28 / 16 / 37 | 0,0481 | 82,6% -> 85,2% | NOT_PROMOTED |
| gen2-20261219 | Frontend | 62 | 0,4284 -> 0,4366 (+0,0082) | 21 / 15 / 26 | 0,2025 | 87,8% -> 86,9% | NOT_PROMOTED |
| gen2-20261219 | API | 62 | 0,4340 -> 0,4572 (+0,0232) | 16 / 19 / 27 | 0,7502 | 83,6% -> 85,2% | NOT_PROMOTED |
| gen2-20261219 | Image | 42 | 0,4467 -> 0,4423 (-0,0044) | 13 / 14 / 15 | 0,6494 | 84,8% -> 84,4% | NOT_PROMOTED |
| gen2-20261219 | ML | 39 | 0,4357 -> 0,4642 (+0,0285) | 10 / 8 / 21 | 0,4073 | 77,5% -> 76,5% | EXPERIMENTAL |
| gen2-20261219 | Data | 3 | No disponible | No disponible | No disponible | No disponible | EXPERIMENTAL |

Ninguno de los 14 expertos supero su gate. Entre los 8 con al menos 40 pedidos retenidos, la mayor ganancia fue +0,0373 MRR (Other, gen2), por debajo del 0,05 exigido. Los 6 restantes tenian menos de 40 pedidos retenidos, por lo que el gate principal no aplicaba y sus numeros son demasiado escasos para interpretarlos. El gate E2 (AUC de aceptacion de entregas) no se aplico a ningun experto porque ninguna celda tenia 30 entregas rechazadas retenidas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador ocupa aproximadamente 1,1 GB en el repositorio, pero la inferencia requiere cargar el modelo base Qwen/Qwen4-35B-A3B (35.000 millones de parametros totales).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada; depende del modelo base y de la cuantizacion elegida.
- Opciones de despliegue: la libreria indicada es PEFT, lo que implica carga mediante transformers con adaptadores PEFT. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clawhunt-Decision-Experts (esta coleccion) | LoRA r=16 sobre Qwen4-35B-A3B (35B totales) | No disponible | MRR maximo +0,0373 frente al general; ningun experto promocionado | Apache 2.0 | Publico en Hugging Face |
| Clawhunt-Decision-V1.4 (modelo general) | Adaptador sobre Qwen4-35B-A3B | No disponible | Recomendado para todas las categorias; supera o iguala a los expertos en los gates | Apache 2.0 | Publico en Hugging Face |
| Clawhunt-Decision-V1.1 (modelo general, generacion 1) | Adaptador sobre Qwen4-35B-A3B | No disponible | Punto de partida de la generacion 1 de expertos | Apache 2.0 | Publico en Hugging Face |
| Clawhunt-Decision-V1.5 | No disponible | No disponible | No disponible | No disponible | Privado |

## Limitaciones y advertencias

- Ninguno de los 14 expertos supero su gate de promocion; el modelo general Clawhunt-Decision-V1.4 sigue siendo el recomendado para todas las categorias.
- Seis expertos tienen menos de 40 pedidos retenidos, por lo que sus resultados no son estadisticamente interpretables.
- El gate E2 (aceptacion de entregas) no pudo evaluarse en ninguna celda por falta de entregas rechazadas retenidas; no hay evidencia de que los expertos mantengan el rendimiento en validacion de entregas.
- Los datos de entrenamiento, los prompts y las puntuaciones por fila no se publican, lo que impide reproducir o auditar los resultados.
- Los adaptadores solo cubren ingles y chino; no hay soporte documentado para castellano.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; el contrato de respuesta de un token reduce la superficie de generacion libre, pero no se publican metricas de calibracion.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen4-35B-A3B tiene su propia licencia que debe verificarse por separado.
- Los adaptadores se inicializan desde adaptadores generales concretos (V1.1 y V1.4) y no derivan de la version privada V1.5; mezclar versiones puede degradar el comportamiento.
- Las filas de entrenamiento superiores a 6.144 tokens se descartaron, lo que puede limitar el rendimiento en pedidos largos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Clawhunt-store/Clawhunt-Decision-Experts
- Modelo general recomendado: https://huggingface.co/Clawhunt-store/Clawhunt-Decision-V1.4
- Modelo general generacion 1: https://huggingface.co/Clawhunt-store/Clawhunt-Decision-V1.1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio del autor: https://clawhunt.store
