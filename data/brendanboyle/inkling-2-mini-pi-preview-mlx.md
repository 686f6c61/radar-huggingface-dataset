# brendanboyle/Inkling-2-Mini-Pi-Preview-MLX

## Resumen

Inkling 2 Mini Pi Preview MLX es un adaptador LoRA empaquetado para MLX y oMLX que porta el adaptador Pi preview de Harness Hub sobre el modelo base Inkling 2 Mini, desarrollado por Thinking Machines Lab. El repositorio lo publica brendanboyle y contiene dos variantes del mismo adaptador: una en formato MLX-LM en la raíz del repositorio (53,5 MB) y otra empaquetada para oMLX en la carpeta `omlx/` (108,2 MB). Ambas conservan los 192 factores float32 originales y el multiplicador LoRA del adaptador de origen.

El adaptador está pensado para funcionar con esfuerzo de razonamiento "none", es decir, desactiva el modo de razonamiento extendido que el modelo base activa por defecto (que es "high"). Por tanto, su función práctica es convertir a Inkling 2 Mini en un modelo de respuesta directa y de baja latencia, sin cadenas de pensamiento largas, algo útil en entornos de producción donde prima el coste por token y el tiempo de respuesta.

La relevancia de esta ficha es doble: por un lado documenta un adaptador concreto de un modelo reciente de Thinking Machines Lab; por otro, sirve de ejemplo de un patrón de distribución (adaptadores LoRA portados a MLX para Apple Silicon) que está creciendo en el ecosistema local. El repo tiene 0,2 GB y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | adaptador LoRA (PEFT) sobre transformer Inkling 2 Mini; formato MLX |
| Parametros totales | no disponible (el adaptador tiene 192 tensores; el modelo base no se especifica en el repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | el adaptador se sirve sobre bases cuantizadas: 4-bit (`mlx-community/Inkling-2-Mini-4bit`) y oQ3e (`mlx-community/Inkling-2-Mini-oQ3e-mtp`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con aviso de la politica de uso aceptable de Thinking Machines) |
| Formato de pesos | safetensors (`adapters.safetensors` para MLX-LM y `adapters.safetensors` empaquetado para oMLX) |
| Tamano del adaptador | 53,5 MB (MLX-LM) / 108,2 MB (oMLX empaquetado) |
| Rango LoRA | 192 factores float32 originales, con multiplicador LoRA |
| Proyecciones afectadas | 96 en MLX-LM; 56 empaquetadas en oMLX |
| Libreria | mlx (MLX-LM), oMLX 0.8.4 probado |

## Arquitectura y entrenamiento

El repositorio no entrena nada: es una conversión de pesos. El adaptador original lo entrenó Harness Hub (modelo `harness-hub/Inkling-2-Mini-pi-adapted-preview`) y este repo lo traduce al formato que consumen MLX-LM y oMLX. La conversión se reproduce con los scripts `convert.py` (para MLX-LM) y `convert_omlx.py` (para oMLX) a partir de los ficheros PEFT originales, con el comando `uv run --no-sync python convert.py --source pi-preview dist/adapter`.

El adaptador opera sobre el modelo base Inkling 2 Mini de Thinking Machines Lab. La model card no detalla la arquitectura interna del base (número de capas, dimensión, atención, etc.), solo que es un transformer de generación de texto con un modo de razonamiento configurable mediante `reasoning_effort`. El adaptador Pi preview está calibrado para el valor `none` de ese parámetro; si se deja el valor por defecto (`high`), el adaptador no se comporta como se espera. La validación incluida en el repo es de compatibilidad de serving, no de calidad: el cargador MLX-LM cargó las 96 proyecciones y los 192 tensores sobre la base 4-bit fijada, y oMLX aplicó las 56 proyecciones empaquetadas sobre oQ3e; ambos servidores devolvieron la llamada a función estructurada esperada en una prueba de humo.

## Capacidades

- Generación de texto condicionada por el adaptador Pi preview, con esfuerzo de razonamiento desactivado (`reasoning_effort: none`).
- Llamada a funciones estructurada (function calling): la prueba de humo del repo verifica que el modelo devuelve una llamada a función con formato correcto tanto en MLX-LM como en oMLX.
- Compatibilidad con Chat Completions en ambos servidores (MLX-LM y oMLX).
- Ejecución local en Apple Silicon mediante MLX y oMLX.
- Capacidades multilingües, de código, matemáticas o visión: no disponibles en la información del repo (dependen del modelo base, no documentado aquí).

## Casos de uso

- Asistente local de baja latencia en Mac: al fijar `reasoning_effort` a `none`, el modelo responde sin cadenas de pensamiento largas, lo que reduce el tiempo hasta el primer token y el coste por consulta en un portátil con Apple Silicon.
- Automatización de llamadas a herramientas en flujos locales: el adaptador conserva la capacidad de function calling verificada en la prueba de humo, por lo que sirve para agentes que invocan APIs o scripts del sistema desde un equipo de desarrollo.
- Prototipado de pipelines de agentes en MLX: el adaptador se integra con `mlx_lm.server` y `--adapter-path`, lo que permite montar un endpoint compatible con Chat Completions en local sin GPU dedicada.
- Evaluación de adaptadores LoRA en Apple Silicon: el repo incluye ficheros de procedencia (`provenance.json`, `omlx/provenance.json`) y `validation.json`, útiles para reproducir y auditar la conversión de PEFT a MLX.
- Despliegue en oMLX con base cuantizada oQ3e: pensado para entornos con memoria unificada limitada, donde la base oQ3e reduce el peso del modelo y el adaptador empaquetado se carga desde la configuración avanzada del modelo.
- Integración en herramientas de desarrollo tipo CLI o editor: un modelo local sin razonamiento extendido encaja en asistentes de autocompletado o revisión de código donde la latencia importa más que la profundidad de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repo solo documenta pruebas de compatibilidad de serving (carga de tensores y respuesta de function calling correcta), no métricas de calidad como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM: no disponible para el adaptador en sí (53,5 MB / 108,2 MB); el consumo real lo determina el modelo base cuantizado.
- Bases probadas: `mlx-community/Inkling-2-Mini-4bit` (revisión `9c0e2960...`) para MLX-LM y `mlx-community/Inkling-2-Mini-oQ3e-mtp` (revisión `5552e32e...`) para oMLX.
- Hardware objetivo: Apple Silicon (el repo está etiquetado `apple-silicon` y usa MLX); no se documentan requisitos para GPU NVIDIA.
- GPU recomendadas: no disponible. Por el formato (MLX), el despliegue natural es en Mac con memoria unificada; no se indica compatibilidad con A100, H100 ni RTX 4090.
- Despliegue: `mlx_lm.server --model  --adapter-path <adapter> --chat-template-args '{"reasoning_effort":"none"}'`; o bien oMLX 0.8.4 con Lightning MTP desactivado y el adaptador seleccionado en Model Settings → Advanced.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkling 2 Mini Pi Preview MLX (este repo) | adaptador LoRA sobre Inkling 2 Mini | no disponible | Apache 2.0 | Port a MLX/oMLX, razonamiento desactivado |
| harness-hub/Inkling-2-Mini-pi-adapted-preview | adaptador LoRA original (PEFT) | no disponible | no disponible en esta ficha | Origen del que se deriva este repo |
| mlx-community/Inkling-2-Mini-4bit | modelo base cuantizado 4-bit | no disponible | no disponible en esta ficha | Base probada para MLX-LM |
| mlx-community/Inkling-2-Mini-oQ3e-mtp | modelo base cuantizado oQ3e | no disponible | no disponible en esta ficha | Base probada para oMLX |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está calibrado para `reasoning_effort: none`. Si se deja el valor por defecto del base (`high`), el comportamiento no es el previsto.
- Es un adaptador, no un modelo completo: requiere descargar una base cuantizada compatible y fijar la revisión concreta probada para reproducir los resultados.
- Solo se ha validado en MLX-LM y oMLX 0.8.4 sobre Apple Silicon; no hay evidencia de funcionamiento en vLLM, llama.cpp, TGI ni GPU NVIDIA.
- La prueba de humo es de compatibilidad de serving, no de calidad; no hay benchmarks que respalden mejoras frente al base.
- Sesgos, riesgo de alucinación y limitaciones idiomáticas: no documentados en el repo; dependen del modelo base Inkling 2 Mini.
- Licencia Apache 2.0 para el adaptador, pero el aviso remite a la política de uso aceptable de Thinking Machines Lab, que puede imponer restricciones adicionales al uso del modelo base.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco contrastado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/brendanboyle/Inkling-2-Mini-Pi-Preview-MLX
- Adaptador original de Harness Hub: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted-preview
- Base MLX-LM 4-bit: https://huggingface.co/mlx-community/Inkling-2-Mini-4bit/tree/9c0e2960609ba7cb40daf92c6f7bf8ed56e1dd62
- Base oMLX oQ3e MTP: https://huggingface.co/mlx-community/Inkling-2-Mini-oQ3e-mtp/tree/5552e32ec7a50fa8e9b0bfe2002aab72f8b78975
- PR de oMLX con la configuración del adaptador: https://github.com/jundot/omlx/pull/5449
- Política de uso aceptable de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
- Validación: `validation.json` en el repositorio
- Procedencia MLX-LM: `provenance.json` en el repositorio
- Procedencia oMLX: `omlx/provenance.json` en el repositorio
