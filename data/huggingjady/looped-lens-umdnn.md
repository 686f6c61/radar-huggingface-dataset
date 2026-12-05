# HuggingJady/looped-lens-umdnn

## Resumen

Looped lens umdnn es el paquete de pesos y material de reproducción presentado por el equipo umdnn a la fase 1 del NDIF Looped Lens Challenge, una competición de interpretabilidad mecanicista centrada en el modelo Inkling 2 Mini de Thinking Machines. No es un modelo generativo: es una lente de interpretabilidad, es decir, un conjunto de mapas lineales de rango 32 que se aplican sobre el estado del último token del prompt en diez visitas de capa concretas (capas 31 a 40 del modelo base, que corresponden a la tercera pasada de un transformer con bucles), dejando el resto del modelo congelado. La lectura en cada visita es la propia distribución de salida del modelo en esa posición.

El objetivo de la lente es hacer que esa distribución de salida nombre el concepto intermedio de una pregunta de razonamiento multi-paso, de modo que se pueda observar qué representación maneja el modelo en cada visita de capa. Los mapas se entrenan con el modelo base congelado sobre familias de preguntas escritas para otros modelos, sin usar nunca el banco de preguntas propio de Inkling. La entrada obtuvo una puntuación pública de 0,9775 en el leaderboard del challenge.

