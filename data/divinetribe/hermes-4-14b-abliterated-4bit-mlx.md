# divinetribe/Hermes-4-14B-abliterated-4bit-mlx

## Resumen
`Hermes-4-14B-abliterated-4bit-mlx` es una cuantizacion a 4 bits en formato MLX de `Babsie/Hermes-4-14B-BF16-abliterated`, un modelo de 14B construido sobre la base Qwen3 y afinado por NousResearch con el post-entrenamiento Hermes 4. Lo publica el usuario divinetribe (Matt Macosko) en Hugging Face, orientado a inferencia local en Apple Silicon. El problema que resuelve es doble: por un lado, comprimir un modelo de ~28 GB en BF16 a unos 8,3 GB en disco para que quepa en un Mac de 16 GB; por otro, aplicar "abliteration" para suprimir la direccion de rechazo aprendida en el modelo base y reducir las negativas a peticiones benignas pero delicadas.

La arquitectura subyacente es Qwen3 (tipo transformer con post-entrenamiento Hermes) con una ventana de contexto de 40.960 tokens (~40 K), heredada sin cambios del Hermes 4 14B original. La cuantizacion es afina de 4 bits con tamano de grupo 64, distribuyendo los pesos en dos shards safetensors (5,35 GB + 2,95 GB). El lote original suma aproximadamente 28 GB, de modo que la conversion MLX reduce el peso un 70% aproximadamente.

