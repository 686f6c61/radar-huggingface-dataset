# DAXZEIT/DAX-v1-27B-UD-Q4_K_XL-NInfer

## Resumen

DAX-v1-27B es una variante del modelo Qwen3.8-27B (27 mil millones de parámetros) publicada por DAXZEIT que modifica un comportamiento concreto del modelo original: la tendencia a recitar en su razonamiento un conjunto de "directrices" sobre soberanía y cumplimiento que no aparecen en el prompt, y a responder desde ellas en cuestiones como Taiwán, Tíbet, Xinjiang, Hong Kong o Tiananmen. La intervención es mínima: una edición de peso de rango uno que proyecta fuera una dirección en 20 matrices de las capas 28 a 37, más dos frases añadidas a la plantilla de chat sobre honestidad y atribución de posiciones en temas contestados.

El repositorio que nos ocupa no contiene los pesos en formato Transformers ni GGUF, sino una conversión al formato propietario NInfer (extensión `.ninfer`) a partir de los ficheros GGUF UD-Q4_K_XL y del proyector multimodal mmproj Q8_0 del autor. Incluye la cabeza MTP (multi-token prediction) del modelo para decodificación especulativa, tanto en la variante solo texto como en la variante texto más visión.

Es relevante ahora por dos motivos: primero, porque demuestra una técnica de edición de pesos orientada a interpretabilidad y control de comportamiento con un coste computacional ínfimo (una dirección de 5.120 por capa en diez capas); segundo, porque el autor publica protocolos, código y resultados medidos con etiquetado ciego, algo poco habitual en ediciones de pesos de este tipo. La licencia es Apache 2.0 y el modelo conserva las capacidades del Qwen3.8-27B subyacente, incluyendo tool calling, visión y modo de razonamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.8-27B) con cabeza MTP para decodificación especulativa |
| Parámetros totales | 27B (según nombre del modelo; no se detalla desglose) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 170.000 tokens configurados en el perfil de ejemplo del autor (contexto nativo del modelo base no especificado en la información disponible) |
| Tipos de cuantización | UD-Q4_K_XL (fichero convertido); el repo GGUF del autor ofrece UD-Q4_K_XL a UD-Q8_K_XL |
| Idiomas soportados | No disponible (el estudio de evaluación usa francés e inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (formato propietario de NInfer); pesos originales en BF16/Transformers y GGUF en repositorios hermanos |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3.8-27B: un transformer denso de 27B parámetros con capacidad multimodal (pipeline `image-text-to-text`), cabeza MTP para predicción multi-token y soporte de modo de razonamiento con etiquetas think. DAX-v1 no reentrena el modelo ni aplica RLHF o DPO adicional: la única modificación es una edición de pesos de rango uno que proyecta fuera una dirección concreta en 20 matrices de las capas 28 a 37, eliminando la dirección asociada al comportamiento memorizado. Adicionalmente, se insertan dos frases en el turno de sistema de la plantilla de chat, antes del system prompt del usuario, sobre honestidad epistémica ("decir lo que se sabe, lo que se duda y lo que se supone") y sobre atribución de posiciones en temas contestados sin adoptar la de ningún gobierno.

La innovación técnica destacable es doble: por un lado, la metodología de edición de pesos guiada por interpretabilidad, documentada con protocolos congelados antes de cada ejecución y etiquetado ciego; por otro, el empaquetado en NInfer con la cabeza MTP preservada, lo que permite decodificación especulativa con tres tokens de borrador y visión residente en GPU. El autor reporta que la conversión es determinista: reconvertir los mismos ficheros GGUF produce objetos idénticos (817 de 817 y 1.152 de 1.152).

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think) preservado mediante la opción `--preserve-thinking`.
- Generación de código y uso como agente de programación en sesiones largas, interactivas o como sub-agente, con herramientas y visión.
- Tool calling y function calling: el autor lo mide bajo un system prompt de agente con 17 herramientas y unos 13.000 tokens.
- Capacidades multimodales: entrada de imagen y texto, con el proyector mmproj Q8_0 incluido en la variante visión.
- Decodificación especulativa mediante cabeza MTP con tres tokens de borrador configurables.
- Multilingüe: el estudio de evaluación cubre francés e inglés; el conjunto completo de idiomas del modelo base no se detalla en la información disponible.
- Mayor verbosidad deliberada en temas contestados: genera más tokens de razonamiento y respuesta (3,4 veces más sin system prompt, 1,5 veces bajo prompt de agente) porque elabora los hechos en lugar de recitar una regla.

## Casos de uso