El interés del artefacto es doble: por un lado, proporciona una lente reutilizable y un conjunto de datos de entrenamiento para estudiar transformers con bucles; por otro, incluye un informe con análisis causal que sostiene que las pasadas tempranas del bucle envían un puntero a la última pasada mediante los mensajes entre pasadas, mientras que la última pasada lee los valores. El repositorio ocupa 0,1 GB e incluye pesos, código, datos y registro de experimentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lente de interpretabilidad (mapas lineales de rango 32) sobre un transformer con bucles (Inkling 2 Mini) |
| Parametros totales | no disponible (los pesos de la lente son mapas de rango 32 por visita; el recuento no se publica) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (heredada de Inkling 2 Mini, no declarada en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (informe bajo CC BY 4.0; filas de datos de fuentes publicas conservan sus licencias) |
| Formato de pesos | safetensors (`restart_uni7.safetensors` como entrada final; otros ficheros de envios anteriores) |

## Arquitectura y entrenamiento

La lente se aplica sobre Inkling 2 Mini, un transformer con bucles en el que cada bloque de capas se recorre varias veces. La intervención del equipo umdnn, denominada "restart maps", edita el estado del último token del prompt en cada una de las diez visitas de capa 31 a 40 (capas 7 a 16 en su tercera pasada) mediante un mapa de rango 32, mientras el resto del modelo permanece congelado. La lectura en cada visita es la distribución de salida del propio modelo en esa posición, y las diez lecturas se agregan (pooling de diez visitas) para producir la predicción final del concepto intermedio.

El entrenamiento se realiza con el modelo base congelado y solo se optimizan los mapas, sobre familias de preguntas redactadas para otros modelos; el banco de preguntas propio de Inkling no se usa en ningún momento. La lente sigue la descripción pública de la propuesta del equipo mingly (inkling2-gated-translator-lens), también empleada por otros equipos; la aportación propia de umdnn son los datos de entrenamiento, el pooling de diez visitas y el análisis causal del informe. El repositorio incluye el código de entrenamiento, los dos conjuntos de datos, los pasos de fusión y exportación y el script de puntuación local.

## Capacidades

- Predicción de conceptos intermedios en preguntas de razonamiento multi-paso mediante lectura de la distribución de salida en diez visitas de capa.
- Soporte de tres familias de tareas evaluadas en el challenge: preguntas de dos saltos en contexto, aritmética y una tercera tarea descrita en el informe.
- Análisis causal de circuitos: permite sustituir mensajes entre pasadas o estados de tokens individuales para medir el efecto sobre la respuesta.
- Reproducibilidad completa: código de entrenamiento, datos, fusión, exportación y puntuación local incluidos en el repositorio.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es un artefacto de interpretabilidad, no un modelo de propósito general.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en interpretabilidad mecanicista: aplicar la lente sobre Inkling 2 Mini para identificar en qué visita de capa se forma un concepto intermedio en preguntas de dos saltos, usando el pooling de diez visitas para obtener una señal agregada.
- Análisis causal de transformers con bucles: replicar los experimentos del informe sustituyendo los mensajes entre pasadas de otro prompt y midiendo el cambio de respuesta (97-100% de pares en el informe), lo que permite aislar el papel de cada pasada.
- Estudio de aritmética en modelos: comprobar la conclusión de que los mensajes entre pasadas no transportan valores de operandos y que la última pasada los lee de sus entradas de embedding y forma la suma, mediante intervenciones sobre estados concretos.
- Reproducción de resultados de un challenge: ejecutar `repro/README.md` para reentrenar la lente desde cero con los dos conjuntos de datos incluidos y verificar la puntuación local frente a la pública de 0,9775.
- Desarrollo de nuevas lentes: reutilizar el código de `repro/entry/` (`main.py`, `lenses.py`, `questions.py`) como base para probar variantes de mapas, rangos o esquemas de pooling sobre el mismo modelo base.
- Docencia y divulgación: usar las seis escenas del vídeo de demostración y el informe en PDF como material para explicar cómo se lee un circuito interno en un transformer con bucles.
- Comparación de metodologías de lentes: contrastar los restart maps con la propuesta original de mingly y con los pesos de envíos anteriores del equipo (`coda_maps`, `restart_maps`, `restart_uni`, `restart_uni5`, `restart_uni6`) conservados en el repositorio.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Puntuacion publica del challenge (entrada `restart_uni7`) | 0,9775 |
| Cambio de respuesta al sustituir mensajes entre pasadas (preguntas de dos saltos en contexto) | 97-100% de pares |
| Cambio de respuesta al sustituir estados de tokens individuales en pasadas 1 y 2 | como maximo 0,11 |
| Acierto de la lente al nombrar el concepto sustituido en la posicion de lectura | 1% de las lecturas |

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el artefacto no es un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, pero la lente requiere cargar el modelo base Inkling 2 Mini, cuyos requisitos no se declaran en la informacion.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible; depende enteramente del modelo base sobre el que se aplica la lente.
- Opciones de despliegue: el material de reproducción está en Python y se ejecuta con el código de `repro/`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Artefacto | Modelo base | Tipo | Licencia | Puntuacion publica | Disponibilidad |
|---|---|---|---|---|---|
| Looped lens umdnn (`restart_uni7`) | Inkling 2 Mini | Lente de interpretabilidad con pooling de diez visitas | MIT | 0,9775 | Pesos, codigo, datos e informe en Hugging Face |
| inkling2-gated-translator-lens (mingly) | Inkling 2 Mini | Lente de interpretabilidad (descripcion publica) | no disponible | no disponible | Referencia publica en Hugging Face |
| Envios anteriores de umdnn (`coda_maps`, `restart_maps`, `restart_uni`, `restart_uni5`, `restart_uni6`) | Inkling 2 Mini | Versiones previas de la misma lente | MIT | no disponible | Incluidos en el mismo repositorio |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas por sí mismo y no debe evaluarse con benchmarks generativos.
- La lente está acoplada a Inkling 2 Mini y a las capas 31-40 concretas; no es trasladable sin reentrenamiento a otros modelos o a otras visitas de capa.
- El análisis causal se limita a las familias de preguntas del challenge y a las tres tareas descritas; la generalización a otras tareas no está establecida.
- La posición de lectura queda fuera de la ruta principal de las tres tareas, y la lente acierta solo en el 1% de las lecturas cuando se sustituye el estado por el de otra pregunta, lo que limita la interpretación directa de la lectura.
- Sesgos conocidos: no disponible; al no generar texto, los sesgos del modelo base no se manifiestan en la salida de la lente, pero condicionan las representaciones que esta lee.
- Riesgo de alucinación: no aplica a la lente en sí; el modelo base puede alucinar, pero la lente no produce texto libre.
- Restricciones de licencia: el repositorio es MIT salvo el informe (CC BY 4.0, © Shengjie Xu) y las filas de datos de fuentes públicas, que conservan sus licencias según `repro/data/NOTICE.md`.
- El material se publicó como entrada de una fase 1 de competición; los pesos de envíos anteriores se conservan solo a efectos de registro y pueden no reproducir la puntuación final.
- No se declaran idiomas soportados ni requisitos de hardware, lo que dificulta planificar un despliegue sin consultar el modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HuggingJady/looped-lens-umdnn
- Pesos de la entrada final: https://huggingface.co/HuggingJady/looped-lens-umdnn/blob/main/restart_uni7.safetensors
- Instrucciones de reproducción: https://huggingface.co/HuggingJady/looped-lens-umdnn/blob/main/repro/README.md
- Informe en PDF: https://huggingface.co/HuggingJady/looped-lens-umdnn/blob/main/repro/report/paper.pdf
- Notas extendidas: https://huggingface.co/HuggingJady/looped-lens-umdnn/blob/main/repro/report/WRITEUP.md
- Datos de entrenamiento: https://huggingface.co/HuggingJady/looped-lens-umdnn/tree/main/repro/data
- Aviso de licencias de datos: https://huggingface.co/HuggingJady/looped-lens-umdnn/blob/main/repro/data/NOTICE.md
- Codigo de la entrada: https://huggingface.co/HuggingJady/looped-lens-umdnn/tree/main/repro/entry
- Experimentos: https://huggingface.co/HuggingJady/looped-lens-umdnn/tree/main/repro/code/ctxhop
- NDIF Looped Lens Challenge: https://ndif.us/looped-lens-challenge/
- Leaderboard publico: https://ndif-looped-lens-challenge.hf.space/
- Modelo base Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Lente de referencia del equipo mingly: https://huggingface.co/mlyang721/inkling2-gated-translator-lens
- Demo en video: https://huggingface.co/HuggingJady/looped-lens-umdnn/blob/main/assets/demo.mp4
- Version GIF de la demo: https://huggingface.co/HuggingJady/looped-lens-umdnn/blob/main/assets/demo.gif
