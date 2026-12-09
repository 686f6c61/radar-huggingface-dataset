# GreenBitAI/Ternary-Bonsai-2.5-27B-gbx

## Resumen

Ternary Bonsai 2.5 27B es un modelo multimodal (texto e imagen) de 27.359 millones de parámetros desarrollado por Prism ML, distribuido aquí por GreenBitAI en un formato específico para su runtime gbx-lm. Su rasgo definitorio es el uso de pesos ternarios (cuantización de muy baja precisión, aproximadamente 1,6 bits efectivos tras la carga), lo que reduce el modelo a 8,6 GB en disco y unos 10 GB en memoria incluyendo la cabeza de predicción multiactual (draft head). A pesar del tamaño nominal de 27B, el modelo cabe en hardware de consumo y en estaciones compactas como el DGX Spark.

Esta ficha concreta no es el modelo original de Prism ML, sino un reempaquetado para gbx-lm: todo el contenido fuera del directorio `mtp/` es idéntico a `prism-ml/Ternary-Bonsai-2.5-27B-mlx-2bit` (revisión aa432fd0, Apache 2.0), y se añade la cabeza de decodificación especulativa de Prism ML con los tensores renombrados para que gbx-lm pueda usarla directamente. El resultado es que la decodificación especulativa funciona con este único repositorio, tanto en Mac (Apple Silicon) como en NVIDIA DGX Spark.

La relevancia actual reside en la combinación de tres factores: un modelo de 27B con capacidad de visión y razonamiento, una huella de memoria de ~10 GB gracias a los pesos ternarios, y una aceleración por decodificación especulativa que eleva el throughput de forma notable (hasta 86 tokens/s en un M2 Ultra con prompts cortos). Está pensado para despliegue local en estaciones de trabajo, no para servidores de GPU de datacenter.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de visión + LLM), pesos ternarios; familia Qwen3.5 según el tag `prism_hadamard_qwen35` |
| Parametros totales | 27.359.638.768 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (según la configuración de Codex en la model card: `model_context_window = 262144`) |
| Tipos de cuantizacion | Ternaria (aproximadamente 1,6 bits efectivos tras la carga en DGX Spark); repo de 8,9 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `mlx`), más `mtp/mtp.safetensors` para la draft head |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de indicar que Bonsai 2.5 comparte arquitectura con Bonsai 2 (solo cambian los pesos) y que el tag del repositorio apunta a `prism_hadamard_qwen35`, lo que sugiere una base Qwen3.5 con transformada de Hadamard para la cuantización ternaria. El modelo incorpora una torre de visión que permite entrada image-text-to-text. Los pesos son ternarios, lo que explica que 27.359 millones de parámetros ocupen solo 8,6 GB en disco.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica destacable es la decodificación especulativa mediante una cabeza de predicción multiactual (MTP) de Prism ML (v2), incluida en `mtp/`. Cada token propuesto por la cabeza es verificado por el modelo principal, de modo que la salida es la del propio modelo y la cabeza solo ahorra pasadas sobre los pesos. La cabeza se activa con la variable de entorno `GBX_QWEN35_MTP=on`.

## Capacidades

- Generación de texto y razonamiento: el modelo razona antes de responder (la model card recomienda `--max-tokens` generoso porque el razonamiento consume tokens).
- Comprensión de imágenes: entrada image-text-to-text mediante la torre de visión de Prism ML; acepta URLs http(s) o URLs `data:` en base64, y `--images` en la CLI.
- Decodificación especulativa con draft head MTP, con verificación por el modelo principal.
- Servidor compatible con la API de OpenAI en `/v1/chat/completions`.
- Soporte de los protocolos de agentes de programación: `/v1/responses` para Codex y `/v1/messages` para Claude Code, además del endpoint OpenAI.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no se documenta explícitamente en la información disponible.
- Modo thinking: la model card menciona que el modelo razona antes de responder y que las mediciones de velocidad se hicieron con "thinking off", lo que implica un modo de razonamiento configurable.

## Casos de uso

- Agente de programación local con Codex: el servidor expone `/v1/responses` en el puerto 11688 y se configura como proveedor en `~/.codex/config.toml` con ventana de contexto de 262.144 tokens, lo que permite trabajar sobre repositorios grandes sin salir de la máquina.
- Agente de programación con Claude Code: mediante `/v1/messages` y las variables `ANTHROPIC_BASE_URL`, `ANTHROPIC_AUTH_TOKEN` y `ANTHROPIC_MODEL`, se puede apuntar Claude Code a este servidor local para tareas de edición y refactorización de código.
- Asistente sobre documentos largos: con 262.144 tokens de contexto y un rendimiento de 62 tokens/s tras un documento de 16k tokens en un M2 Ultra, es adecuado para resumir, extraer y responder preguntas sobre informes extensos.
- Análisis de imágenes en local: al aceptar entradas `image_url` (URL o base64), sirve para describir capturas, extraer texto de imágenes o responder preguntas sobre diagramas sin enviar datos a la nube.
- Despliegue en estación compacta: en un DGX Spark (GB10) el modelo y la draft head ocupan unos 10 GB, lo que permite tener un asistente multimodal de 27B en un equipo de sobremesa con 62 tokens/s en prompts cortos.
- Prototipado de aplicaciones con API OpenAI: cualquier cliente escrito contra la API de OpenAI funciona contra `http://127.0.0.1:11688/v1/chat/completions`, útil para desarrollar y probar pipelines sin coste de API.
- Generación de respuestas largas: con la draft head activada rinde 84 tokens/s en una respuesta de 2.048 tokens en M2 Ultra (58 en DGX Spark), adecuado para generación de documentación o código extenso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye mediciones de velocidad de decodificación (tokens por segundo, greedy, thinking off, una petición a la vez) frente al repositorio gbx de Bonsai 2 en las mismas máquinas:

