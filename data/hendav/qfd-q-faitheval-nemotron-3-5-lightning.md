# HenDav/qfd-q-faitheval-nemotron-3.5-lightning

## Resumen

Este repositorio no contiene un modelo de lenguaje completo, sino un adaptador de decodificación denominado Q-head, asociado a la técnica Q-Filtered Decoding (QFD) descrita en el artículo "Q-Filtered Decoding: Tuning LLMs While Retaining Their Strengths" (arXiv:2612.11172). Lo desarrolla Hen Davidov junto con Bat-Sheva Einbinder, Yarin Gal, Yaniv Romano, Yee Whye Teh y Patrick Rebeschini. El Q-head es una única matriz de 2688 × 2688 parámetros (7.225.344 en total) que se aplica al estado oculto de la última capa del modelo base y pasa por su LM head congelado para estimar la probabilidad de fallo de cada token candidato durante la decodificación.

El modelo base sobre el que opera es nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (revisión a9904d24bcc1), un transformer de tipo Mixture of Experts con 30.000 millones de parámetros totales y 3.000 millones activos, según la nomenclatura del identificador. El adaptador está calibrado específicamente para la tarea FaithEval, que evalúa la fidelidad contextual del modelo ante contextos contrafactuales, inconsistentes o sin respuesta.

La relevancia de esta pieza reside en que QFD modula el comportamiento del modelo sin modificar sus pesos: en cada paso de decodificación elimina los tokens cuya probabilidad estimada de conducir a una generación fallida supera un umbral calibrado y muestrea del resto en sus proporciones originales. El resultado es un ajuste hacia un criterio de éxito concreto (en este caso, la fidelidad al contexto) manteniendo las capacidades del modelo base. La matriz se distribuye con licencia MIT, aunque su uso requiere el modelo base, sujeto a su propia licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matriz lineal (Q-head) de 2688 × 2688 aplicada al estado oculto de la última capa del modelo base; no es un transformer independiente |
| Parametros totales | 7.225.344 (solo el adaptador Q-head) |
| Parametros activos | No aplica al adaptador; el modelo base Nemotron 3.5 Lightning es MoE con 30B totales y 3B activos según su identificador |
| Longitud de contexto | No disponible para el adaptador; depende del modelo base |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización aplicaría al modelo base) |
| Idiomas soportados | No disponible |
| Licencia | MIT (adaptador); el modelo base se rige por su propia licencia y términos de uso |
| Formato de pesos | safetensors (un único tensor `weight`) más `config.json` |

## Arquitectura y entrenamiento

El Q-head es un estimador de la función Q que se formula como Q̂(s,·) = 1 − σ(W_LM · M · h), donde M es la matriz de 2688 × 2688 entrenada, h es el estado oculto de la última capa del modelo base y W_LM es el LM head congelado del propio modelo. De este modo, el adaptador puntúa todos los tokens candidatos en una sola pasada reutilizando la cabeza de lenguaje original, sin añadir un clasificador externo. La dimensión 2688 corresponde al tamaño del estado oculto del modelo base.

El entrenamiento se realizó sobre rollouts del modelo base en las indicaciones de entrenamiento de la tarea FaithEval, con 8 generaciones por indicación para entrenamiento y 2 por indicación para validación, etiquetadas según el criterio de éxito (seleccionar la opción que el contexto respalda en el caso contrafactual, señalar el conflicto en el inconsistente o abstenerse en el sin respuesta). El objetivo fue entropía cruzada binaria sobre el logit de cada token muestreado frente a la etiqueta de fallo de la generación, promediada primero sobre los tokens de una generación y luego sobre el lote. Se optimizó durante un máximo de 30 épocas con tasa de aprendizaje 0,0001, 1000 pasos de calentamiento, lote de 16 generaciones, parada temprana con paciencia 3 y semilla 0.

La calibración emplea un cuantil conformal de la probabilidad máxima de fallo por generación, calculado sobre las generaciones de validación exitosas del modelo base (759 de 923). La AUC de validación de la probabilidad máxima de fallo como predictor de fallo es de 0,978. La configuración de muestreo forma parte de la política base y los umbrales están calibrados para ella: temperatura 1, sin top-k, top-p 0,95 y razonamiento activado antes de responder.

## Capacidades

- Filtrado de decodificación orientado a fidelidad contextual: en cada paso descarta tokens con probabilidad estimada de fallo superior al umbral y muestrea del resto en sus proporciones originales.
- Estimación de la probabilidad de fallo por token en una sola pasada mediante la matriz M y el LM head congelado del modelo base.
- Ajuste por niveles α: el parámetro α controla la fracción de generaciones exitosas del modelo base que QFD puede dejar de retener, con umbrales de fallo calibrados para cada nivel.
- Soporte de tres regímenes de FaithEval: contextos contrafactuales (seleccionar la opción respaldada), inconsistentes (señalar el conflicto) y sin respuesta (abstenerse).
- Conservación de las capacidades del modelo base: no se modifican los pesos, de modo que el resto de comportamientos del modelo subyacente permanecen intactos.
- Integración con la biblioteca value-steer mediante las clases QHead, generate y make_engine, con salida que indica si la generación difiere de la del modelo base bajo las mismas extracciones aleatorias.
- No se dispone de información sobre tool calling, capacidades de agente, visión, audio ni multilingüismo específicas del adaptador.

