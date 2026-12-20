# modrun/river

## Resumen

river es un motor de inferencia para Apple Silicon escrito en Swift 6 y Metal 4, desarrollado por modrun (TweakLabs). No es un modelo de lenguaje en si mismo, sino un runtime de inferencia sin dependencias externas que ejecuta checkpoints en formato MLX sobre GPUs Apple mediante Metal. Su repositorio en Hugging Face aloja el binario precompilado para macOS arm64 de la version v0.1.0.

El proyecto resuelve un problema concreto: ofrecer una alternativa ligera y nativa a los runtimes de inferencia existentes (llama.cpp, MLX propio, Ollama) en el ecosistema Apple Silicon, con soporte para servidor compatible con la API de OpenAI, streaming, razonamiento y tool calling. Los pesos no se incluyen en el repositorio; el usuario debe descargar un checkpoint MLX compatible, como Swift-Qwen4-35B-A3B-MLX-8bit.

Es relevante porque propone un binario unico sin dependencias, con licencia MIT, que expone una API compatible con OpenAI y soporta modelos MoE de gran tamano (35B con 3B activos) en memoria unificada de Macs Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia (runtime) para modelos transformer/MoE en formato MLX; no es un modelo |
| Parametros totales | No disponible (depende del checkpoint cargado; ejemplo: 35B en Swift-Qwen4-35B-A3B) |
| Parametros activos | No disponible (ejemplo: 3B activos en Swift-Qwen4-35B-A3B) |
| Longitud de contexto | No disponible en el runtime; el ejemplo soporta 256K con el checkpoint indicado |
| Tipos de cuantizacion | No disponible (el ejemplo usa 8-bit MLX) |
| Idiomas soportados | No disponible |
| Licencia | MIT (el runtime); los pesos del ejemplo son Apache 2.0 |
| Formato de pesos | MLX (checkpoints compatibles con MLX) |

## Arquitectura y entrenamiento

river es un motor de inferencia, no un modelo entrenado. Esta implementado en Swift 6 y utiliza Metal 4 para ejecutar operaciones sobre la GPU integrada de Apple Silicon. El binario es autocontenido (zero-dependency) y se distribuye como tarball para macOS arm64.

El runtime carga checkpoints en formato MLX y expone tres modos de uso: `river test` para validacion, `river run` para ejecucion interactiva y `river serve` para levantar un servidor HTTP compatible con la API de OpenAI. Este ultimo soporta streaming, razonamiento y tool calling. No se dispone de informacion sobre tecnicas de optimizacion internas (decodificacion especulativa, cuantizacion dinamica, kernels especificos) mas alla de la mencion a Metal 4.

## Capacidades

- Inferencia de modelos de lenguaje en formato MLX sobre Apple Silicon.
- Servidor HTTP compatible con la API de OpenAI (`river serve`).
- Soporte de streaming de tokens.
- Soporte de razonamiento (etiquetas think) segun la model card.
- Soporte de tool calling / function calling.
- Ejecucion de checkpoints MoE de gran tamano (ejemplo: 35B totales, 3B activos).
- Contexto largo segun el checkpoint (ejemplo: 256K con Swift-Qwen4-35B-A3B).
- Sin dependencias externas: binario unico en Swift 6 + Metal 4.
- No se documentan capacidades de vision, audio ni multilingues propias del runtime.

## Casos de uso

- Servidor local compatible con OpenAI en Mac: `river serve` expone un endpoint con la misma interfaz que OpenAI, permitiendo conectar clientes, SDKs y frameworks existentes sin cambios de codigo, lo que facilita prototipado y desarrollo en local.
- Ejecucion de modelos MoE grandes en memoria unificada: con 96-128 GB de memoria unificada se puede ejecutar un checkpoint de 35B con 3B activos a 8 bits y 256K de contexto, algo inviable en GPUs de consumo convencionales.
- Agentes y tool calling en local: el soporte de tool calling y razonamiento permite construir agentes multi-paso que llaman a funciones locales o remotas sin depender de APIs en la nube.
- Desarrollo de aplicaciones macOS nativas con IA: al ser un binario Swift sin dependencias, se puede integrar en apps macOS arm64 que necesiten inferencia local con baja friccion de despliegue.
- Pipelines de generacion de codigo en local: el soporte de razonamiento y tool calling hace viable usar el modelo como asistente de codigo en entornos sin conexion o con requisitos de privacidad.
- Evaluacion y benchmarking de checkpoints MLX: `river test` permite validar rapidamente que un checkpoint MLX carga y genera correctamente antes de integrarlo en produccion.
- Sustitucion de llama.cpp/Ollama en flujos Apple: para equipos que ya usan checkpoints MLX, river ofrece una alternativa con API compatible OpenAI y binario unico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Apple Silicon Mac (imprescindible; no hay soporte para x86 ni otras plataformas).
- macOS 15 o superior.
- Memoria unificada suficiente para el checkpoint: el ejemplo de Swift-Qwen4-35B-A3B a 8 bits con 256K de contexto requiere 96-128 GB.
- GPU: no aplica GPU dedicada; utiliza la GPU integrada de Apple Silicon via Metal 4.
- No cabe en GPUs de consumo x86 (NVIDIA/AMD) porque el runtime es exclusivo de macOS arm64.
- Despliegue: binario precompilado (`river`), con modos `test`, `run` y `serve` (API compatible OpenAI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Runtime | Plataforma | Licencia | API OpenAI | Formatos | Dependencias |
|---|---|---|---|---|---|
| river v0.1.0 | Apple Silicon (macOS 15+) | MIT | Si (`river serve`) | MLX | Ninguna (binario Swift + Metal) |
| llama.cpp | Multiplataforma | MIT | Si (llama-server) | GGUF | Compilacion C/C++ |
| Ollama | Multiplataforma | MIT | Si | GGUF | Runtime propio |
| MLX (Apple) | Apple Silicon | MIT | No nativa | MLX | Python |

## Limitaciones y advertencias

- Es un runtime, no un modelo: no tiene capacidades propias de lenguaje, vision ni idiomas; todo depende del checkpoint cargado.
- Exclusivo de Apple Silicon y macOS 15+; no funciona en Linux, Windows ni GPUs x86.
- El binario no esta firmado: Gatekeeper lo bloquea si se descarga desde el navegador hasta ejecutar `xattr -d com.apple.quarantine river`.
- Requiere memoria unificada muy alta para los checkpoints de ejemplo (96-128 GB para 35B a 8 bits con 256K de contexto).
- Proyecto en version v0.1.0, con 8 descargas y 0 likes en Hugging Face; madurez y soporte comunitario limitados.
- No se documentan benchmarks de rendimiento ni comparativas de latencia.
- La licencia MIT aplica al runtime; los pesos tienen su propia licencia (el ejemplo Swift/Qwen es Apache 2.0) y deben verificarse por separado.
- No se especifican sesgos, riesgos de alucinacion ni limitaciones de idioma porque dependen del modelo cargado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/modrun/river
- Codigo fuente y releases: https://github.com/tweak-labs/river
- Pagina del proyecto: https://tweaklabs.org/river/
- Perfil del autor: https://huggingface.co/modrun
- TweakLabs: https://tweaklabs.org
- Checkpoint de ejemplo: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-MLX-8bit
