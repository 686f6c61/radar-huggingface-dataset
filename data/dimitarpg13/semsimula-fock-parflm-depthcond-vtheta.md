# dimitarpg13/semsimula-fock-parflm-depthcond-vtheta

## Resumen

`semsimula-fock-parflm-depthcond-vtheta` es un modelo de lenguaje de investigación desarrollado por el autor independiente dimitarpg13 dentro del marco Semantic Simulation. No es un transformer: se trata de un modelo de lenguaje conservativo basado en un potencial escalar aprendido, donde la dinámica de las representaciones se rige por un campo de fuerzas derivado analíticamente de una función de energía, en lugar de por atención. Esta variante concreta emplea un potencial de mezcla de gaussianas acotado, condicionado por profundidad y con múltiples contextos, sobre un espacio de Fock con registros virtuales.

El checkpoint es la versión a escala TinyStories (d=256, L=8) de la familia de potencial gaussiano multicanal; su hermano mayor es la variante a escala OpenWebText (53,4 M de parámetros, perplejidad 27,23). El objetivo del modelo no es competir en calidad bruta de generación, sino aislar y estudiar el diseño del potencial en régimen de escala pequeña: el autor documenta explícitamente que la acotación estructural del potencial gaussiano cuesta expresividad frente a alternativas no acotadas, con una brecha de 6,63 puntos de perplejidad respecto a la línea base MLP.

Es relevante ahora porque representa una línea de investigación poco frecuente (modelos sin atención, con inferencia de memoria constante y gradientes analíticos) y porque su model card documenta con inusual transparencia los compromisos entre interpretabilidad, acotación matemática y calidad. Está entrenado exclusivamente en inglés sobre el dataset TinyStories y su licencia es CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM v2.1: modelo de lenguaje conservativo (campo de fuerzas derivado de potencial escalar), sin atención, con canales xi de EMA causal, potencial V_theta de mezcla gaussiana condicionado por profundidad y potencial V_phi MLP estructural disperso, más pool de registros de Fock |
| Parametros totales | no disponible (el hermano a escala OpenWebText declara 53,4 M; este checkpoint no publica cifra) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | no disponible (repositorio PyTorch, 0,2 GB) |

## Arquitectura y entrenamiento

La arquitectura sustituye la atención por un esquema de integración en L=8 pasos, donde cada paso actualiza el estado oculto mediante fuerzas conservativas. Hay cuatro canales de contexto xi calculados como media móvil exponencial causal de la representación, y cada canal dispone de un banco de 8 pozos gaussianos (32 centros atractores en total). El potencial por canal es `V_m = -sum_k w_k^m exp(-0.5 a_k^m (h - mu_k^m)^2)`, acotado por construcción en el rango [-4, 0], y la fuerza se obtiene en forma cerrada como el gradiente analítico negativo respecto de h. Un código de profundidad aprendido por capa desplaza los centros de cada canal, de modo que cada horizonte temporal tiene su propia especialización. A esto se suma un potencial V_phi de pares con selección top-k (k=8) de vecinos mediante Gumbel-softmax y un pool de 16 registros virtuales de Fock con compuertas de creación Q/K/V y disciplina de pila LIFO.

El entrenamiento se realizó sobre el dataset TinyStories (roneneldan/TinyStories) durante 16 000 pasos, con `prefix_causal_registers=True` desde el paso 0. Según la model card, este checkpoint no requirió reentrenamiento por fuga causal, a diferencia de sus hermanos MLP y SQ3, y las pruebas de perturbación futura bit-exacta y las comprobaciones de perplejidad honesta frente a estándar pasaron limpiamente durante todo el entrenamiento. No se documentan en la información disponible el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto en inglés a escala TinyStories: narrativa infantil sencilla, vocabulario limitado y estructuras sintácticas cortas.
- Modelado de lenguaje autorregresivo con perplejidad de validación declarada de 16,33.
- Inferencia con memoria constante: el diseño sin atención y con registros de tamaño fijo evita el crecimiento cuadrático de memoria con la longitud de secuencia.
- Gradientes analíticos cerrados para el potencial V_theta, lo que permite inspeccionar las fuerzas que actúan sobre el estado oculto.
- Interpretabilidad estructural: 32 centros atractores explícitos, uno por combinación de canal de contexto y pozo, con especialización por capa mediante código de profundidad.
- Enrutamiento disperso de vecinos (top-k con k=8) en el potencial de pares.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Investigación sobre modelos sin atención: sirve como banco de pruebas reproducible para estudiar si la dinámica conservativa puede sustituir a la atención en secuencias cortas, con un punto de comparación directo frente a los hermanos MLP y SQ3 del mismo autor.
- Estudio de acotación de potenciales: al tener V_theta en [-4, 0] por construcción, permite medir empíricamente el coste en expresividad de imponer cotas estructurales, cuantificado en la brecha de 6,63 puntos de perplejidad frente a la línea base MLP.
- Análisis de interpretabilidad mecanicista: los 32 centros atractores y el código de profundidad por capa permiten rastrear qué horizontes temporales activa el modelo y qué pozos dominan en cada paso de integración.
- Validación de pipelines de entrenamiento sin fugas causales: el checkpoint se entrenó con registros prefijo-causales desde el inicio y sus sondas de perturbación futura pasan, por lo que es útil como referencia limpia para verificar implementaciones propias.
- Experimentos de memoria constante en despliegue: adecuado para prototipos donde el presupuesto de memoria debe ser fijo independientemente de la longitud de entrada, aunque la calidad quede limitada al dominio TinyStories.
- Docencia y divulgación: ilustra de forma concreta la diferencia entre modelos de energía, campos conservativos y transformers, con código PyTorch y una formulación matemática explícita en la model card.
- Reproducción de resultados a escala pequeña: con 0,2 GB de repositorio y un dataset público, permite replicar el entrenamiento en hardware modesto antes de escalar a la variante OpenWebText.

