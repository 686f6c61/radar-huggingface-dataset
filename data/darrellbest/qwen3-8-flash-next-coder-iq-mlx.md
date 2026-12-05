# darrellbest/Qwen3.8-Flash-Next-Coder-iQ-MLX

## Resumen

Qwen3.8-Flash-Next-Coder-iQ-MLX es una cuantizacion no oficial de tipo Q4-uniform en formato MLX del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario darrellbest bajo el paraguas de la familia "Magma-Coder". El modelo base lo desarrolla Qwen (Alibaba), y esta version concreta es una conversión comunitaria pensada para ejecutarse en Apple Silicon mediante mlx-lm, mlx-serve o el runtime Magma. No se trata de un fine-tune ni de una poda: todos los pesos provienen del modelo original y se conservan los 512 expertos enrutados de las 48 capas, ademas de la cabeza MTP.

La particularidad de esta build es que la calibracion de la cuantizacion a 4 bits de los expertos se ha hecho con una importance matrix (imatrix) recogida sobre texto de programacion, tool-calling, razonamiento y trazas de agentes, en lugar de texto web generico. Con 133.195.562.899 parametros totales y un repositorio de 107,3 GB, esta orientada a cargas de trabajo de codigo y agentes sobre hardware de Apple con gran capacidad de memoria unificada.

El modelo es relevante porque demuestra que es posible mantener calidad cercana al original en un empaquetado de 4 bits para Mac, con metricas de divergencia KL medidas y publicadas, y porque el ecosistema MLX carece todavia de alternativas bien calibradas para modelos MoE de este tamano. Su licencia es la Qwen Community License 1.0, con restricciones especificas para servicios gestionados y asistentes de codigo comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con cabeza MTP y torre de vision (layout `qwen4_exp`); pesos en MLX |
| Parametros totales | 133.195.562.899 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4-uniform (expertos enrutados a 4 bits, affine, grupo 64, busqueda de escala ponderada por imatrix; resto a 8 bits; norms, convs y parametros SSM en bf16) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | safetensors (MLX), mas `ngram_table.bin` y `model-vision.safetensors` en bf16 |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer con mezcla de expertos (MoE) de 48 capas y 512 expertos enrutados por capa, segun los datos de la model card de esta cuantizacion. Incorpora ademas una cabeza MTP (multi-token prediction) y una torre de vision separada, lo que sugiere capacidades multimodales en el modelo original. La model card menciona tambien "parametros SSM" y "convs", lo que apunta a componentes de estado espacial o hibridos dentro de la arquitectura, aunque no se detalla su disposicion exacta ni el numero de parametros activos por token.

Esta build concreta no ha sido reentrenada ni fine-tuneada: es una cuantizacion post-entrenamiento. La calibracion se realizo con un corpus de aproximadamente 1,5 millones de tokens, cada documento renderizado a traves de la plantilla de chat de Qwen3.8 (tool calls en XML, bloques `<tool_response>` y etiquetas think). La composicion del corpus fue: 40% agentes (60% transcripciones privadas de sesiones de agente de codigo del autor, filtradas de secretos y no distribuidas, y 40% trayectorias del benchmark de agentes KannaCode), 25% codigo (issues de SWE-bench Lite con sus parches gold, mas ficheros fuente de Magma y KannaCode), 15% tool calling (hermes-function-calling-v1 de NousResearch), 15% razonamiento (MATH-500 y GSM8K) y 5% general (ultrachat_200k). El texto de calibracion y la imatrix no se distribuyen; se reservo un 10% por categoria como conjunto de evaluacion.

La innovacion tecnica principal es el uso de la imatrix para decidir que pesos conservan mas precision al bajar los expertos a 4 bits, junto con una busqueda de escalas ponderada. La model card reporta que la tabla n-gram (PLE) sola, cuantizada a 4 bits grupo 32, cuesta KLD 0,171 y 13 puntos de top-1 frente a la tabla BF16 sin perdidas, un efecto mayor que cualquier cuantizacion de expertos probada.

## Capacidades

