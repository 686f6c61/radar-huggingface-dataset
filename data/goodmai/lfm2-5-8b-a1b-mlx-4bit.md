# goodmai/LFM2.5-8B-A1B-MLX-4bit

## Resumen

LFM2.5-8B-A1B-MLX-4bit es una cuantización en formato MLX de 4 bits del modelo LFM2.5-8B-A1B, desarrollado por Liquid AI y convertido por el usuario goodmai mediante mlx-lm 0.31.3. Se trata de un modelo de lenguaje de arquitectura MoE (Mixture of Experts) orientado a dispositivos edge y Apple Silicon, con 8.000 millones de parámetros totales y aproximadamente 1.000 millones activos por token (de ahí la denominación A1B). El modelo está diseñado para ejecutarse en portátiles y estaciones de trabajo con memoria unificada, manteniendo capacidades de razonamiento y uso de herramientas.

La relevancia de esta versión radica en su cuantización específica para el stack MLX de Apple: pesos a 4 bits por peso con tamaño de grupo 64 en modo affine, mientras que las puertas de enrutamiento MoE se mantienen a 8 bits para preservar la calidad del enrutamiento. El repositorio ocupa 4,9 GB, lo que permite su despliegue en equipos con 16-24 GB de memoria unificada. Soporta nueve idiomas (inglés, árabe, chino, francés, alemán, japonés, coreano, español y portugués) y se distribuye bajo la LFM Open License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (lfm2_moe), transformer con componentes liquid |
| Parametros totales | 8B (aproximadamente 8.000 millones, según nomenclatura del modelo) |
| Parametros activos | 1B (aproximadamente 1.000 millones, según nomenclatura A1B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (group size 64, affine); puertas de enrutamiento MoE a 8 bits |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es, pt |
| Licencia | LFM Open License v1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base LFM2.5-8B-A1B emplea una arquitectura MoE dentro de la familia LFM2 de Liquid AI, que combina capas transformer con mecanismos de tipo liquid. La nomenclatura 8B-A1B indica 8.000 millones de parámetros totales con aproximadamente 1.000 millones activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamaño. El informe técnico de la familia LFM2 está disponible en arXiv:2511.23404.

Esta versión concreta es una conversión a MLX realizada con mlx-lm 0.31.3 desde el modelo original LiquidAI/LFM2.5-8B-A1B. La cuantización aplica 4 bits por peso con tamaño de grupo 64 en modo affine, y mantiene las puertas de enrutamiento MoE a 8 bits. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo base es de tipo razonamiento, con cadena de pensamiento explícita en los turnos del asistente.

## Capacidades

- Generación de texto conversacional con plantilla de chat tipo ChatML.
- Razonamiento explícito: el modelo base es un modelo de razonamiento que genera cadena de pensamiento antes de la respuesta final (etiquetas think gestionadas por la plantilla de chat).
- Soporte de function calling / tool use mediante el parámetro `tools` de `tokenizer.apply_chat_template`.
- Capacidades multilingües en nueve idiomas: inglés, árabe, chino, francés, alemán, japonés, coreano, español y portugués.
- Orientado a despliegue edge y Apple Silicon mediante MLX.
- No se dispone de información sobre capacidades de visión, audio u otras modalidades.

## Casos de uso

- Asistente personal local en portátil Apple Silicon: el modelo puede ejecutarse con mlx-lm o Basalt en equipos con memoria unificada suficiente (el repositorio ocupa 4,9 GB), ofreciendo conversación multi-turno y razonamiento sin depender de la nube.
- Automatización de agentes con tool calling: al soportar function calling mediante la plantilla de chat, puede integrarse en flujos de agente que invocan APIs externas, ejecutan búsquedas o consultan bases de datos locales.
- Generación y revisión de código en entornos de desarrollo locales: su naturaleza de modelo de razonamiento y su tamaño reducido permiten asistencia de programación en IDE con latencia baja en hardware de consumo.
- Atención al cliente multilingüe: los nueve idiomas soportados permiten gestionar conversaciones en español, inglés, árabe, chino, francés, alemán, japonés, coreano y portugués con un único modelo desplegado en local.
- Procesamiento de documentos y resúmenes en local: adecuado para pipelines de extracción y resumen donde los datos no deben salir del dispositivo, aprovechando el formato MLX para privacidad en macOS.
- Prototipado de aplicaciones de razonamiento multi-paso: la cadena de pensamiento explícita facilita tareas de planificación y descomposición de problemas en entornos de investigación con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio de pesos ocupa 4,9 GB en cuantización 4-bit; se recomienda al menos 8-16 GB de memoria unificada para inferencia con contexto, aunque el dato exacto de VRAM no está disponible en la información proporcionada.
- GPU recomendadas: hardware Apple Silicon (M-series) con soporte MLX; no se especifican modelos concretos de GPU NVIDIA en la información disponible.
- Compatibilidad con GPU de consumo: orientado a Apple Silicon; no se dispone de datos sobre compatibilidad con RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: mlx-lm (Python), Basalt v0.11.0 / v0.23.0 (macOS, Swift 6.4, Apple Silicon), servidor local con endpoints OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP (`basalt serve --mcp`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-8B-A1B-MLX-4bit (este) | 8B totales / 1B activos | no disponible | LFM Open License v1.0 | MLX safetensors 4-bit | Hugging Face (goodmai) |
| LiquidAI/LFM2.5-8B-A1B | 8B totales / 1B activos | no disponible | LFM Open License v1.0 | safetensors (original) | Hugging Face (LiquidAI) |
| LiquidAI/LFM2.5-8B-A1B-MLX-4bit | 8B totales / 1B activos | no disponible | LFM Open License v1.0 | MLX safetensors 4-bit | Hugging Face (LiquidAI) |

No se dispone de información sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos específicos en la información disponible; como todo modelo entrenado con datos web, puede heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: presente como en cualquier modelo de lenguaje; el modo de razonamiento con cadena de pensamiento no elimina este riesgo.
- Limitaciones de contexto o idioma: la longitud de contexto no está disponible; el soporte multilingüe se limita a los nueve idiomas listados.
- Restricciones de licencia: LFM Open License v1.0 (license: other); es necesario revisar el archivo LICENSE y la model card original para conocer las condiciones de uso comercial.
- Caveats para producción: esta es una cuantización de terceros (goodmai) del modelo original de Liquid AI; para producción se recomienda validar la calidad frente al modelo base y verificar que la cuantización 4-bit con puertas a 8 bits mantiene el rendimiento esperado. El despliegue está orientado a Apple Silicon/MLX, no a GPUs NVIDIA.
- El recuento de parámetros no está verificado según la información de Hugging Face; no se deben inferir tamaños de pesos ni VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goodmai/LFM2.5-8B-A1B-MLX-4bit
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Versión MLX original: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B-MLX-4bit
- Documentación de Liquid AI: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground: https://playground.liquid.ai/
- LEAP: https://leap.liquid.ai/
- Discord de Liquid AI: https://discord.com/invite/liquid-ai
- Blog del modelo: www.liquid.ai/blog/lfm2-5-8b-a1b
- Informe técnico LFM2: arXiv:2511.23404
- Basalt (GitHub): https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Basalt v0.11.0: https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Lanzador Basalt: https://goodmai-run-with-basalt.static.hf.space/
- Sitio web de Basalt: https://bas-alt.vercel.app
- Agent Index (llms.txt): https://bas-alt.vercel.app/llms.txt
