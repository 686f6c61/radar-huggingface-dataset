# asterbraid/jqweave-7b-synthetic-v3

## Resumen

jqweave-7b-synthetic-v3 es un ajuste fino con LoRA del modelo Qwen2.5-Coder-7B-Instruct, desarrollado por asterbraid, especializado en traducir peticiones en inglés para procesar JSON a comandos de `jq`. El modelo resuelve un problema acotado: dada una petición en lenguaje natural y un JSON de entrada representativo, devuelve un único comando `jq` válido, sin nombres de fichero, tuberías de shell, Markdown ni explicaciones.

Con 7.615.616.512 parámetros totales y una ventana de 1024 tokens durante el entrenamiento, el modelo está pensado para inferencia local y sin conexión a APIs externas. Los adaptadores LoRA (rango 32, alpha 64) se fusionaron en pesos estándar de Transformers, y se distribuyen versiones cuantizadas en GGUF (Q4_K_M y Q8_0) para llama.cpp y Ollama.

La relevancia de esta versión radica en su evaluación sobre composición y variación de tareas: sobre el split sintético en distribución alcanza el 100 % de validez y corrección (3900/3900), y en el conjunto de confirmación aislado mejora del v2 (15/24 frente a 8/24) tras añadir 6.120 filas de entrenamiento de 34 familias generales de `jq`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer, familia Qwen2 (fine-tune LoRA de Qwen2.5-Coder-7B-Instruct) |
| Parámetros totales | 7.615.616.512 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en los metadatos; la longitud máxima de secuencia usada en entrenamiento es 1024 tokens |
| Tipos de cuantización | BF16 (pesos fusionados), Q4_K_M, Q8_0 |
| Idiomas soportados | Inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (Transformers) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B-Instruct, un transformer denso con decodificación autorregresiva. Sobre él se aplicó un ajuste con LoRA de rango 32 y alpha 64, dropout 0.05, dirigido a las proyecciones de atención y de perceptrón multicapa (MLP). Tras el entrenamiento los adaptadores se fusionaron en los pesos ordinarios para su uso en Transformers. El proceso se hizo en un ciclo (epoch), con decaimiento coseno, tasa de aprendizaje 5e-05, batch efectivo de 64 y longitud máxima de secuencia de 1024 tokens. La optimización se efectuó en FP32 con AdamW no fusionado, una norma máxima de gradiente de 0.5, y la exportación final en BF16.

Los datos provienen del conjunto asterbraid/jqweave-data: 43.320 filas de entrenamiento y 5.180 de validación, de las que 500 filas de validación se muestrearon durante el entrenamiento para evaluación. La versión 3 añade 6.120 filas de entrenamiento y 680 de validación repartidas en 34 familias generales de `jq`, con formulaciones explícitas de peticiones naturales que cubren recursión, particionado (slicing), valores de reserva (fallbacks), redondeo, agrupación, ordenación, reestructuración de objetos y formato. Cada comando de referencia del conjunto fue ejecutado sobre dos entradas con jq 1.6. La configuración completa se encuentra en `training_config.json`.

## Capacidades

- Generación de comandos `jq` a partir de una petición en inglés y un JSON de entrada representativo.
- Generación de código especializada: el modelo emite texto únicamente y debe seguir el contrato de salida "un comando `jq` desnudo, sin explicación ni Markdown".
- Capacidad conversacional básica heredada del modelo base; el uso previsto es la tarea de traducción petición-a-comando.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés.
- El modelo se declara "execution-verified": se entrenó con comandos de referencia que ejecutan correctamente sobre dos JSON en jq 1.6, y los resultados de evaluación distinguen entre validez (ejecuta sobre la entrada principal) y corrección (salida igual en la entrada principal y la segunda).
- Se han publicado versiones GGUF compatibles con llama.cpp y Ollama.
- No tiene capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Automatización de pipelines de datos: el modelo genera el comando `jq` de filtrado, extracción y transformación para una petición dada, lo que permite aplicar tareas de limpieza y reestructuración sobre JSON sin escribir las expresiones a mano.
- Asistencia en scripts de shell: el comando producido puede usarse como base en scripts de automatización de respuestas HTTP, ficheros de configuración o logs en JSON, revisándolo antes de su uso por la limitación relativa a nombres de fichero.
- Extracción de campos en aplicaciones backend: p. ej., peticiones como "extract the value of the 'name' field" se traducen a `.name`; puede integrarse en utilidades que necesiten un comando verificable para cada consulta de forma reproducible.
- Herramientas de validación y pruebas: en flujos de desarrollo, el modelo puede proponer el comando y un runner puede ejecutarlo bajo las restricciones de `run_jq` (solo stdin/stdout, sin rutas ni opciones extra) para comprobar el resultado.
- Ciudadano local sin red: las versiones GGUF (Q4_K_M y Q8_0) permiten usar el modelo en portátiles o servidores modestos vía llama.cpp u Ollama, sin enviar JSON sensible a servicios externos.
- Educación y demostración de `jq`: al transformar peticiones en comandos de forma determinista (generación greedy), sirve para mostrar a desarrolladores noveles cómo expresar operaciones de particionado, agrupación, ordenación o recursión.
- Normalización de JSON heterogéneo: las familias añadidas en la v3 (reestructuración de objetos, redondeo, formatos) permiten generar comandos para uniformar estructuras antes de cargarlas en un almacén analítico.
- Generación dentro de pipelines de CI/CD: al no necesitar API externa y emitir un único comando ejecutable, se puede incluir en tareas de validación de JSON o en utilidades de infraestructura donde no se quiera salir a Internet.

