# jc1122/circuit-atlas-snapshots-2

## Resumen

Circuit atlas: training snapshots (part 2) es un repositorio de artefactos de investigación publicado por el usuario jc1122 en Hugging Face, no un modelo desplegable. Contiene redes neuronales crudas y estados intermedios de entrenamiento procedentes del proyecto Mechanistic Interpretability Circuit Atlas, un esfuerzo por catalogar circuitos y dinámicas de entrenamiento en tareas algorítmicas, con especial atención al fenómeno del grokking. Esta segunda parte existe porque el repositorio original alcanzó el límite de ficheros por repositorio de Hugging Face.

El contenido son checkpoints intermedios, ejecuciones fallidas y entrenamientos sin terminar, empaquetados en ficheros safetensors bajo una estructura `runs/<run>/out/<file>.safetensors` con un `manifest.json` por ejecución que registra fichero, tamaño y sha256. Un mismo fichero empaquetado puede contener conjuntos de tensores de varias semillas, por lo que no debe interpretarse un fichero como una única semilla.

Su relevancia es acotada y muy específica: sirve a investigadores en interpretabilidad mecanicista y en dinámica de entrenamiento que quieran reproducir o analizar trayectorias de aprendizaje, no a desarrolladores que busquen un modelo para inferencia. El tamaño del repositorio, 715,8 GB, refleja la naturaleza masiva de los snapshots de entrenamiento más que el tamaño de un modelo individual.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (redes neuronales de tareas algorítmicas; arquitectura concreta no especificada en la información) |
| Parámetros totales | no disponible (varía por ejecución; no se documenta un tamaño único) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (se distribuyen pesos en safetensors sin cuantizar documentada) |
| Idiomas soportados | no disponible (tareas algorítmicas, no procesamiento de lenguaje natural) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors, con manifest.json por ejecución |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura de las redes incluidas: se describe el contenido como "raw nets and intermediate states of runs" de tareas algorítmicas, sin especificar si son transformers, MLP, recurrentes u otras. El foco del proyecto es el grokking, es decir, la transición abrupta de memorización a generalización que ocurre tras muchas épocas de entrenamiento en tareas algorítmicas, y las snapshots capturan precisamente esos estados intermedios de la trayectoria de entrenamiento.

No se documentan en esta ficha el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO, porque el material no es un modelo de lenguaje y la model card remite para detalles y limitaciones a la tarjeta del primer repositorio (circuit-atlas-snapshots), no incluida en la información proporcionada. La innovación técnica aquí no es arquitectónica sino metodológica: la publicación sistemática de checkpoints intermedios, incluidas ejecuciones fallidas, para permitir análisis de circuitos y reproducibilidad.

## Capacidades

- Almacenar y distribuir snapshots de entrenamiento de redes entrenadas en tareas algorítmicas.
- Facilitar análisis de circuitos de interpretabilidad mecanicista sobre estados intermedios.
- Permitir el estudio de dinámicas de entrenamiento y del fenómeno de grokking.
- Servir de base para reproducir ejecuciones del proyecto Circuit Atlas.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión como modelo desplegable.
- No dispone de tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües.
- No incluye modo thinking, visión ni audio.

## Casos de uso

- Investigación en interpretabilidad mecanicista: cargar los safetensors de una ejecución concreta y aplicar técnicas de análisis de circuitos para localizar subredes responsables de una tarea algorítmica, usando el manifest.json para verificar integridad por sha256.
- Estudio del grokking: comparar snapshots de distintas fases de entrenamiento de una misma ejecución para caracterizar el cambio de memorización a generalización, aprovechando que se conservan estados intermedios.
- Reproducibilidad de experimentos: reconstruir ejecuciones del Circuit Atlas a partir de los pesos publicados y contrastar resultados con los del repositorio original, dado que el proyecto prioriza la reproducibilidad como etiqueta declarada.
- Análisis de fallos de entrenamiento: examinar las ejecuciones fallidas o sin terminar incluidas para estudiar modos de fracaso y estabilidad del entrenamiento en tareas algorítmicas.
- Comparación entre semillas: al poder contener un fichero tensores de varias semillas, analizar la variabilidad de circuitos y trayectorias entre inicializaciones distintas.
- Docencia y formación en interpretabilidad: usar snapshots pequeños o intermedios como material didáctico para practicar técnicas de análisis sin necesidad de reentrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no es un modelo evaluable y la model card no incluye métricas de rendimiento.

## Requisitos de hardware

- El repositorio ocupa 715,8 GB, por lo que el almacenamiento necesario para descargarlo completo es del orden de 0,7 TB.
- No se especifica la VRAM necesaria para cargar snapshots individuales; dependerá del tamaño de cada red y del número de semillas empaquetadas por fichero, dato no disponible.
- No se indican GPU recomendadas ni si cabe en GPU de consumo; al tratarse de redes de tareas algorítmicas, es plausible que muchos snapshots individuales sean pequeños, pero no hay confirmación en la información.
- Opciones de despliegue: no aplica como modelo de inferencia; el consumo previsto es mediante scripts de análisis que carguen safetensors (por ejemplo, con PyTorch o safetensors) y lean los manifest.json.
- Latencia y throughput: no disponibles y no pertinentes para este tipo de artefacto.

## Comparativa con modelos similares

| Aspecto | circuit-atlas-snapshots-2 | circuit-atlas-snapshots (parte 1) | Modelos desplegables convencionales |
|---|---|---|---|
| Tipo | Snapshots de entrenamiento | Snapshots de entrenamiento | Pesos de modelo para inferencia |
| Autor | jc1122 | jc1122 | Varios |
| Licencia | cc-by-4.0 | cc-by-4.0 | Variable |
| Uso previsto | Investigación en interpretabilidad | Investigación en interpretabilidad | Inferencia en producción |
| Tamaño | 715,8 GB | No disponible en esta información | Variable |

La única alternativa directamente comparable identificada en la información es la primera parte del mismo proyecto, que agotó el límite de ficheros por repositorio. No se conocen en la información proporcionada otros repositorios de snapshots de interpretabilidad equivalentes.

## Limitaciones y advertencias

- No es un modelo desplegable: no debe usarse para inferencia, generación ni producción.
- Incluye ejecuciones fallidas, intermedias y sin terminar que pueden no resolver su tarea; no deben interpretarse como modelos funcionales.
- Un fichero empaquetado puede contener tensores de varias semillas; tratarlo como una sola semilla produce análisis erróneos.
- La model card remite a la tarjeta del primer repositorio para detalles y limitaciones, que no están incluidos en la información disponible.
- No se documentan sesgos, riesgos de alucinación ni comportamiento lingüístico porque el contenido no es un modelo de lenguaje.
- La licencia cc-by-4.0 permite uso comercial con atribución, pero el uso previsto es de investigación; conviene verificar la atribución requerida al proyecto Circuit Atlas.
- El volumen de 715,8 GB implica costes de almacenamiento y transferencia considerables para su descarga y manejo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jc1122/circuit-atlas-snapshots-2
- Primera parte del repositorio: https://huggingface.co/jc1122/circuit-atlas-snapshots
- Proyecto en GitHub: https://github.com/jc1122/mechanistic-interpretability-circuit-atlas