## Casos de uso

- Mitigación de alucinaciones en respuestas sobre documentos: el Q-head filtra tokens que probablemente conduzcan a respuestas no respaldadas por el contexto, útil en sistemas de pregunta-respuesta sobre corpus cerrados donde la fidelidad es crítica.
- Abstención controlada ante preguntas sin respuesta: en asistentes documentales, el nivel α permite calibrar cuánta agresividad aplicar al filtro para que el modelo declare que no puede responder en lugar de inventar.
- Detección de conflictos en contextos inconsistentes: en pipelines de verificación de datos, el adaptador favorece que el modelo señale la contradicción en lugar de resolverla arbitrariamente.
- Evaluación comparativa de robustez contextual: investigadores pueden usar el Q-head para medir cuánto mejora la fidelidad de un modelo base concreto bajo distintos niveles α sin reentrenar.
- Despliegue en producción con requisitos de auditoría: al no modificar los pesos del modelo base, el adaptador se puede activar o desactivar por petición, lo que facilita trazas y comparaciones A/B entre decodificación estándar y filtrada.
- Investigación en decodificación controlada: el repositorio sirve como referencia reproducible para extender QFD a otras tareas y modelos, reutilizando el formato de un único tensor más configuración.
- Ajuste fino de políticas de seguridad conversacional: el mecanismo de umbral conformal permite fijar garantías sobre la fracción de respuestas correctas que se conservan, útil en entornos regulados.

## Benchmarks y rendimiento

Resultados publicados en la model card para FaithEval con Nemotron 3.5 Lightning (tasa de éxito del modelo base: 0,811):

| α | Umbral de fallo | c sobre Q̂ | Tasa de éxito QFD | Ganancia sobre base | Fracción de éxitos base retenidos |
|---|---|---|---|---|---|
| 0,05 | 0,995470 | 0,004530 | 0,809 | −0,001 | 0,973 |
| 0,25 | 0,962011 | 0,037989 | 0,811 | +0,001 | 0,862 |
| 0,45 | 0,894179 | 0,105821 | 0,819 | +0,009 | 0,739 |
| 0,65 | 0,755705 | 0,244295 | 0,825 | +0,015 | 0,595 |
| 0,85 | 0,541877 | 0,458123 | 0,833 | +0,022 | 0,408 |

AUC de validación de la probabilidad máxima de fallo como predictor de fallo: 0,978. No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para este adaptador.

## Requisitos de hardware

- El adaptador Q-head ocupa 7.225.344 parámetros, aproximadamente 29 MB en BF16, por lo que su huella de memoria es despreciable frente al modelo base.
- El requisito real de VRAM lo determina el modelo base Nemotron 3.5 Lightning de 30B totales; en BF16 se estiman del orden de 60 GB de pesos, aunque no se dispone de cifras oficiales en la información proporcionada.
- GPU recomendadas para el modelo base: no disponible en la información; por tamaño, cabría esperar A100 80 GB o H100 para BF16 sin cuantizar, pero no se confirma.
- Viabilidad en GPU de consumo: no disponible; dependería de cuantizar el modelo base, algo no documentado aquí.
- Opciones de despliegue: la integración documentada es la biblioteca value-steer (QHead, make_engine, generate); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles; el filtrado añade una multiplicación de matriz de 2688 × 2688 por paso de decodificación sobre el estado oculto.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye adaptadores de decodificación comparables ni resultados de otros Q-heads sobre el mismo modelo base o tarea.

## Limitaciones y advertencias

- El adaptador está calibrado exclusivamente para la tarea FaithEval y para el modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 en la revisión a9904d24bcc1; su uso con otro modelo o revisión invalida los umbrales.
- Los umbrales dependen de la configuración de muestreo (temperatura 1, sin top-k, top-p 0,95, razonamiento activado); cambiarla rompe la calibración.
- El nivel α no garantiza una mejora monótona: en α = 0,05 la tasa de éxito es ligeramente inferior a la del modelo base (−0,001) y en α = 0,85 se retiene solo el 40,8 % de los éxitos originales.
- El Q-head no corrige sesgos del modelo base ni aporta capacidades nuevas; solo modula la selección de tokens hacia el criterio de fidelidad contextual.
- Riesgo de alucinación persistente fuera del dominio de FaithEval: no hay evidencia de que el filtrado generalice a otras tareas.
- No se dispone de información sobre sesgos, idiomas soportados ni comportamiento multilingüe del adaptador.
- La licencia MIT cubre únicamente la matriz; el uso comercial requiere cumplir además la licencia y términos del modelo base de NVIDIA.
- El repositorio tiene un tamaño de 0,0 GB y 27 descargas en el momento de la consulta, lo que sugiere una validación comunitaria muy limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HenDav/qfd-q-faitheval-nemotron-3.5-lightning
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Artículo: https://arxiv.org/abs/2612.11172
- Página del artículo en Hugging Face: https://huggingface.co/papers/2612.11172
- Blog del autor: https://hendavidov.com/qfd/
- Biblioteca value-steer: https://github.com/HenDav/value-steer
- Repositorio de experimentos del artículo: https://github.com/HenDav/qfd
