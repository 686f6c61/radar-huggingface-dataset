# goodmai/LFM2.5-24B-A2B-MLX-4bit

## Resumen

LFM2.5-24B-A2B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Liquid AI, disenado especificamente para agentes que se ejecutan en dispositivos (on-device). Esta ficha describe la version cuantizada a 4 bits en formato MLX publicada por el usuario goodmai, que permite ejecutar el modelo en Apple Silicon mediante la libreria mlx-lm. El modelo base cuenta con 23.971.585.280 parametros totales y activa solo una fraccion de ellos por token (la denominacion A2B sugiere aproximadamente 2.000 millones de parametros activos, aunque el dato exacto no esta confirmado en la informacion disponible).

El modelo pertenece a la familia LFM2.5 de Liquid AI, sucesora de LFM2 (descrita en el informe tecnico arXiv:2511.23404). Esta orientado a generacion de texto, razonamiento con cadena de pensamiento explicita y uso de herramientas (function calling), con soporte para diez idiomas: ingles, arabe, chino, frances, aleman, japones, coreano, espanol, portugues e italiano. Su relevancia actual radica en que combina una arquitectura MoE eficiente con un formato optimizado para hardware de consumo Apple, lo que facilita el despliegue local de agentes sin depender de infraestructura en la nube.

