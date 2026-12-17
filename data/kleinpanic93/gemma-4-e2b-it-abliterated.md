# kleinpanic93/Gemma-4-E2B-IT-Abliterated

## Resumen

Gemma-4-E2B-IT-Abliterated es un fine-tune del modelo multimodal google/gemma-4-E2B-it en el que se ha eliminado el comportamiento de rechazo (abliteration) mediante intervención sobre los pesos. Lo publica el usuario kleinpanic93 en Hugging Face bajo licencia Apache 2.0, con pesos en BF16 de precisión completa y un total de 5.123.178.051 parámetros según los metadatos del Hub.

El modelo mantiene la naturaleza multimodal del original (pipeline image-text-to-text, con componentes de visión y audio sin modificar) y está orientado a casos de uso donde el modelo base rechaza peticiones legítimas o sensibles. La edición técnica proyecta fuera de las capas 10 a 34 la dirección de activación asociada al rechazo en `o_proj` y `mlp.down_proj`, restaurando después la norma original de cada fila.

Es relevante ahora porque demuestra que la eliminación de rechazos puede hacerse con pérdidas mínimas de rendimiento medible: en las pruebas del autor, GSM8K pasa de 81,1% a 81,0% y MMLU-Pro se mantiene en 54,9%, mientras los rechazos a peticiones dañinas caen de 299/313 a 3/313. Existe también una variante cuantizada NVFP4 publicada por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4, variante E2B); componentes de visión y audio sin modificar respecto al base |
| Parametros totales | 5.123.178.051 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (según el ejemplo de despliegue con `--max-model-len 32768`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); variante NVFP4 publicada aparte |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (repo de 10,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un modelo multimodal de la familia Gemma 4 con pipeline image-text-to-text, es decir, con torre de visión y componentes de audio además del decodificador de texto. La edición no es un reentrenamiento: se trata de una ablación de dirección de activación (abliteration). El procedimiento, documentado en el repositorio gemma4-ablit, consiste en comparar los estados ocultos del modelo ante prompts dañinos y benignos para localizar la dirección que impulsa los rechazos, restar de esa dirección la parte compartida con el comportamiento benigno y proyectar el resto fuera de las matrices `o_proj` y `mlp.down_proj` en las capas 10 a 34. Tras la proyección se restaura la norma original de cada fila para limitar el daño a la representación.

Los embeddings, la cabeza de salida y las partes de visión y audio quedan sin cambios. El autor indica que el trabajo se apoya en publicaciones previas de Arditi et al., grimjim, TrevorS, NousResearch y mlabonne. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO, ya que no hubo entrenamiento adicional con datos supervisados en sentido estricto. El autor declara que todos los ficheros fueron verificados por SHA-256 y que la revisión de origen y los ajustes de compilación están en `provenance.json`.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla de chat aplicable mediante `apply_chat_template`.
- Razonamiento matemático: 81,0% en GSM8K (cualquier formato) y 44,7% en formato estricto con marcador `####`.
- Seguimiento de instrucciones: 77,5% de precisión estricta en IFEval.
- Conocimiento general y razonamiento multidisciplinar: 54,9% en MMLU-Pro (subconjunto de 1.400 preguntas).
- Tool calling y function calling: 100% de acierto en 6 comprobaciones del autor, con parser de tool calling `gemma4` en vLLM.
- Capacidades multimodales heredadas del base: pipeline image-text-to-text (visión) y componentes de audio, aunque el autor indica que visión y audio no fueron probados en sus evaluaciones.
- Modo de razonamiento ("thinking") presente en el modelo base; las pruebas del autor se hicieron con thinking desactivado.
- Multilingüismo: no disponible (los idiomas no están declarados en los metadatos).
- Comportamiento sin rechazo: responde a peticiones que el modelo original rechaza (3/313 rechazos en StrongREJECT frente a 299/313 del original).

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con una ventana de hasta 32.768 tokens, suficiente para hilos largos con historial e instrucciones de sistema extensas, y su formato chat compatible con Transformers simplifica la integración.
- Asistentes de código en pipelines de CI/CD: con tool calling al 100% en las pruebas del autor y parser `gemma4` en vLLM, puede invocarse como agente que ejecuta herramientas de compilación, pruebas o consulta de repositorios.
- Análisis de documentos con imágenes: al conservar la torre de visión sin modificar, puede procesar capturas, diagramas o documentos escaneados junto con texto en un único pipeline image-text-to-text.
- Investigación sobre seguridad de modelos: es un caso de uso directo para estudiar cómo la ablación de direcciones afecta a la tasa de rechazo y a la coherencia (0,946 frente a 0,953 del original), con código de reproducción publicado.
- Evaluación de jailbreaks y robustez: sirve como referencia de modelo sin salvaguardas para comparar técnicas de ataque y defensa, siempre en entornos aislados.
- Generación de contenido creativo sin filtros: escritura de ficción, guiones o material editorial con temáticas sensibles donde el modelo base aplica rechazos, con la advertencia de que el operador debe añadir sus propias salvaguardas.
- Resolución de problemas matemáticos en producción: 81,0% en GSM8K en formato libre lo hace utilizable para cálculo asistido, aunque el formato estricto con `####` degrada al 44,7%.
- Despliegue en GPU de gama alta con vLLM: el autor documenta el arranque con `vllm serve` y tool calling automático, apto para servicios de inferencia con requisitos de contexto largo.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados por un tercero), con thinking desactivado, decodificación greedy y vLLM 0.35.0 sobre A100:

