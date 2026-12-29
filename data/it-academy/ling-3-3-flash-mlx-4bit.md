# it-academy/Ling-3.3-flash-MLX-4bit

## Resumen

Ling-3.3-flash-MLX-4bit es una conversion no oficial a formato MLX del modelo inclusionAI/Ling-3.3-flash, realizada por la Academy of Information Technologies (Magas, Rusia). Se trata de una cuantizacion mixta de 4/8/16 bits disenada para ejecutar un modelo MoE de 564B parametros totales y 25B activos en un unico Mac con Apple Silicon y 512 GB de memoria unificada, manteniendo capacidades multimodales de texto, imagen y video.

El modelo base emplea una arquitectura hibrida de atencion lineal (capas KDA) combinada con capas CSA de atencion MLA con indexador disperso por bloques, 512 expertos con enrutado top-8 mas uno compartido, y un tower de vision estilo Qwen3 con M-RoPE 3D. La conversion ocupa 326,6 GB en safetensors MLX (unos 4,6 bits por peso de media) frente a los aproximadamente 567 GB de los pesos FP8 originales.

Su relevancia radica en que demuestra que un MoE de casi 600B parametros con vision y video puede ejecutarse localmente en hardware de consumo profesional (Mac Studio M3 Ultra) sin `--trust-remote-code`, mediante dos ficheros de codigo adicionales que anaden soporte para las capas CSA, el clipping SwiGLU y el tower de vision, aun no integrados en mlx-lm upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido con atencion lineal (KDA) y capas CSA de atencion MLA con indexador disperso; tower de vision estilo Qwen3 con M-RoPE 3D |
| Parametros totales | 564B (modelo base) |
| Parametros activos | 25B |
| Longitud de contexto | No disponible de forma explicita; se reporta un pico de memoria con 16k tokens de contexto; el indexador disperso CSA se activa a partir de 2052 tokens |
| Tipos de cuantizacion | Mixta: expertos enrutados en 4-bit afin (grupo 64); atencion, MLP densos, expertos compartidos, embeddings y lm_head en 8-bit (grupo 64); tower de vision, proyector, norms y router en BF16; `expert_bias`, `A_log` y `dt_bias` en FP32 |
| Idiomas soportados | Ingles, chino, ruso |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (326,6 GB, ~4,6 bits por peso de media) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 564B parametros totales con 25B activos y 512 expertos, con enrutado top-8 mas un experto compartido. Sobre la arquitectura `bailing_moe_v3` de mlx-lm, Ling-3.3-flash introduce tres elementos nuevos: capas CSA (9 de 72, una cada 8) que implementan atencion MLA con un indexador disperso por bloques, donde las claves se agrupan en bloques de 4 tokens y cada query asiste a los 512 bloques superiores (2048 tokens) cuando el contexto supera 2052 tokens; clipping SwiGLU en los expertos de las ultimas 8 capas; y un tower de vision de 27 bloques con patch 16 y fusion 2x2, seguido de un proyector de 2 capas y M-RoPE 3D (tiempo, altura, anchura) en las capas CSA. El video se lee a 2 fps con marca temporal antes de cada par de fotogramas. La capa MTP no esta incluida en esta conversion.

La implementacion de referencia del autor se valido en FP32 sobre un modelo pequeno aleatorio: CSA con seleccion dispersa coincide en ~4·10⁻⁷, MoE con clipping en ~1·10⁻⁷ y el modelo completo con y sin cache KV en <=2·10⁻⁶. El preprocesado de imagen produce los mismos pixeles y rejillas que la referencia (incluidas fotos de mas de 4 MP), el tower de vision mas proyector coinciden en 5·10⁻⁷ y las posiciones M-RoPE son identicas a `get_rope_index` para imagen y video. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo extendido ("detailed thinking on" activado por defecto en la plantilla de chat, desactivable con `enable_thinking: false`).
- Comprension de imagenes: descripcion, comparacion entre varias imagenes y OCR (el ejemplo de la model card reescribe el texto de una foto).
- Comprension de video con marcas temporales a 2 fps, con peticiones de descripcion segundo a segundo.
- Conversacion multi-turno con plantilla de chat compatible con la API OpenAI (`mlx_lm.server`).
- Capacidades multilingues en ingles, chino y ruso.
- No se documenta soporte de tool calling ni function calling, ni modo de agentes multi-paso.

## Casos de uso

