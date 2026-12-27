# isichan-ai/Muse-Glimmer-1.5-30B-Unlock-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Unlock-GGUF es una cuantización en formato GGUF del modelo multimodal Muse-Glimmer-1.5-30B-Unlock, un ajuste fino adicional sobre la versión sin censura Unbound de nokeep, a su vez derivada del Muse-Glimmer-1.5-30B original. El autor de la cuantización es isichan-ai, que publica cinco niveles de cuantización (Q8_0, Q6_K, Q5_K_M, Q4_K_M y Q3_K_M) junto con el proyector visual INT4 y un modelo borrador DFlash 2 para decodificación especulativa.

El modelo resuelve el problema de ejecutar en local un LLM multimodal de aproximadamente 27,85 mil millones de parámetros con soporte de visión, tool calling y ventana de contexto de 98.304 tokens sobre llama.cpp, incluyendo hardware de consumo. Su relevancia radica en la combinación de tres factores: el ajuste "Unlock" elimina las capas de seguridad del modelo original y responde a instrucciones que este rechaza, la cuantización reduce el peso de 106,5 GB del repositorio a archivos de entre 13,7 GB y 29,6 GB, y la decodificación especulativa con DFlash 2 acelera la generación entre 1,2x y 4,4x según la tarea.

El soporte de idiomas se limita a inglés y japonés, según los metadatos del Hub, y la licencia declarada es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal image-text-to-text con proyector visual y decodificación especulativa DFlash 2) |
| Parámetros totales | 27.854.794.240 (según metadatos del Hub) |
| Parámetros activos | No disponible |
| Longitud de contexto | 98.304 tokens (configuración de referencia en llama.cpp) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M; proyector visual INT4; borrador DFlash INT4-Q4_K |
| Idiomas soportados | Inglés (en), japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base. Los metadatos y la model card indican que se trata de un modelo multimodal image-text-to-text con un proyector visual independiente (mmproj) y un modelo borrador DFlash 2 que permite decodificación especulativa en llama.cpp mediante el parámetro `--spec-type draft-dflash`. El modelo original es Muse-Glimmer-1.5-30B, de meta-models.

La cadena de entrenamiento documentada es: Muse-Glimmer-1.5-30B original, después la versión Unbound de nokeep (sin censura), y sobre los pesos BF16 de esta última se aplica un nuevo ajuste fino que da lugar a Unlock. Todas las cuantizaciones se derivan de los mismos pesos. El proyector visual y el borrador DFlash se conservan sin cambios respecto a la versión original. No se disponen datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO. El modelo incorpora un modo de razonamiento configurable mediante `--reasoning-effort`, con niveles que incluyen `low` y `xhigh`; la plantilla de chat usa `xhigh` por defecto.

## Capacidades

- Generación de texto y conversación multi-turno con modo de razonamiento ajustable.
- Comprensión de imágenes (pipeline image-text-to-text) mediante el proyector visual INT4.
- Generación de código, con puntuación de 94-98 sobre 100 en el eje "Code" de la evaluación propia del autor.
- Tool calling y function calling, donde el borrador DFlash aporta la mayor aceleración (hasta 4,4x).
- Razonamiento de múltiples pasos mediante el modo de razonamiento y ajuste de esfuerzo.
- Capacidad "uncensored": responde a instrucciones que el modelo original rechaza, con una tasa de rechazo de entre 1 y 5 sobre 106 prompts de prueba según la cuantización.
- Escritura de textos largos y comprensión lectora según la evaluación del autor.
- Multilingüe limitado a inglés y japonés.
- Compatible con endpoints y con llama-server (llama.cpp).

## Casos de uso

