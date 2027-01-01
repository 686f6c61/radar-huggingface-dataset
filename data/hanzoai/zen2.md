# hanzoai/zen2

## Resumen

Zen 2 es un modelo de fundacion denso de 7B parametros de segunda generacion de la familia Zen, desarrollado por Hanzo AI, Inc. en colaboracion con Zoo Labs Foundation. La ficha de Hugging Face `hanzoai/zen2` distribuye el checkpoint cuantizado a 4 bits en formato Apple MLX (`group_size=64`), derivado del checkpoint canonico original en BF16 de 16 bits.

El modelo emplea una arquitectura transformer densa con atencion de consultas agrupadas (GQA), 28 capas y un tamano oculto de 3.584, con una ventana de contexto de 32.768 tokens. Resuelve tareas generales de generacion de texto y conversacion en ingles, chino y otros idiomas multilingues, y su relevancia principal reside en que el checkpoint MLX 4-bit ocupa solo 5,85 GB, lo que facilita la inferencia local en Apple Silicon.

La distribucion se realiza bajo licencia Apache 2.0, con pesos en cuatro fragmentos `.safetensors` y una suma de verificacion SHA-256 para comprobar la integridad de la descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zen 2 Dense GQA Transformer |
| Parametros totales | 7B (denso) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Apple MLX affine 4-bit (`group_size=64`); checkpoint canonico en BF16 16-bit |
| Idiomas soportados | ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | `.safetensors` (4 fragmentos, 5,85 GB en total) |
| Capas / tamano oculto | 28 capas / 3.584 |

## Arquitectura y entrenamiento

Zen 2 es un transformer denso con atencion de consultas agrupadas (GQA), organizado en 28 capas con un tamano oculto de 3.584 y una ventana de contexto de 32.768 tokens. El checkpoint publicado es una cuantizacion affine de 4 bits en formato MLX con `group_size=64`, obtenida a partir del checkpoint canonico en BF16. El repositorio ocupa 5,9 GB e incluye un archivo `SHA256SUMS` para verificar los cuatro fragmentos `.safetensors`.

No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La model card unicamente indica que se trata de la segunda generacion de la familia Zen y que la cuantizacion se ha realizado desde el checkpoint BF16 canonico.

## Capacidades

- Generacion de texto y conversacion en ingles, chino y otros idiomas multilingues.
- Razonamiento general y respuesta a instrucciones segun la model card (pipeline `text-generation`, `conversational`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision, audio o modo de razonamiento explicito: no disponible.
- Capacidades multilingues: si, con foco en ingles y chino.

## Casos de uso

- Asistente conversacional local en Mac: el checkpoint MLX 4-bit de 5,85 GB se ejecuta con `mlx-lm` o `hanzo-engine` en Apple Silicon, lo que permite desplegar un asistente de 7B completamente en local sin depender de la nube.
- Generacion de texto sobre documentos largos: la ventana de 32.768 tokens permite resumir, extraer informacion y responder preguntas sobre contratos, informes o articulos que caben en ese contexto.
- Traduccion y atencion bilingue ingles-chino: el modelo declara soporte para ambos idiomas, por lo que puede usarse en flujos de traduccion y respuesta en entornos hispanohablantes con clientes chinos.
- Prototipado de aplicaciones de IA en equipos de investigacion: al ser Apache 2.0 y de pesos abiertos, se puede ajustar con LoRA o evaluar sin restricciones de licencia comercial.
- Clasificacion y etiquetado de texto por lotes: su tamano de 7B permite procesar volumenes medios de textos en una sola GPU consumer o en un Mac con memoria unificada.
- Integracion en pipelines internos de generacion de contenido: mediante la API de `mlx-lm` o el servidor `hanzo-engine serve`, se puede exponer un endpoint local para tareas de redaccion y extraccion estructurada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para la version MLX 4-bit: aproximadamente 5,85 GB de pesos mas overhead de KV cache; con 32.768 tokens de contexto la memoria adicional puede ser de varios GB.
- GPU recomendadas: Apple Silicon con memoria unificada (M1/M2/M3/M4 con al menos 16 GB para contexto largo); en el caso del checkpoint BF16 original se requiere una GPU con 16-20 GB de VRAM, si bien no se ha publicado el checkpoint BF16 en esta ficha.
- Cabe en GPU consumer: si, en Mac Apple Silicon de 16 GB o mas; en GPU NVIDIA consumer (RTX 4090, 24 GB) cabria el modelo en BF16, aunque el formato publicado es MLX y no es directamente ejecutable en CUDA.
- Opciones de despliegue: `mlx-lm` y `hanzo-engine serve` (segun la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint MLX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion publicada | Licencia | Formato |
|---|---|---|---|---|---|
| Zen 2 (hanzoai/zen2) | 7B denso | 32.768 | MLX 4-bit (`group_size=64`) | Apache 2.0 | safetensors (MLX) |
| Qwen2 7B | 7B denso | 32.768 (hasta 131.072 via RoPE scaling) | no disponible en esta informacion | Apache 2.0 | safetensors |
| Llama 3.1 8B | 8B denso | 131.072 | no disponible en esta informacion | Llama 3.1 Community License | safetensors |

La comparativa con Qwen2 7B y Llama 3.1 8B se incluye por similitud de tamano y contexto; no se dispone de datos de benchmarks del modelo publicados en la informacion proporcionada, por lo que no se puede establecer una comparacion de rendimiento.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento real frente a modelos de referencia es desconocido.
- La cuantizacion 4-bit introduce degradacion en calidad respecto al checkpoint BF16 original; no se documenta el nivel de perdida.
- El modelo solo declara soporte de ingles, chino y multilingue generico; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a modelos de 7B sin documentacion de tecnicas de mitigacion.
- No se documentan sesgos conocidos ni la composicion del dataset de entrenamiento.
- Aunque la licencia Apache 2.0 permite uso comercial, el repositorio ha sido publicado el 1 de enero de 2027, con 0 descargas y 0 likes; no consta validacion externa del modelo.
- El checkpoint publicado es exclusivamente MLX, orientado a Apple Silicon; para entornos NVIDIA se requeriria una conversion o el checkpoint BF16, que no aparece en esta ficha.
- La URL de la ficha de Hugging Face apunta a `hanzoai/zen2`, pero la model card hace referencia a `zenlm/zen2` en los comandos de descarga; conviene verificar el nombre real del repositorio antes de integrarlo.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/hanzoai/zen2
- Sitio de Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
- Licencia Apache 2.0: https://huggingface.co/zenlm/zen2/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen2/raw/main/NOTICE
- Perfil de Antje Worring (CEO): https://www.linkedin.com/in/antje-worring/
- Perfil de Zach Kelling (Founding CTO): https://www.linkedin.com/in/zeekay/