- Analisis de imagenes desde linea de comandos en un Mac local: el script `ask_ling.py` permite preguntas sobre una o varias imagenes sin salir del equipo, util para prototipado rapido de aplicaciones de vision por computador.
- Descripcion y resumen de video: la lectura a 2 fps con marcas temporales permite generar narraciones segundo a segundo de clips locales, por ejemplo para documentar grabaciones o auditar material audiovisual.
- OCR y reescritura de texto en imagenes: el ejemplo oficial de la model card reescribe todo el texto de una foto; aplica a digitalizacion de documentos y capturas en entornos sin conexion.
- Servidor compatible con OpenAI para texto e imagen: `mlx_lm.server` expone el modelo en `/v1` y admite `image_url`, lo que permite probar clientes y pipelines que usen el SDK de OpenAI de forma local.
- Prototipado de asistentes conversacionales multilingues: con ingles, chino y ruso, sirve para desarrollar y evaluar flujos de chat en esos idiomas antes de pasar a despliegue en nube.
- Investigacion y validacion de quantizacion: la conversion mixta 4/8/BF16 y los scripts de comprobacion (`check_model.py`, `convert_ling33.py`, que reporta unos 6 minutos en M3 Ultra) permiten estudiar el impacto de la precision por capa en un MoE de gran escala.
- Evaluacion de arquitecturas de atencion dispersa: al incluir las capas CSA con indexador por bloques y el clipping SwiGLU, el modelo proporciona un banco de pruebas real de estas tecnicas en hardware Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria: 512 GB de memoria unificada en Apple Silicon; los pesos ocupan 327 GB y con 16k tokens de contexto el pico medido es de 337 GB.
- Hardware probado: Mac Studio M3 Ultra con 512 GB. No cabe en Macs de 64, 128 o 192 GB unificada.
- Ajuste del sistema: elevar el limite de memoria de la GPU con `sudo sysctl iogpu.wired_limit_mb=480000` (macOS asigna por defecto ~75 % de la RAM; el ajuste se reinicia al arrancar).
- Software: `mlx` >= 0.32.5, `mlx-lm` desde git en el commit `c4c9c76`, copiando los dos ficheros de `mlx_lm_models/` (`bailing_moe_v3_vl.py` y `ling_vision.py`) al directorio `models` de mlx-lm. Para video, `opencv-python-headless`.
- Despliegue: `mlx_lm.server` para texto e imagen (no admite video); `ask_ling.py` para texto, imagen y video desde linea de comandos; API en Python con `load` y `generate`. LM Studio no esta soportado todavia porque el modelo no esta en mlx-lm upstream.
- GPU x86 (NVIDIA, AMD) o tecnicas CUDA: no aplican a esta conversion MLX; no se dispone de datos de latencia o throughput en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Formatos | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| it-academy/Ling-3.3-flash-MLX-4bit | 564B / 25B | No disponible (16k probados en memoria) | MLX safetensors 4/8-bit mixto (326,6 GB) | MIT | Apple Silicon, 512 GB unificada |
| inclusionAI/Ling-3.3-flash | 564B / 25B | No disponible | FP8 (~567 GB) | No disponible | Servidores con GPU de alta memoria |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es una conversion no oficial de la comunidad: la Academy of Information Technologies no tiene afiliacion con inclusionAI; no hay garantias de soporte ni de actualizaciones.
- Requiere hardware muy especifico: unicamente Mac con Apple Silicon y 512 GB de memoria unificada, con el riesgo de OOM si el contexto crece mas alla de lo medido (pico de 337 GB con 16k tokens).
- La capa MTP queda excluida, lo que impide tecnicas de decodificacion especulativa basadas en ese modulo.
- El video solo funciona mediante `ask_ling.py`; `mlx_lm.server` acepta unicamente imagenes.
- Requiere copiar manualmente dos ficheros de codigo en la instalacion de mlx-lm y una version concreta del commit `c4c9c76`; cambios en mlx-lm pueden romper la ejecucion.
- LM Studio y otras herramientas que dependen de mlx-lm upstream no estan soportadas en el momento de la publicacion.
- La plantilla de chat activa el razonamiento por defecto ("detailed thinking on"); sin `enable_thinking: false` las respuestas pueden ser mas largas y lentas de lo esperado.
- Riesgo de alucinacion en generacion libre y en OCR de imagenes de baja calidad: no se han publicado evaluaciones de fidelidad.
- Idiomas limitados a ingles, chino y ruso; el rendimiento en castellano no esta documentado.
- No se han publicado benchmarks; la calidad del modelo cuantizado respecto al FP8 original no esta medida numericamente.
- Licencia MIT en la conversion, pero la licencia y condiciones del modelo base deverian verificarse en inclusionAI/Ling-3.3-flash antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/it-academy/Ling-3.3-flash-MLX-4bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Version en ruso de la model card: README.ru.md (en el repositorio del modelo)
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm (commit `c4c9c76`)
- Academia de Tecnologias de la Informacion: https://ingacademy.ru/
