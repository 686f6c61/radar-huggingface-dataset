# brendanboyle/Inkling-2-Mini-Codex-MLX

## Resumen

Inkling-2-Mini-Codex-MLX es un adaptador LoRA empaquetado para MLX que porta a Apple Silicon el adaptador Codex de Harness Hub para el modelo base Inkling 2 Mini. Lo publica el usuario brendanboyle y no se trata de un modelo completo, sino de un conjunto de pesos de adaptación (53,5 MB en formato MLX-LM y 108,2 MB en formato empaquetado para oMLX) que se aplica sobre variantes ya cuantizadas de Inkling 2 Mini: la versión 4bit de mlx-community para MLX-LM y la versión oQ3e MTP para oMLX.

El adaptador está entrenado para un esfuerzo de razonamiento alto (reasoning effort high) y su función es dotar al modelo base de un comportamiento orientado a tareas de programación y llamadas a funciones estructuradas, en la línea del agente Codex de OpenAI. El repositorio conserva los 192 factores float32 originales del LoRA y el multiplicador de escala, de modo que la conversión desde los ficheros PEFT no altera el comportamiento del adaptador.

Su relevancia es práctica: permite ejecutar localmente en Mac con chip Apple un modelo de código con soporte de tool calling estructurado, sin depender de GPUs NVIDIA ni de servicios en la nube. El modelo base Inkling 2 Mini lo desarrolló Thinking Machines Lab y el adaptador original lo entrenó Harness Hub; esta ficha describe el port, no el modelo fundacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (Inkling 2 Mini); formato MLX |
| Parametros totales | No disponible (el adaptador tiene 192 tensores; el modelo base no declara recuento en la informacion disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base probada en 4bit (MLX-LM) y oQ3e con MTP (oMLX) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_config.json + adapters.safetensors); 53,5 MB MLX-LM, 108,2 MB oMLX empaquetado |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. Se aplica sobre Inkling 2 Mini, un transformer del que la informacion disponible no detalla numero de capas, dimensiones ni regimen de entrenamiento. El adaptador conserva 192 factores float32 y el multiplicador LoRA originales; en MLX-LM se cargan las 96 proyecciones sobre la base 4bit, y en oMLX se aplican las 56 proyecciones empaquetadas sobre la base oQ3e.

El adaptador original lo entreno Harness Hub sobre Inkling 2 Mini con un objetivo orientado a Codex y esfuerzo de razonamiento alto. Este repositorio solo realiza la conversion de formato (PEFT a MLX-LM y a oMLX) mediante los scripts `convert.py` y `convert_omlx.py`. No hay informacion disponible sobre volumen de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO en el adaptador.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo alto configurable mediante `reasoning_effort` en la plantilla de chat.
- Generacion y asistencia de codigo, heredada del entrenamiento tipo Codex del adaptador original.
- Llamadas a funciones estructuradas (tool calling): las pruebas de humo devolvieron la llamada estructurada esperada tanto en MLX-LM (Chat Completions) como en oMLX (endpoint Responses).
- Integracion con el endpoint OpenAI Responses en oMLX (`/v1/responses`), adecuado para flujos tipo Codex.
- Compatibilidad con servidores MLX-LM existentes mediante `--adapter-path`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo local en Mac: ejecutar el adaptador sobre Inkling 2 Mini 4bit con MLX-LM permite autocompletar, explicar y refactorizar codigo sin salir del equipo, aprovechando la memoria unificada de Apple Silicon.
- Agente de programacion con tool calling: gracias a la llamada estructurada verificada, se puede conectar a herramientas de edicion de ficheros, ejecucion de tests o control de versiones en un bucle multi-paso.
- Integracion con Codex mediante oMLX: usar el endpoint `/v1/responses` para que clientes compatibles con la API de OpenAI Responses apunten a un servidor local con el adaptador cargado.
- Prototipado de pipelines de CI en local: validar prompts y flujos de agente antes de desplegarlos en infraestructura mayor, usando la misma interfaz de chat.
- Evaluacion de adaptadores LoRA: el repositorio incluye ficheros de procedencia y validacion que sirven para reproducir conversiones y comprobar la carga de tensores en entornos MLX.
- Desarrollo en entornos sin GPU NVIDIA: equipos con chip Apple pueden servir el modelo con MLX-LM u oMLX, cubriendo pruebas de integracion de agentes de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas metricas aportadas son de compatibilidad de servicio: carga de 96 proyecciones y 192 tensores en la base 4bit con MLX-LM, aplicacion de 56 proyecciones empaquetadas en oQ3e con oMLX, y devolucion correcta de una llamada a funcion estructurada en ambas rutas. Los resultados a nivel de harness se remiten a la model card del adaptador original.