Es relevante ahora porque combina varias tendencias: el despliegue local sin nube ni telemetria en Macs, el ecosistema MLX-LM de Apple y la demanda de modelos sin filtros de rechazo para investigacion y flujos automatizados. La licencia declarada es Apache 2.0, heredada de la familia Qwen3/Hermes 4. El repo cuenta con 2.513 descargas y 7 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 con post-entrenamiento Hermes 4 |
| Parametros totales | 14B (segun denominacion del modelo; el recuento oficial del repo esta sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | 4-bit affine, group size 64 (formato MLX) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 (heredada de Qwen3 / Hermes 4) |
| Formato de pesos | MLX safetensors (dos shards: 5,35 GB y 2,95 GB) |
| Tamano en disco | ~8,3 GB |
| Biblioteca | mlx-lm |
| Modelo base | Babsie/Hermes-4-14B-BF16-abliterated |
| Descargas / likes | 2.513 / 7 |

## Arquitectura y entrenamiento
El modelo deriva de Hermes 4 de NousResearch, una familia de modelos instruction-tuned construida a partir de la base Qwen3 de Alibaba. Al tener Qwen3 como cimiento, comparte su tokenizador y su plantilla de chat, mientras que el post-entrenamiento Hermes aporta el ajuste especifico para tool use, salida estructurada y menor tendencia al rechazo previo en peticiones benignas.

Sobre ese modelo, Babsie aplico abliteration: una proyeccion de la direccion de rechazo en los pesos BF16, segun la tecnica descrita en Arditi et al. (2024, arXiv:2406.11717). Esta operacion elimina la direccion dominante asociada a negativas sin reentrenar el modelo, conservando el resto de capacidades. Por eso el autor subraya que aglitteration no es una mejora general de capacidades, sino una supresion selectiva del comportamiento de rechazo, que desplaza la moderacion al usuario. Divinetribe realiza la cuantizacion final a 4 bits con `mlx-lm` 0.31.2, con el fin de que el modelo quepa y corra a velocidad nativa en Apple Silicon. La model card no detalla composiciones de datos de entrenamiento, numero de tokens, ni si hubo RLHF/DPO especificos; ese dato figura como no disponible en la documentacion del repo.

## Capacidades
- Generacion de texto y conversacion multi-turno en ingles.
- Instruction-following afinado por el post-entrenamiento Hermes 4.
- Soporte de tool calling y salida estructurada (declarado en la model card como parte del ajuste de Hermes).
- Sesgo reducido al rechazo: la abliteration minimiza negativas a peticiones benignas pero delicadas.
- Uso local sin nube, sin API keys ni telemetria, sobre Apple Silicon.
- Servidor local compatible con la API de OpenAI mediante `mlx_lm.server`.
- Punto de entrada compatible con API de Anthropic a traves del proyecto claude-code-local.
- No se documentan capacidades de vision, audio, thinking mode ni agentes multietapa especificas.

## Casos de uso
- Asistente local en un MacBook de 16 GB: el modelo cabe en ~8 GB, de modo que se puede mantener un 14B funcionando con el resto del sistema y sin depender de APIs externas para tareas cotidianas de redaccion, resumen y preguntas.
- Automatizacion de flujos de trabajo con salida estructurada y tool calling: el ajuste Hermes 4 esta orientado a formatear respuestas para consumirlas desde scripts, lo que encaja en pipelines locales de extraccion y transformacion de datos.
- Reemplazo del endpoint de OpenAI en desarrollo: con `mlx_lm.server` se expone un `/v1/chat/completions` local, por lo que cualquier SDK de OpenAI puede apuntarse a `http://localhost:8080` durante pruebas sin coste ni latencia de red.
- Ejecucion de agentes de codigo locales: el proyecto `claude-code-local` enruta clientes compatibles con la API de Anthropic (como Claude Code) al modelo local, permitiendo desarrollo asistido 100% en el dispositivo.
- Investigacion sobre comportamiento de rechazo: al suprimir la direccion de abliteration, es util para estudiar como afecta esta tecnica a seguridad, utilidad y alineacion, siempre en entornos controlados.
- Flujos con requisitos de confidencialidad (legal, sanidad, NDA): la ejecucion local evita enviar datos a la nube; el autor ofrece este ecosistema dentro de su linea AirGap AI.
- Aplicaciones multilingue no documentadas: la model card solo declara ingles, por lo que no se recomienda su uso como modelo principal para castellano u otros idiomas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/aprox. en memoria unificada: ~8,3 GB en disco y un consumo de memoria unificado del mismo orden durante la carga; el autor indica que funciona comodamente en un Mac de 16 GB.
- GPU recomendadas: Apple Silicon con memoria unificada; el ecosistema MLX no esta pensado para CUDA, por lo que no aplica A100, H100 ni RTX 4090 en su forma nativa.
- Cabe en GPU consumer equivalente: si, en Macs de 16 GB en adelante; el autor reporta que en equipos de 32 GB o mas rinde holgadamente y que en 64+ GB se pueden mantener varios modelos cargados a la vez.
- Opciones de despliegue: `mlx-lm` (Python API), `mlx_lm.server` (servidor compatible OpenAI) y el stack `claude-code-local` (servidor compatible Anthropic).
- Latencia y throughput: no se publican cifras concretas de tokens/s en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `divinetribe/Hermes-4-14B-abliterated-4bit-mlx` | 14B | 40.960 | MLX 4-bit / ~8,3 GB | Apache 2.0 | Hugging Face, local Apple Silicon |
| `Babsie/Hermes-4-14B-BF16-abliterated` | 14B | No disponible | BF16 / ~28 GB | Apache 2.0 | Hugging Face |
| `divinetribe/gemma-4-31b-it-abliterated-4bit-mlx` | 31B | No disponible | MLX 4-bit / ~16 GB | No disponible | Hugging Face, Macs de 32 GB+ |
| `divinetribe/Llama-3.3-70B-Instruct-abliterated-8bit-mlx` | 71B | No disponible | MLX 8-bit / ~75 GB | No disponible | Hugging Face, Macs de 96 GB+ |

La comparativa refleja el propio lineup del autor: el modelo de 14B es el que mejor equilibra tamano en disco (8 GB) y requisitos minimos (Mac de 16 GB), frente a los 16 GB de Gemma 4 31B y los 75 GB de Llama 3.3 70B. Frente al base BF16 de Babsie, la conversion MLX permite ejecutar en equipos que de otro modo no podrian cargar los ~28 GB. No se dispone de datos de benchmarks que permitan una comparacion cuantitativa de calidad.

## Limitaciones y advertencias
- La cuantizacion a 4 bits y la abliteration pueden degradar la calidad y la alineacion del modelo original; la model card no reporta evaluaciones que midan el efecto.
- Riesgo de alucinacion tipico de modelos de 14B y acentuado por la supresion de la direccion de rechazo, que no aporta mejoras de capacidad.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La abliteration elimina las negativas aprendidas del modelo, por lo que el moderado pasa a ser el usuario y el modelo puede responder a peticiones sensibles; uso bajo responsabilidad del desplegador.
- La licencia declarada es Apache 2.0, pero la model card remite a las licencias aguas arriba de Hermes 4 y Qwen3; conviene revisar esas condiciones antes de un uso comercial.
- El recuento de parametros del repositorio esta sin verificar, por lo que el tamano nominal de 14B proviene de la denominacion del modelo y no de una comprobacion del repo.
- Formato MLX, no portable a CUDA en su forma actual; usar en GPU NVIDIA requiere otra cuantizacion.
- La model card no documenta configuracion de thinking mode, vision ni audio, y no ofrece cifras de throughput.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/divinetribe/Hermes-4-14B-abliterated-4bit-mlx
- Modelo base cuantizado: https://huggingface.co/Babsie/Hermes-4-14B-BF16-abliterated
- Paper de abliteration: https://arxiv.org/abs/2406.11717
- Organizacion NousResearch: https://huggingface.co/NousResearch
- Organizacion Qwen: https://huggingface.co/Qwen
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- GitHub del autor: https://github.com/nicedreamzapp
- Proyecto claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Biblioteca mlx-lm: https://github.com/ml-explore/mlx-lm
- Coleccion de modelos abliterated MLX: https://huggingface.co/collections/divinetribe/text-abliterated-mlx-apple-silicon-6a7ecb045065b03333496ccd
