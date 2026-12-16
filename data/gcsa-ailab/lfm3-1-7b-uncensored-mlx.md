# GCSA-AiLab/LFM3-1.7B-Uncensored-MLX

## Resumen

LFM3-1.7B-Uncensored-MLX es una variante comunitaria del modelo LiquidAI/LFM3-1.7B, publicada por GCSA-AiLab y orientada a despliegue en el borde (edge deployment). Se trata de un derivado que aplica modificaciones del estilo Abliterix sobre las proyecciones de atencion del modelo base, con el objetivo declarado de alterar el comportamiento de rechazo (refusal) del modelo original. El resultado se distribuye en formato MLX, es decir, optimizado para ejecucion en Apple Silicon mediante el framework MLX.

El modelo se presenta como una coleccion de precisiones (4-bit, 6-bit, 8-bit y BF16) en repositorios separados, con un repositorio agregado de 7,7 GB que agrupa todas las variantes. La model card indica que los cambios pueden afectar al comportamiento de rechazo y a las salvaguardas, y recomienda validar el formato exacto en la tarea concreta antes de su uso. El modelo base pertenece a la familia LFM3 de LiquidAI, disenada para despliegue eficiente en dispositivos con recursos limitados.

La relevancia de esta ficha reside en que documenta una modificacion no oficial de un modelo pequeno (1,7B) con licencia abierta, lo que plantea cuestiones practicas sobre licencias derivadas, seguridad y reproducibilidad en entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivado de LiquidAI/LFM3-1.7B; la model card no detalla la arquitectura interna) |
| Parametros totales | 1,7B (segun el nombre del modelo y el modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit, 6-bit, 8-bit y BF16 (variantes MLX publicadas en repositorios separados) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | lfm-open-license-v1.0 (etiquetada como "other") |
| Formato de pesos | MLX (safetensors; tags: safetensors, 4-bit) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo base LiquidAI/LFM3-1.7B ni sobre el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo unico que se indica es que se trata de un derivado comunitario con "cambios de Abliterix en las proyecciones de atencion", una tecnica de edicion de pesos que busca modificar direcciones en las proyecciones de atencion para alterar el comportamiento de rechazo sin reentrenamiento completo.

No se dispone de informacion sobre innovaciones tecnicas adicionales, datos de entrenamiento ni detalles del procedimiento de abliteracion aplicado (por ejemplo, que capas o proyecciones concretas se modificaron, ni que dataset de calibracion se utilizo). Tampoco se especifica si el modelo conserva las capacidades del base tras la edicion.

## Capacidades

- Generacion de texto conversacional (pipeline: text-generation, tag: conversational).
- Soporte multilingue limitado a chino e ingles.
- Despliegue en el borde (edge-deployment) mediante MLX en Apple Silicon.
- Comportamiento de rechazo alterado respecto al modelo base (efecto declarado de la edicion Abliterix).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No se documentan capacidades de codigo ni matematicas mas alla de las inherentes al modelo base, que no se detallan.

## Casos de uso

- Prototipado local en Apple Silicon: el modelo en formato MLX 4-bit puede ejecutarse en Macs con Apple Silicon para experimentar con generacion de texto conversacional sin depender de la nube, gracias a su tamano de 1,7B parametros.
- Investigacion sobre edicion de modelos: util para estudiar el efecto de la tecnica Abliterix en las proyecciones de atencion y comparar el comportamiento de rechazo frente al modelo base LiquidAI/LFM3-1.7B.
- Evaluacion de seguridad y alineacion: sirve como caso de estudio para medir como la abliteracion afecta a las salvaguardas y al comportamiento de rechazo en un modelo pequeno.
- Generacion de texto en chino e ingles en entornos con recursos limitados: adecuado para tareas de generacion conversacional en dispositivos con poca memoria, usando las variantes 4-bit o 6-bit.
- Experimentos de cuantizacion comparativa: la coleccion de precisiones (4/6/8-bit y BF16) permite comparar calidad y rendimiento entre niveles de cuantizacion MLX en una misma tarea.
- Educacion y demos: modelo ligero para talleres o demostraciones sobre despliegue local de LLM en macOS con MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa basada en el tamano de 1,7B parametros, las variantes 4-bit ocuparian del orden de 1-2 GB y las BF16 del orden de 3-4 GB, pero la model card no confirma estas cifras.
- GPU recomendadas: no disponible. El formato MLX esta orientado a Apple Silicon (chips M1/M2/M3/M4), no a GPU NVIDIA.
- Compatibilidad con GPU de consumo: disenado para ejecucion en Apple Silicon; no se documenta soporte para RTX 4090 u otras GPU NVIDIA en esta variante MLX.
- Opciones de despliegue: framework MLX (Apple). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en esta variante.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GCSA-AiLab/LFM3-1.7B-Uncensored-MLX | 1,7B | No disponible | lfm-open-license-v1.0 | MLX (4/6/8-bit, BF16) | Derivado comunitario con edicion Abliterix |
| LiquidAI/LFM3-1.7B | 1,7B | No disponible | lfm-open-license-v1.0 | No disponible | Modelo base oficial |
| GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-4bit | 1,7B | No disponible | lfm-open-license-v1.0 | MLX 4-bit | Variante dedicada 4-bit del mismo derivado |

No se dispone de datos de rendimiento para comparar numericamente con alternativas de la misma categoria.

## Limitaciones y advertencias

- La edicion Abliterix puede afectar al comportamiento de rechazo y a las salvaguardas del modelo; la propia model card recomienda validar el formato exacto en la tarea antes de usarlo.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados.
- Soporte idiomatico limitado a chino e ingles; no se documenta espanol.
- La licencia lfm-open-license-v1.0 (etiquetada como "other") impone condiciones que deben revisarse antes de uso comercial; no se detallan en la informacion disponible.
- Al ser un derivado comunitario no oficial, no cuenta con el respaldo de LiquidAI y su reproducibilidad y mantenimiento no estan garantizados.
- La longitud de contexto no esta documentada, lo que limita la planificacion de aplicaciones que dependan de ventanas largas.
- El formato MLX restringe el despliegue a entornos Apple Silicon; no hay pesos GGUF ni safetensors estandar para otros runtimes en esta variante.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Variante MLX 4-bit: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-8bit
- Variante MLX BF16: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-BF16
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX/blob/main/docs/en.md
- Notas tecnicas (ingles): https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX/blob/main/docs/technical-en.md
- Notas tecnicas (chino simplificado): https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX/blob/main/docs/technical-zh-CN.md
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX/blob/main/LICENSE
- Archivos del repositorio: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX/tree/main
