# infosave/BotPsy-0.8B-cmf

## Resumen

BotPsy-0.8B-cmf es un paquete cuantizado en formato CMF del modelo base qvac/BotPsy-0.8B, desarrollado por Tether AI Research (QVAC) y empaquetado por el usuario infosave para el motor de inferencia cortiq, escrito en Rust sin dependencias de Python ni de frameworks de machine learning. El modelo base es un transformer de 0,8 mil millones de parametros construido sobre Qwen3.5-0.8B, con una arquitectura hibrida de Gated DeltaNet y atencion con gating de 24 capas, orientado especificamente a tool calling y flujos de agentes.

La relevancia de este repositorio radica en su enfoque de despliegue en dispositivo (on-device): ofrece dos unicos ficheros CMF autocontenidos (8 bits y 4 bits) que se ejecutan en GPU NVIDIA via CUDA o Vulkan, GPU AMD e Intel via Vulkan, Apple Silicon via Metal y CPU, con un servidor compatible con la API de OpenAI para function calling. El modelo esta bajo licencia Apache-2.0 y soporta ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Gated DeltaNet + atencion con gating, 24 capas |
| Parametros totales | 0,8B (aproximadamente 800 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (se menciona un prompt de 4096 tokens en las pruebas de rendimiento) |
| Tipos de cuantizacion | 8 bits (q8_2f) y 4 bits (q4tp), cuantizados desde BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | CMF (ficheros unicos para cortiq) |

## Arquitectura y entrenamiento

El modelo base BotPsy-0.8B emplea una arquitectura hibrida que combina Gated DeltaNet con atencion con gating a lo largo de 24 capas, una variante de Qwen3.5-0.8B. Esta combinacion busca equilibrar eficiencia computacional y capacidad de modelado de secuencias largas. El repositorio distribuido por infosave contiene unicamente los pesos cuantizados en formato CMF, derivados del checkpoint BF16 original mediante dos esquemas: q8_2f (8 bits, 783 MB) y q4tp (4 bits, 422 MB).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la model card proporcionada. La evaluacion de calidad reportada se limita a la perplejidad medida sobre 450 tokens del fichero docs/ppl_nat.txt del repositorio cortiq: 12,10 para BF16, 12,20 para q8_2f y 13,88 para q4tp, lo que indica que la cuantizacion de 8 bits es practicamente sin perdidas.

## Capacidades

- Generacion de texto en ingles y chino.
- Tool calling y function calling con salida estructurada en formato `message.tool_calls` y `finish_reason: "tool_calls"`.
- Soporte de agentes y razonamiento multi-paso mediante el servidor compatible con OpenAI de cortiq.
- Ejecucion on-device en GPU NVIDIA (CUDA/Vulkan), AMD e Intel (Vulkan), Apple Silicon (Metal) y CPU.
- Servidor HTTP con endpoints `/v1/chat/completions`, `/v1/completions` y `/v1/models`.
- Control de muestreo configurable (temperature, top-k, top-p, max-tokens) y modo greedy determinista.
- Capacidad aritmetica basica y respuesta a preguntas (se muestra un ejemplo de calculo de minutos en 3,5 horas).

## Casos de uso

- Agentes locales de automatizacion personal: el modelo puede ejecutarse en un portatil con Apple Silicon (80-132 tok/s en Metal) o en una GPU de consumo, gestionando llamadas a funciones como consultas meteorologicas, calendario o control de dispositivos sin enviar datos a la nube.
- Asistentes de escritorio con function calling: mediante `cortiq serve` y la API compatible con OpenAI, se integra en aplicaciones de escritorio que necesitan invocar herramientas locales (sistema de ficheros, APIs internas) manteniendo la privacidad.
- Pipelines de agentes en entornos con recursos limitados: con solo 422 MB en q4tp, cabe en GPUs de gama media y permite desplegar agentes multi-paso en contenedores o dispositivos edge.
- Prototipado rapido de herramientas de IA sin Python: al ejecutarse con un binario Rust (`cortiq-cli`), es adecuado para equipos que quieren evitar dependencias de Python y frameworks ML en produccion.
- Chat interactivo en terminal: el modo `cortiq run` ofrece una interfaz de chat local para consultas generales y razonamiento basico en ingles o chino.
- Servicio de inferencia local con latencia baja: en RTX A5000 con CUDA alcanza 296-369 tok/s en decodificacion y 20 200 tok/s de prefill para prompts de 4096 tokens, adecuado para aplicaciones interactivas con requisitos de respuesta inferior a un segundo.
- Evaluacion de cuantizacion en produccion: los dos ficheros con perplejidades conocidas permiten comparar el impacto de 8 bits frente a 4 bits en tareas reales de tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento proporcionados son de velocidad de inferencia y perplejidad:

| Metrica | q8_2f | q4tp | BF16 (referencia) |
|---|---:|---:|---:|
| Tamano | 783 MB | 422 MB | no disponible |
| Perplejidad (450 tokens) | 12,20 | 13,88 | 12,10 |
| Decode RTX A5000 CUDA (tok/s) | 296-307 | 354-369 | no disponible |
| Decode RTX A5000 Vulkan (tok/s) | 212 | 222 | no disponible |
| Decode Apple M4 Metal (tok/s) | 80 | 132 | no disponible |
| Decode Apple M4 CPU (tok/s) | 78 | 88 | no disponible |
| Prefill 4096 tokens RTX A5000 CUDA (tok/s) | 20 200 | 20 200 | no disponible |
| Prefill 4096 tokens RTX A5000 Vulkan (tok/s) | 1 970 | 16 800 | no disponible |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para q8_2f (783 MB de pesos) e inferior a 0,5 GB para q4tp (422 MB), mas el espacio de estado KV segun contexto.
- GPU recomendadas: RTX A5000 (referencia medida), cualquier GPU NVIDIA con CUDA o Vulkan, GPU AMD e Intel con Vulkan, Apple Silicon con Metal.
- Cabe en GPU de consumo: si, cualquier GPU con al menos 1-2 GB de VRAM disponible; tambien en CPU.
- Opciones de despliegue: cortiq (CLI `cortiq run` y servidor `cortiq serve`), instalable via `cargo install cortiq-cli`; binarios precompilados para Linux, macOS y Windows en la pagina de releases del repositorio cmf. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en RTX A5000 con CUDA, primer token tras 0,20 s para un prompt de 4096 tokens; decodificacion de 296-369 tok/s. En Apple M4 con Metal, 80-132 tok/s. En Vulkan con q8_2f el prefill de 4096 tokens baja a 1 970 tok/s (2,1 s hasta el primer token).
- Requiere cortiq 0.8.96 o superior para el backend CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| BotPsy-0.8B-cmf | 0,8B | no disponible | Apache-2.0 | CMF (cortiq) | Cuantizado 8/4 bits, tool calling, on-device |
| qvac/BotPsy-0.8B | 0,8B | no disponible | Apache-2.0 | BF16 (original) | Modelo base sin cuantizar |
| Qwen3.5-0.8B | 0,8B | no disponible | no disponible | no disponible | Arquitectura base sobre la que se construye BotPsy |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado principalmente en ingles; el autor recomienda usar ingles aunque se declara soporte de chino.
- No se han publicado benchmarks estandar, por lo que el rendimiento en tareas de razonamiento, codigo o matematicas no esta cuantificado.
- Al ser un modelo de 0,8B, la capacidad de razonamiento complejo y el conocimiento factual son limitados en comparacion con modelos de mayor tamano; riesgo de alucinacion en preguntas abiertas.
- La cuantizacion q4tp incrementa la perplejidad de 12,10 a 13,88, lo que puede degradar la precision en tool calling; se recomienda q8_2f para produccion.
- El formato CMF y el motor cortiq son especificos de este ecosistema; no hay soporte documentado para vLLM, llama.cpp u otros runners.
- El backend CUDA requiere cortiq 0.8.96 o superior.
- La licencia Apache-2.0 permite uso comercial, pero se deben conservar los ficheros LICENSE y ATTRIBUTIONS.md del repositorio.
- No se dispone de informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/infosave/BotPsy-0.8B-cmf
- Modelo base: https://huggingface.co/qvac/BotPsy-0.8B
- Repositorio CMF: https://github.com/infosave2007/cmf
- Releases de cortiq/cmf: https://github.com/infosave2007/cmf/releases
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
