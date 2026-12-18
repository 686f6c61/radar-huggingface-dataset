# divinetribe/gemma-4-31b-it-abliterated-4bit-mlx

## Resumen

`divinetribe/gemma-4-31b-it-abliterated-4bit-mlx` es una cuantización de 4 bits en formato MLX del modelo `null-space/gemma-4-31b-it-abliterated`, una variante "abliterated" (sin mecanismos de rechazo) de Gemma 4 31B en su versión instruct. El modelo lo publica el desarrollador independiente divinetribe (Matt Macosko) y está pensado para inferencia local en Apple Silicon, dentro de su stack `claude-code-local`.

La relevancia práctica es que reduce el modelo base BF16 (unos 62 GB) a un repositorio de 17,3 GB mediante cuantización afín de 4 bits con group size 64, lo que permite ejecutarlo en Macs de 32 GB de memoria unificada y con holgura en equipos de 64 GB o más. La ablación elimina la dirección de rechazo mediante proyección (Arditi et al., 2024), de modo que el modelo no declina peticiones; el autor advierte explícitamente que la responsabilidad de moderación recae en el usuario.

El modelo se distribuye bajo licencia Apache 2.0 según los metadatos del repositorio, si bien la model card enlaza también a la licencia de Gemma 4 de Google, lo que conviene verificar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4, variante instruct); detalles internos no disponibles |
| Parametros totales | 31B (según nomenclatura del modelo); recuento sin verificar |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit affine, group size 64 (MLX) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (metadatos); enlace a licencia Gemma 4 en la model card |
| Formato de pesos | MLX safetensors |
| Tamano del repositorio | 17,3 GB (aproximadamente 16 GB en disco según el autor) |
| Modelo base | null-space/gemma-4-31b-it-abliterated (BF16, ~62 GB) |
| Libreria | mlx-lm |
| Throughput declarado | ~15 tok/s en M4 Max con mlx-lm 0.21+ |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento de un Gemma 4 31B instruct ya modificado. La arquitectura subyacente es la de Gemma 4, un transformer de 31B parámetros; la model card no proporciona detalles sobre número de capas, dimensión de atención, mecanismos de atención (local/global), datos de entrenamiento ni proceso de alineación (RLHF/DPO) del modelo original.

La innovación destacable es doble. Por un lado, la ablación del modelo base: se aplica proyección de la dirección de rechazo siguiendo el método de Arditi et al. (2024), que identifica y elimina la dirección en el espacio de activaciones responsable de que el modelo decline peticiones. Por otro, la cuantización MLX de 4 bits con group size 64, que reduce el peso de ~62 GB a ~16 GB manteniendo el formato nativo de Apple Silicon para ejecución con `mlx-lm`. No se documentan datos de calibración, número de tokens de entrenamiento ni evaluación de la pérdida de calidad introducida por la cuantización.

## Capacidades

- Generación de texto conversacional en inglés, en modo instruct.
- Razonamiento y código heredados de Gemma 4 31B instruct (sin evaluación publicada en esta ficha).
- Capacidad multimodal declarada en los tags (`multimodal`), aunque la model card no detalla qué modalidades están operativas tras la cuantización.
- Comportamiento sin rechazos: el modelo no aplica filtros de seguridad en la generación, por diseño de la ablación.
- Integración con `mlx-lm` para carga y generación en Python, y con el servidor MLX de `claude-code-local` compatible con la API de Anthropic.
- Soporte de tool calling y agentes: no confirmado explícitamente en la model card; el uso previsto en `claude-code-local` sugiere flujos de agente, pero no hay documentación de function calling.
- Capacidades multilingües: limitadas al inglés según el campo `language`.

## Casos de uso

- **Asistente de código local en Mac**: el modelo se integra en `claude-code-local`, que expone un servidor MLX con API compatible con Anthropic; permite usar un flujo tipo Claude Code sin conexión a la nube en un Mac de 32 GB o más, con ~15 tok/s en M4 Max.
- **Procesamiento de documentos sensibles sin salida a red**: al ejecutarse íntegramente en local, encaja en flujos con requisitos de confidencialidad (legal, sanitario, NDA), escenario que el autor menciona con su producto AirGap AI.
- **Generación de texto sin restricciones temáticas**: para investigación sobre comportamiento de modelos, estudios de seguridad o red teaming, la versión abliterated permite obtener respuestas que el modelo original rechazaría.
- **Prototipado de agentes en Apple Silicon**: el repositorio forma parte del leaderboard Agent-12 del autor, orientado a evaluar modelos locales en tareas de agente juzgadas por el sistema de ficheros; útil para comparar modelos en hardware homogéneo.
- **Inferencia offline en portátil**: con 17,3 GB de pesos, cabe en un MacBook de 32 GB de memoria unificada, lo que permite trabajar en entornos sin conectividad.
- **Sustitución de un endpoint en desarrollo**: la API de `mlx-lm` y el servidor de `claude-code-local` permiten apuntar herramientas que esperan una API de chat a un modelo local, útil para desarrollo y pruebas sin coste de tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El `model-index` de la model card declara una entrada para el modelo con la lista de resultados vacía. El único dato de rendimiento es el throughput declarado por el autor: aproximadamente 15 tokens por segundo en un M4 Max con `mlx-lm` 0.21 o superior.

