# LaertesAI/Nostos-0.6B

## Resumen

Nostos-0.6B es un modelo especializado de 0,6B parámetros (596.049.920 pesos según los metadatos del Hub) desarrollado por LaertesAI mediante fine-tuning de Qwen/Qwen3-0.6B. Su propósito único es el enrutamiento determinista de llamadas a herramientas en formato JSON estricto, junto con la capacidad de abstenerse cuando ninguna herramienta proporcionada coincide con la petición del usuario. Está diseñado como componente del arnés de agentes Penelope, escrito en Rust.

El modelo resuelve un problema concreto de coste y latencia en agentes de código: en lugar de invocar un modelo frontera para cada lectura de fichero, búsqueda grep o ejecución de tests, Nostos realiza ese enrutamiento localmente en CPU o en cualquier GPU, con una huella de aproximadamente 640 MB en cuantización Q8_0 GGUF y menos de 2 GB de VRAM en BF16. Su relevancia actual radica en que permite desplegar agentes de código (Cline, Continue.dev, Roo Code, opencode) con enrutamiento de herramientas fiable en hardware modesto o en el borde.

Los datos publicados por el autor indican un 91,8 % de precisión en llamadas JSON estrictas sobre esquemas de herramientas no vistos en el conjunto `fresh_penelope5`, frente al 35,4 % del Qwen3-0.6B sin entrenar. El modelo está publicado bajo licencia Apache 2.0 y solo declara soporte para inglés y alemán.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning de Qwen/Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q8_0 (~640 MB) y Q4_K_M (~400 MB); BF16 en transformers (< 2 GB VRAM) |
| Idiomas soportados | Inglés (en), alemán (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo LaertesAI/Nostos-0.6B-GGUF) |

## Arquitectura y entrenamiento

Nostos-0.6B es un fine-tuning del modelo Qwen/Qwen3-0.6B, cuya arquitectura es un transformer denso de 0,6B parámetros. No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; la información disponible solo indica que el ajuste se orientó a la emisión de llamadas a herramientas en JSON estricto y a la abstención ante peticiones fuera del ámbito de las herramientas suministradas.

El autor declara que el modelo está entrenado para una única tarea: leer una petición junto con esquemas JSON de herramientas y emitir una etiqueta de llamada a herramienta válida y tipada, o abstenerse. Los resultados internos reportados muestran una mejora de entre 57 y 59 puntos porcentuales en suites congeladas de llamadas a herramientas respecto al modelo base, y de 56,4 puntos en esquemas no vistos del conjunto `fresh_penelope5`. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Enrutamiento de llamadas a herramientas en JSON estricto a partir de esquemas de funciones proporcionados.
- Abstención explícita cuando ninguna herramienta disponible coincide con la petición (comportamiento de "out-of-scope abstention").
- Soporte de tool calling y function calling con salida tipada.
- Integración con protocolos de agentes, incluido MCP, y con arneses de código como Cline, Continue.dev, Roo Code y opencode.
- Capacidad multilingüe limitada a inglés y alemán.
- No está diseñado como modelo de chat general, generación de código ni razonamiento abierto; el autor lo describe explícitamente como un enrutador dedicado.

## Casos de uso

- Enrutamiento local de herramientas en agentes de código: el modelo decide qué herramienta (búsqueda grep, lectura de fichero, ejecución de tests) invocar a partir de la petición del usuario, con una huella de ~640 MB en Q8_0, lo que permite ejecutarlo en la misma máquina del desarrollador sin coste de API.
- Servidor compatible con OpenAI para agentes de IDE: desplegado con `vllm serve LaertesAI/Nostos-0.6B --enable-auto-tool-choice --tool-call-parser hermes`, expone una API de tool calling que Cline, Continue.dev o Roo Code pueden consumir en `localhost`.
- Reducción de costes en pipelines de CI/CD: el modelo gestiona llamadas deterministas a herramientas de bajo nivel (linter, tests, búsqueda en el repositorio) sin recurrir a un modelo frontera, reservando este último para las tareas de razonamiento complejo.
- Filtrado de peticiones fuera de ámbito: la capacidad de abstención permite descartar peticiones que no corresponden a ninguna herramienta antes de escalarlas a un modelo mayor, evitando llamadas innecesarias.
- Despliegue en el borde (edge AI): con ~400 MB en Q4_K_M y ejecución en CPU, el modelo cabe en dispositivos con recursos limitados y permite agentes locales sin conexión a la nube.
- Demostración interactiva en navegador: los pesos Q4_K_M pueden ejecutarse vía WebAssembly dentro del navegador, lo que permite probar el enrutamiento de herramientas sin instalación.
- Orquestación de herramientas en entornos MCP: sirve como capa de decisión que selecciona qué herramienta expuesta por un servidor MCP debe invocarse ante una petición dada.

