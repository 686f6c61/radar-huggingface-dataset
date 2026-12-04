# litert-community/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B (LiteRT-LM) es un empaquetado del modelo base Qwen/Qwen4-35B-A3B, publicado por la comunidad litert-community, en un unico fichero `.litertlm` listo para inferencia local y privada mediante LiteRT-LM, el runtime de Google para ejecutar LLMs en dispositivos (macOS, Windows, Linux, Android, iOS y web). El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, segun indica el nombre, y admite entrada de texto e imagen (pipeline image-text-to-text).

La propuesta de valor de esta variante no es entrenar un modelo nuevo, sino ofrecer un artefacto unico que combina el modelo con un runtime de alto rendimiento con aceleracion por GPU (Metal en Apple Silicon, WebGPU en Windows/Linux/web y TensorRT-RTX en GPUs NVIDIA RTX), manteniendo la licencia Apache 2.0 del modelo original. Segun la model card, soporta contexto largo (256K por defecto, ampliable a 1M con `--max-num-tokens`), comprension de imagenes y tool calling.

Es relevante para desarrolladores que quieren desplegar un modelo multimodal de gran contexto en local o en el borde sin depender de APIs en la nube, y para quienes necesitan un servidor compatible con OpenAI para integrar clientes existentes. El repositorio ocupa 29,4 GB y, en el momento de la consulta, no registra descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo mezcla de expertos (MoE), segun el tag `qwen4_moe` del autor |
| Parametros totales | 35B (segun el nombre del modelo) |
| Parametros activos | 3B (segun el nombre del modelo) |
| Longitud de contexto | 256K por defecto, hasta 1M con `--max-num-tokens` |
| Tipos de cuantizacion | No disponible (el autor indica que es una version "quantized" del modelo base, sin detallar el esquema) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (fichero unico para LiteRT-LM) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE): 35.000 millones de parametros totales con 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. El autor no detalla en la model card la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO; esa informacion corresponderia a la model card del modelo base original (Qwen/Qwen4-35B-A3B), no incluida aqui.

La innovacion principal de esta variante es el empaquetado y el runtime. LiteRT-LM integra aceleracion nativa mediante ML Drift (Metal en Apple Silicon, WebGPU en Windows/Linux/web) y NVIDIA TensorRT-RTX en GPUs RTX, y el fichero `.litertlm` incluye tanto el modelo como la configuracion necesaria para ejecutarlo. La model card afirma que el contexto de 1M puede ejecutarse en un Mac de 36 GB sin swapping, y que el modelo mantiene velocidad a medida que crece el contexto. Tambien menciona soporte de tool calling en paralelo y una opcion `--thinking`.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Comprension de imagenes: lectura de capturas de pantalla, recibos, tablas, graficos y codigo, ademas de comprension de la disposicion espacial en fotografias.
- Tool calling y function calling, con soporte de llamadas paralelas a herramientas.
- Capacidades orientadas a agentes: la model card indica verificacion con tareas de codigo y agentes de terminal a traves de `litert-lm serve`.
- Contexto largo: ventana de 256K por defecto ampliable a 1M.
- Modo thinking configurable mediante la opcion `--thinking` del CLI.
- Servidor compatible con OpenAI en `http://localhost:9379/v1`, integrable con clientes como Open WebUI y el SDK Google Antigravity.
- Soporte multilingue: no disponible (la model card no detalla idiomas).

## Casos de uso

- Asistente de atencion al cliente en local: el modelo puede gestionar conversaciones multi-turno con historial extenso gracias a su ventana de 256K tokens, y desplegarse en infraestructura propia sin enviar datos a terceros.
- Procesamiento de documentos con imagenes: lectura de recibos, tablas, graficos y capturas de pantalla para extraccion de datos estructurados, usando el pipeline image-text-to-text y el backend de vision.
- Agentes de codigo y terminal: la model card indica verificacion con tareas de agente de codigo y terminal a traves del servidor compatible con OpenAI, con soporte de tool calling en paralelo; adecuado para automatizar tareas de desarrollo en entornos controlados.
- Asistente de escritorio privado en Mac o PC con GPU: ejecucion local con aceleracion Metal o TensorRT-RTX, util en entornos con requisitos de privacidad o sin conectividad.
- Analisis de imagenes en el borde: inspeccion de fotografias y comprension de disposicion espacial para aplicaciones de vision en dispositivos, con backend de vision acelerado por GPU.
- Servidor interno compatible con OpenAI: integracion con clientes existentes (Open WebUI u otros) apuntando a `http://localhost:9379/v1`, sin modificar el codigo de la aplicacion.
- Procesamiento de contexto muy largo en memoria limitada: la model card afirma que 1M de contexto cabe en un Mac de 36 GB sin swapping, lo que permite analisis de corpus extensos en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Mac: Apple Silicon con 36 GB o mas de memoria (segun la model card).
- Windows/Linux con GPU: 24 GB o mas de VRAM.
- Solo CPU: 32 GB o mas de RAM.
- Aceleracion: Metal nativo en Apple Silicon, WebGPU en Windows/Linux/web, TensorRT-RTX en GPUs NVIDIA RTX (requiere el plugin `ai-edge-litert-sdk-nvidia-nightly` y `--backend=npu`).
- Despliegue: CLI `litert-lm` (instalacion via `uv tool install litert-lm-nightly` o `pip install -U litert-lm-nightly`) y servidor compatible con OpenAI con `litert-lm serve`.
- VRAM estimada por cuantizacion: no disponible (el autor no detalla el esquema de cuantizacion ni el reparto de pesos).
- Latencia y throughput: no disponibles (la model card solo indica "respuestas rapidas e interactivas" sin cifras).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (LiteRT-LM) | 35B totales / 3B activos | 256K, hasta 1M | Apache 2.0 | `.litertlm` | Empaquetado para LiteRT-LM, multimodal, tool calling |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible en esta ficha | Apache 2.0 | No disponible en esta ficha | Modelo original sin empaquetar; requiere otro runtime |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de otros modelos MoE multimodales comparables en la informacion proporcionada |

## Limitaciones y advertencias

- No se detalla la composicion del dataset de entrenamiento ni los idiomas soportados, por lo que el comportamiento multilingue es incierto.
- Riesgo de alucinacion inherente a los LLM; la model card no documenta evaluaciones de fiabilidad.
- La cuantizacion aplicada no se especifica, lo que impide estimar la perdida de calidad frente al modelo base.
- El formato `.litertlm` ata el despliegue al runtime LiteRT-LM; no es directamente compatible con vLLM, llama.cpp, Ollama o TGI.
- Los requisitos de memoria son elevados para hardware de consumo: 36 GB en Mac, 24 GB de VRAM en GPU y 32 GB de RAM en CPU.
- El rendimiento y la velocidad solo estan descritos cualitativamente; no hay cifras de latencia ni throughput.
- El modelo se publico con 0 descargas y 1 like en el momento de la consulta; se trata de un artefacto reciente sin validacion de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero el autor no aporta garantias ni soporte; conviene verificar la licencia del modelo base original.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LiteRT-LM (documentacion): https://developers.google.com/edge/litert-lm
- LiteRT (documentacion): https://developers.google.com/edge/litert
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Guia CLI de LiteRT-LM: https://developers.google.com/edge/litert-lm/cli/configuration
- Blog ML Drift: https://developers.googleblog.com/ml-drift-next-gen-gpu-aiml-inference-at-the-edge/
- Guia "Run Qwen 4 Locally with LiteRT-LM": https://huggingface.co/blog/litert-community/qwen4-in-litertlm
