# brendanboyle/Inkling-2-Mini-Hermes-MLX

## Resumen

Inkling-2-Mini-Hermes-MLX es un adaptador LoRA portado de forma independiente por brendanboyle para el modelo base Inkling 2 Mini de Thinking Machines Lab. El adaptador original fue entrenado por Harness Hub sobre el modelo Hermes-adapted de Inkling 2 Mini con esfuerzo de razonamiento alto, y este repositorio ofrece una conversión del mismo a dos formatos compatibles con el ecosistema Apple Silicon: MLX-LM (adaptador de 53,5 MB en la raíz del repositorio) y oMLX (adaptador empaquetado de 108,2 MB en la carpeta `omlx/`).

El propósito del modelo es dotar al modelo base Inkling 2 Mini de capacidades de agente Hermes, es decir, ejecución de llamadas a funciones estructuradas y razonamiento multi-paso orientado a tareas, manteniendo el esfuerzo de razonamiento en nivel alto. Al ser un adaptador y no un modelo completo, su utilidad depende enteramente del modelo base sobre el que se aplica, que en este caso es una cuantización de 4 bits (MLX-LM) u oQ3e con MTP (oMLX).

La relevancia de esta ficha radica en que ejemplifica el patrón de distribución de adaptadores LoRA para inferencia local en hardware Apple: pesos ligeros, base cuantizada y compatibilidad con servidores OpenAI-compatibles. No obstante, la información pública sobre el modelo base (arquitectura, parámetros, contexto, benchmarks) no está disponible en la documentación proporcionada, por lo que muchos campos de esta ficha se marcan explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base Inkling 2 Mini; arquitectura del base no disponible |
| Parametros totales | No disponible (adaptador: 192 tensores, 96 proyecciones en MLX-LM; 56 proyecciones empaquetadas en oMLX) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base probado en 4 bits (MLX-LM) y oQ3e con MTP (oMLX); adaptador en float32 (192 factores originales) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador MLX-LM y adaptador empaquetado oMLX) |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador LoRA, no un modelo completo. El adaptador original fue entrenado por Harness Hub sobre `harness-hub/Inkling-2-Mini-hermes-adapted` con esfuerzo de razonamiento alto y posteriormente portado por brendanboyle a dos formatos: MLX-LM (53,5 MB, 192 tensores float32, 96 proyecciones) y oMLX (108,2 MB, 56 proyecciones empaquetadas). Ambos formatos preservan los 192 factores float32 originales y el multiplicador LoRA del adaptador de origen.

La conversión se realizó mediante scripts `convert.py` y `convert_omlx.py` a partir de los ficheros PEFT fijados. La validación reportada incluye la carga correcta de los 96/192 tensores en MLX-LM sobre la base de 4 bits fijada y de las 56 proyecciones empaquetadas en oMLX sobre la base oQ3e. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el adaptador original, más allá de que el modelo base fue creado por Thinking Machines Lab.

## Capacidades

- Generación de texto condicionada por el adaptador Hermes sobre el modelo base Inkling 2 Mini.
- Ejecución de llamadas a funciones estructuradas (function calling) mediante el proveedor Chat Completions compatible con OpenAI de Hermes Agent.
- Razonamiento multi-paso orientado a agentes, con esfuerzo de razonamiento configurado en `high`.
- Integración con servidores MLX-LM (`mlx_lm.server`) y oMLX mediante `--adapter-path` y selección de adaptador en la interfaz.
- Compatibilidad con plantillas de chat que aceptan el argumento `reasoning_effort` (etiquetas think gestionadas por la plantilla del base).
- Capacidades multilingües: no disponibles.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Agentes locales en Apple Silicon: el adaptador se carga sobre una base cuantizada de 4 bits u oQ3e en un Mac con MLX-LM u oMLX, permitiendo ejecutar un agente Hermes con llamadas a funciones sin salir del equipo.
- Automatización de tareas con tool calling: al conservar el comportamiento Hermes del adaptador original, el modelo puede emitir llamadas estructuradas a herramientas en flujos de Chat Completions, integrándose en orquestadores de agentes que esperan ese formato.
- Prototipado de pipelines de agentes en local: útil para desarrolladores que quieren validar la lógica de un agente antes de desplegarlo en infraestructura con el modelo completo o con otro proveedor.
- Evaluación de adaptadores LoRA en producción: sirve como caso de referencia para medir la viabilidad de distribuir adaptadores ligeros (53,5 MB) en lugar de modelos completos en entornos con ancho de banda limitado.
- Servidores OpenAI-compatibles autoalojados: el adaptador puede servirse con `mlx_lm.server` en el puerto configurado y consumirse desde clientes que hablan Chat Completions, útil en entornos de desarrollo internos.
- Reproducción de experimentos: los ficheros `pyproject.toml`, `uv.lock`, `validation.json` y los de procedencia permiten reproducir el servidor probado y verificar la conversión desde los ficheros PEFT fijados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta comprobaciones de compatibilidad de servicio (carga de tensores y devolución de una llamada a función estructurada esperada en una prueba de humo), no métricas de calidad.