La licencia es LFM Open License v1.0 (identificada como "other" en Hugging Face), lo que implica condiciones especificas que deben revisarse antes de un uso comercial. El repositorio ocupa 13,6 GB y utiliza safetensors como formato de pesos, con la libreria mlx como dependencia principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), tag lfm2_moe |
| Parametros totales | 23.971.585.280 (aproximadamente 24B) |
| Parametros activos | A2B (aproximadamente 2B activos, no confirmado exactamente) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits por peso (group size 64, modo affine); embeddings a 6 bits; puertas de enrutamiento MoE en float32 sin cuantizar |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es, pt, it |
| Licencia | LFM Open License v1.0 (license: other) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de Mezcla de Expertos (MoE), identificada por el tag lfm2_moe y la familia lfm2.5. El modelo base es LiquidAI/LFM2.5-24B-A2B, del que esta version es una conversion a MLX realizada con mlx-lm 0.32.0. La cuantizacion aplica 4 bits por peso con group size 64 en modo affine, mantiene los embeddings (atados a la cabeza de salida) a 6 bits y deja las puertas de enrutamiento de los expertos sin cuantizar en float32, lo que preserva la precision del enrutamiento.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo es de razonamiento: los turnos del asistente incluyen una cadena de pensamiento explicita (etiquetas think) antes de la respuesta final, y utiliza una plantilla de chat de estilo ChatML. Se recomienda mlx-lm 0.32.0 o superior, ya que versiones anteriores cargan el modelo pero enrutan los expertos de forma incorrecta.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat tipo ChatML.
- Razonamiento explicito con cadena de pensamiento (etiquetas think) antes de la respuesta final.
- Soporte de function calling / tool use: se pasan las herramientas a traves de `tokenizer.apply_chat_template(..., tools=...)`.
- Orientado a agentes y razonamiento multi-paso, segun la denominacion "Built for Fast On-Device Agents".
- Capacidades multilingues en diez idiomas: ingles, arabe, chino, frances, aleman, japones, coreano, espanol, portugues e italiano.
- Ejecucion local en Apple Silicon mediante MLX, sin necesidad de Python en el ecosistema Basalt.
- No se documentan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Agentes locales en macOS: el modelo puede ejecutarse en Apple Silicon mediante mlx-lm o la aplicacion Basalt, permitiendo asistentes que funcionan sin conexion y sin enviar datos a la nube.
- Asistencia conversacional con razonamiento: gracias a la cadena de pensamiento explicita, es adecuado para tareas que requieren descomponer un problema antes de responder, como analisis o planificacion.
- Automatizacion con herramientas: el soporte de function calling permite integrarlo en flujos donde el modelo debe invocar APIs, consultar datos o ejecutar acciones estructuradas.
- Prototipado de agentes multi-paso: su orientacion a agentes lo hace util para construir pipelines donde el modelo encadena varias llamadas a herramientas antes de dar una respuesta.
- Atencion al cliente multilingue: con soporte para diez idiomas, puede gestionar conversaciones en espanol, ingles, frances, aleman, entre otros, en un mismo despliegue.
- Desarrollo y pruebas en hardware de consumo: la cuantizacion a 4 bits en MLX permite validar comportamientos de un MoE de 24B en un portatil o equipo de sobremesa Apple, sin GPU dedicada.
- Investigacion sobre eficiencia MoE: sirve para estudiar el comportamiento de enrutamiento de expertos y el impacto de la cuantizacion selectiva (embeddings a 6 bits, puertas en float32).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio estimado: el repositorio ocupa 13,6 GB en cuantizacion de 4 bits, por lo que se necesita al menos esa cantidad de memoria unificada libre para cargar los pesos.
- Hardware objetivo: Apple Silicon (macOS), dado que el formato es MLX y la libreria es mlx. No esta pensado para GPUs NVIDIA en este formato.
- Cabe en equipos Apple Silicon con memoria unificada suficiente (16 GB o mas recomendable, dado el tamano del repositorio y el overhead de ejecucion).
- Opciones de despliegue: mlx-lm 0.32.0 o superior; la aplicacion Basalt v0.11.0 (macOS 27+, Swift 6.4, sin Python) mediante `basalt serve --model goodmai/LFM2.5-24B-A2B-MLX-4bit --rest`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM2.5-24B-A2B (este, MLX 4-bit) | 24B totales, ~2B activos | no disponible | LFM Open License v1.0 | safetensors MLX | Conversion comunitaria de goodmai, orientada a Apple Silicon |
| LiquidAI/LFM2.5-24B-A2B | 24B totales, ~2B activos | no disponible | LFM Open License v1.0 | safetensors | Modelo base original de Liquid AI |
| LiquidAI/LFM2.5-24B-A2B-MLX-4bit | 24B totales, ~2B activos | no disponible | LFM Open License v1.0 | safetensors MLX | Conversion oficial de Liquid AI en MLX 4-bit |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia LFM Open License v1.0 (license: other) impone condiciones especificas; es obligatorio revisar el archivo LICENSE antes de cualquier uso comercial.
- Al ser un modelo de razonamiento, genera cadenas de pensamiento que incrementan el numero de tokens de salida y, por tanto, la latencia y el coste computacional.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- No se dispone de informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.
- La longitud de contexto no esta indicada, lo que limita la planificacion de aplicaciones con ventanas largas.
- Requiere mlx-lm 0.32.0 o superior; versiones anteriores cargan el modelo pero enrutan los expertos incorrectamente, produciendo resultados erroneos.
- El formato MLX restringe el despliegue a hardware Apple Silicon; no es directamente utilizable en GPUs NVIDIA ni en servidores x86 convencionales sin conversion.
- Solo esta disponible la cuantizacion a 4 bits en este repositorio; no se ofrecen otras precisiones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goodmai/LFM2.5-24B-A2B-MLX-4bit
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- Conversion oficial MLX 4-bit: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B-MLX-4bit
- Playground de Liquid AI: https://playground.liquid.ai/
- Documentacion de LFM: https://docs.liquid.ai/lfm/getting-started/welcome
- Documentacion de plantilla de chat: https://docs.liquid.ai/lfm/key-concepts/chat-template
- Documentacion de tool use: https://docs.liquid.ai/lfm/key-concepts/tool-use
- Blog de Liquid AI sobre LFM2.5-24B-A2B: https://www.liquid.ai/blog/lfm2-5-24b-a2b
- Informe tecnico LFM2 (arXiv:2511.23404): https://arxiv.org/abs/2511.23404
- Discord de Liquid AI: https://discord.com/invite/liquid-ai
- Basalt (aplicacion): https://bas-alt.vercel.app
- Basalt v0.11.0 (GitHub): https://github.com/goodmai/basalt/releases/tag/v0.11.0