- Generacion de texto y conversacion multi-turno, con plantilla de chat propia (`chat_template.jinja`).
- Generacion y edicion de codigo, incluyendo resolucion de issues estilo SWE-bench y escritura de tests.
- Tool calling y function calling con formato XML estructurado; la model card muestra un smoke test correcto de `get_weather`.
- Razonamiento multi-paso y uso como agente, calibrado explicitamente sobre trayectorias de agentes de codigo.
- Razonamiento matematico basico e intermedio (calibrado con MATH-500 y GSM8K).
- Capacidades de vision a traves de la torre de vision incluida en `model-vision.safetensors` (bf16); el alcance funcional concreto no se detalla en la informacion disponible.
- Modo de razonamiento con etiquetas think, segun la plantilla de chat empleada en la calibracion.
- Prediccion multi-token mediante la cabeza MTP conservada en la cuantizacion.
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local sobre Mac: con prefill de unos 1.300 tok/s y decodificacion de 37-57 tok/s en magma-mlx, es viable para autocompletado, refactorizacion y explicacion de codigo en un flujo de trabajo interactivo sobre Apple Silicon de gama alta.
- Agente de resolucion de issues: el modelo esta calibrado sobre SWE-bench Lite y trayectorias de agentes, por lo que encaja en pipelines que reciben un issue, exploran el repositorio, aplican un parche y ejecutan tests, con tool calling estructurado.
- Integracion en editores y CLI de desarrollo: al ejecutarse en mlx-lm o mlx-serve, puede exponerse como endpoint local compatible con herramientas que consumen una API de chat, sin enviar codigo a la nube.
- Generacion de tests unitarios: los smoke tests de la model card muestran la generacion de una funcion `merge_intervals` con asserts de test correctos, lo que respalda su uso para crear suites de prueba a partir de implementaciones existentes.
- Automatizacion de tool calling en flujos internos: la calibracion con hermes-function-calling-v1 y el formato XML de Qwen permiten construir asistentes que invocan APIs internas (consultas a bases de datos, ticketing, despliegues) de forma estructurada.
- Prototipado de agentes de investigacion o analisis: la combinacion de razonamiento, contexto conversacional y tool calling permite construir agentes que consultan fuentes, sintetizan y reportan, aunque el contexto maximo no esta documentado.
- Evaluacion y experimentacion con cuantizacion: investigadores pueden reproducir las metricas de KLD y top-1 publicadas para estudiar el impacto de la cuantizacion de expertos MoE en MLX.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks academicos estandar (MMLU, HumanEval, GSM8K) para esta cuantizacion. Si publica metricas de fidelidad de la cuantizacion frente a una referencia Q8_0 con su propia tabla n-gram Q8_0, sobre texto mixto held-out de codigo, tool-call, razonamiento, agente y chat (2 fragmentos de 4.096 tokens, unas 4.000 posiciones puntuadas):

| Build | KLD media | KLD mediana | KLD p99 | Top-1 igual | RMS Δp | Ratio PPL |
|---|---|---|---|---|---|---|
| Q4-uniform (esta build) | 0,207 ± 0,011 | 0,0085 | 3,24 | 86,83 ± 0,53% | 12,23% | 0,965 |
| PerExpert (experimental) | 0,221 ± 0,012 | 0,0089 | 3,49 | 86,37 ± 0,54% | 12,72% | 1,112 |
| Per-layer mix (no publicada) | 0,262 ± 0,012 | 0,0108 | 3,82 | 85,83 ± 0,55% | 14,37% | 1,082 |

La muestra es de dos fragmentos, por lo que diferencias de aproximadamente una sigma son ruido. La ruta de referencia es determinista: el Q8_0 puntuado contra si mismo da KLD 0,000000 y 100% de top-1.

Rendimiento medido:

| Entorno | Prefill | Decodificacion | Memoria |
|---|---|---|---|
| Mac con magma-mlx (MLX Q4-uniform) | ~1.300 tok/s | 37-57 tok/s | ~109 GB wired (cabe en limite Metal de 115 GB) |
| Mac con llama.cpp Metal sobre el GGUF equivalente | 140 tok/s | 11,4 tok/s | no disponible |
| RTX PRO 6000 con llama-server `--jinja` (Q4-uniform) | no disponible | 57 tok/s (merge_intervals), 55 tok/s (get_weather) | no disponible |

## Requisitos de hardware

