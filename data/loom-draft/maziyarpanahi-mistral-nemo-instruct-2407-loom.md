# loom-draft/MaziyarPanahi-Mistral-Nemo-Instruct-2407-loom

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino un paquete de despliegue en formato Loom (`.loom` más una tarjeta `model.json`) generado a partir del checkpoint GGUF `Mistral-Nemo-Instruct-2407.Q4_K_M.gguf` publicado por MaziyarPanahi, que a su vez deriva del modelo Mistral-Nemo-Instruct-2407 de Mistral AI y NVIDIA. El paquete lo publica el usuario `loom-draft` y se ha producido con la herramienta `loom-port`, sin intervención de un LLM en el proceso de generación.

El objetivo es ejecutar Mistral-Nemo-Instruct-2407 cuantizado en Q4_K_M sobre GPUs AMD mediante el runtime `hrx-loom` / `loom-serve`, con una API compatible con OpenAI (`/v1/chat/completions`). Es relevante porque demuestra la portabilidad de checkpoints GGUF existentes a un stack de inferencia alternativo orientado a hardware AMD (en concreto Strix Halo, gfx1151), aunque se trata de un runtime en estado de borrador.

El modelo subyacente es un transformer denso de Mistral AI con 12,2 mil millones de parámetros y una ventana de contexto de 128 000 tokens en su especificación original; el paquete Loom limita el contexto por petición a 40 960 tokens y la concurrencia a una única petición simultánea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Mistral-Nemo-Instruct-2407); empaquetado como programas Loom generados por `loom-port` |
| Parametros totales | 12,2 mil millones (modelo base Mistral-Nemo-Instruct-2407); no disponible en la ficha del paquete |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40 960 tokens por petición en este paquete (128 000 tokens en el modelo base) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom usa `weights.loom` generado a partir de ese GGUF |
| Idiomas soportados | No disponible en la ficha del paquete (el modelo base es multilingüe, con cobertura destacada de inglés, francés, alemán, español e italiano según su documentación original) |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint de origen) y `weights.loom` / `program/*.loom` (formato del runtime Loom) |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo: toma el GGUF `Mistral-Nemo-Instruct-2407.Q4_K_M.gguf` del repositorio de MaziyarPanahi (commit `eba4e74`) y genera, mediante `loom-port` (commit `40c6eb6cf9`), un conjunto de programas `.loom` y un fichero `weights.loom` que el runtime `hrx-loom` ejecuta sobre GPU AMD. La generación se hizo sin LLM en el bucle, es decir, de forma determinista a partir del checkpoint y de su configuración (`llm_config.json`).

El modelo subyacente, Mistral-Nemo-Instruct-2407, es un transformer denso de Mistral AI y NVIDIA con 12,2 mil millones de parámetros, entrenado sobre un corpus multilingüe y ajustado con instrucciones y preferencias (SFT y DPO según la documentación original del modelo). El paquete Loom no aporta datos nuevos de entrenamiento ni innovaciones algorítmicas propias más allá de la compilación de kernels para el backend ROCm/hrx-system; no incluye decodificación especulativa, modo de razonamiento ni soporte de herramientas en esta versión.

## Capacidades

- Generación de texto conversacional en formato chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40 960 tokens por petición en este paquete (frente a los 128 000 tokens del modelo base).
- Salida máxima de 4 096 tokens por petición (preset `max_tokens`).
- Concurrencia limitada a una petición simultánea.
- Tool calling / function calling: no aplicable según la tabla de características del paquete.
- Modo de razonamiento o thinking: no aplicable.
- Decodificación especulativa: no aplicable.
- Entrada de imagen y de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado no determinado en la ficha.
- Capacidades multilingües: heredadas del modelo base, aunque la ficha del paquete no las detalla.

## Casos de uso