## Benchmarks y rendimiento

| Modelo | Dataset | Metrica | Valor |
|---|---|---|---|
| semsimula-fock-parflm-depthcond-vtheta (este) | TinyStories, validation | Perplejidad | 16,33 |
| semsimula-fock-parflm-structured-vtheta (SQ3) | TinyStories, validation | Perplejidad | 10,90 |
| semsimula-fock-parflm (MLP) | TinyStories, validation | Perplejidad | 9,70 |

Los valores proceden del model-index y de la tabla comparativa de la model card; la métrica de este checkpoint figura como no verificada. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,2 GB, lo que sugiere que los pesos en precisión completa caben holgadamente en cualquier GPU consumer.
- GPU recomendadas: no disponible. Por escala (d=256, L=8), cualquier GPU con unos pocos GB de VRAM debería ser suficiente, incluidas GTX 1660, RTX 3060 o superiores.
- Cabe en GPU consumer: sí, con alta probabilidad, dado el tamaño del repositorio y la dimensión del modelo.
- Opciones de despliegue: la librería declarada es PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no ser un transformer es improbable que estos motores lo soporten sin adaptación.
- Latencia y throughput: no disponibles. El diseño sin atención y con memoria constante favorece teóricamente la eficiencia en secuencias largas, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad TinyStories | Potencial | Licencia |
|---|---|---|---|---|---|
| Este (gaussiano condicionado por profundidad) | no disponible | no disponible | 16,33 | Acotado [-4, 0], 32 pozos | CC BY 4.0 |
| semsimula-fock-parflm-structured-vtheta (SQ3) | no disponible | no disponible | 10,90 | No acotado, 8 centros | CC BY 4.0 |
| semsimula-fock-parflm (MLP) | no disponible | no disponible | 9,70 | No acotado, caja negra | CC BY 4.0 |
| semsimula-fock-parflm-depthcond-vtheta-openwebtext | 53,4 M | no disponible | no aplica (OpenWebText, 27,23) | Acotado, 5 canales xi | CC BY 4.0 |

Los tres primeros comparten escala (d=256, L=8) y dataset, por lo que la comparación es directa. No se dispone de comparación con transformers convencionales de tamaño equivalente en la información proporcionada.

## Limitaciones y advertencias

- Calidad limitada: la perplejidad de 16,33 queda muy por detrás de las alternativas no acotadas del mismo autor (10,90 y 9,70), y el propio autor señala que la acotación del potencial gaussiano no basta para igualarlas en régimen de escala pequeña.
- Dominio restringido: entrenado solo con TinyStories, genera narrativa infantil simple; no es apto para código, matemáticas, razonamiento complejo ni texto técnico.
- Monolingüe: solo inglés; no hay soporte documentado de otros idiomas.
- Riesgo de alucinación: no evaluado en la información disponible; como modelo de lenguaje generativo es susceptible a ello, especialmente fuera de su distribución de entrenamiento.
- Sesgos: no documentados en la model card; al entrenarse con TinyStories, hereda los sesgos y simplificaciones de ese corpus sintético.
- Longitud de contexto no especificada: no se publica la ventana máxima, lo que dificulta planificar despliegues con entradas largas.
- Estado de investigación: pensado para estudiar el diseño del potencial, no para producción; no hay soporte de tool calling, agentes ni integraciones con motores de inferencia estándar.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero al ser un modelo de investigación sin garantías de calidad, su uso en producto requeriría validación adicional.
- Métrica no verificada: el valor de perplejidad figura como no verificado en el model-index, por lo que conviene reproducirlo antes de citarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-depthcond-vtheta
- Variante a escala OpenWebText: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-depthcond-vtheta-openwebtext
- Hermano MLP: https://huggingface.co/dimitarpg13/semsimula-fock-parflm
- Hermano SQ3 estructurado: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-structured-vtheta
- Marco Semantic Simulation (DOI): https://doi.org/10.5281/zenodo.19712427
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
