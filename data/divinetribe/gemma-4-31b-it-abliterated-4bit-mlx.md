# divinetribe/gemma-4-31b-it-abliterated-4bit-mlx

## Resumen

`divinetribe/gemma-4-31b-it-abliterated-4bit-mlx` es una cuantizacion a 4 bits en formato MLX de `null-space/gemma-4-31b-it-abliterated`, una version "abliterated" (sin direccion de rechazo) del modelo Gemma 4 31B instruct de Google. La publica el usuario divinetribe (Matt Macosko) como parte de su coleccion de modelos MLX para Apple Silicon y como pieza del proyecto `claude-code-local`, un stack que ejecuta Claude Code en local sobre chips de Apple.

Su proposito es ofrecer inferencia local sin conexion de un modelo de 31B de parametros en Macs con memoria unificada de 32 GB o mas, ocupando unos 17,3 GB en disco (unos 16 GB segun la model card) y sin censura de rechazos, gracias a la proyeccion de la direccion de rechazo descrita por Arditi et al. (2024). La cuantizacion es afin de 4 bits con tamano de grupo 64, en safetensors MLX.

Es relevante ahora porque permite ejecutar en un MacBook un modelo de escala 31B con capacidad multimodal declarada en las etiquetas, cuando la version BF16 del modelo base ocupa unos 62 GB y no cabe en la mayoria de equipos de consumo. No obstante, la model card no documenta arquitectura, contexto ni resultados de benchmarks, por lo que esos datos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetas del repo indican "multimodal" y familia Gemma 4) |
| Parametros totales | no disponible (el nombre indica 31B; el recuento de parametros del repo no esta verificado) |
| Parametros activos | no aplica (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit afin, group size 64 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 en el repo; el campo `license_link` apunta a la licencia de Gemma 4 de Google |
| Formato de pesos | MLX safetensors (repositorio de 17,3 GB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna, la composicion del dataset ni el proceso de entrenamiento del modelo base. Los metadatos del repositorio indican que deriva de `null-space/gemma-4-31b-it-abliterated` mediante cuantizacion (`base_model_relation: quantized`), y las etiquetas mencionan familia Gemma 4, capacidades multimodales y "ablation".

La intervencion tecnica documentada es la abliteracion: proyeccion de la direccion de rechazo segun Arditi et al. (2024), aplicada antes sobre el modelo BF16 (~62 GB) que sirve de base. Sobre ese modelo se aplica una cuantizacion MLX de 4 bits afin con tamano de grupo 64. No se indica si hubo RLHF, DPO u otras tecnicas de alineamiento posteriores; la abliteracion suele eliminar parte de ese comportamiento de rechazo, pero no se detalla el procedimiento exacto ni los datos empleados.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, uso conversacional).
- Razonamiento y generacion de codigo, segun la naturaleza instruct del modelo base Gemma 4; no se documentan benchmarks que lo cuantifiquen.
- Capacidad multimodal declarada en las etiquetas del repositorio, aunque la model card no detalla modalidades concretas ni como invocarlas.
- Comportamiento "uncensored": la abliteracion reduce los rechazos del modelo alineado original.
- Uso local en Apple Silicon mediante `mlx-lm` (version 0.21+ segun la model card).
- No se documenta soporte de tool calling, agentes, modo de razonamiento explicito ni audio.
- Alcance idiomatico declarado: ingles unicamente.

## Casos de uso

- Ejecucion de Claude Code en local: el proyecto `claude-code-local` expone un servidor compatible con la API de Anthropic sobre MLX; este modelo es una de las opciones recomendadas para tareas de agente en Mac sin conexion.
- Asistente de programacion sin nube en equipos con datos sensibles: al correr 100 % en local no requiere API key ni envia codigo a terceros, lo que encaja en flujos con NDA o datos de clientes.
- Investigacion sobre abliteracion y seguridad: permite estudiar el efecto de eliminar la direccion de rechazo en un modelo de 31B cuantizado y compararlo con la version alineada.
- Inferencia offline en MacBook: con 17,3 GB en disco y unos 15 tok/s en M4 Max, sirve para resumen, redaccion y preguntas tecnicas sin conexion.
- Prototipado de aplicaciones conversacionales en Apple Silicon: integracion directa con `mlx_lm.load` y `mlx_lm.generate` en scripts de Python.
- Redaccion tecnica en ingles sin restricciones de rechazo sobre temas sensibles (seguridad, medicina, legal), con la advertencia de que el usuario asume la moderacion.
- Evaluacion comparativa de cuantizacion: medir la perdida de calidad del paso de BF16 (~62 GB) a 4-bit MLX en tareas concretas del propio usuario.

## Benchmarks y rendimiento

El campo `model-index` de la model card declara resultados vacios (`"results": []`). No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento proporcionado es de inferencia: aproximadamente 15 tokens por segundo en un M4 Max medido con `mlx-lm` 0.21+.

## Requisitos de hardware

- Memoria: el repositorio ocupa 17,3 GB (la model card indica unos 16 GB en disco). Se necesita memoria unificada suficiente para cargar los pesos mas la cache KV; segun la model card corre con comodidad en un Mac de 32 GB y con soltura en 64 GB o mas.
- GPU recomendadas: Apple Silicon de la familia M con memoria unificada; el dato de rendimiento corresponde a M4 Max.
- No esta pensado para GPU NVIDIA: el formato es MLX safetensors, exclusivo del ecosistema de Apple.
- Opciones de despliegue: `mlx-lm` (biblioteca Python) y servidor MLX con API estilo Anthropic (script `scripts/start-mlx-server.sh` del proyecto `claude-code-local`).
- Latencia y throughput: ~15 tok/s en M4 Max segun el autor; no hay datos para otros chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Notas |
|---|---|---|---|---|---|
| `divinetribe/gemma-4-31b-it-abliterated-4bit-mlx` (este) | 31B (nombre, no verificado) | no disponible | 4-bit MLX, safetensors | apache-2.0 (link a licencia Gemma 4) | Solo Apple Silicon, ~17,3 GB, ~15 tok/s en M4 Max |
| `null-space/gemma-4-31b-it-abliterated` (modelo base) | 31B | no disponible | BF16 (~62 GB) | no disponible en la informacion | Mismo modelo sin cuantizar; requiere mucha mas memoria |
| Otros modelos de la coleccion de divinetribe (Gemma 4 12B, Llama 3.3 70B, Qwen3, Qwen3-VL, Hermes 4, Muse Glimmer 30B) | variable | no disponible | MLX 4-bit | variable, no disponible | Misma familia de cuantizaciones para Apple Silicon; no se ofrecen metricas comparativas |

No se dispone de datos de rendimiento para construir una comparativa numerica con alternativas.

## Limitaciones y advertencias

- Al ser un modelo abliterated, se han reducido los mecanismos de rechazo del modelo alineado; el autor advierte que la moderacion pasa a ser responsabilidad del usuario. Es esperable un mayor riesgo de generar contenido inapropiado o danoso.
- Riesgo de alucinacion: no hay benchmarks que lo midan y la cuantizacion a 4 bits puede degradar la precision respecto al modelo BF16.
- Solo declara soporte de ingles; el comportamiento en castellano u otros idiomas no esta documentado.
- No se conoce la longitud de contexto, lo que impide planificar aplicaciones que dependan de ventanas largas.
- Licencia: el repo declara apache-2.0, pero el enlace de licencia apunta a los terminos de Gemma 4 de Google; conviene revisar ambas antes de uso comercial, ya que pueden aplicar restricciones adicionales de uso aceptable.
- Exclusivo de Apple Silicon: no se puede ejecutar en GPU NVIDIA o AMD con este formato.
- La model card incluye afirmaciones de popularidad del autor y enlaces comerciales que no estan verificados en la informacion disponible.
- Los datos de rendimiento (~15 tok/s, memoria) son declaraciones del autor y proceden de un unico chip (M4 Max).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divinetribe/gemma-4-31b-it-abliterated-4bit-mlx
- Modelo base: https://huggingface.co/null-space/gemma-4-31b-it-abliterated
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Proyecto claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Perfil GitHub del autor: https://github.com/nicedreamzapp
- Perfil Hugging Face del autor: https://huggingface.co/divinetribe
- Coleccion Abliterated MLX: https://huggingface.co/collections/divinetribe/text-abliterated-mlx-apple-silicon-6a7ecb045065b03333496ccd
- Leaderboard de agentes locales: https://nicedreamzapp.github.io/agent12/
- Listado de modelos del autor: https://nicedreamzwholesale.com/software/huggingface/
- Portfolio de software: https://nicedreamzwholesale.com/software/
- AirGap AI: https://nicedreamzwholesale.com/airgap/
- Patrocinio en GitHub: https://github.com/sponsors/nicedreamzapp
- Paper de referencia de abliteration: Arditi et al. (2024), citado en la model card sin enlace directo