- VRAM/memoria: en Mac se requieren aproximadamente 109 GB de memoria unificada "wired", ajustandose al limite de working set de Metal de 115 GB. El repositorio ocupa 107,3 GB, de los cuales 70,1 GiB son pesos safetensors y 29,8 GiB la tabla n-gram (mapeada en memoria y fuera del conjunto residente).
- GPU recomendadas: Apple Silicon de gama alta con 128 GB o mas de memoria unificada (por ejemplo, M3/M4 Max o Ultra configurados al maximo). En el lado NVIDIA, la model card menciona una RTX PRO 6000 para los smoke tests con llama-server.
- GPU de consumo: no cabe en tarjetas consumer convencionales de 24 GB (RTX 4090) ni en configuraciones de 48 GB; el tamano del modelo lo impide.
- Opciones de despliegue: mlx-lm y mlx-serve en modo estandar, el runtime Magma (magma-mlx) para el que esta optimizado, y llama.cpp/LM Studio/Ollama mediante la build GGUF equivalente de la misma familia. Para vLLM existe una build W4A16 separada en compressed-tensors.
- Latencia y throughput: prefill de aproximadamente 1.300 tok/s y decodificacion de 37-57 tok/s en Mac con magma-mlx; 57 tok/s de decodificacion en una RTX PRO 6000 con llama-server. La variante PerExpert cae a 6-9 tok/s con expertos parcialmente en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Coder-iQ-MLX (esta build) | 133,2 B | no disponible | MLX safetensors Q4-uniform | qwen-community-1.0 | Hugging Face, 238 descargas |
| Qwen3.8-Flash-Next-Magma-Coder-GGUF (misma familia) | 133,2 B (base) | no disponible | GGUF Q4-uniform | qwen-community-1.0 | Hugging Face; corre en llama.cpp, LM Studio y Ollama |
| Qwen3.8-Flash-Next-Magma-Coder-W4A16 (misma familia) | 133,2 B (base) | no disponible | compressed-tensors W4A16 | qwen-community-1.0 | Hugging Face; corre en vLLM |
| Qwen/Qwen3.8-Flash-Next (modelo base) | 133,2 B | no disponible | safetensors bf16 | qwen-community-1.0 | Hugging Face (oficial) |

No se dispone de datos de benchmarks comparativos frente a modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion no oficial: el autor declara explicitamente que no esta afiliado ni respaldado por Qwen o Alibaba; no debe tratarse como una distribucion oficial.
- Perdida de fidelidad medible: KLD media de 0,207 y solo 86,83% de coincidencia en top-1 frente a la referencia Q8_0; el p99 de KLD llega a 3,24, lo que indica colas de error apreciables en algunas posiciones.
- La tabla n-gram cuantizada introduce por si sola un coste de KLD 0,171 y 13 puntos de top-1, superior al de la cuantizacion de expertos; es el principal foco de degradacion segun el autor.
- Muestra de evaluacion pequena (dos fragmentos de 4.096 tokens), por lo que las diferencias entre variantes son en gran parte ruido.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de tasas de alucinacion para esta build.
- Sesgos: no se documenta ninguna evaluacion de sesgos; la calibracion esta fuertemente sesgada hacia codigo, agentes y tool calling, lo que puede degradar el rendimiento en texto general.
- Idiomas: no se especifica la cobertura linguistica; la calibracion se realizo integramente en el formato de chat de Qwen sin detallar composicion por idioma.
- Contexto maximo no documentado: no se puede garantizar el comportamiento en ventanas largas sin conocer la longitud de contexto soportada por el modelo base.
- Licencia Qwen Community License 1.0: exige mantener avisos de copyright; los productos o servicios con mas de 100 millones de usuarios activos mensuales o 20 millones de dolares de ingresos mensuales deben mostrar de forma prominente el nombre del modelo; y un licenciatario que opere un servicio Model-as-a-Service o un AI Work Assistant (asistente de codigo o productividad de oficina) necesita una licencia separada de Qwen antes de cualquier uso comercial. El uso puramente interno sin exposicion a terceros esta exento.
- Sin garantia: el software y sus salidas se proporcionan "as is".
- El texto de calibracion y la imatrix no se distribuyen, lo que limita la reproducibilidad exacta de la cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-Coder-iQ-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Build GGUF Q4-uniform: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-Magma-Coder-GGUF
- Build W4A16 para vLLM: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-Magma-Coder-W4A16
- Build GGUF PerExpert: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-Magma-Coder-GGUF-PerExpert
- Build MLX PerExpert: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-Magma-Coder-MLX-PerExpert
- Original 8-bit (Q8_0 de Unsloth): https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-Base-GGUF
