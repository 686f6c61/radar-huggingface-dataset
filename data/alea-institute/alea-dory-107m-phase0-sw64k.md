# alea-institute/alea-dory-107m-phase0-sw64k

## Resumen

ALEA dory-107m (fase 0, SW64K) es un modelo de lenguaje recurrente de pequeno tamano (106,5 millones de parametros) desarrollado por alea-institute y publicado como vista previa de investigacion. Se entrena desde inicializacion aleatoria sobre el conjunto de datos SW64K y esta disenado para comparar relaciones semanticas, aritmetica y seguimiento de reglas entre checkpoints usando el mismo orden de datos que un modelo companero.

El modelo emplea una arquitectura recurrente en la que cada entrada pasa por tres pasadas de las capas intermedias compartidas, con un contexto de entrenamiento de 1.024 tokens y 131.072 posiciones por actualizacion completa del optimizador. El checkpoint publicado (step-003000) ha consumido 393.216.000 tokens de un total previsto de 4.857.976.071, por lo que se trata de un modelo base experimental y no de un asistente final.

Su relevancia radica en su caracter de control cientifico: el paso cero actua como referencia sin entrenar y los distintos checkpoints permiten reproducir resultados de forma exacta. No obstante, al ser una vista previa de investigacion con descargas y likes nulos y sin licencia declarada, no esta pensado para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente (tres pasadas por las capas intermedias compartidas) |
| Parametros totales | 106.557.440 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer recurrente en el que cada token de entrada atraviesa tres pasadas de las mismas capas intermedias compartidas, lo que reduce el numero de parametros unicos frente a un transformer estandar de profundidad equivalente. El vocabulario del tokenizador incluido tiene 65.536 IDs. El contexto durante el entrenamiento es de 1.024 tokens, con 131.072 posiciones por cada actualizacion completa del optimizador.

El entrenamiento se realiza mediante prediccion del siguiente token, incluyendo los limites de documento en la secuencia. El checkpoint step-003000 ha procesado 393.216.000 tokens de un total de 4.857.976.071 previstos, sobre el dataset alea-institute/alea-mix-v1.1-phase0-shuffled-sw64k. El paso cero funciona como control sin entrenar y los checkpoints etiquetados por paso permiten reproducir resultados. No se menciona uso de RLHF, DPO ni tecnicas de alineacion en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva mediante prediccion del siguiente token.
- Modelo base experimental orientado a evaluar relaciones semanticas, aritmetica y seguimiento de reglas entre checkpoints.
- Capacidad de reproducir resultados mediante revisiones etiquetadas por paso (por ejemplo, step-003000).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Capacidades especiales (modo pensamiento, vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre arquitecturas recurrentes: el modelo sirve como banco de pruebas para medir como evolucionan las representaciones a lo largo del entrenamiento, comparando checkpoints con el mismo orden de datos.
- Estudios de escalado de tokens: al publicar el numero exacto de tokens consumidos (393.216.000 de 4.857.976.071), permite trazar curvas de aprendizaje y comparar con el modelo companero.
- Analisis de seguimiento de reglas y aritmetica: su diseno experimental facilita evaluar tareas controladas de reglas y operaciones basicas en un modelo pequeno.
- Control de referencia sin entrenar: el checkpoint step zero actua como linea base para aislar el efecto del entrenamiento frente a la inicializacion aleatoria.
- Reproducibilidad de experimentos: las revisiones por paso permiten reconstruir exactamente un resultado concreto sin depender del ultimo checkpoint.
- Prototipado de pipelines con transformers: al cargarse con AutoModelForCausalLM y AutoTokenizer (probado con Transformers 5.27.1), sirve para validar integraciones de inferencia en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 106,5 millones de parametros, en precision completa (fp32) el peso ocupa aproximadamente 0,43 GB; en fp16/bf16 unos 0,21 GB; en cuantizacion de 8 bits unos 0,11 GB y en 4 bits unos 0,05 GB, mas el coste de la cache KV para 1.024 tokens de contexto, que es despreciable.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM libre, e incluso en CPU.
- Opciones de despliegue: transformers (probado con 5.27.1); no se confirma soporte en vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada; la comparativa se limita a parametros y contexto.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ALEA dory-107m (fase 0) | 106.557.440 | 1.024 tokens | no disponible | Hugging Face (0 descargas) |
| Modelo companero de alea-institute | no disponible | no disponible | no disponible | no disponible |
| Alternativas de ~100M parametros | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo base experimental y no un asistente alineado; no se ha aplicado RLHF ni DPO segun la informacion disponible.
- Entrenamiento parcial: solo ha consumido 393.216.000 de 4.857.976.071 tokens previstos, por lo que su calidad es limitada.
- Contexto muy corto (1.024 tokens), insuficiente para tareas que requieran ventanas largas.
- Idiomas soportados no declarados; no se garantiza un buen rendimiento en castellano ni en otros idiomas.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones legales.
- Riesgo de alucinacion elevado por el tamano reducido y el entrenamiento parcial.
- Sesgos conocidos: no disponibles.
- Descargas y likes nulos en el Hub; sin validacion de la comunidad.
- No se confirma soporte en motores de inferencia optimizados (vLLM, llama.cpp, Ollama, TGI).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alea-institute/alea-dory-107m-phase0-sw64k
- Dataset de entrenamiento: https://huggingface.co/datasets/alea-institute/alea-mix-v1.1-phase0-shuffled-sw64k/tree/4136bd7d6f267966679ad6350f94eb3eb22329df
- Resultados de busqueda web no relacionados con el modelo (sitios de videojuegos, mobiliario y matematicas con el nombre "Alea"): https://aleaonline.com/, https://www.aleaoffice.com/fr/, https://www.mathalea.fr/alea/, https://ecoagri.agriculture.gouv.fr/aleanat/