## Requisitos de hardware

- VRAM/unified memory: depende del modelo base, no del adaptador. El adaptador MLX-LM ocupa 53,5 MB y el empaquetado oMLX 108,2 MB; la base de 4 bits u oQ3e requiere memoria adicional no especificada en la información disponible.
- GPU recomendadas: Apple Silicon (MLX y oMLX están diseñados para chips Apple); no se documentan requisitos para GPU NVIDIA.
- ¿Cabe en GPU de consumo? El adaptador es ligero, pero la viabilidad depende de la base cuantizada; no se dispone de cifras de memoria del base.
- Opciones de despliegue: `mlx_lm.server` con `--adapter-path` y argumento de plantilla `{"reasoning_effort":"high"}`; oMLX 0.8.4 con Lightning MTP desactivado y selección del adaptador en Model Settings → Advanced.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Hermes-MLX (este) | Adaptador LoRA para MLX/oMLX | No disponible (adaptador 53,5/108,2 MB) | No disponible | Apache 2.0 | Hugging Face |
| harness-hub/Inkling-2-Mini-hermes-adapted | Adaptador LoRA original (PEFT) | No disponible | No disponible | No disponible | Hugging Face |
| mlx-community/Inkling-2-Mini-4bit | Modelo base cuantizado 4 bits | No disponible | No disponible | No disponible | Hugging Face |
| mlx-community/Inkling-2-Mini-oQ3e-mtp | Modelo base cuantizado oQ3e con MTP | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: sin el modelo base correcto (4 bits para MLX-LM u oQ3e para oMLX) no es funcional.
- Las bases están fijadas a revisiones concretas (`9c0e296...` para 4 bits y `5552e32...` para oQ3e); usar otras revisiones puede romper la compatibilidad.
- El esfuerzo de razonamiento debe mantenerse en `high`; otros valores no están validados.
- En oMLX se probó con Lightning MTP desactivado; el comportamiento con MTP activo no está documentado.
- Las comprobaciones reportadas son de compatibilidad de servicio, no de calidad de las respuestas; no hay benchmarks que respalden el rendimiento del adaptador.
- Sesgos, riesgo de alucinación y limitaciones idiomáticas del modelo base: no disponibles.
- La licencia del adaptador es Apache 2.0, pero el uso del modelo base está sujeto a la política de uso aceptable de Thinking Machines Lab, que puede imponer restricciones adicionales al uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/brendanboyle/Inkling-2-Mini-Hermes-MLX
- Adaptador original de Harness Hub: https://huggingface.co/harness-hub/Inkling-2-Mini-hermes-adapted
- Base MLX-LM de 4 bits: https://huggingface.co/mlx-community/Inkling-2-Mini-4bit/tree/9c0e2960609ba7cb40daf92c6f7bf8ed56e1dd62
- Base oQ3e MTP: https://huggingface.co/mlx-community/Inkling-2-Mini-oQ3e-mtp/tree/5552e32ec7a50fa8e9b0bfe2002aab72f8b78975
- Pull request de ajustes de adaptador en oMLX: https://github.com/jundot/omlx/pull/5449
- Política de uso aceptable de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