## Benchmarks y rendimiento

Los siguientes resultados proceden del `model-index` y de la model card del autor (datos declarados, no verificados de forma independiente):

| Suite | Metrica | Qwen3-0.6B sin entrenar | Nostos 0.6B | Delta |
|---|---|---:|---:|---:|
| Suites internas congeladas de tool calling | Strict JSON `call_ok` | ~35–38 % | 94,2 – 96,5 % | +57–59 pts |
| `fresh_penelope5` (esquemas de herramientas no vistos) | Strict JSON `call_ok` | 35,4 % | 91,8 % | +56,4 pts |
| Huella de memoria | RAM / VRAM pico | < 2 GB (BF16) | ~640 MB (Q8_0) | CPU y edge |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K u otras métricas estándar. El autor señala además un comportamiento de sobre-abstención conservadora en puntos de control tempranos sobre BFCL v4 en modo de un solo turno.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 2 GB en BF16; aproximadamente 640 MB en Q8_0 GGUF y unos 400 MB en Q4_K_M.
- GPU recomendadas: cualquier GPU con capacidad para 0,6B parámetros; el autor destaca la viabilidad en CPU, por lo que GPU dedicada no es requisito.
- Cabe en GPU de consumo: sí, en cualquier RTX o equivalente con más de ~1 GB de VRAM libre en cuantización Q8_0; también en CPU.
- Opciones de despliegue: Ollama (`ollama run hf.co/LaertesAI/Nostos-0.6B-GGUF:Q8_0`), llama.cpp (`llama-cli -hf LaertesAI/Nostos-0.6B-GGUF:Q8_0`), LM Studio, vLLM (`vllm serve` con `--enable-auto-tool-choice --tool-call-parser hermes`), llama-server con `--jinja`, y transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Comentario |
|---|---|---|---|---|---|
| Nostos-0.6B | 596 M | No disponible | Especializado en JSON estricto y abstención | Apache 2.0 | Fine-tuning de Qwen3-0.6B para enrutamiento de herramientas |
| Qwen/Qwen3-0.6B | 0,6B | No disponible | Generalista, ~35,4 % en `fresh_penelope5` | Apache 2.0 | Modelo base sin ajuste específico para tool calling |
| Otros enrutadores ligeros | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos adicionales en la información proporcionada |

## Limitaciones y advertencias

- Modelo dedicado: entrenado únicamente para lectura de peticiones y esquemas JSON y emisión de llamadas a herramientas o abstención; no es un modelo de chat general ni de generación de código.
- Sobre-abstención observada: los puntos de control tempranos muestran una abstención excesivamente conservadora en BFCL v4 de un solo turno.
- Riesgo de alucinación en llamadas a herramientas: aunque la métrica reportada es de JSON estricto, los resultados son declarados por el autor y no verificados de forma independiente.
- Cobertura idiomática limitada a inglés y alemán; no se declara soporte de castellano.
- La longitud de contexto no está documentada, por lo que no se puede garantizar el comportamiento con ventanas largas o esquemas de herramientas extensos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo base Qwen3-0.6B y de las dependencias (vLLM, llama.cpp) antes de producción.
- Este fichero se basa en una model card parcialmente truncada; algunos parámetros de entrenamiento y evaluación no están disponibles.

## Enlaces

- Hugging Face (repositorio principal): https://huggingface.co/LaertesAI/Nostos-0.6B
- Cuantizaciones GGUF: https://huggingface.co/LaertesAI/Nostos-0.6B-GGUF
- Demo en navegador (WASM): https://huggingface.co/spaces/LaertesAI/Nostos-0.6B-Tool-Calling-Demo
- Arnés Penelope (Rust): https://github.com/LaertesAI/Penelope
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
