# Jibay-Ai/Jibay-1.5p-1M-PhD

## Resumen

Jibay-1.5p-1M-PhD es un modelo de generacion de texto de 1 millon de parametros desarrollado por Jibay-Ai (Team Jibay), presentado como una red neuronal escrita integramente en PHP puro y ejecutable en entornos de hosting compartido de bajos recursos o en dispositivos moviles mediante servidores PHP locales (KSWEB, Termux). El modelo se distribuye bajo licencia Apache 2.0 y declara soporte bilingue para ingles y persa (farsi).

La propuesta tecnica se articula alrededor de lo que el autor denomina "PhD Core v1.5", una arquitectura que segun la model card emplea inicializacion de pesos Xavier, activacion Leaky ReLU y softmax completo, con un tokenizador propio optimizado para procesamiento bilingue. El entrenamiento declarado consistio en 3 dias de aprendizaje supervisado continuo y el modelo se publica con una libreria propia llamada "PhD", sin dependencias externas de Python o C++.

La relevancia de esta ficha es limitada desde el punto de vista de evaluacion tecnica: el tamano de 1M de parametros esta varios ordenes de magnitud por debajo de los modelos de lenguaje contemporaneos, el repositorio ocupa 0.0 GB (sin pesos verificables), no hay descargas ni likes registrados y no se han publicado resultados de benchmarks. Se documenta como caso de estudio de un modelo experimental de nicho, no como una alternativa practica a modelos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PhD Core v1.5 (red neuronal densa en PHP puro; no se especifica si es transformer) |
| Parametros totales | 1.000.000 (1M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) y persa/farsi (fa) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.bin` (formato binario propio, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card describe "PhD Core v1.5" como una arquitectura neuronal de alta densidad con retropropagacion avanzada y optimizador Adam, inicializacion de pesos Xavier para estabilidad durante el entrenamiento, activacion Leaky ReLU para evitar neuronas muertas y una integracion completa de softmax. No se especifica si la arquitectura subyacente es un transformer, una red recurrente, un perceptron multicapa o una mezcla, ni se detalla el numero de capas, dimensiones de embedding, numero de cabezas de atencion ni mecanismo de atencion. El autor afirma que el modelo se ejecuta en PHP 7.4 o superior sin dependencias externas, lo que sugiere una implementacion de inferencia completamente artesanal.

El entrenamiento declarado consistio en 3 dias de aprendizaje supervisado continuo. No se indica el numero de tokens de entrenamiento, la composicion del dataset, si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones, ni el hardware utilizado. El tokenizador es propio y esta optimizado para el procesamiento bilingue ingles-persa. La model card menciona una "tasa de precision del 99.9% para los datasets aprendidos", pero no aporta metodologia, conjunto de evaluacion ni comparacion con lineas base, por lo que esa cifra no es verificable.

## Capacidades

- Generacion de texto en ingles y persa (farsi) segun la model card.
- Razonamiento logico declarado por el autor mediante Leaky ReLU, sin evidencia cuantitativa publicada.
- Procesamiento bilingue con tokenizador propio optimizado para en/fa.
- Ejecucion en entornos PHP 7.4+ sin dependencias externas (sin Python, sin C++).
- Despliegue mediante un unico endpoint HTTP (`run.php?q=...`) sobre hosting compartido.
- Ejecucion local en Android/iOS mediante KSWEB o Termux.
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think no mencionadas).

## Casos de uso

- Docencia y divulgacion sobre inferencia de redes neuronales: el modelo permite mostrar el ciclo completo de carga de pesos, tokenizacion y generacion en un entorno PHP sin dependencias, util para explicar conceptos basicos de IA en asignaturas introductorias.
- Pruebas de concepto en hosting compartido: al ejecutarse sobre PHP 7.4+ sin Python ni GPU, sirve para validar flujos de despliegue en entornos donde no se pueden instalar runtimes de ML.
- Experimentos de IA offline en movil: mediante KSWEB o Termux se puede levantar un servidor PHP local y consultar el modelo sin conexion, util para demostraciones de privacidad en dispositivo.
- Prototipado de interfaces bilingues en/fa: el tokenizador propio cubre ingles y persa, lo que permite explorar respuestas basicas en ambos idiomas en aplicaciones web ligeras.
- Investigacion sobre arquitecturas de muy bajo parametraje: con 1M de parametros y entrenamiento declarado de 3 dias, es un caso de estudio sobre los limites de capacidad de modelos diminutos.
- Evaluacion de formatos de pesos propietarios: el uso de `model.bin` en lugar de safetensors o GGUF permite estudiar estrategias de serializacion y carga en lenguajes no convencionales.
- Benchmark de latencia en PHP: al no requerir GPU, sirve para medir tiempos de respuesta de inferencia en CPU sobre hosting de gama baja, aunque no se publican cifras de throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una "tasa de precision del 99.9% para los datasets aprendidos" y declara metricas `accuracy` y `bertscore` en los metadatos, pero no se aportan valores, conjuntos de evaluacion ni comparaciones con modelos de referencia. La afirmacion sobre GPQA Diamond (97%) corresponde a un modelo distinto, Jibay 5, que el autor indica que no es open source y que no forma parte de esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula en GPU; el modelo se ejecuta en CPU sobre PHP 7.4+. Con 1M de parametros, el peso en memoria es del orden de unos pocos MB, aunque el repositorio declara 0.0 GB y no se puede verificar el tamano real de `model.bin`.
- GPU recomendadas: no aplica; el autor disena el modelo para CPU y hosting compartido.
- Cabe en GPU consumer: si, en cualquier GPU consumer o incluso sin GPU, al ejecutarse en CPU.
- Opciones de despliegue: servidor PHP 7.4+ con `run.php`, `model.bin` y `tokenizer.json`; en movil mediante KSWEB o Termux. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato de pesos es propietario (`model.bin`).
- Latencia y throughput estimados: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

No se dispone de modelos comparables en la misma categoria (modelos de lenguaje de 1M de parametros ejecutados en PHP puro) dentro de la informacion proporcionada. A modo de referencia estructural, se compara con modelos de muy bajo parametraje y con el propio linaje declarado por el autor:

| Modelo | Parametros | Contexto | Licencia | Runtime | Disponibilidad |
|---|---|---|---|---|---|
| Jibay-1.5p-1M-PhD | 1M | no disponible | Apache 2.0 | PHP puro | Hugging Face (0 descargas) |
| Jibay-2.0p-500M (version nueva declarada) | 500M | no disponible | no disponible | no disponible | referenciado en la model card |
| Jibay 5 (no open source) | no disponible | no disponible | propietaria | no disponible | jibay.ir (segun el autor) |

No se han identificado alternativas open source equivalentes en la informacion disponible.

## Limitaciones y advertencias

- Capacidad muy limitada: con 1M de parametros, el modelo esta ordenes de magnitud por debajo de los modelos de lenguaje actuales; no es adecuado para tareas de razonamiento, codigo o generacion de texto complejo en produccion.
- Ausencia de benchmarks verificables: las cifras de precision (99.9%) y las metricas declaradas en metadatos no van acompanadas de metodologia ni de conjuntos de evaluacion publicos.
- Repositorio sin pesos verificables: el tamano del repo es 0.0 GB y no hay descargas ni likes, lo que impide confirmar que `model.bin` y `tokenizer.json` esten realmente disponibles.
- Formato de pesos propietario (`model.bin`): no es compatible con safetensors, GGUF ni con los runners habituales (vLLM, llama.cpp, Ollama, TGI), lo que bloquea su integracion en pipelines estandar.
- Cobertura linguistica limitada a ingles y persa; no se declara soporte de espanol ni de otros idiomas.
- Longitud de contexto no especificada: no se puede planificar su uso en conversaciones multi-turno ni en tareas que requieran contexto largo.
- Riesgo de alucinacion elevado por la baja capacidad parametrica y por la ausencia de datos de entrenamiento documentados.
- Sesgos desconocidos: no se documenta la composicion del dataset ni procesos de mitigacion de sesgos.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de documentacion tecnica y de pesos verificables hace desaconsejable su uso en produccion.
- La model card incluye afirmaciones promocionales no contrastadas (comparacion con GPT-6 Astra, "el modelo mas eficiente del mundo") que deben tratarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/Jibay-Ai/Jibay-1.5p-1M-PhD
- Version nueva referenciada en la model card: JibayAi/Jibay-2.0p-500M (enlace no proporcionado en la informacion disponible)
- Sitio del autor para Jibay 5 (no open source): https://jibay.ir/Jibay-5
- Poster referenciado en la model card: https://huggingface.co/JibayAi/Jibay-1.5p-30M/resolve/main/Jibay-1.5p.jpg
- No se han encontrado papers, blogs tecnicos, repositorios adicionales ni demos en la informacion disponible.
