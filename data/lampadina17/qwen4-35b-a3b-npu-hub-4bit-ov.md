# Lampadina17/Qwen4-35B-A3B-npu-hub-4bit-ov

## Resumen

Qwen4-35B-A3B-npu-hub-4bit-ov es una conversion no oficial del modelo MoE Qwen4-35B-A3B (desarrollado por Qwen) realizada por el usuario Lampadina17. El objetivo es ejecutar los pesos expertos del modelo en la NPU integrada de los portatiles Intel Core Ultra mediante OpenVINO, manteniendo el grafo principal en CPU. Los expertos se cuantizan a 4 bits y se empaquetan en un formato propio (`experts.pak`).

El modelo resuelve un problema concreto: desplegar un MoE de 35.000 millones de parametros totales y 3.000 millones activos en hardware de portatil con NPU y 32 GB de RAM, algo inviable con los formatos OpenVINO estandar. No es un modelo nuevo ni afinado: se trata de una conversion vanilla, solo cuantizada y reempaquetada.

Es relevante para desarrolladores que trabajen con inferencia local en Intel Core Ultra, aunque su uso esta restringido a la aplicacion NPU-Hub. Segun el autor, solo se ha probado en un Core Ultra 7 258V con 32 GB de RAM y Ubuntu 24.04, con prompts de hasta unos 5500 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) heredado de Qwen4-35B-A3B; grafo OpenVINO con operacion personalizada `NpuExperts` |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones), segun la nomenclatura A3B del modelo base |
| Longitud de contexto | Probado hasta unos 5500 tokens; el maximo teorico del modelo base no disponible |
| Tipos de cuantizacion | Expertos en 4 bits (int4); resto del grafo segun OpenVINO/Qwen4-35B-A3B-int4-ov |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO (grafo) + `experts.pak` (formato propietario de NPU-Hub) + `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con 35.000 millones de parametros totales y 3.000 millones activos por token. Esta conversion conserva la arquitectura, pero sustituye las capas de expertos por una operacion personalizada llamada `NpuExperts` que ejecuta los expertos en la NPU. El grafo principal, los embeddings y el tokenizador proceden de OpenVINO/Qwen4-35B-A3B-int4-ov.

Los expertos se cuantizaron a 4 bits a partir de los pesos originales (revision `c93e56b88723044caa5fb44d752795e41f7a0cc8`) usando la matriz de importancia publicada en unsloth/Qwen4-35B-A3B-GGUF. No hay fine-tuning, RLHF ni DPO adicional: es una conversion pura. El autor no documenta el numero de tokens de entrenamiento del modelo base ni la composicion del dataset, por lo que esos datos se consideran no disponibles en esta ficha.

## Capacidades

- Generacion de texto conversacional en modo texto.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B (capacidades exactas no verificadas en esta conversion).
- Soporte de API compatible con Ollama y OpenAI a traves del servidor de NPU-Hub.
- Reutilizacion de conversacion en NPU-Hub para procesar solo el texto nuevo.
- Capacidades de vision: no incluidas (la parte vision del modelo original se ha eliminado).
- Tool calling / function calling: no probado segun el autor.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.
- Ejecucion de expertos en NPU Intel con el grafo en CPU.

## Casos de uso

- Asistente local en portatiles Intel Core Ultra: ejecutar Qwen4-35B-A3B en un equipo con 32 GB de RAM y NPU integrada, sin GPU dedicada, usando NPU-Hub como servidor.
- Chat conversacional de desarrollo: pruebas de generacion de texto y codigo en local mediante la pagina de chat de NPU-Hub, con contextos de hasta unos 5500 tokens.
- Integracion con clientes OpenAI u Ollama: NPU-Hub expone APIs compatibles, lo que permite conectar herramientas existentes que hablen esos protocolos.
- Prototipado offline: evaluar el comportamiento de un MoE de 35B en hardware de consumo antes de desplegarlo en infraestructura mayor.
- Experimentacion con cuantizacion de expertos: comparar las variantes 2 bits, mix 2/3/4 bits y 4 bits del mismo autor midiendo la divergencia KL respecto al modelo original.
- Investigacion sobre ejecucion hibrida CPU+NPU: estudiar el rendimiento de una operacion personalizada que delega los expertos a la NPU mientras la CPU ejecuta el grafo OpenVINO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar en la informacion disponible. El autor indica explicitamente que no se ejecuto ningun benchmark convencional y solo reporta divergencia KL de las probabilidades del siguiente token respecto al modelo original en muestras pequenas de texto (valores mas bajos = mas cercano al original):

| Variante | Expertos | Tamano `experts.pak` | RAM libre para cargar | KL matematicas | KL codigo | KL general |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-npu-hub-2bit-ov | 2 bits | 10 GB | unos 15 GB | 0.54 | 0.52 | 0.45 |
| Qwen4-35B-A3B-npu-hub-mix24-ov | 2, 3 y 4 bits | 14 GB | unos 19 GB | 0.25 | 0.18 | 0.20 |
| Qwen4-35B-A3B-npu-hub-4bit-ov | 4 bits | 18 GB | unos 23 GB | 0.21 | 0.13 | 0.06 |

Rendimiento medido en un Core Ultra 7 258V con 32 GB de RAM y Ubuntu 24.04: aproximadamente 4-6 tokens por segundo generando y unos 37 tokens por segundo leyendo el prompt.

## Requisitos de hardware

- RAM libre estimada para cargar: unos 23 GB en la variante de 4 bits (tamano del repo: 31,5 GB).
- NPU: Intel NPU de portatiles Intel Core Ultra; el autor solo ha probado el Core Ultra 7 258V.
- GPU: no se requiere ni se usa GPU; el grafo se ejecuta en CPU y los expertos en la NPU.
- Cabe en hardware de consumo con 32 GB de RAM (portatil Core Ultra), no en GPU de consumo.
- Despliegue: exclusivamente mediante NPU-Hub (rama `feat/index-local-models`, compilada con su worker de OpenVINO). `optimum-intel`, OpenVINO GenAI y OpenVINO Model Server no pueden cargarlo.
- Throughput estimado: 4-6 tok/s generando, unos 37 tok/s leyendo prompt. Latencia no disponible.
- Windows y otras NPU: no probado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-npu-hub-4bit-ov | 35B totales / 3B activos | ~5500 tokens probados | 4-6 tok/s en NPU; KL general 0.06 | Apache 2.0 | Solo via NPU-Hub |
| Qwen4-35B-A3B-npu-hub-mix24-ov | 35B / 3B | no disponible | KL general 0.20 | Apache 2.0 | Solo via NPU-Hub |
| Qwen4-35B-A3B-npu-hub-2bit-ov | 35B / 3B | no disponible | KL general 0.45 | Apache 2.0 | Solo via NPU-Hub |
| Qwen/Qwen4-35B-A3B (original) | 35B / 3B | no disponible | No cuantizado; requiere hardware mayor | Apache 2.0 | Hugging Face |
| OpenVINO/Qwen4-35B-A3B-int4-ov | 35B / 3B | no disponible | Ejecucion OpenVINO estandar (CPU/GPU) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- No es un modelo OpenVINO estandar: usa la operacion personalizada `NpuExperts` y el formato `experts.pak`; solo funciona con NPU-Hub y no con `optimum-intel`, OpenVINO GenAI ni OpenVINO Model Server.
- Es una conversion no oficial de la comunidad, sin afiliacion con Qwen, Intel ni Unsloth.
- No se han ejecutado benchmarks estandar; la divergencia KL no equivale a una puntuacion de benchmark.
- Solo se ha probado en un Core Ultra 7 258V con 32 GB de RAM y Ubuntu 24.04; Windows y otras NPU no estan verificados.
- El contexto probado es de unos 5500 tokens; contextos mayores podrian funcionar segun la memoria disponible, pero no se han probado.
- Solo texto: la parte de vision del modelo original no esta incluida.
- Tool calling no probado.
- Idiomas soportados no disponibles.
- Riesgo de alucinacion inherente a un modelo de lenguaje y a la cuantizacion a 4 bits; la divergencia KL general de 0.06 indica desviacion frente al original, no ausencia de errores.
- Restricciones de licencia: Apache 2.0, pero el uso fuera de NPU-Hub no esta soportado por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/Lampadina17/Qwen4-35B-A3B-npu-hub-4bit-ov
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Repositorio NPU-Hub: https://github.com/Lampadina17/NPU-Hub
- Rama de NPU-Hub para modelos locales: https://github.com/Lampadina17/NPU-Hub/tree/feat/index-local-models
- Matriz de importancia (Unsloth GGUF): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Conversion OpenVINO de referencia: https://huggingface.co/OpenVINO/Qwen4-35B-A3B-int4-ov