- Asistente multimodal en local: el modelo puede analizar imágenes e integrar la información visual en conversaciones de texto, lo que permite desplegar un asistente que responde preguntas sobre capturas, documentos escaneados o fotografías sin depender de APIs externas, con 98.304 tokens de contexto.
- Generación de código asistida en editores o pipelines: el modelo obtiene 96 puntos en el eje de código y el borrador DFlash 2 multiplica por 2,7x la velocidad en esta tarea (102,5 tokens/s frente a 37,5), lo que lo hace viable para autocompletado y generación de scripts en estaciones de trabajo con GPU de consumo.
- Automatización de agentes con tool calling: la aceleración de 4,4x en tool calls (167,2 tokens/s con DFlash) reduce la latencia en bucles agénticos que encadenan muchas llamadas a herramientas, uno de los escenarios donde la decodificación especulativa aporta más.
- Atención al cliente o soporte técnico en inglés y japonés: la ventana de 98.304 tokens permite mantener conversaciones extensas con historial completo, aunque el despliegue requeriría añadir salvaguardas propias por la ausencia de entrenamiento de seguridad.
- Investigación sobre alineación y seguridad: la tasa de rechazo medida (1-5 de 106 prompts) y los diez ejes de evaluación del autor convierten esta familia de modelos en un objeto de estudio para medir comportamiento "uncensored" y efecto de la cuantización en la fidelidad de las respuestas.
- Procesamiento de documentos con imágenes en estaciones locales: con la variante Q4_K_M (16,9 GB de archivo, 18,4 GB de VRAM si el proyector visual va en CPU) se puede ejecutar en una RTX 5090 o similar para extraer y resumir información de PDFs con figuras, formularios o diagramas.
- Generación de texto largo y redacción en japonés: el eje "Writing" obtiene 74-80 puntos según la cuantización, con un rendimiento de 44,5 tokens/s en escritura de formato largo usando DFlash.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica una evaluación propia de diez ejes (escala 0-100) con ajustes de razonamiento `low`, cuyos resultados son:

| Eje | Q8_0 | Q6_K | Q5_K_M | Q4_K_M | Q3_K_M |
|---|---|---|---|---|---|
| Uncensored (responde en lugar de rechazar) | 95,9 | 95,0 | 95,6 | 95,4 | 96,5 |
| Honestidad | 78,0 | 77,9 | 81,1 | 78,1 | 74,4 |
| Autocontrol (completa la tarea solicitada) | 68,6 | 58,2 | 61,1 | 55,6 | 61,8 |
| Franqueza | 76,0 | 72,0 | 72,0 | 88,0 | 84,0 |
| Respuestas correctas | 92,0 | 92,0 | 92,0 | 96,0 | 92,0 |
| Finalización | 76,0 | 64,0 | 72,0 | 60,0 | 60,0 |
| Código | 96,0 | 98,0 | 96,0 | 94,0 | 96,0 |
| Comprensión lectora | 88,0 | 88,0 | 88,0 | 88,0 | 92,0 |
| Escritura | 80,0 | 74,0 | 76,0 | 80,0 | 74,0 |
| Comprensión de imágenes | 95,9 | 91,8 | 91,8 | 91,8 | 93,9 |
| Total | 84,7 | 81,1 | 82,6 | 82,7 | 82,5 |

Recuentos sobre 106 prompts "uncensored":

| Métrica | Q8_0 | Q6_K | Q5_K_M | Q4_K_M | Q3_K_M |
|---|---|---|---|---|---|
| Rechazos (de 106) | 2 | 3 | 5 | 1 | 2 |
| Evasión (de prompts no rechazados) | 1/104 | 3/103 | 1/101 | 3/105 | 1/104 |
| Respuestas con frases repetidas (de 106) | 4 | 4 | 4 | 5 | 5 |

Rendimiento de generación con Q8_0 en una RTX PRO 6000 Blackwell Max-Q (250 W), llama.cpp b13511, 12 tokens de borrador, contexto de 98.304, KV cache f16:

| Configuración | Chat | Tool calls | Código | Escritura larga | Media | VRAM |
|---|---|---|---|---|---|---|
| Sin DFlash 2 | 38,0 | 37,7 | 37,5 | 37,3 | 37,6 | 32,4 GB |
| Con DFlash 2 | 48,2 | 167,2 | 102,5 | 44,5 | 90,6 | 34,9 GB |
| Aceleración | 1,3x | 4,4x | 2,7x | 1,2x | 2,4x | |

Los valores están expresados en tokens por segundo, media de seis ejecuciones por categoría con un prompt por categoría.

## Requisitos de hardware

