# asterbraid/jqweave-1.5b-synthetic-v2

## Resumen

Jqweave 1.5B Synthetic v2 es un modelo de lenguaje de 1.543.714.304 parametros desarrollado por asterbraid, especializado en traducir peticiones en ingles de procesamiento de JSON, acompanadas de una entrada representativa, a un comando `jq` ejecutable. Se trata de un ajuste fino mediante LoRA sobre Qwen/Qwen2.5-Coder-1.5B-Instruct, con el adaptador fusionado en pesos estandar de Transformers para inferencia local y offline sin necesidad de clave de API.

El modelo resuelve un problema muy acotado: generar comandos `jq` sintacticamente validos y semanticamente correctos a partir de lenguaje natural, con un contrato de salida estricto (un unico comando `jq` sin nombre de fichero, tuberia de shell, Markdown ni explicacion). Su relevancia actual reside en que combina un tamano reducido (1.5B parametros) con licencia Apache-2.0 y verificacion de ejecucion en el conjunto de datos, lo que permite desplegarlo en entornos locales o en pipelines de datos sin depender de servicios externos.

La version 2 anade 6.000 filas de entrenamiento y 600 de validacion distribuidas en 30 familias generales de `jq`, manteniendo el conjunto de desafio fuera del entrenamiento y de la seleccion del modelo. Los pesos estan disponibles en formato safetensors y GGUF (Q4_K_M y Q8_0), e incluyen integracion con Ollama y llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2), ajuste LoRA fusionado sobre Qwen/Qwen2.5-Coder-1.5B-Instruct |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (longitud maxima de secuencia de entrenamiento: 1024) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only con 1.543.714.304 parametros. Sobre el se aplico un ajuste fino con LoRA de rango 32, alpha 64 y dropout 0.05, dirigido a las proyecciones de atencion y MLP. Tras el entrenamiento, el adaptador se fusiono en los pesos ordinarios de Transformers. La optimizacion se realizo en FP32 por estabilidad numerica, con exportacion en BF16, AdamW no fusionado y norma maxima de gradiente de 0.5. El esquema fue de una epoca con decaimiento coseno, tasa de aprendizaje 5e-05, tamano de lote efectivo 64 y longitud maxima de secuencia de 1024 tokens.

Los datos de entrenamiento proceden del conjunto asterbraid/jqweave-data: 37.200 filas con 3.900 filas de validacion. Cada comando de referencia del dataset se ejecuto sobre dos entradas con `jq` 1.6. La version 2 incorpora 6.000 filas de entrenamiento y 600 de validacion adicionales en 30 familias generales de `jq`, mientras que el conjunto `challenge_test` de 30 tareas originales fuera de las familias gramaticales quedo excluido del entrenamiento y de la seleccion del modelo. La configuracion completa esta en `training_config.json`. No se reportan datos sobre uso de RLHF o DPO.

## Capacidades

- Generacion de texto especializada en traduccion de peticiones en ingles sobre JSON a comandos `jq`.
- Generacion de codigo con contrato de salida estricto: un unico comando `jq` sin Markdown, sin nombre de fichero, sin tuberia de shell y sin explicaciones.
- Verificacion de ejecucion integrada en el conjunto de datos: los comandos de referencia se validaron ejecutandolos con `jq` 1.6 sobre dos entradas.
- Capacidad conversacional heredada del modelo base, aunque el uso previsto es la generacion de un comando por peticion.
- Soporte de `jq` de una sola entrada, con acceso a campos, filtros y transformaciones generales del lenguaje.
- Integracion con el CLI incluido y con `jqweave.execution.run_jq`, que acepta solo `jq` por stdin/stdout y rechaza nombres de ficheros, opciones adicionales, modulos, acceso al entorno y entradas adicionales.
- Sin capacidades de vision, audio ni tool calling documentadas.

## Casos de uso

- Generacion asistida de comandos `jq` en entornos de desarrollo: un desarrollador describe en ingles la operacion sobre un JSON de ejemplo y obtiene un comando ejecutable de forma inmediata, sin dependencia de API externa.
- Procesamiento de datos en pipelines locales: el modelo convierte peticiones en comandos `jq` que se ejecutan sobre ficheros y flujos de trabajo reales, con la garantia de que el contrato de salida excluye tuberias de shell y nombres de fichero.
- Automatizacion de tareas de extraccion de campos: peticiones como extraer el valor del campo `name` se traducen a comandos `jq '.name'`, verificados sobre la entrada de ejemplo.
- Integracion en herramientas interactivas de linea de comandos: el CLI incluido (`jqweave`) admite entrada por tuberia y la opcion `--run` para imprimir el comando en stderr y ejecutarlo con la proteccion de seguridad incluida.
- Despliegue en entornos con restricciones de red o de privacidad: al ser un modelo local de 1.5B parametros con pesos safetensors y GGUF, es adecuado para sistemas que no pueden enviar datos a servicios externos.
- Creacion de asistentes para usuarios no expertos en `jq`: el modelo traduce descripciones en ingles a comandos correctos, con la advertencia de revisar el comando generado antes de ejecutarlo.
- Evaluacion y experimentacion en investigación: el modelo sirve como referencia para estudiar la transferencia de modelos de codigo pequenos a tareas de dominio acotado con verificacion por ejecucion.