## Benchmarks y rendimiento

Evaluación con generación greedy, una predicción por fila. "Válido" significa que `jq` ejecuta el comando sobre la entrada principal; "Correcto" exige igualdad exacta de salida en la entrada principal y en la segunda.

| Modelo | Test válido | Test correcto |
| --- | ---: | ---: |
| Qwen/Qwen2.5-Coder-7B-Instruct (base) | 12,7 % (496/3900) | 9,1 % (354/3900) |
| Jqweave 7B Synthetic v3 | 100,0 % (3900/3900) | 100,0 % (3900/3900) |

Resultados de generalización (split `confirmation_test`, sin solapamiento de entradas ni de pares petición/comando con el entrenamiento):

| Modelo | Desarrollo válido | Desarrollo correcto | Confirmación válido | Confirmación correcto | Sintético correcto |
| --- | ---: | ---: | ---: | ---: | ---: |
| Jqweave 7B Synthetic v2, Transformers | 29/30 | 26/30 | 18/24 | 8/24 | 3900/3900 |
| Jqweave 7B Synthetic v2, Q4_K_M | 30/30 | 27/30 | 19/24 | 7/24 | 3900/3900 |
| Jqweave 7B Synthetic v3, Transformers | 30/30 | 30/30 | 19/24 | 15/24 | 3900/3900 |
| Jqweave 7B Synthetic v3, Q4_K_M | 30/30 | 30/30 | 20/24 | 13/24 | 3900/3900 |

Nota: el `challenge_test` de Jqweave Data se usó como datos de desarrollo; el `confirmation_test` (24 tareas originales de composición y variación) permaneció excluido del entrenamiento y de la selección de modelos y es la medida relevante de generalización. Los resultados completos y las predicciones están en `evaluation/`. La compilación Q8_0 se distribuye sin evaluación de precisión separada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra oficial; por el tamaño del modelo (7,6 millardos de parámetros) cabe esperar valores en torno a los 16 GB en BF16 y a los 4-5 GB en Q4_K_M, como estimación orientativa.
- GPU recomendadas: no disponible en la ficha; la distribución en GGUF Q4_K_M y Q8_0 está pensada para ejecución local en CPU y GPU de consumo.
- Compatibilidad con GPU de consumo: las cuantizaciones Q4_K_M y Q8_0 están orientadas a este escenario; el autor confirma que Q4_K_M pasó generación real y evaluación completa.
- Despliegue documentado: Transformers (Python 3.10+), llama.cpp (`llama-server -m jqweave-7b-synthetic-v3.Q4_K_M.gguf --host 127.0.0.1 --port 8080`), Ollama (`ollama create jqweave-7b-synthetic-v3 -f Modelfile`, ver `OLLAMA.md`) y endpoints compatibles con text-generation-inference según los metadatos del Hub.
- CLI incluido en el repositorio: instalación con `pip install -e '.[model]'`, opción `--run` para ejecutar con la protección de seguridad de `jqweave.execution.run_jq`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tarea jq | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| jqweave-7b-synthetic-v3 | 7,6B | 1024 (entrenamiento) | Confirmación 15/24; sintético 3900/3900 | Apache-2.0 | Hugging Face (Transformers + GGUF) |
| Qwen/Qwen2.5-Coder-7B-Instruct (base) | 7,6B | No disponible en la información | Test sintético 354/3900 correcto | Apache-2.0 | Hugging Face |
| Jqweave 7B Synthetic v2 | No disponible | No disponible | Confirmación 8/24 Transformers; 7/24 Q4_K_M | Apache-2.0 | Versión anterior del mismo autor |

No se han identificado alternativas independientes de la misma categoría (traducción de peticiones en inglés a comandos `jq`) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo está entrenado exclusivamente con datos sintéticos y en inglés.
- Riesgo de alucinación: un comando puede ser válido y aun así implementar la petición equivocada; el autor recomienda revisar los comandos generados antes de usarlos.
- Limitaciones de contexto e idioma: solo inglés; el contexto máximo usado en entrenamiento es de 1024 tokens. No admite nombres de fichero, módulos, acceso a entorno ni entradas adicionales.
- Uso comercial: la licencia Apache-2.0 (herencia del base y del código) permite uso comercial; no se indican restricciones adicionales.
- Validez del dato de rendimiento: el 100 % de acierto se obtiene en el split sintético en distribución y desde las mismas 39 familias de tareas que el entrenamiento; no establece precisión amplia en el mundo real. El resultado significativo es el de confirmación (15/24 en Transformers, 13/24 en Q4_K_M).
- Sensibilidad a la formulación: los comandos pueden variar según el enunciado; se recomienda formular peticiones explícitas en operaciones, campos y valores.
- Seguridad de ejecución: el CLI y la demo ejecutan con `run_jq`, que solo admite `jq` sobre stdin/stdout y rechaza nombres de fichero, opciones adicionales, módulos, acceso a entorno y entradas adicionales, con límites de CPU, memoria, tamaño de fichero y tiempo.
- La cuantización Q8_0 no ha sido evaluada de forma separada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asterbraid/jqweave-7b-synthetic-v3
- Dataset: https://huggingface.co/datasets/asterbraid/jqweave-data
- Demo (Space): https://huggingface.co/spaces/asterbraid/jqweave-7b-synthetic-v3-demo
- Repositorio del modelo (CLI incluido, `Modelfile`, `OLLAMA.md`, `training_config.json`, `evaluation/`): el repositorio de Hugging Face indicado arriba