- Asistente conversacional local sobre GPU AMD: el paquete expone un endpoint `/v1/chat/completions` que se puede consumir desde cualquier cliente compatible con OpenAI, útil para prototipos en equipos con Ryzen AI Max+ 395 (Strix Halo) sin depender de CUDA.
- Procesamiento de documentos largos en local: con 40 960 tokens por petición se pueden resumir o extraer información de informes, contratos o artículos de decenas de miles de palabras en una sola llamada, sin fragmentación agresiva.
- Evaluación de la pila Loom frente a llama.cpp: el paquete incluye puertas de corrección (`golden`, `compare`, `kl`, `sampling`, `logits`) pensadas para comparar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF, lo que lo convierte en material de banco de pruebas para ingenieros de runtime.
- Generación de código asistida en entornos aislados: el modelo base rinde bien en tareas de programación y el despliegue local evita enviar código propietario a servicios externos, aunque en este paquete no hay tool calling ni integración con agentes.
- Chat de soporte interno con datos sensibles: al ejecutarse íntegramente en la máquina, encaja en escenarios donde la política de privacidad impide usar APIs en la nube; la concurrencia de una sola petición lo limita a uso individual o de baja carga.
- Investigación sobre portabilidad de GGUF a backends no CUDA: sirve para estudiar cómo se traduce un checkpoint cuantizado Q4_K_M a kernels generados y qué desviaciones numéricas aparecen respecto a la implementación de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La ficha del paquete indica explícitamente que las mediciones de rendimiento en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como no remedidas, es decir, sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible en la ficha. Como referencia orientativa, un GGUF Q4_K_M de 12,2 mil millones de parámetros ocupa del orden de 7-8 GB de pesos, más la caché KV para hasta 40 960 tokens, que puede añadir varios GB según la configuración.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; el paquete está pensado para `amdgpu://` a través de `hrx-loom`.
- GPU NVIDIA: no soportadas por este paquete, que depende del stack ROCm/hrx-system.
- Despliegue: `loom-serve` (instalación vía `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull loom-draft/MaziyarPanahi-Mistral-Nemo-Instruct-2407-loom`). La versión publicada de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavía; hay que compilar `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Opciones de arranque relevantes: `--pool_backing=fixed` (reserva el pool de memoria por adelantado) y `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo).
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han vuelto a realizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Mistral-Nemo-Instruct-2407 (paquete Loom, este repo) | 12,2 B (denso) | 40 960 tokens por petición | MIT | Runtime Loom en borrador, GPU AMD | Sin tool calling, sin razonamiento, concurrencia 1 |
| Mistral-Nemo-Instruct-2407 (GGUF de MaziyarPanahi) | 12,2 B (denso) | 128 000 tokens en el modelo base | MIT | llama.cpp, Ollama y otros runners GGUF | Referencia de corrección usada por este paquete |
| Mistral-Nemo-Instruct-2407 (original de Mistral AI / NVIDIA) | 12,2 B (denso) | 128 000 tokens | Mistral Research License / Apache 2.0 según versión | Pesos safetensors en Hugging Face | Modelo base del que derivan los GGUF |
| Gemma 2 9B Instruct | 9 B (denso) | 8 192 tokens | Términos propios de Google | Amplia, con GGUF y safetensors | Alternativa de tamaño similar, contexto mucho menor |

Los datos de rendimiento comparado no están disponibles en la información proporcionada; la comparativa se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra una revisión concreta de ROCm/hrx-system y no los sirven las versiones publicadas de hrx-loom 0.3.0 ni Lemonade; es necesario compilar `loom-serve` desde el commit indicado.
- Sin evidencia de corrección: ninguna de las puertas de calidad (kernels, golden, compare, kl, sampling, logits, consistency, agent, decision) tiene medición registrada en Strix Halo, por lo que no hay garantía publicada de equivalencia numérica con llama.cpp.
- Funcionalidades ausentes: no hay tool calling, ni modo de razonamiento, ni decodificación especulativa, ni entrada de imagen o audio; el muestreo figura como "no determinado".
- Concurrencia de una sola petición y salida máxima de 4 096 tokens, lo que limita su uso en producción con múltiples usuarios o respuestas muy largas.
- Contexto reducido a 40 960 tokens frente a los 128 000 del modelo base, lo que descarta casos de uso que dependan de ventanas mayores.
- Licencia MIT declarada en el paquete, pero el modelo subyacente Mistral-Nemo-Instruct-2407 tiene sus propios términos (Mistral Research License o Apache 2.0 según la versión); conviene verificar la licencia aplicable al checkpoint de origen antes de un uso comercial.
- Riesgo de alucinación y sesgos: inherentes al modelo base de 12,2 mil millones de parámetros; la ficha del paquete no documenta evaluaciones de sesgo ni de seguridad.
- Idiomas soportados no documentados en la ficha del paquete; la cobertura multilingüe debe contrastarse con la documentación del modelo original.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado; no hay evidencia de uso en producción.

## Enlaces

- Repositorio del paquete: https://huggingface.co/loom-draft/MaziyarPanahi-Mistral-Nemo-Instruct-2407-loom
- Checkpoint GGUF de origen: https://huggingface.co/MaziyarPanahi/Mistral-Nemo-Instruct-2407-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor compatible): https://lemonade-server.ai/docs/guide/install/
- Modelo original Mistral-Nemo-Instruct-2407: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
