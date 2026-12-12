# hdae/karume-gemma4-qat-mobile

## Resumen

Karume-gemma4-qat-mobile es una conversión no oficial de los checkpoints móviles de Gemma 4 con cuantización consciente del entrenamiento (QAT) de Google, empaquetados en el formato de contenedor del runtime de inferencia WebGPU llamado Karume. El autor de la conversión es el usuario hdae, y no tiene afiliación ni respaldo de Google. El modelo resuelve el problema de ejecutar un decodificador de texto Gemma 4 cuantizado directamente en el navegador, Node y Deno mediante WebGPU, sin necesidad de infraestructura de servidor.

La distribución incluye dos variantes: `e2b` (derivada de google/gemma-4-E2B-it-qat-mobile-transformers) y `e4b` (derivada de google/gemma-4-E4B-it-qat-mobile-transformers), cada una con tres cuantizaciones internas (`i4`, `i4-gemvpar`, `i4-fast`, siendo `i4-fast` la predeterminada). Se trata de una conversión experimental solo de texto: se han eliminado las torres de visión y audio, así como el soporte de MTP (multi-token prediction). La conversión preserva los enteros y escalas fijos del QAT original y usa cuantización de rango estático (SRQ) para las activaciones.

El interés actual radica en la posibilidad de desplegar un modelo Gemma 4 en entornos de cliente (navegador) con un contenedor optimizado para WebGPU, aunque la validación amplia de calidad y contexto largo sigue incompleta según el propio autor. El repositorio ocupa 5,1 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Gemma 4), convertido al formato de contenedor Karume con grafo embebido; pipeline `gemma4-qat/1` |
| Parametros totales | no disponible (variantes `e2b` y `e4b`; el nombre sugiere escalas E2B y E4B, sin cifra exacta publicada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no declarada en la información proporcionada) |
| Tipos de cuantizacion | `i4`, `i4-gemvpar`, `i4-fast` (predeterminada `i4-fast`); QAT original con enteros y escalas fijos; activaciones con cuantización de rango estático (SRQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | Contenedor Karume (`.krm`, secuencia de partes; la primera lleva el grafo y los descriptores del modelo); no legible por transformers |
| Tamano del repo | 5,1 GB |
| Exportador | `karume/0.25.0`; manifiesto `karume.json` (`karume/6`) |
| Modelos base | google/gemma-4-E2B-it-qat-mobile-transformers (commit `dd693ff...`), google/gemma-4-E4B-it-qat-mobile-transformers (commit `8e3ac78...`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder de Gemma 4 en su variante móvil con QAT, es decir, un modelo cuantizado de forma consciente durante el entrenamiento para operar con enteros de 4 bits y escalas fijas. La conversión realizada por hdae no reentrena ni ajusta el modelo: extrae el decodificador de texto y lo reexpresa en el formato de contenedor de Karume, preservando los enteros cuantizados, sus escalas y los rangos estáticos de activación sin recuantizar. Las incrustaciones por capa se mueven fuera del grafo a activos del contenedor que el host recolecta, la salida se restringe a los logits y estados ocultos de las filas seleccionadas, y los cos/sin rotatorios llegan como entradas generadas por el host.

El entrenamiento original (número de tokens, composición del dataset, uso de RLHF/DPO) corresponde a Google y se documenta en el informe técnico referenciado (arXiv:2607.02770), pero no se detalla en la información proporcionada. La innovación destacable de esta conversión es la preservación de la cuantización QAT en un contenedor ejecutable por WebGPU, con reducciones de CPU y GPU que pueden cruzar límites de redondeo y seleccionar tokens distintos. No se incluyen visión, audio ni MTP.

## Capacidades

- Generación de texto conversacional (chat) con entrada y salida de tipo string.
- Razonamiento y respuesta a preguntas en formato multi-turno, según la interfaz `pipeline.chat`.
- Ejecución en navegador, Node (con implementación WebGPU inyectada) y Deno.
- Muestreo configurable (por ejemplo, `temperature: 0` para greedy) y límite de tokens nuevos (`maxNewTokens`).
- Tres variantes de cuantización seleccionables (`i4`, `i4-gemvpar`, `i4-fast`).
- Selección entre dos escalas de modelo (`e2b` y `e4b`).
- Capacidades de visión, audio, tool calling, agentes o modo thinking: no disponibles en esta conversión (solo texto; visión y audio no incluidas).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Chat en el navegador sin servidor: el modelo se ejecuta vía WebGPU en el cliente, permitiendo asistentes conversacionales que no envían datos a un backend y aprovechan la cuantización `i4-fast` para reducir el uso de memoria.
- Aplicaciones de escritorio o Electron con Node: se puede inyectar una implementación WebGPU y usar `Pipeline.fromPretrained` para generar texto localmente en una app de escritorio.
- Prototipado rápido de interfaces conversacionales: la API `pipeline.chat` con `maxNewTokens` y sampler configurable permite iterar en demos de chat sin infraestructura de inferencia.
- Herramientas de productividad offline: generación de borradores, resúmenes o respuestas asistidas dentro de una aplicación web que funciona sin conexión tras la carga del contenedor.
- Evaluación de cuantización QAT en el borde: investigadores pueden comparar las variantes `i4`, `i4-gemvpar` e `i4-fast` y las escalas `e2b`/`e4b` en condiciones de cliente reales.
- Educación y demos de IA en el navegador: permite mostrar inferencia de un modelo Gemma 4 cuantizado en WebGPU con fines didácticos, fijando un commit para builds reproducibles.
- Integración en Deno para servicios ligeros: ejecución de generación de texto en entornos Deno con WebGPU, útil para funciones edge o scripts de automatización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que la validación amplia de calidad y de contexto largo sigue incompleta, y que las reducciones de CPU y GPU pueden cruzar límites de redondeo y seleccionar tokens distintos, lo que afecta a la reproducibilidad exacta de las salidas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 5,1 GB y las cuantizaciones son de 4 bits (`i4`), por lo que la huella en memoria es reducida, pero no se publica una cifra de VRAM.
- GPU recomendadas: no disponible; el runtime requiere una implementación de WebGPU (navegador compatible, Node con implementación WebGPU inyectada o Deno).
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada; al ser WebGPU y cuantización de 4 bits, está orientado a hardware de cliente, pero no se detallan modelos concretos.
- Opciones de despliegue: runtime Karume (`jsr:@karume/models/gemma4-qat-mobile`), WebGPU en navegador, Node y Deno; no compatible con transformers, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| karume-gemma4-qat-mobile (este) | no disponible (e2b/e4b) | no disponible | i4 / i4-gemvpar / i4-fast (QAT, SRQ) | Apache 2.0 | Karume / WebGPU (navegador, Node, Deno) |
| google/gemma-4-E2B-it-qat-mobile-transformers | no disponible | no disponible | QAT móvil | Apache 2.0 | transformers |
| google/gemma-4-E4B-it-qat-mobile-transformers | no disponible | no disponible | QAT móvil | Apache 2.0 | transformers |
| google/gemma-4-E2B-it / E4B-it (completos) | no disponible | no disponible | no cuantizado | Apache 2.0 | transformers y ecosistema estándar |

La comparativa se limita a los checkpoints de origen, ya que no se han proporcionado datos de rendimiento ni de modelos alternativos de la misma categoría. No disponible información sobre benchmarks comparativos.

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada ni respaldada por Google; los checkpoints originales no se distribuyen en este repositorio.
- Solo texto: visión, audio y MTP no están incluidos.
- No legible por transformers: es un contenedor distinto con grafo embebido; requiere el runtime Karume.
- Validación incompleta: la calidad amplia y el contexto largo no están plenamente validados según el autor.
- Reproducibilidad: las reducciones de CPU y GPU pueden cruzar límites de redondeo y seleccionar tokens distintos, por lo que las salidas pueden variar entre dispositivos.
- Riesgo de alucinación y sesgos: no documentados en esta ficha; deben consultarse las model cards de origen de Google antes de usar el modelo.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe.
- Licencia: Apache 2.0, con enlace a la licencia de Gemma 4 de Google; deben revisarse los términos de uso comercial de Gemma 4 antes de producción.
- Fijar un commit: sin `revision`, se sigue `main` y una actualización futura del repositorio puede romper la aplicación.
- Contexto máximo: no declarado; no debe asumirse una ventana larga sin verificación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hdae/karume-gemma4-qat-mobile
- Modelo base E2B-it: https://huggingface.co/google/gemma-4-E2B-it
- Modelo base E2B-it QAT móvil: https://huggingface.co/google/gemma-4-E2B-it-qat-mobile-transformers
- Modelo base E4B-it: https://huggingface.co/google/gemma-4-E4B-it
- Modelo base E4B-it QAT móvil: https://huggingface.co/google/gemma-4-E4B-it-qat-mobile-transformers
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Texto de la licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Pull request de remediación de tokens E2B: https://huggingface.co/google/gemma-4-E2B-it/discussions/51
- Pull request de remediación de tokens E4B: https://huggingface.co/google/gemma-4-E4B-it/discussions/50
