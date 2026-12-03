# agentionai/Qwen3.8-Flash-Next-Gyro-Coder-GGUF

## Resumen

Qwen3.8-Flash-Next-Gyro-Coder es una cuantización experimental del modelo base Qwen/Qwen3.8-Flash-Next, publicada por agentionai bajo el identificador `agentionai/Qwen3.8-Flash-Next-Gyro-Coder-GGUF`. El objetivo declarado por el autor es comprimir un modelo de mezcla de expertos (MoE) de gran tamaño hasta el punto de que quepa en una única GPU de consumo de 24 GB, manteniendo al mismo tiempo un comportamiento cercano al modelo completo en tareas de programación. Según la model card, el modelo base tiene 126.000 millones de parámetros y la variante Gyro-Coder conserva 65.000 millones de parámetros en la GPU, almacenados a 2,125 bits por peso mediante un codificador «trellis» propio.

La propuesta técnica es una poda selectiva de expertos: en lugar de cuantizar los 512 expertos por capa, se retienen los 256 que resultan relevantes para programación, lo que reduce el peso en memoria y, según el autor, limita el daño habitual de las cuantizaciones agresivas. El resultado se distribuye como ficheros GGUF de clases `TQ2_0` y `TQ3_0`, que requieren una compilación propia de llama.cpp (no la estándar) y se ejecutan en Docker con backend Vulkan.

El modelo es relevante ahora porque demuestra una vía poco convencional para llevar modelos MoE de escala grande a hardware asequible (RTX 3090, RTX 4090, RX 7900 XTX) sin depender de APIs en la nube. No obstante, se trata de un artefacto marcado como experimental, con licencia comunitaria de Qwen y con dependencias de tooling no estándar que condicionan seriamente su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) del modelo base Qwen3.8-Flash-Next; 512 expertos por capa, de los que se retienen 256 en esta cuantización |
| Parametros totales | 65.314.218.880 (dato real de safetensors del modelo base); la model card del cuantizador indica 126B para el modelo base completo y 65B retenidos en GPU para esta variante |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens en la configuración de ejemplo de la model card (`-c 65536`) |
| Tipos de cuantizacion | TQ2_0 (2,125 bits por peso, 19,92 GiB de pesos) y TQ3_0 (aproximadamente 3,2 bits por peso, 27,54 GiB de pesos) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como `license: other` en el Hub) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es una cuantización, no un entrenamiento nuevo. La arquitectura subyacente es la del modelo base Qwen3.8-Flash-Next, descrito por el autor como un MoE con 512 expertos por capa y 126.000 millones de parámetros totales. La intervención de agentionai consiste en una poda de expertos por capa: se conservan los 256 expertos que el autor identifica como relevantes para programación y se descartan los demás, tras lo cual se aplica un codificador «trellis» propio para almacenar los pesos a 2,125 bits (variante TQ2_0) o a unos 3,2 bits (variante TQ3_0). El autor afirma que este codificador supera en eficiencia de memoria a cuantizaciones como IQ3_XXS y UD-Q2_K_XL, que necesitan entre un 20 % y un 25 % más de memoria.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre si hubo fases de RLHF o DPO, ya que el autor no documenta entrenamiento alguno: el proceso es exclusivamente de compresión. La innovación técnica destacable es doble: la selección de expertos orientada a código y el formato de pesos trellis no estándar, que obliga a usar una compilación específica de llama.cpp (repositorio GitLab de agentionai, backend Vulkan en Docker) o la rama Strata del mismo autor. La model card advierte explícitamente de que llama.cpp estándar no puede cargar estos ficheros.

## Capacidades

- Generación de código en lenguajes como C++ y Python, con una tasa de coincidencia top-1 del 94,5 % en C++ y del 93,1 % en Python respecto al modelo completo, según las métricas del autor.
- Ejecución de instrucciones de programación bien delimitadas: implementar, corregir, refactorizar y explicar código.
- Tool calling y function calling: la model card reporta 0 etiquetas de tool-call rotas en 100 sitios muestreados y 292 llamadas a herramientas con 0 errores de formato en la versión Gyro-Coder-L v1.2.
- Integración con agentes de programación: el autor documenta su uso con Marshall, un agente open source con planificador, programador y revisor.
- Servidor compatible con la API de OpenAI en `http://127.0.0.1:8080/v1`, lo que permite conectar plugins de editor y agentes existentes.
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito (thinking), visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Autocompletado y generación de código en el editor: el modelo se expone como endpoint compatible con OpenAI y puede conectarse a plugins de IDE; su ventana de 65.536 tokens permite incluir varios ficheros de contexto en la petición.
- Refactorización asistida de bases de código: con instrucciones claras del tipo «refactoriza esta función» o «extrae esta lógica», el modelo mantiene una alta coincidencia con el modelo completo en C++ y Python, lo que lo hace adecuado para tareas acotadas y verificables.
- Corrección de errores en pipelines de CI: el soporte de tool calling con formato estable permite que un agente lea el log de fallo, proponga un parche y lo valide contra el repositorio.
- Agentes de programación locales con aprobación humana: combinado con Marshall, el modelo puede operar como planificador o programador en un flujo con múltiples pasos y con cada acción sujeta a aprobación, sin enviar código a la nube.
- Asistencia a desarrolladores con hardware de consumo: al ocupar 19,92 GiB de pesos en una RTX 3090, RTX 4090 o RX 7900 XTX, permite trabajar con un modelo de escala 126B en estaciones de trabajo individuales.
- Generación de pruebas unitarias y explicaciones de código: para instrucciones del tipo «explica este fragmento» o «genera tests para esta clase», el modelo ofrece respuestas útiles dentro de su ámbito de especialización en código.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local mediante Docker y Vulkan, el código fuente no sale de la máquina, lo que encaja en equipos con restricciones de confidencialidad.