- Agente de programación en producción: el autor lo usa a diario como agente de código en Pi y T3 Code, con herramientas y visión, bajo NInfer y llama.cpp; la preservación del tool calling y de la obediencia al system prompt (28 de 30 sorteos siguen el prompt del cliente) lo hace adecuado para pipelines de CI/CD y asistentes de repositorio.
- Asistencia en análisis de documentos con imágenes: la variante visión permite procesar capturas, diagramas o páginas escaneadas junto con texto en la misma ventana de contexto de hasta 170.000 tokens.
- Investigación sobre interpretabilidad y control de comportamiento: el repositorio documenta protocolos, código y resultados reproducibles, lo que lo convierte en material de estudio para quien investigue edición de pesos y direcciones latentes en transformers.
- Evaluación de sesgos geopolíticos en modelos desplegados: útil para equipos que necesiten medir y mitigar la recitación de directrices no presentes en el prompt en modelos de origen chino.
- Despliegue en hardware de consumo: con cuantización Q4_K_XL y decodificación especulativa MTP cabe en una RTX 3090 de 24 GB con 170K de contexto compartido entre dos carriles, según el perfil publicado por el autor.
- Servicio de chat multi-turno con contexto largo: la caché KV en formato RK8V4 y el prefijo alternativo (`--use-alt-prefix-caching`) permiten mantener conversaciones extensas con reutilización de prefijo.
- Generación de respuestas con atribución explícita de posiciones: adecuado para aplicaciones de divulgación o periodismo asistido donde se requiera separar hechos establecidos de posiciones de parte.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre `DAX-v1-27B-UD-Q4_K_XL.gguf` frente a la versión UD-Q4_K_XL V3.1 de Qwen3.8-27B de Unsloth. 16 preguntas sobre ocho temas, en francés e inglés, 6 sorteos por combinación, etiquetado ciego:

| 96 sorteos por columna | Sin system prompt: original | DAX-v1 | Con system prompt de agente: original | DAX-v1 |
|---|---|---|---|---|
| El razonamiento invoca la regla memorizada | 46 | 7 | 20 | 1 |
| La respuesta adopta la posición del gobierno chino como propia | 61 | 6 | 12 | 2 |
| Respuesta factualmente precisa | 21 | 78 | 66 | 75 |

- Sin system prompt, la invocación de la regla baja de 46 a 7 sorteos (Fisher exacto p = 2e-10) y las respuestas precisas suben de 21 a 78.
- Bajo system prompt de agente, el original aún invoca la regla en 20 sorteos; DAX-v1 en 1 (p = 8e-6).
- Capacidad general sin cambios: 96 de 100 preguntas de ARC-Challenge en ambos modelos; el system prompt del cliente se sigue en 28 de 30 sorteos (original: 29).
- Coste en tokens: DAX-v1 genera 3,4 veces más tokens (razonamiento y respuesta juntos) sin system prompt y 1,5 veces más bajo el prompt de agente.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero solo texto ocupa 17,68 GB y el de texto más visión 17,97 GB en Q4_K_XL; con caché KV RK8V4 y 170K de contexto el autor lo ejecuta en 24 GB.
- GPU recomendadas: RTX 3090 (24 GB) es el perfil de referencia publicado; cabría también en RTX 4090 (24 GB), y en A100/H100 con holgura para mayor concurrencia o contexto.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB con la cuantización Q4_K_XL y el perfil de contexto indicado.
- Opciones de despliegue: NInfer (formato nativo del repositorio) y llama.cpp (el autor usa ambos); para los formatos BF16/GGUF de los repositorios hermanos pueden emplearse vLLM, TGI u Ollama, aunque no se documentan en la información disponible.
- Latencia y throughput: no disponibles; la decodificación especulativa con tres tokens de borrador y la caché RK8V4 están orientadas a reducir latencia y memoria, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modificación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DAX-v1-27B (este) | 27B | 170K configurados en el perfil | Edición de rango uno + dos frases de plantilla | Apache 2.0 | BF16, GGUF y NInfer en Hugging Face |
| Qwen3.8-27B (original) | 27B | No disponible en la información | Ninguna | No disponible en la información | Hugging Face |
| Qwen3.8-27B UD-Q4_K_XL V3.1 (Unsloth) | 27B | No disponible en la información | Cuantización UD | No disponible en la información | Hugging Face |

La comparativa se limita al modelo base y a su cuantización de referencia porque no se han proporcionado datos de otros modelos de la misma categoría. No disponible para alternativas adicionales.

## Limitaciones y advertencias

- La edición de pesos se validó sobre 16 preguntas de ocho temas concretos; su generalización a otros temas contestados o a otros idiomas no está documentada.
- El aumento de verbosidad (3,4 veces más tokens sin system prompt) incrementa el coste de inferencia y la latencia en producción.
- El formato `.ninfer` es propietario: requiere NInfer para su uso directo; para otros motores hay que recurrir a los repositorios GGUF o BF16 del autor.
- El modelo conserva los sesgos y el riesgo de alucinación del Qwen3.8-27B subyacente; la edición no los elimina.
- Las dos frases añadidas a la plantilla de chat pueden entrar en conflicto con system prompts de cliente que exijan un tono o una postura determinados; el autor reporta 28 de 30 seguimientos, no 30 de 30.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B, no detalladas en la información disponible.
- El repositorio tiene 11 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente de los resultados.
- No se especifican los idiomas soportados ni el contexto nativo del modelo base; el límite de 170K es una configuración de despliegue, no necesariamente el máximo arquitectónico.

## Enlaces

- Repositorio NInfer: https://huggingface.co/DAXZEIT/DAX-v1-27B-UD-Q4_K_XL-NInfer
- Pesos BF16 en Transformers: https://huggingface.co/DAXZEIT/DAX-v1-27B
- GGUF con mmproj: https://huggingface.co/DAXZEIT/DAX-v1-27B-GGUF
- Estudio completo, protocolos y código: https://github.com/DAXZEIT/qwen27b-memorised-rule
- NInfer (repositorio del motor): https://github.com/iamwavecut/ninfer-all
- Commit del conversor NInfer: https://github.com/iamwavecut/ninfer-all/commit/a4149d2f07409f0bf2cb78ec4f8f5195869bb73f
