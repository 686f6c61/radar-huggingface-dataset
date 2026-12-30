# aquaduck/Qwen3.8-27B-MLX

## Resumen

Qwen3.8-27B-MLX es un repositorio de terceros publicado por el usuario aquaduck que aloja una cuantización 4bit en formato MLX del modelo base Qwen/Qwen3.8-27B, desarrollado por el Qwen Team de Alibaba Cloud. No se trata de un modelo nuevo ni de un fine-tune: los pesos provienen del modelo base y la cuantización MLX se ingiere desde el repositorio Qwen/Qwen3.8-27B, limitándose este espacio a hospedar el resultado y empaquetarlo en shards por capas.

El modelo base es un transformer causal de aproximadamente 27,8B parámetros con 64 capas, dimensión oculta 5120 y atención con GQA (24 cabezas de consulta y 4 de clave/valor), con una longitud de contexto nativa de 262.144 tokens. La versión 4bit en MLX reduce el peso a unos 15,13 GB en un único fichero safetensors, lo que la hace apta para ejecución local en Apple Silicon mediante mlx-lm.

Su relevancia es de infraestructura más que algorítmica: además del modelo completo, el repositorio incluye dos shards contiguos de capas (0-31 y 32-63) pensados para carga por etapas o en múltiples nodos con el formato propietario aqd mlx-package-v1 del cliente Aquaduck CLI o Aquaduck Desktop App.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen3.8-27B: GQA (24 cabezas Q / 4 KV), 64 capas, hidden dim 5120 |
| Parametros totales | 27,8B |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (contexto nativo) |
| Tipos de cuantizacion | 4bit MLX |
| Idiomas soportados | Multilingue (segun el modelo base; lista no disponible) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), lib mlx; empaquetado mlx-package-v1 para los shards |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen3.8-27B: un transformer causal de 27,8B parámetros, 64 capas, dimensión oculta de 5120 y atención con 24 cabezas de consulta y 4 de clave/valor (Grouped Query Attention). No consta información sobre otros detalles de arquitectura (posición rotatoria, normalización o tipo de activación) en la documentación proporcionada.

No hay entrenamiento asociado a este repositorio: la cuantización 4bit MLX proviene del propio Qwen/Qwen3.8-27B y el proceso se realizó con mlx-lm. Los shards de capas son simples cortes contiguos en el punto medio (capa 32, con un máximo de dos etapas) del fichero completo, sin recuantización ni modificación de pesos. La model card no documenta número de tokens de entrenamiento, composición del dataset ni fases de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto conversacional, en modo instruct y en modo pensamiento (etiquetas think), según la documentación del modelo base.
- Razonamiento multi-paso y conversaciones multi-turno, con soporte de hasta 262.144 tokens de contexto nativo.
- Multilingüismo heredado del modelo base, sin lista de idiomas publicada en este repositorio.
- Generación de código y resolución de tareas técnicas, sujeto a las capacidades del modelo base.
- Compatibilidad con el cliente Aquaduck CLI y Aquaduck Desktop App para descarga y carga de paquetes, incluida la carga escalonada por shards.
- No se documenta en este repositorio soporte de tool calling, uso de agentes, visión ni audio.

## Casos de uso

- Ejecución local en Apple Silicon: cargar `model-00001-of-00003.safetensors` (unos 15,13 GB) con mlx-lm para asistencia conversacional y generación de texto sin recurrir a servicios en la nube.
- Análisis de documentos largos: los 262.144 tokens de contexto nativo permiten pasar contratos, manuales técnicos o bases de código extensas en una sola instancia.
- Carga escalonada en máquinas con memoria limitada: los shards de capas 0-31 (7,57 GB) y 32-63 (8,28 GB) permiten repartir la carga por etapas con el cliente Aquaduck, en lugar de reservar los 15,13 GB de golpe.
- Despliegue dividido en dos nodos: el punto de corte en la capa 32 facilita distribuir la inferencia de un modelo de 27,8B entre dos dispositivos cuando el fichero completo no cabe en uno solo.
- Prototipado de aplicaciones de IA en desarrollo local: al ser un paquete MLX compatible con mlx-lm, se integra en scripts Python de generación y pruebas sin infraestructura GPU dedicada.
- Herramientas internas de empresa con requisitos de privacidad: la ejecución local del peso 4bit evita sacar datos sensibles de la máquina y la licencia apache-2.0 permite uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no hay evaluaciones separadas para la cuantización MLX ni para los shards, y remite a la documentación de Qwen/Qwen3.8-27B.

## Requisitos de hardware

- VRAM/memoria unificada: el fichero 4bit completo ocupa unos 15,13 GB, por lo que se necesitan al menos ~16 GB de memoria disponible para los pesos, más el margen para caché KV y activaciones (no cuantificado en la documentación).
- Carga por shards: 7,57 GB (capas 0-31) y 8,28 GB (capas 32-63), útil en equipos con poca memoria o para dividir la carga en dos etapas.
- GPU o aceleradores: el formato MLX apunta a Apple Silicon (series M); no se documenta soporte para GPU NVIDIA ni AMD en este repositorio.
- Opciones de despliegue: mlx-lm para el fichero completo; Aquaduck CLI y Aquaduck Desktop App para los paquetes `mlx-package-v1`. Los shards no son modelos completos ejecutables con mlx-lm estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aquaduck/Qwen3.8-27B-MLX (este repo) | 27,8B | 262.144 tokens | 4bit MLX, safetensors | apache-2.0 | Hugging Face, 189 descargas |
| Qwen/Qwen3.8-27B (base) | 27,8B | 262.144 tokens | distribuido por Qwen | apache-2.0 | Hugging Face |
| Cuantizaciones 4bit de terceros del mismo base | 27,8B | 262.144 tokens | no disponible | apache-2.0 | no verificado |

## Limitaciones y advertencias

- La cuantización 4bit puede degradar la calidad respecto a las versiones de mayor precisión del modelo base, según advierte la propia model card.
- Los sesgos y riesgos son los mismos que los del modelo base Qwen/Qwen3.8-27B; este repositorio no añade mitigaciones.
- Los shards `layers-*-*/model.safetensors` no son modelos completos: no funcionan en mlx-lm estándar y solo sirven con el cliente Aquaduck en modo de carga escalonada.
- Es obligatorio usar la plantilla de chat del modelo base, incluidos los modos de pensamiento e instructivo; otros formatos no producen resultados correctos.
- El modelo es exclusivo del ecosistema MLX; no hay pesos GGUF ni soporte documentado para otros runtimes.
- Licencia apache-2.0, heredada del modelo base: permite uso comercial, pero deben respetarse las advertencias del repositorio Qwen/Qwen3.8-27B.
- No hay evaluación propia de esta cuantización, por lo que el rendimiento efectivo del 4bit no está medido.
- El recuento de descargas es bajo (189) y el número de likes es 0; el repositorio no tiene evidencia de adopción amplia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aquaduck/Qwen3.8-27B-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Perfil del autor: https://huggingface.co/aquaduck
- Cliente Aquaduck: https://aquaduck.ai/download
- mlx-lm: https://github.com/ml-explore/mlx-lm