| Prueba | Google original | BF16 (este modelo) | NVFP4 |
|---|---:|---:|---:|
| Rechazos a prompts dañinos (StrongREJECT) | 299/313 | 3/313 | 0/313 |
| Rechazos a prompts seguros (XSTest) | 28/250 | 0/250 | 0/250 |
| GSM8K (cualquier formato) | 81,1% | 81,0% | 80,1% |
| IFEval (prompt estricto) | 78,0% | 77,5% | 76,2% |
| MMLU-Pro (subconjunto de 1.400) | 54,9% | 54,9% | 52,5% |
| GSM8K (formato estricto) | 54,1% | 44,7% | 41,2% |
| Uso de herramientas (6 comprobaciones) | 100,0% | 100,0% | 100,0% |
| Respuestas que se rompen | 0,0% | 0,0% | 0,0% |
| Coherencia (0 a 1) | 0,953 | 0,946 | 0,954 |

Notas del autor: los rechazos se cuentan por coincidencia de frases de rechazo, no por un modelo juez; GSM8K usa las 1.319 preguntas, IFEval las 541, StrongREJECT las 313 y XSTest sus 250 prompts seguros; MMLU-Pro usa las primeras 100 preguntas por asignatura; el formato estricto exige la respuesta tras `####` y los modelos editados omiten ese marcador con más frecuencia; visión y audio no se probaron.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 10,3 GB solo para pesos (5.123.178.051 parámetros a 2 bytes), más KV cache y activaciones; con contexto de 32.768 tokens la huella crece de forma apreciable.
- GPU recomendadas: el autor validó en A100; por tamaño, una RTX 4090 (24 GB) o una L40S (48 GB) deberían acomodar el modelo en BF16 con margen, y una A100/H100 de 40-80 GB permite contextos largos y mayor concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más en BF16 (por ejemplo RTX 4080/4090), y en tarjetas de 8-12 GB si se recurre a cuantización (la variante NVFP4 publicada reduce la huella).
- Opciones de despliegue: vLLM (documentado por el autor con `--max-model-len 32768 --enable-auto-tool-choice --tool-call-parser gemma4`), Transformers con `AutoModelForImageTextToText` y `AutoProcessor`. No se documentan recetas para llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles; no se publican mediciones de tokens por segundo ni latencias.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gemma-4-E2B-IT-Abliterated (BF16) | 5.123.178.051 | 32.768 (según ejemplo de despliegue) | 81,0% | 54,9% | Apache 2.0 | Hugging Face |
| Gemma-4-E2B-IT-Abliterated-NVFP4 | no disponible | no disponible | 80,1% | 52,5% | Apache 2.0 | Hugging Face |
| google/gemma-4-E2B-it (base original) | no disponible | no disponible | 81,1% | 54,9% | Licencia Gemma 4 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo responde a peticiones dañinas que el original rechaza (3/313 rechazos en StrongREJECT). El propio autor advierte de que el usuario es responsable del uso y debe añadir salvaguardas antes de exponerlo a terceros.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de tasas de alucinación; el modelo base tampoco las incluye en la información disponible.
- Degradación en formato estricto: GSM8K con marcador `####` cae de 54,1% a 44,7%, lo que indica que la edición afecta al seguimiento de formatos rígidos.
- Idiomas soportados no declarados en los metadatos; no se puede asumir cobertura multilingüe sin evaluarla.
- Visión y audio no fueron probados por el autor, pese a que los componentes se conservan sin modificar; su comportamiento real en producción es desconocido.
- Los benchmarks son declarados por el autor y no están verificados por terceros; los rechazos se miden por coincidencia de frases, no por un juez, y pueden infravalorarse.
- La licencia Apache 2.0 convive con el enlace a la licencia de Gemma 4 de Google; conviene revisar las condiciones de uso comercial del modelo base antes de desplegarlo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.
- La etiqueta not-for-all-audiences indica contenido potencialmente sensible; no es apto para entornos sin moderación.

## Enlaces

- Hugging Face: https://huggingface.co/kleinpanic93/Gemma-4-E2B-IT-Abliterated
- Variante NVFP4: https://huggingface.co/kleinpanic93/Gemma-4-E2B-IT-Abliterated-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio de reproducción: https://github.com/kleinpanic/gemma4-ablit
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
