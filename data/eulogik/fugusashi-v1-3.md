# eulogik/fugusashi-v1.3

## Resumen

Fugusashi v1.3 (identificador `eulogik/fugusashi-v1.3`) es un clasificador basado en ModernBERT desarrollado por eulogik que actúa como motor de enrutamiento de prompts entre distintos modelos de lenguaje. Su funcion no es generar texto, sino decidir a que LLM conviene enviar cada peticion (por ejemplo, entre clases de modelos tipo gpt-oss o lfm) y devolver una explicacion legible de esa decision, con puntuacion de confianza y estrategia de respaldo.

El modelo cuenta con 149.607.171 parametros y un repositorio de 1,2 GB en formato safetensors, con licencia MIT y soporte declarado unicamente para ingles. La propuesta es relevante para infraestructuras de inferencia porque permite enrutar peticiones en CPU o en dispositivos Apple (MPS) con una latencia mediana declarada de 22 ms en MPS y 35 ms en CPU (M3 Pro), reduciendo coste y latencia al evitar enviar prompts sencillos a modelos grandes.

La version v1.3.0 se presenta como un componente de orquestacion multi-modelo con enfoque federado y de privacidad diferencial, orientado a despliegues autoalojados, pasarelas de LLM y sistemas de agentes que necesitan seleccionar modelo de forma explicable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder basado en ModernBERT (clasificador) |
| Parametros totales | 149.607.171 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un clasificador de prompts construido sobre ModernBERT, pensado para asignar cada entrada a una de tres clases de modelo destino. Segun la model card, el entrenamiento se realizo con entropia cruzada, un scheduler coseno y 4 epocas sobre un conjunto de 224 ejemplos con particion 179/45 y semilla 42, con un tiempo de entrenamiento de 163 segundos en CPU (Apple M3 Pro). La model card tambien menciona tecnicas de optimizacion evolutiva (CMA-ES), aprendizaje federado con agregacion federada y privacidad diferencial a nivel de cliente con epsilon analitico.

La arquitectura de orquestacion descrita incluye un primer nivel de despacho inteligente que combina el clasificador aprendido con un router de similitud y un optimizador de coste, seguido de una capa de consenso y puntuacion de confianza. Si la confianza es inferior a 0,3, se activa un segundo nivel de orquestacion multi-agente con entrenamiento GRPO. La model card menciona tambien una fase de RL (GRPO) y un protocolo de aprendizaje federado, aunque la propia documentacion advierte de que la exactitud simulada del protocolo federado fue retirada a la espera de una nueva ejecucion.

## Capacidades

- Clasificacion de prompts para seleccionar entre tres o mas clases de modelos (gpt-oss, lfm y otros).
- Enrutamiento explicable: devuelve una explicacion en lenguaje natural de la decision de enrutamiento.
- Puntuacion de confianza con umbral (0,3) y estrategia de respaldo hacia orquestacion multi-agente.
- Seleccion sensible al coste mediante un optimizador de coste integrado en el nivel 1.
- Router de similitud como componente complementario al clasificador.
- Inferencia en CPU y en MPS (Apple Silicon) con baja latencia.
- Integracion declarada con API compatible con OpenAI (`/v1/chat/completions`, streaming, function calling).
- Soporte de despliegue autoalojado, en el borde y en dispositivo.
- Capacidades de orquestacion de agentes y enrutamiento para RAG, segun las etiquetas de la model card.

## Casos de uso

- Pasarela de LLM (LLM gateway): el modelo decide, en menos de 4 ms de sobrecarga, si un prompt debe ir a un modelo pequeno y barato o a uno grande y costoso, reduciendo el gasto en inferencia sin intervencion manual.
- Atencion al cliente automatizada: clasifica consultas entrantes y las deriva al modelo adecuado segun complejidad, manteniendo trazabilidad mediante la explicacion de la decision.
- Orquestacion de agentes multi-paso: cuando la confianza del clasificador es baja, activa el nivel 2 de orquestacion multi-agente para resolver tareas ambiguas antes de elegir modelo.
- Enrutamiento en pipelines RAG: distingue consultas factuales, de codigo o creativas para enviarlas a modelos especializados y mejorar la calidad de la respuesta final.
- Despliegue en el borde o en dispositivo: al ejecutarse en CPU o MPS con 22-35 ms de latencia, puede integrarse en aplicaciones locales o moviles sin GPU dedicada.
- Optimizacion de costes en produccion: el optimizador de coste y el router de similitud permiten priorizar modelos gratuitos o economicos (por ejemplo, via OpenRouter) antes de escalar a modelos de pago.
- Observabilidad y gobernanza de IA: las decisiones de enrutamiento y las explicaciones en lenguaje natural sirven como registro auditable para supervision humana (human-in-the-loop).