| Configuracion | Mac Studio (M2 Ultra) | DGX Spark |
|---|---|---|
| Bonsai 2.5, draft head on | 86 / 62 / 84 | 62 / 37 / 58 |
| Bonsai 2.5, sin draft head | 61 / 52 / 61 | 31 / 26 / 31 |
| Bonsai 2, su draft head on | 84 / 61 / 75 | 61 / 37 / 49 |

Los tres valores corresponden a: prompts cortos / tras un documento de 16k tokens / respuesta de 2.048 tokens. En DGX Spark el modelo se mantiene en forma de 1,6 bits tras la carga.

## Requisitos de hardware

- Memoria: aproximadamente 10 GB para el modelo y la draft head, más la caché de la conversación.
- Mac: macOS 15.0 o superior, chip Apple Silicon (arm64); no hay build para Intel. No requiere Python (el binario incluye lo necesario).
- Linux: solo NVIDIA DGX Spark (GB10), arm64, glibc 2.39 o superior (DGX OS / Ubuntu 24.04), driver NVIDIA con soporte CUDA 13. No requiere toolkit CUDA ni Python. Otras máquinas Linux no están soportadas todavía.
- GPU de consumo: no se documenta soporte para RTX 4090 u otras GPU consumer; el soporte Linux se limita al DGX Spark. En Mac, el modelo cabe en Apple Silicon con suficiente memoria unificada.
- Despliegue: runtime propietario gbx-lm v0.8.10 o superior (binarios `gbx_lm-darwin-arm64.tar.gz` y `gbx_lm-linux-arm64.tar.gz`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 86 tokens/s (M2 Ultra, prompts cortos, draft head on) y 62 tokens/s (DGX Spark, prompts cortos, draft head on); ver tabla de benchmarks para el resto de escenarios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B (este repo) | 27,36B | 262.144 | 86 tok/s en M2 Ultra (draft head on) | Apache 2.0 | gbx-lm en Mac y DGX Spark |
| Bonsai 2 27B (repo gbx de GreenBitAI) | no disponible | no disponible | 84 tok/s en M2 Ultra (draft head on) | no disponible | gbx-lm |
| prism-ml/Ternary-Bonsai-2.5-27B-mlx-2bit | 27,36B | no disponible | no disponible | Apache 2.0 | runtime MLX de Prism ML |

La comparativa se limita a las variantes de la misma familia Bonsai, ya que la información proporcionada no incluye datos de modelos de otros autores. Bonsai 2.5 mejora a Bonsai 2 en velocidad con la draft head activada (86 frente a 84 tok/s en M2 Ultra con prompts cortos; 84 frente a 75 en respuestas de 2.048 tokens).

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan evaluaciones de sesgo.
- Riesgo de alucinación: no se documenta; al ser un modelo que razona antes de responder, el riesgo existe y no hay métricas publicadas.
- Limitaciones de plataforma: solo Mac con Apple Silicon (macOS 15.0+) y NVIDIA DGX Spark (GB10); no hay soporte para otras máquinas Linux ni para GPU consumer tipo RTX 4090.
- Runtime propietario: requiere el binario gbx-lm, no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Idiomas: no se especifican los idiomas soportados.
- Licencia: Apache 2.0, permisiva para uso comercial; el contenido fuera de `mtp/` es copyright de Prism ML y la draft head también es Apache 2.0 (ver `NOTICE.txt`).
- Cuantización ternaria: la precisión de los pesos es muy baja (aproximadamente 1,6 bits efectivos en DGX Spark), lo que puede degradar la calidad frente a versiones en mayor precisión; no hay benchmarks de calidad publicados para cuantificar esta pérdida.
- Actualizaciones: al actualizar gbx-lm hay que borrar el directorio de desempaquetado previo (`rm -rf ~/.libra/cache/onefile/gbx_lm`) o macOS puede fallar con `Killed: 9`.
- Clientes de agentes: Codex y Claude Code piden un modelo pequeño para trabajo en segundo plano, por lo que todos los nombres en la configuración deben corresponder a modelos servidos por este servidor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GreenBitAI/Ternary-Bonsai-2.5-27B-gbx
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-mlx-2bit
- Repositorio gbx-lm: https://github.com/GreenBitAI/gbx-lm
- Bonsai 2 27B para gbx-lm: https://huggingface.co/GreenBitAI/Ternary-Bonsai-2-27B-gbx