## Requisitos de hardware

- VRAM o memoria unificada: depende del modelo base; el adaptador anade solo 53,5 MB (MLX-LM) o 108,2 MB (oMLX) sobre la base cuantizada. No se especifica el consumo total de la base en la informacion disponible.
- GPU recomendadas: chips Apple Silicon con memoria unificada suficiente para la base 4bit u oQ3e; no se documentan requisitos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en equipos Apple Silicon, que es el objetivo del port; no hay datos para GPU discrete de consumo.
- Despliegue: servidor MLX-LM (`mlx_lm.server` con `--adapter-path`) y oMLX 0.8.4 con Lightning MTP desactivado en la prueba de humo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-Codex-MLX (este) | Adaptador LoRA MLX | Inkling 2 Mini | 4bit / oQ3e | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| harness-hub/Inkling-2-Mini-codex-adapted | Adaptador LoRA PEFT original | Inkling 2 Mini | Segun base | No disponible | No disponible | Hugging Face |
| mlx-community/Inkling-2-Mini-4bit | Modelo base cuantizado | Inkling 2 Mini | 4bit | No disponible | No disponible | Hugging Face |
| mlx-community/Inkling-2-Mini-oQ3e-mtp | Modelo base cuantizado con MTP | Inkling 2 Mini | oQ3e | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: requiere descargar y cargar una base compatible (Inkling 2 Mini 4bit para MLX-LM u oQ3e MTP para oMLX).
- Las pruebas realizadas son de compatibilidad de servicio (carga de tensores y una llamada a funcion estructurada), no evaluaciones de calidad de codigo ni de razonamiento.
- El adaptador esta ajustado a `reasoning_effort: high`; no se documenta su comportamiento con otros niveles.
- No hay informacion sobre sesgos, tasas de alucinacion ni cobertura idiomatica.
- El uso queda sujeto, ademas de a Apache 2.0, a la politica de uso aceptable del modelo de Thinking Machines enlazada en el repositorio.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia de uso en produccion.
- La fecha de creacion indicada (2026-12-03) y el tamano del repo (0,2 GB) deben interpretarse con cautela al planificar despliegues.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/brendanboyle/Inkling-2-Mini-Codex-MLX
- Adaptador original de Harness Hub: https://huggingface.co/harness-hub/Inkling-2-Mini-codex-adapted
- Base MLX-LM 4bit: https://huggingface.co/mlx-community/Inkling-2-Mini-4bit/tree/9c0e2960609ba7cb40daf92c6f7bf8ed56e1dd62
- Base oMLX oQ3e MTP: https://huggingface.co/mlx-community/Inkling-2-Mini-oQ3e-mtp/tree/5552e32ec7a50fa8e9b0bfe2002aab72f8b78975
- Pull request de oMLX con ajustes de adaptador: https://github.com/jundot/omlx/pull/5449
- Politica de uso aceptable de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
- Validacion: validation.json (en el repositorio)
- Procedencia MLX-LM: provenance.json (en el repositorio)
- Procedencia oMLX: omlx/provenance.json (en el repositorio)
