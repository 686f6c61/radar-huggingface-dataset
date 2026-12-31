# divinetribe/gemma-4-31b-it-abliterated-4bit-mlx

## Resumen

`divinetribe/gemma-4-31b-it-abliterated-4bit-mlx` es una cuantización de 4 bits en formato MLX de `null-space/gemma-4-31b-it-abliterated`, un derivado de Gemma 4 31B en su variante instruct ("it") al que se le ha aplicado una ablación de la dirección de rechazo (abliteration) siguiendo el método de Arditi et al. (2024). El modelo original en BF16 ocupa unos 62 GB, mientras que esta versión cuantizada reduce el repositorio a 17,3 GB, lo que permite ejecutarlo en equipos Apple Silicon con 32 GB de memoria unificada.

La ficha corresponde a un modelo orientado a inferencia local en macOS: usa la librería `mlx-lm` y está pensado como reemplazo directo para el stack `claude-code-local` del autor, que ejecuta Claude Code íntegramente en local sobre un servidor compatible con la API de Anthropic. Destaca por combinar tres características poco frecuentes a la vez: tamaño grande (31B), cuantización 4-bit de tipo affine con grupo de 64 y eliminación de las negativas ("refusals") del modelo original.

Su relevancia práctica radica en que permite disponer de un modelo de 31B en un MacBook (con 32 GB o más), sin conexión a la nube y sin claves de API, aunque el idioma declarado oficialmente es únicamente inglés y la ficha no documenta benchmarks de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4), según etiquetas del repo |
| Parametros totales | 31B (según nombre del modelo; no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine, group size 64 (MLX) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 (con enlace a Gemma 4 License de Google) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantización de `null-space/gemma-4-31b-it-abliterated`, que a su vez deriva de Gemma 4 31B instruct. La model card no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si el original incluyó etapas de RLHF o DPO; tampoco especifica si la variante 31B emplea MoE o transformer denso. Se etiqueta como "multimodal", pero no se documenta la arquitectura del componente multimodal.

La innovación clave es el proceso de abliteración aplicado al modelo base: mediante proyección de la dirección de rechazo (Arditi et al., 2024) se elimina la tendencia del modelo a negarse a responder. Sobre ese modelo se aplica una cuantización 4-bit affine con group size 64 usando MLX, con pesos en formato `safetensors` compatible con `mlx-lm` (versión 0.21+). No se documenta decodificación especulativa ni mecanismos de atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, según el pipeline `text-generation`.
- Marcado como multimodal en las etiquetas del repositorio, aunque la model card no detalla las modalidades soportadas.
- Uso como agente local: el modelo está pensado para consumirse a través del servidor Anthropic-API de `claude-code-local`, lo que implica uso en el bucle agente de Claude Code.
- Ausencia de negativas: al estar abliterated, no aplica filtros de rechazo típicos de los instruct originales.
- No se documenta explícitamente tool calling, function calling, modo thinking, visión o audio en la ficha.

## Casos de uso

- Programación en local sin nube: integrado en `claude-code-local` como modelo "fighter" del bucle agente, permitiendo ejecutar Claude Code en un Mac sin enviar código a servidores externos.
- Desarrollo en entornos air-gapped: el modelo forma parte de la colección "Abliterated MLX for Apple Silicon" y se promociona para flujos legales, sanitarios o bajo NDA mediante la oferta AirGap AI del autor.
- Prototipado rápido de agentes: el servidor MLX compatible con Anthropic-API permite usar el modelo con clientes que hablen el protocolo de Claude, útil para iterar prompts de agentes en local.
- Sustitución directa en pipelines MLX existentes: al estar etiquetado como reemplazo real del hipotético `mlx-community/...` referenciado por el stack del autor, encaja en configuraciones que esperan un modelo Gemma 4 31B cuantizado en 4 bits.
- Generación de texto y conversación asistida en inglés: con ~15 tok/s en M4 Max, es viable para chat interactivo de un solo usuario en local.
- Evaluación de mecanismos de abliteración: útil para investigadores que quieran reproducir o comparar el efecto de la ablación de rechazo sobre un modelo de 31B en tamaño reducido.
- Benchmarking en placa local: la model card publica un repositorio `Agent-12` con tareas de agente juzgadas por el sistema de ficheros, y este modelo está alineado con dicha evaluación.

## Benchmarks y rendimiento

El autor no ha declarado resultados de benchmarks en el `model-index` (lista `results` vacía).

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño en disco: 17,3 GB según el repositorio; ~16 GB en la model card.
- Memoria recomendada: 32 GB de memoria unificada en Apple Silicon (el autor indica que "corre cómodamente"); 64 GB o más está descrito como "vuela".
- GPU compatibles: Apple Silicon exclusivamente (librería `mlx`). No se menciona soporte para NVIDIA o AMD.
- Cabe en Mac con 32 GB; la model card no aclara si cabe en 16 GB (previsiblemente muy ajustado o inviable).
- Despliegue: `mlx-lm` (Python), o el servidor MLX del stack `claude-code-local` con `scripts/start-mlx-server.sh`.
- Throughput medido por el autor: ~15 tok/s en M4 Max con `mlx-lm` 0.21+.
- No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI (fuera del ecosistema MLX).

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/gemma-4-31b-it-abliterated-4bit-mlx | 31B (declarado) | 4-bit MLX affine (g=64) | en | apache-2.0 | HF (17,3 GB) |
| null-space/gemma-4-31b-it-abliterated | 31B (declarado) | BF16 (~62 GB) | en | heredada del original (no detallada en la ficha) | HF |
| Otros modelos de la colección "Abliterated MLX for Apple Silicon" (Gemma 4 12B, Llama 3.3 70B, Qwen3, Qwen3-VL, Hermes 4, Muse Glimmer 30B) | Variados | 4-bit MLX | en (según modelo) | según familia base | HF (colección) |

La ficha no incluye comparativa cuantitativa con modelos externos. En cuanto a contexto, arquitectura o calidad, no hay datos disponibles en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: el propio autor advierte "you are now the moderator". El filtrado de contenido dañino debe hacerse en capa de aplicación.
- Idiomas: solo inglés declarado oficialmente; el rendimiento en castellano u otros idiomas no está verificado.
- Contexto no documentado: no se conoce la longitud de ventana del original ni posibles diferencias tras cuantización.
- Cuantización de 4 bits: cabe esperar degradación de calidad frente a BF16, aunque no se publican métricas comparativas.
- Licencia: el campo `license` indica `apache-2.0`, pero la `license_link` apunta a la "Gemma 4 License" de Google. Esta discrepancia debe revisarse antes de uso comercial, ya que los términos de la Gemma License suelen incluir restricciones de uso adicionales.
- Hardware: el formato MLX no es portable a CUDA/ROCm; queda limitado a Apple Silicon.
- Metadatos inconsistentes: la descarga reportada en la ficha (5.673) difiere de los 15,6k "all-time" que cita la model card; el tamaño de parámetros está "sin verificar" según la propia plataforma.
- No se documentan riesgos específicos de alucinación, sesgos, ni evaluación de seguridad tras la ablación.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/gemma-4-31b-it-abliterated-4bit-mlx
- Modelo base abliterado: https://huggingface.co/null-space/gemma-4-31b-it-abliterated
- Colección "Abliterated MLX for Apple Silicon": https://huggingface.co/collections/divinetribe/text-abliterated-mlx-apple-silicon-6a7ecb045065b03333496ccd
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en HF: https://huggingface.co/divinetribe
- Stack claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Modelos del autor: https://nicedreamzwholesale.com/software/huggingface/
- Portfolio de software: https://nicedreamzwholesale.com/software/
- AirGap AI: https://nicedreamzwholesale.com/airgap/