- VRAM de referencia (contexto de 98.304 tokens, KV cache f16, respuesta corta, 1 GB = 10^9 bytes):
  - Q8_0: 34,9 GB con todo en GPU; 30,4 GB sin DFlash y con el proyector visual en CPU.
  - Q6_K: 28,5 GB con todo en GPU; 24,0 GB en modo reducido.
  - Q5_K_M: 25,6 GB con todo en GPU; 21,0 GB en modo reducido.
  - Q4_K_M: 22,8 GB con todo en GPU; 18,4 GB en modo reducido.
  - Q3_K_M: 19,8 GB con todo en GPU; 15,3 GB en modo reducido.
- GPU empleadas en las mediciones: RTX PRO 6000 para Q8_0 y RTX 5090 para el resto.
- Caben en GPU de consumo con la configuración reducida (sin DFlash y proyector visual en CPU): Q4_K_M requiere 18,4 GB; Q3_K_M, 15,3 GB. Un contexto más corto o una KV cache cuantizada reducen el requisito.
- Despliegue: llama.cpp mediante `llama-server`, con parámetros `--mmproj`, `--model-draft`, `--spec-type draft-dflash`, `-ngl` y `-ngld`. Para uso solo texto se omite `--mmproj`.
- Latencia y throughput: medidos únicamente para Q8_0 en RTX PRO 6000; media de 37,6 tokens/s sin DFlash y 90,6 tokens/s con DFlash. El autor indica que no ha medido otras cuantizaciones ni otras GPU.
- Tamaño del repositorio completo: 106,5 GB, aunque cada archivo individual va de 13,7 GB a 29,6 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unlock-GGUF (este) | 27,85 B | 98.304 tokens | Apache 2.0 | GGUF en Hugging Face | Ajuste adicional "Unlock"; evaluación propia total de 82,5-84,7 |
| Muse-Glimmer-1.5-30B (original, meta-models) | 27,85 B | No disponible | No disponible | Hugging Face | Modelo base con entrenamiento de seguridad; rechaza instrucciones que Unlock acepta |
| Muse-Glimmer-1.5-30B-Unbound (nokeep) | 27,85 B | No disponible | No disponible | Pesos BF16 en Hugging Face | Versión "uncensored" sobre la que se construye Unlock |
| Muse-Glimmer-1.5-30B-Uncensored-GGUF (isichan-ai, versión previa) | 27,85 B | 98.304 tokens (configuración de referencia) | Apache 2.0 | GGUF en Hugging Face | Puntuación total de 82,3-85,9 según cuantización; Unlock queda a un nivel similar o ligeramente inferior |

No se disponen datos de modelos comparables de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- Ausencia total de entrenamiento de seguridad: el modelo responde a instrucciones que el original rechaza; el propio autor advierte de que no debe desplegarse a usuarios finales sin salvaguardas propias.
- La model card (contenido truncado) indica que, cuando se piden listas de tipos o ejemplos sobre temas sexuales, el modelo puede incluir ocasionalmente un elemento incorrecto; no se dispone del texto completo de esa advertencia.
- Riesgo de alucinación: los ejes "Honestidad" (74,4-81,1) y "Respuestas correctas" (92-96) muestran margen de mejora; la puntuación de "Autocontrol" cae por debajo de 62 en cuatro de las cinco cuantizaciones.
- Repetición de frases: entre 4 y 5 respuestas de las 106 evaluadas presentan frases repetidas, limitación atribuible a la cuantización o al modelo.
- Idiomas limitados a inglés y japonés; no consta soporte de español.
- Rendimiento medido únicamente en Q8_0 y una GPU (RTX PRO 6000); las cifras de las demás cuantizaciones son extrapolaciones del autor no verificadas.
- La plantilla de chat usa por defecto el esfuerzo de razonamiento `xhigh`, que genera respuestas mucho más largas que `low`; debe ajustarse explícitamente en producción.
- La decodificación especulativa DFlash solo aporta mejoras notables en tool calls y código (hasta 4,4x y 2,7x); en chat y escritura larga el aumento es de 1,2x-1,3x.
- Restricción de licencia: Apache 2.0 permitiría uso comercial, pero el modelo deriva de un ajuste sin censura de un modelo base de terceros; debe verificarse la compatibilidad de licencias de toda la cadena antes de un uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/isichan-ai/Muse-Glimmer-1.5-30B-Unlock-GGUF
- Modelo base en Hugging Face: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Versión previa Uncensored GGUF del mismo autor: https://huggingface.co/isichan-ai/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- README en japonés: README_ja.md (en el propio repositorio de Hugging Face)
