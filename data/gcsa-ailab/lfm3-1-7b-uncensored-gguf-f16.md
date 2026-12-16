# GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-F16

## Resumen

LFM3-1.7B-Uncensored-GGUF-F16 es una cuantizacion en formato GGUF de precision F16 del modelo LiquidAI/LFM3-1.7B, publicada por el usuario GCSA-AiLab. Se trata de una variante "uncensored" (etiquetada con el termino abliterix, asociado a tecnicas de abliteracion que eliminan direcciones de rechazo del modelo) orientada a despliegue en el borde (edge-deployment) y a generacion de texto conversacional. El modelo base es un transformer de 1.728.801.600 parametros desarrollado por LiquidAI.

El repositorio contiene unicamente un archivo GGUF en F16 (`LFM3-F16.gguf`, aproximadamente 3,229 GiB), lo que simplifica la distribucion y permite su uso en runtimes compatibles con GGUF que incluyan soporte explicito para la arquitectura LFM3. La model card advierte de que las modificaciones en el comportamiento de rechazo pueden debilitar las salvaguardas del modelo original, por lo que su uso en produccion exige evaluacion propia de calidad y seguridad.

La relevancia de esta ficha radica en que documenta una variante derivada de un modelo pequeno de LiquidAI, con licencia LFM Open License v1.0, pensada para entornos con recursos limitados y con soporte declarado para chino e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LFM3, modelo base LiquidAI/LFM3-1.7B); detalles internos no disponibles |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (unica variante incluida en este repositorio) |
| Idiomas soportados | zh, en |
| Licencia | lfm-open-license-v1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (`LFM3-F16.gguf`, ~3,229 GiB) |

## Arquitectura y entrenamiento

El modelo es una derivacion del modelo base LiquidAI/LFM3-1.7B, de 1.728.801.600 parametros. La informacion disponible no detalla la arquitectura interna mas alla de la familia LFM3 ni describe el proceso de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO). Tampoco se documenta el procedimiento exacto de la modificacion "uncensored"/abliterix aplicada sobre el modelo base.

La model card indica que la evaluacion de origen corresponde al modelo BF16 original y recomienda verificar la exportacion concreta (en este caso, F16 GGUF) sobre las tareas propias del usuario. Se requiere un runtime de texto con soporte explicito para LFM3.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Capacidades multilingues limitadas a chino (zh) e ingles (en) segun los metadatos.
- Despliegue en el borde (edge-deployment) gracias al formato GGUF y al tamano reducido.
- Comportamiento de rechazo modificado respecto al modelo base (variante "uncensored").
- No se documentan capacidades de vision, audio, tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Generacion de texto en dispositivos con recursos limitados: el modelo, en F16 GGUF, ocupa aproximadamente 3,229 GiB en disco y puede ejecutarse en runtimes GGUF con soporte LFM3, lo que lo hace apto para portatiles y equipos de borde.
- Prototipado conversacional en chino e ingles: su soporte declarado para ambos idiomas permite construir asistentes de chat basicos en esas dos lenguas.
- Experimentacion con tecnicas de abliteracion: investigadores interesados en estudiar como cambia el comportamiento de rechazo respecto al modelo base pueden comparar esta variante con LiquidAI/LFM3-1.7B.
- Evaluacion comparativa de cuantizaciones: al ser una exportacion F16, sirve como referencia de precision frente a futuras cuantizaciones de menor numero de bits del mismo modelo.
- Despliegue local en entornos sin GPU dedicada: el formato GGUF permite usar backends de CPU, aunque la model card exige soporte explicito de LFM3.
- Filtrado y generacion de contenido en pipelines internos: util en escenarios donde se necesita un modelo pequeno y con menos restricciones de rechazo, siempre bajo evaluacion de seguridad propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el archivo F16 ocupa aproximadamente 3,229 GiB en disco, por lo que se requiere al menos esa cantidad de memoria (mas overhead del runtime).
- GPU recomendadas: no disponibles; el tag edge-deployment sugiere hardware modesto.
- Cabe en GPU de consumo: no se especifica; con ~3,2 GiB de pesos en F16 es plausible en GPUs con al menos 4-6 GB de VRAM, aunque no hay confirmacion en la informacion proporcionada.
- Opciones de despliegue: runtimes GGUF con soporte explicito para LFM3 (la model card menciona oMLX); no se confirman vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-1.7B-Uncensored-GGUF-F16 (este) | 1.728.801.600 | no disponible | lfm-open-license-v1.0 | GGUF F16, repo GCSA-AiLab |
| LiquidAI/LFM3-1.7B (base) | 1.728.801.600 | no disponible | lfm-open-license-v1.0 | Hugging Face, LiquidAI |
| Otras variantes LFM3-1.7B GGUF | no disponible | no disponible | lfm-open-license-v1.0 | repo GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La modificacion "uncensored" puede debilitar las salvaguardas del modelo base; la model card recomienda revisar la calidad y seguridad de las salidas para la tarea concreta.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados.
- Soporte linguistico limitado a chino e ingles; no se declara espanol.
- La licencia lfm-open-license-v1.0 ("other") impone condiciones propias; es necesario revisar el archivo LICENSE antes de uso comercial y conservar avisos de licencia, copyright y atribucion al redistribuir.
- La evaluacion de origen corresponde al modelo BF16 original, no a esta exportacion F16 GGUF; el rendimiento real de esta variante debe verificarse.
- Se requiere un runtime con soporte explicito para LFM3; una descarga correcta no garantiza que el backend pueda ejecutar el modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso publico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-F16
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-F16/blob/main/LICENSE
- Repositorio relacionado (variantes GGUF): https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-F16/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-F16/blob/main/docs/zh-CN.md