## Benchmarks y rendimiento

Generacion voraz, una prediccion por fila. "Valido" significa que `jq` ejecuta el comando sobre la entrada principal. "Correcto" exige igualdad exacta de la salida en la entrada principal y en la segunda. Solo se eliminan los tokens especiales finales; el Markdown no se repara.

| Modelo | Valido en test | Correcto en test |
|---|---:|---:|
| Qwen/Qwen2.5-Coder-1.5B-Instruct (base) | 0,0 % (0/3900) | 0,0 % (0/3900) |
| Jqweave 1.5B Synthetic v2 | 100,0 % (3900/3900) | 100,0 % (3900/3900) |

El conjunto de test contiene 3900 filas generadas gramaticalmente a partir de las mismas 39 familias de tareas que el entrenamiento, con registros aleatorios distintos. Mide comportamiento en distribucion, no competencia general en el mundo real.

Desafio de generalizacion original (`challenge_test`, 30 tareas sinteticas fuera de las familias gramaticales originales):

| Modelo | Sintetico valido | Sintetico correcto | Desafio valido | Desafio correcto |
|---|---:|---:|---:|---:|
| Jqweave 1.5B Synthetic, Transformers | 3900/3900 | 3900/3900 | 24/30 | 12/30 |
| Jqweave 1.5B Synthetic, Q4_K_M | 3897/3900 | 3897/3900 | 23/30 | 12/30 |
| Jqweave 1.5B Synthetic v2, Transformers | 3900/3900 | 3900/3900 | 24/30 | 20/30 |
| Jqweave 1.5B Synthetic v2, Q4_K_M | 3900/3900 | 3900/3900 | 23/30 | 20/30 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible. La precision de Q8_0 no se evaluo por separado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra publicada; el modelo tiene 1.543.714.304 parametros y se ofrece en BF16 (safetensors) y en GGUF Q4_K_M y Q8_0, y el repositorio ocupa 5,7 GB.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, el modelo es apto para GPU de consumo, pero no se detallan modelos concretos.
- Cabe en GPU de consumo: no disponible como afirmacion explicita; el despliegue documentado incluye llama.cpp y Ollama, lo que implica ejecucion local.
- Opciones de despliegue: Transformers, llama.cpp (`llama-server -m jqweave-1.5b-synthetic-v2.Q4_K_M.gguf --host 127.0.0.1 --port 8080`), Ollama (`ollama create jqweave-1.5b-synthetic-v2 -f Modelfile`), y el CLI incluido en el repositorio (`pip install -e '.[model]'`).
- Latencia y throughput estimados: no disponibles.
- Requisitos de software: Python 3.10+ y `jq` para el CLI; la generacion Q4_K_M paso una comprobacion real de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea `jq` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jqweave 1.5B Synthetic v2 | 1.543.714.304 | No disponible (entrenamiento a 1024) | 3900/3900 valido y correcto en test; 24/30 valido y 20/30 correcto en desafio (Transformers) | Apache-2.0 | Hugging Face, safetensors y GGUF |
| Qwen/Qwen2.5-Coder-1.5B-Instruct (base) | No disponible en la informacion | No disponible | 0,0 % valido y 0,0 % correcto en test | Apache-2.0 | Hugging Face |
| Jqweave 1.5B Synthetic (version 1) | No disponible en la informacion | No disponible | 3900/3900 en test; 24/30 valido y 12/30 correcto en desafio (Transformers) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo ingles: el modelo no soporta otros idiomas.
- Salida limitada a `jq` de una sola entrada; no genera comandos con nombres de ficheros, modulos, acceso al entorno ni entradas adicionales.
- El conjunto de test es sintetico y en distribucion, por lo que no establece precision general en el mundo real.
- Las salidas pueden ser sensibles a la formulacion de la peticion; se recomienda indicar operaciones, campos y valores de forma explicita.
- El modelo solo emite texto: no ejecuta comandos por si mismo. La ejecucion opcional pasa por `jqweave.execution.run_jq`, que aplica limites de CPU, memoria, tamano de fichero y tiempo, y rechaza nombres de fichero, opciones adicionales, modulos, acceso al entorno y entradas adicionales.
- Un comando valido puede implementar la peticion equivocada: es necesario revisar los comandos generados antes de usarlos.
- El 100 % en el test sintetico no debe interpretarse como competencia general: en el conjunto de desafio fuera de distribucion la version 2 obtiene 24/30 validos y 20/30 correctos.
- La cuantizacion Q8_0 se ofrece para usuarios que prefieran mayor precision, pero su exactitud no se evaluo por separado.
- Licencia: codigo y pesos fusionados bajo Apache-2.0; los datos de entrenamiento son CC-BY-4.0 y requieren atribucion a Asterbraid al redistribuirlos.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asterbraid/jqweave-1.5b-synthetic-v2
- Dataset: https://huggingface.co/datasets/asterbraid/jqweave-data
- Demo (Space): https://huggingface.co/spaces/asterbraid/jqweave-1.5b-synthetic-v2-demo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