## Requisitos de hardware

- **Memoria**: ~16-17,3 GB de pesos; el autor indica que funciona con holgura en un Mac de 32 GB de memoria unificada y "vuela" en 64 GB o más. Para contexto largo habrá que añadir la memoria de la caché KV, no cuantificada en los datos disponibles.
- **GPU recomendadas**: Apple Silicon exclusivamente (formato MLX). El autor cita M4 Max como referencia; no se documentan pruebas en M1/M2/M3 ni en GPUs NVIDIA.
- **Consumer GPU**: no aplica en el sentido habitual; no hay pesos GGUF ni safetensors estándar para CUDA en este repositorio. En Apple Silicon, un Mac de 32 GB es el mínimo práctico.
- **Despliegue**: `mlx-lm` (librería Python) y el servidor MLX de `claude-code-local` (`scripts/start-mlx-server.sh`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: ~15 tok/s en M4 Max según el autor; no hay datos de latencia por petición ni de time-to-first-token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| divinetribe/gemma-4-31b-it-abliterated-4bit-mlx | 31B (sin verificar) | No disponible | MLX 4-bit | Apache 2.0 (metadatos) | Abliterated, solo Apple Silicon, ~16 GB |
| null-space/gemma-4-31b-it-abliterated | 31B | No disponible | BF16 safetensors | No disponible en esta ficha | Modelo base, ~62 GB, requiere hardware de gama alta |
| Gemma 4 31B instruct (original) | 31B | No disponible | Safetensors | Licencia Gemma 4 | Con filtros de rechazo; no cuantizado en MLX en esta ficha |
| Otros modelos abliterated MLX de divinetribe (Gemma 4 12B, Llama 3.3 70B, Qwen3, Qwen3-VL, Hermes 4, Muse Glimmer 30B) | 12B-70B | No disponible | MLX | Variable | Misma colección; alternativas de menor y mayor tamaño |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas opciones.

## Limitaciones y advertencias

- **Sin filtros de seguridad**: la ablación elimina los rechazos por diseño; el autor advierte "you are now the moderator". No es apto para aplicaciones de cara al público sin una capa de moderación propia.
- **Riesgo de alucinación**: inherente a un modelo de 31B cuantizado a 4 bits; no hay evaluación publicada del impacto de la cuantización en la fidelidad factual.
- **Solo inglés**: el campo `language` declara únicamente `en`; el rendimiento en castellano no está garantizado ni evaluado.
- **Exclusivo de Apple Silicon**: el formato MLX no se ejecuta en GPUs NVIDIA ni en CPU x86 sin conversión; no hay pesos GGUF en este repositorio.
- **Contexto desconocido**: no se documenta la longitud de contexto soportada ni el coste de memoria de la caché KV en 4 bits.
- **Licencia ambigua**: los metadatos declaran Apache 2.0, pero la model card enlaza a la licencia de Gemma 4 de Google; conviene revisar ambas antes de uso comercial, ya que la licencia de Gemma impone condiciones adicionales.
- **Recuento de parámetros sin verificar**: la plataforma advierte que el recuento de 31B no está verificado y no debe inferirse el tamaño real de pesos ni la VRAM a partir de él.
- **Capacidad multimodal no confirmada**: los tags mencionan multimodal, pero la model card no describe cómo se preserva tras la cuantización ni qué modalidades funcionan.
- **Metadatos de popularidad inconsistentes**: la model card cita 13,6k descargas totales y 3,9k estrellas en GitHub, mientras que la ficha de Hugging Face muestra 5568 descargas y 1 like; estos datos no son verificables de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/gemma-4-31b-it-abliterated-4bit-mlx
- Modelo base: https://huggingface.co/null-space/gemma-4-31b-it-abliterated
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio del autor (claude-code-local): https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Colección de modelos abliterated MLX: https://huggingface.co/collections/divinetribe/text-abliterated-mlx-apple-silicon-6a7ecb045065b03333496ccd
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Portfolio del autor: https://nicedreamzwholesale.com/software/
- Página de modelos del autor: https://nicedreamzwholesale.com/software/huggingface/
- AirGap AI: https://nicedreamzwholesale.com/airgap/
- GitHub Sponsors: https://github.com/sponsors/nicedreamzapp
