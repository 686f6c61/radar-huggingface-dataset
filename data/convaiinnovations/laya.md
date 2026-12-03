# convaiinnovations/laya

## Resumen

Laya es un modelo de clasificación de texto desarrollado por ConvAI Innovations (Embedding Space) que se presenta como un "motor de decisiones System 1" no autorregresivo. A diferencia de los LLM generativos, Laya no produce texto: recibe un estado (texto, correo, ticket o JSON) junto con preguntas tipadas y devuelve respuestas tipadas con probabilidades calibradas matemáticamente en un único pase forward de aproximadamente 33 ms. El modelo cuenta con 421,3 millones de parámetros y está disponible en formato safetensors bajo licencia Apache 2.0.

La propuesta central es evitar la generación de texto y, con ello, los problemas asociados: no hay nada que parsear ni margen para alucinaciones en el sentido generativo. El modelo se entrena con aprendizaje por refuerzo contra reglas de puntuación estrictamente propias (RLCD, *Reinforcement Learning with Calibrated Decisions*), de modo que reportar probabilidades honestas es la única vía para maximizar la recompensa. La versión 0.5 añade soporte multimodal (imagen, audio y vídeo) y una ventana de contexto de 73.728 tokens.

Es relevante ahora porque ocupa un nicho distinto al de los LLM conversacionales: enrutamiento, guardarraíles, moderación y scoring con probabilidades calibradas y capacidad de abstención controlada. El modelo se distribuye además con el paquete `laya` (`pip install laya`), que permite usar cualquier LLM congelado como "lector" subyacente, desde 0,8B hasta 27B parámetros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No autorregresiva, motor de decisión tipo System 1 sobre un lector LLM congelado (motor vegaml) |
| Parámetros totales | 421.293.830 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 73.728 tokens |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Más de 100 idiomas (según model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

Laya no es un transformer generativo al uso. El motor de decisión (procedente del proyecto vegaml) sitúa la entrada como una partícula en un espacio de decisión de baja dimensión donde cada respuesta candidata es un "valle"; la partícula rueda y se asienta en uno de ellos, y la profundidad del asentamiento determina la probabilidad asignada. El proceso es determinista y de coste constante, sin generación de tokens. Sobre este motor se apoya un lector LLM congelado (de 0,8B a 27B parámetros) que procesa la entrada una sola vez.

El entrenamiento utiliza aprendizaje por refuerzo contra reglas de puntuación estrictamente propias (RLCD), lo que incentiva la calibración de las probabilidades. El modelo incorpora mecanismos de abstención (`abstain`) calibrados para mantener la tasa de error por debajo de un riesgo configurable (10% por defecto), conjuntos conformales (`prediction_set`) a un nivel alpha de 0,10, y una señal `unbound` para entradas fuera de distribución. Según la model card, el aprendizaje continuo desde respuestas confirmadas permite pasar de un 84,7% el primer día a un 96,0% tras 120 respuestas confirmadas en 14 plantillas de decisión, aunque esa capacidad de aprendizaje continuo no forma parte de este paquete.

## Capacidades

- Clasificación y scoring con probabilidades calibradas en un único pase forward.
- Respuestas tipadas a preguntas tipadas sobre estados de texto, correo, ticket o JSON.
- Multimodalidad: procesa imagen, audio y vídeo mediante `agent.predict(...)` con `image=`, `audio=` o `video=`.
- Abstención calibrada (`abstain`) con umbral ajustable al riesgo objetivo.
- Conjuntos conformales (`prediction_set`) para detectar ambigüedad real en la entrada.
- Señal de fuera de distribución (`unbound`).
- Enrutamiento (`route`) con valores `auto` o `review`, ajustable con etiquetas mediante `agent.fit` / `agent.calibrate`.
- Soporte multilingüe en más de 100 idiomas.
- Uso de cualquier LLM congelado como lector (0,8B a 27B).
- No genera texto: no requiere parseo de salida ni produce alucinaciones generativas.

## Casos de uso

- Guardarraíles y moderación de contenido: Laya puede actuar como puerta de decisión sobre mensajes de usuario, devolviendo una probabilidad calibrada de que el contenido sea tóxico o inseguro, con abstención cuando la confianza no alcanza el umbral de riesgo configurado.
- Enrutamiento de tickets de soporte: clasifica tickets entrantes por categoría o equipo destino y usa `route` para decidir entre asignación automática y revisión humana, manteniendo la precisión por encima del 95% cuando se calibra con etiquetas propias.
- Detección de inyección de prompts: como filtro previo a un LLM generativo, evalúa si una entrada contiene un intento de manipulación y deriva a revisión los casos ambiguos.
- Scoring de riesgo en banca y seguros: con la ventana de 73.728 tokens puede leer contratos o hilos completos y emitir decisiones tipadas con probabilidad calibrada y conjunto conformal.
- Clasificación multilingüe de correo entrante: al soportar más de 100 idiomas, puede puntuar correos de clientes en distintos idiomas sin pipelines separados por lengua.
- Análisis de documentos con imagen y audio: la multimodalidad permite clasificar capturas, grabaciones o vídeos (por ejemplo, adjuntos de reclamaciones) con la misma interfaz que el texto.
- Aprendizaje a partir de respuestas confirmadas: en producción, `agent.fit` / `agent.calibrate` permiten ajustar el enrutamiento con ejemplos etiquetados (300 respuestas en 34 s en 8 hilos de CPU, según la model card).

## Benchmarks y rendimiento

Los datos publicados en la model card se refieren al motor de decisión y al aprendizaje continuo, no a benchmarks generativos clásicos. Se recogen a continuación los resultados disponibles:

| Escenario | Laya | Jev 1.14 (referencia) |
|---|---|---|
| 14 plantillas, día uno | 84,7% | 89,5% |
| Tras 40 respuestas confirmadas | 91,6% | 91,5% |
| Tras 120 respuestas confirmadas | 96,0% | 92,6% |
| banking77 (924 held out, tras 4.928 filas) | 87,5%, ECE 0,028 | 79,4% (ECE 0,078) |
| typed-decisions (2.000 decisiones, tras 1.200 filas) | 73,7%, ECE 0,031 | 74,7%, ECE 0,047 |

Rendimiento según el lector (50.676 registros held out, motor idéntico): 0,8B 76,5%, 4B 79,1%, 27B 81,1%, con ECE entre 0,010 y 0,021.

Coste de aprendizaje: 300 respuestas en 34 s con 8 hilos de CPU (0,72 s por respuesta, 6,4 GB de RAM); en GPU, 40 ms y 2 GB. El fine-tuning clásico de un encoder sobre las mismas 300 filas tarda 89 s en GPU con 9 GB y reescribe los 421M de pesos.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El motor de decisión completo pesa 2,4 GB en el repositorio (safetensors).
- Inferencia de decisión en CPU: 0,72 s por respuesta con 8 hilos y 6,4 GB de RAM en tareas de aprendizaje; en GPU, 40 ms y 2 GB.
- El lector LLM subyacente condiciona los requisitos: desde 0,8B (cabe en GPU de consumo) hasta 27B (requiere GPU profesional tipo A100 o H100 para inferencia cómoda).
- El motor de decisión en sí cabe en GPU de consumo (RTX 4090, RTX 3090) y en CPU.
- Despliegue mediante el paquete `laya` (`pip install laya`), compatible con endpoints y despliegue en Azure según los tags del repositorio; la librería base es transformers.
- Latencia declarada del motor: aproximadamente 33 ms por pase forward.
- No se dispone de datos de throughput agregado más allá de las cifras anteriores.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Laya | 421M (motor) + lector LLM | 73.728 tokens | Decisión no autorregresiva con probabilidades calibradas | Apache 2.0 | Hugging Face + paquete `laya` |
| Jev 1.14 | No disponible | No disponible | Decisión por criterios, solo prompting, sin aprendizaje | No disponible | API alojada (364 ms por petición desde India) |
| Encoder clásico (fine-tuning) | 421M | No disponible | Clasificación supervisada clásica | No disponible | No disponible |

La comparación directa con LLM generativos no es aplicable: Laya no genera texto y su métrica principal es la calibración (ECE) y la tasa de enrutamiento automático a precisión fija, no el rendimiento en tareas generativas.

## Limitaciones y advertencias

- En zero-shot sobre suites públicas genéricas, un modelo alojado de gran tamaño obtiene mejores resultados según la propia model card.
- Como puerta de inyección de prompts en tráfico real (ToxicChat, 1,8% de ataques), Jev sin entrenamiento detecta el 79,1% con 0,3% de rechazos, frente al 73,0% con 0,7% de una cabeza ajustada.
- La señal `unbound` no enruta por sí sola: se disparó también en el 71% de filas normales de banking77, por lo que no debe usarse como único criterio de revisión.
- El aprendizaje continuo no está incluido en el paquete; solo se distribuyen los pesos y la librería.
- No es un modelo generativo: no puede redactar respuestas, resumir ni conversar; su uso está limitado a decisiones tipadas.
- Los datos de benchmarks estándar (MMLU, HumanEval, GSM8K) no están disponibles.
- No se especifican sesgos conocidos ni composición del dataset de entrenamiento en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del lector LLM subyacente que se utilice.
- El rendimiento depende fuertemente del lector elegido (76,5% con 0,8B frente a 81,1% con 27B en los datos publicados).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/convaiinnovations/laya
- Repositorio vegaml: https://github.com/NandhaKishorM/vegaml
- Artículo: M, N.; M, A. From Laya to Vega: Open Non-Autoregressive Decision Models with Calibrated Probabilities. *Preprints* 2026, 2026110781. https://doi.org/10.20944/preprints202611.0781.v1
- Sitio de Embedding Space: https://embedding.in
