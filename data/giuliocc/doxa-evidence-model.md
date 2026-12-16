# Giuliocc/doxa-evidence-model

## Resumen

`Giuliocc/doxa-evidence-model` es un modelo experimental de clasificación de texto en inglés desarrollado por Giuliocc como parte del proyecto TACITUS, donde ocupa el rol de `research-baseline`. Su tarea nativa es `claim_presentation`, es decir, clasificar cómo se presenta una afirmación en un discurso político, no verificar su veracidad. El modelo se distribuye con licencia Apache 2.0 y está etiquetado con los tags `political-discourse`, `text-classification` y `experimental`.

La información pública no especifica arquitectura, número de parámetros ni longitud de contexto. El artefacto de inferencia se carga localmente mediante un SDK propio (`PortableModel` sobre `model.json`) y un manifiesto de tarea (`portfolio-task.json`) con hashes fijados, lo que sugiere un modelo ligero y determinista orientado a investigación reproducible más que a despliegue productivo. El autor restringe explícitamente su uso: no debe emplearse para verificación factual, puntuación de verdad, porcentajes de sesgo político ni certificación de neutralidad.

Su relevancia actual es metodológica: forma parte de una infraestructura de evaluación con contratos de procedencia, revisión humana separada de las predicciones y un registro de revisores que arranca vacío. Es un ejemplo de baseline de investigación con límites de alcance documentados, no un clasificador listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.json` (artefacto de inferencia propio del SDK `PortableModel`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura del modelo, el número de parámetros, el volumen de tokens de entrenamiento ni si se aplicaron técnicas de ajuste como RLHF o DPO. El artefacto se carga mediante `PortableModel(f"{path}/model.json")`, una interfaz propia del proyecto DOXA/TACITUS que expone un método `predict(claim, quote)` y devuelve la etiqueta nativa `claim_presentation`.

El modelo se enmarca en la "DOXA Methods foundation", que aporta un sobre común de petición/resultado, un cargador de activos con commit exacto y esquemas verificados de fuente y revisor. El manifiesto de tarea fija el artefacto de inferencia y los hashes esperados, y se ejecuta con el SDK de Methods mediante `doxa portfolio fetch` y `doxa portfolio run`. La documentación indica que la actualización descrita cambia documentación y contratos, no los parámetros aprendidos. El estado de portafolio registrado es `development_preview`.

## Capacidades

- Clasificación de texto en inglés sobre la tarea nativa `claim_presentation`, que evalúa la presentación de una afirmación a partir de un par (afirmación, cita).
- Recibe dos entradas: una afirmación (por ejemplo, "The assistance grant paid the invoices.") y una cita extraída (por ejemplo, "Quotation from the director's statement.").
- La cita extraída se trata como una señal candidata (`candidate cue`), no como verificación factual.
- Ejecución local mediante SDK propio; el texto del documento permanece en local.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento según la información disponible.
- Multilingüe: no; solo inglés.

## Casos de uso

- Investigación sobre discurso político: usar el modelo como baseline reproducible para clasificar la presentación de afirmaciones en corpus de discurso político, comparando predicciones frente a juicios de fuente y revisión humana separados.
- Evaluación metodológica de contratos de procedencia: integrar el modelo en el pipeline DOXA/TACITUS con `doxa portfolio fetch` y `doxa portfolio run` para validar hashes, esquemas de fuente y revisor, y trazabilidad de commit exacto.
- Conjuntos de desafío en desarrollo: emplear las plantillas ficticias de desarrollo y los pares de desafío (donde ambos aciertan solo 1/8) para calibrar expectativas de rendimiento antes de construir un nuevo conjunto de evaluación.
- Análisis de citas candidatas: extraer citas de documentos y clasificar su presentación como señal preliminar que luego un revisor humano valida, manteniendo separadas predicción y revisión.
- Docencia y formación en evaluación de IA: ilustrar buenas prácticas de baseline experimental con límites de alcance explícitos, registro de revisores vacío y prohibición de certificar neutralidad.
- Prototipado de investigación local: ejecutar inferencia sin servicios alojados, manteniendo el texto sensible en local y fijando la revisión `840f28fbbccc39f835fc4ad66db9a5d6db73f5c7` para reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica mencionada es que, en los pares de desafío, ambos aciertan 1/8, lo que refleja el bajo rendimiento del baseline en ese conjunto de desarrollo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto es un `model.json` cargado por un SDK local, sin datos de tamaño.
- GPU recomendadas: no disponible; no se documenta requisito de GPU.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: SDK local `PortableModel` del proyecto DOXA/TACITUS; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Uso prohibido para verificación de afirmaciones en producción o puntuación de verdad factual.
- No debe usarse para informar probabilidades calibradas ni afirmaciones de precisión revisadas por humanos de forma independiente.
- No debe emplearse para porcentajes de sesgo político, inferencia de ideología de autor ni certificación de neutralidad.
- No sustituye a la verificación de evidencia relativa a la fuente (`doxa-evidence-verifier`).
- No desplegar sobre formulaciones del mundo real no familiares sin un nuevo conjunto de desafío evaluado.
- Solo inglés; sin soporte multilingüe documentado.
- Estado `development_preview` y rol `research-baseline`: plantillas de desarrollo ficticias y rendimiento bajo en pares de desafío (1/8).
- La cita extraída es una señal candidata, no verificación factual.
- El registro de nuevos revisores de producción arranca vacío; juicios de fuente, predicciones y revisión humana permanecen separados.
- Licencia Apache 2.0 permite uso comercial, pero las restricciones de alcance del autor siguen aplicando como advertencias de uso responsable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Giuliocc/doxa-evidence-model
- Dataset DOXA Methods foundation: https://huggingface.co/datasets/Giuliocc/doxa-methods
- Guía de fundamentos de investigación (Space DOXA Lab): https://huggingface.co/spaces/Giuliocc/doxa-lab/blob/main/RESEARCH_FOUNDATION.md