## Benchmarks y rendimiento

Los datos publicados en la model card son los siguientes, con la advertencia de que la evaluacion es preliminar y de tamano reducido:

| Metrica | Valor |
|---|---|
| Precision de despacho inteligente | 80,0 % (24/30 prompts reservados, 3 modelos) |
| Mejora frente a baseline solo-coste | 2,2x (80,0 % frente a 36,7 %; prueba exacta de Fisher p = 1,4 x 10^-3) |
| Baseline por palabras clave | 76,7 % |
| Baseline kNN | 83,3 % (diferencias no significativas, p = 1,00) |
| Precision de test | 80,0 % (36/45, macro F1 0,83) |
| Latencia de inferencia | 22 ms mediana en MPS; 35 ms en CPU (M3 Pro) |
| Tiempo de entrenamiento | 163 s en CPU (Apple M3 Pro, 4 epocas) |
| Datos de entrenamiento | 224 ejemplos, particion 179/45, semilla 42 |
| Sobrecarga por decision | <4 ms (sin incluir la inferencia del modelo destino) |

La model card advierte explicitamente de que la evaluacion de 20 prompts curados a mano es demasiado pequena para publicarse como benchmark y que la exactitud simulada del protocolo federado fue retirada a la espera de una nueva ejecucion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 149,6 M de parametros, la inferencia en CPU o MPS es viable sin GPU dedicada segun la model card.
- GPU recomendadas: no se especifican; el modelo esta disenado para CPU y Apple Silicon (MPS).
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU de consumo moderna, aunque no se publican cifras de VRAM.
- Opciones de despliegue: autoalojado, en dispositivo, en el borde; integracion con API compatible con OpenAI y con OpenRouter segun las etiquetas y la model card.
- Latencia y throughput: 22 ms de mediana en MPS y 35 ms en CPU (M3 Pro); sobrecarga por decision inferior a 4 ms.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de enrutamiento equivalentes en la informacion disponible. La model card solo compara contra baselines internos (solo-coste, palabras clave y kNN), no contra otros clasificadores de enrutamiento publicos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fugusashi v1.3 | 149,6 M | no disponible | 80,0 % en despacho (24/30) | MIT | Hugging Face, GitHub, PyPI |
| Baseline solo-coste | no disponible | no disponible | 36,7 % | no disponible | interno |
| Baseline palabras clave | no disponible | no disponible | 76,7 % | no disponible | interno |
| Baseline kNN | no disponible | no disponible | 83,3 % | no disponible | interno |

## Limitaciones y advertencias

- Evaluacion preliminar: 24/30 prompts reservados y 45 ejemplos de test; el propio autor advierte de que es demasiado pequeno para considerarse benchmark.
- Solo soporta ingles; no se declara soporte multilingue.
- La exactitud del protocolo federado simulado fue retirada a la espera de una nueva ejecucion, por lo que las afirmaciones de privacidad diferencial no estan verificadas publicamente.
- No es un modelo generativo: no produce respuestas finales, solo decisiones de enrutamiento y explicaciones.
- La latencia depende del hardware; las cifras de 22-35 ms corresponden a un Apple M3 Pro y pueden variar en otras plataformas.
- Riesgo de alucinacion en las explicaciones en lenguaje natural de la decision: no se documenta evaluacion especifica de fidelidad de las explicaciones.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias de los modelos destino a los que enruta.
- No se publican datos de sesgos, contexto maximo ni cuantizaciones soportadas.

## Enlaces

- Hugging Face: https://huggingface.co/eulogik/fugusashi-v1.3
- GitHub: https://github.com/eulogik/fugusashi
- PyPI: https://pypi.org/project/fugusashi/
- Paper (LaTeX): https://github.com/eulogik/fugusashi/blob/main/paper/main.tex
- ModernBERT base: https://huggingface.co/microsoft/modernbert-base