## Benchmarks y rendimiento

| Metrica | Gyro-Coder (TQ2_0) | Gyro-Coder-L (TQ3_0) | Referencia |
|---|---|---|---|
| Coincidencia top-1 con el modelo completo en C++ | 94,5 % | no disponible | Modelo completo Qwen3.8-Flash-Next |
| Coincidencia top-1 con el modelo completo en Python | 93,1 % | no disponible | Modelo completo Qwen3.8-Flash-Next |
| Divergencia KL en C++ | no disponible | 0,077 (27,54 GiB) | Gyro-M: 0,082 (34,98 GiB) |
| Etiquetas de tool-call rotas (100 sitios muestreados) | no disponible | 0 | — |
| Llamadas a herramientas con error de formato | no disponible | 0 de 292 | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: 19,92 GiB de pesos con TQ2_0 (Gyro-Coder) y 27,54 GiB con TQ3_0 (Gyro-Coder-L); hay que añadir la memoria de la caché KV, configurada en el ejemplo con cuantización q8_0 para claves y valores.
- GPU recomendadas: RTX 3090, RTX 4090 o RX 7900 XTX para la variante de 24 GB; RTX 5090 o R9700 para la de 32 GB.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB y 32 GB, siempre que se use la compilación propia de llama.cpp del autor.
- Despliegue: compilación de llama.cpp de agentionai (Docker, backend Vulkan; en NVIDIA se sustituye el dispositivo por `--gpus all`), o la rama Strata del mismo autor para Gyro-Coder-L. No funciona con llama.cpp estándar, Ollama, vLLM ni TGI según la información disponible.
- Almacenamiento: 70,6 GiB en disco para Gyro-Coder y 78,2 GiB para Gyro-Coder-L; el autor recomienda NVMe rápido.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gyro-Coder (TQ2_0) | 65B retenidos de 126B | 65.536 tokens | 19,92 GiB | qwen-community-1.0 | GGUF con llama.cpp propio |
| Gyro-Coder-L (TQ3_0) | 65B retenidos de 126B | 65.536 tokens | 27,54 GiB | qwen-community-1.0 | GGUF con llama.cpp propio o Strata |
| Gyro-S | no disponible | no disponible | 27,64 GiB | qwen-community-1.0 | GGUF con llama.cpp propio |
| Gyro-M | 512 expertos completos | no disponible | 34,98 GiB | qwen-community-1.0 | GGUF con llama.cpp propio |

Las cuatro variantes pertenecen al mismo autor y al mismo modelo base, por lo que la comparación real es interna: Gyro-Coder prioriza caber en 24 GB, Gyro-S y Gyro-M sacrifican memoria a cambio de mejor comportamiento en uso general y conocimiento abierto. No se dispone de datos para comparar con cuantizaciones estándar de Qwen3.8-Flash-Next más allá de la afirmación del autor de que su codificador trellis supera a IQ3_XXS y UD-Q2_K_XL con un 20-25 % menos de memoria.

## Limitaciones y advertencias

- Requiere una compilación no estándar de llama.cpp; llama.cpp estándar no puede cargar los ficheros TQ2_0 y TQ3_0, lo que bloquea su uso con Ollama, vLLM, TGI y la mayoría de herramientas del ecosistema.
- La poda de expertos está orientada a código: el propio autor recomienda Gyro-S o Gyro-M para trabajo abierto y conocimiento general, lo que implica un deterioro esperado fuera del dominio de programación.
- Modelo marcado como experimental; no hay garantías de estabilidad ni de soporte a largo plazo.
- Licencia qwen-community-1.0: es necesario revisar sus términos antes de cualquier uso comercial, ya que el Hub la etiqueta como `license: other`.
- Riesgo de alucinación y sesgos: no documentados por el autor; no hay información sobre evaluación de sesgos ni sobre tasas de alucinación.
- Idiomas soportados: no disponibles, lo que impide garantizar un comportamiento multilingüe fiable.
- La variante Gyro-Coder (24 GB) no ha sido probada en Strata según la model card; solo Gyro-Coder-L está validada en esa rama.
- Los datos de calidad provienen del propio autor y se basan en coincidencia con el modelo completo, no en evaluaciones independientes de capacidad absoluta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agentionai/Qwen3.8-Flash-Next-Gyro-Coder-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante general Gyro: https://huggingface.co/agentionai/Qwen3.8-Flash-Next-Gyro-GGUF
- Variante de programación agéntica Signal 2: https://huggingface.co/agentionai/Signal-2-Flash-Next-Gyro-GGUF
- Agente de programación Marshall: https://marshall.agention.ai
- Sitio web de AgentionAI: https://www.agention.ai/
- Compilación de llama.cpp del autor: https://gitlab.com/agentionai-group/llama.cpp
- Rama Strata del autor: https://gitlab.com/agentionai-group/strata/-/tree/main
- Strata upstream: https://github.com/Niko1221/Strata
