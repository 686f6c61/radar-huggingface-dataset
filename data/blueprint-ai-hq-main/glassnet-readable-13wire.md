# blueprint-ai-hq-main/glassnet-readable-13wire

## Resumen

`glassnet-readable-13wire` es un modelo de lenguaje a nivel de palabra desarrollado por `blueprint-ai-hq-main` que prioriza la interpretabilidad sobre el rendimiento bruto. Su mecanismo de respuesta es una suma exacta de contribuciones de conceptos con nombre: cada palabra del vocabulario (6.256 entradas) se predice combinando un subconjunto reducido de 42 conceptos, con una mediana de 13 "cables" activos por palabra (p90 de 15, maximo de 17). El 68,66% de los pesos de la capa de respuesta son exactamente cero.

El modelo tiene 2.558.714 parametros, una ventana de contexto de 64 tokens y se distribuye como un unico fichero `.npz` de 8,92 MB cargable con NumPy puro, sin dependencias de frameworks de deep learning. No es un asistente conversacional: es un modelo de investigacion disenado para estudiar transparencia mecanistica y sparsity en capas de salida.

Su relevancia actual radica en que documenta de forma explicita el coste de la interpretabilidad: frente al brazo denso de 42 cables (0,6068 de precision en ventanas retenidas), este checkpoint obtiene 0,5584, una perdida de aproximadamente 4,9 puntos por la sparsity estructural mas 1,19 puntos adicionales por el recorte posterior al entrenamiento. Ademas, publica una auditoria que cuantifica cuando una activacion "ruidosa" de un concepto resulta enganosa (18,1% de las ranuras en este fichero).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje a nivel de palabra con cuello de botella de conceptos (concept bottleneck) y capa de respuesta dispersa |
| Parametros totales | 2.558.714 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens |
| Tipos de cuantizacion | No disponible (pesos en precision nativa NumPy, fichero `.npz`) |
| Idiomas soportados | No disponible (vocabulario de 6.256 palabras, idioma no declarado) |
| Licencia | AGPL-3.0 |
| Formato de pesos | NumPy `.npz` (8,92 MB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer o red de proyeccion a nivel de palabra con un cuello de botella de 42 conceptos con nombre. La inferencia se reduce a tres operaciones: embedding de los IDs de entrada, proyeccion lineal a activaciones de concepto con sigmoide (`concept.W`, `concept.b`), y proyeccion lineal final a logits sobre el vocabulario (`answer.W`, `answer.b`). La capa de respuesta es dispersa: cada palabra conserva solo los cables cuyo peso absoluto cubre el 90% de su peso total absoluto (minimo 1, sin limite superior), lo que produce la mediana de 13 cables por palabra.

El checkpoint deriva de `ours30topk20_s0_best`, entrenado 30 epocas con una proyeccion top-20 dura. Sobre ese modelo se aplico un unico paso posterior al entrenamiento: recorte de cables por palabra segun el criterio de masa del 90%, sin reentrenamiento. El coste medido de ese recorte es de 1,19 puntos de precision (0,5703 antes, 0,5584 despues) sobre las mismas ventanas. La proyeccion se calculo unicamente a partir de los pesos, sin usar etiquetas, por lo que no se filtra informacion de test en el cableado.

Los nombres de concepto superan la auditoria de honestidad de etiquetas en 26 de 26 casos dentro de esta familia de brazos, y la auditoria se mantiene con 10 y 20 cables. El modelo se entreno con una sola semilla; el brazo top-20 sin recortar tiene dos semillas con 58,67% y 58,37% (58,52 +/- 0,15), con brechas emparejadas de -5,13 y -4,72 frente al brazo denso.

## Capacidades

- Prediccion de la siguiente palabra a nivel de palabra sobre un vocabulario de 6.256 entradas y ventanas de 64 tokens.
- Relleno de posiciones enmascaradas (masked prediction) evaluado sobre 1.500 ventanas y 1.259 posiciones enmascaradas.
- Trazabilidad exacta de la prediccion: cada logit es una suma de contribuciones de conceptos con nombre, auditable individualmente.
- Analisis de sparsity: permite medir cuantas contribuciones son necesarias para explicar el 90% del peso de una respuesta (mediana de 5 conceptos en este fichero).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de pensamiento, vision ni audio.
- Capacidades multilingues: no disponibles; el vocabulario y el idioma de entrenamiento no se declaran.

## Casos de uso

- Investigacion en interpretabilidad mecanistica: el modelo permite estudiar la relacion entre activacion de un concepto y su contribucion real a la prediccion, comparando el brazo denso de 42 cables con los brazos dispersos de 20, 13 y 10 cables.
- Auditoria de honestidad de etiquetas de conceptos: los 26 nombres de concepto se validan con una auditoria reproducible (`tools/audit_activation_vs_contribution.py`), util para metodologias de evaluacion de explicabilidad.
- Educacion y divulgacion: el fichero `.npz` de 8,92 MB se carga con una expresion NumPy de tres lineas, lo que permite mostrar en un cuaderno el calculo completo de un logit sin frameworks de deep learning.
- Estudio de sparsity en capas de salida: el modelo cuantifica el coste en precision de recortar cables (1,19 puntos por el recorte de masa 0,90; aproximadamente 4,9 puntos por la sparsity estructural frente al denso), como referencia para diseno de arquitecturas interpretables.
- Reproduccion de experimentos: el repositorio incluye codigo, tests y todas las mediciones, con hash SHA-256 del fichero (`d26eceebda251d7fa643eaebfc6a9f76ad1f8c28d6b8a3b94c446e514c408f47`) para verificar integridad.
- Analisis de fiabilidad de explicaciones: la tabla de auditoria (0,48% de conceptos ruidosos enganosos en el denso frente a 18,1% en este fichero) sirve como caso de estudio sobre cuando una activacion alta no implica relevancia causal.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision enmascarada retenida (1.500 ventanas, 1.259 posiciones) | 0,5584 |
| Precision antes del recorte (top-20 sin recortar, misma ventana) | 0,5703 |
| Precision del brazo denso de 42 cables (misma ventana) | 0,6068 |
| Cables por palabra (mediana / p90 / maximo) | 13 / 15 / 17 |
| Pesos de respuesta exactamente cero | 68,66% |
| Ranuras de concepto ruidosas enganosas (200 ventanas retenidas) | 148 de 817 (18,1%) |
| Brazo denso: ranuras ruidosas enganosas | 5 de 1.043 (0,48%) |
| Brazo top-20 entrenado: ranuras ruidosas enganosas | 98 de 817 (12,0%) |
| Brazo top-10 entrenado: ranuras ruidosas enganosas | 168 de 693 (24,2%) |
| Auditoria de honestidad de etiquetas | 26 de 26 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB; el fichero de pesos ocupa 8,92 MB y la inferencia se ejecuta con operaciones NumPy sobre matrices de 6.256 x 42 y 42 x 6.256 aproximadamente.
- GPU recomendadas: no requiere GPU; cualquier CPU es suficiente. El modelo es compatible con cualquier entorno que ejecute NumPy.
- Cabe en cualquier GPU consumer y en CPU sin aceleracion.
- Opciones de despliegue: carga directa con `numpy.load` sobre el fichero `.npz`; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision retenida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| glassnet-readable-13wire (este) | 2.558.714 | 64 tokens | 0,5584 | AGPL-3.0 | Hugging Face, `.npz` |
| glassnet brazo denso 42 cables | No disponible | 64 tokens | 0,6068 | AGPL-3.0 (mismo proyecto) | Repositorio del proyecto |
| glassnet top-20 entrenado | No disponible | 64 tokens | 0,5703 | AGPL-3.0 (mismo proyecto) | Repositorio del proyecto |
| glassnet top-10 entrenado | No disponible | 64 tokens | No disponible | AGPL-3.0 (mismo proyecto) | Repositorio del proyecto |

No se dispone de informacion sobre modelos comparables de otros proyectos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de investigacion a nivel de palabra con vocabulario de 6.256 palabras y ventana de 64 tokens; no puede mantener una conversacion ni comportarse como asistente.
- En este fichero, aproximadamente uno de cada seis conceptos con activacion alta (18,1%) no contribuye a la palabra elegida, porque su cable fue recortado; la metrica honesta es `activacion x peso`, no la activacion sola.
- El efecto de conceptos ruidosos enganosos depende del numero de cables muertos, no del momento del recorte, por lo que es una propiedad general de capas de respuesta dispersas.
- El modelo se entreno con una unica semilla; la variabilidad entre semillas del brazo top-20 sin recortar es de +/-0,15 puntos.
- La precision de 0,5584 es sustancialmente inferior a la del brazo denso (0,6068): la legibilidad tiene un coste medido de aproximadamente 4,9 puntos por sparsity estructural mas 1,19 puntos por el recorte de masa 0,90.
- La licencia AGPL-3.0 impone obligaciones de copyleft para uso en red y distribucion; debe revisarse antes de cualquier uso comercial o integracion en productos propietarios.
- El idioma de entrenamiento y la composicion del dataset no se declaran, por lo que no se puede evaluar el sesgo linguistico ni cultural.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo predice palabras por suma de contribuciones de concepto, sin mecanismo de absteccion declarado.
- No hay soporte de tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/blueprint-ai-hq-main/glassnet-readable-13wire
- Repositorio del proyecto (codigo, tests y mediciones): https://github.com/blueprint-ai-hq-git/glassnet
