# nace-ai/drex-max-v1-affine-q4

## Resumen

Drex Max v1 affine Q4 es la versión cuantizada a 4 bits (afín, grupo de 64) del modelo Drex Max v1, desarrollado por nace-ai. Se trata de un modelo de decisión ("decision model") de tipo system-one, una categoría distinta de los LLM generativos convencionales: en lugar de producir texto libre, devuelve respuestas estructuradas en JSON con campos de probabilidad para preguntas de tipo elección (`choice`), numéricas (`noul`) y de puntuación (`score`). El checkpoint contiene 25.624.600.064 parámetros y ocupa 14,5 GB en el repositorio.

La relevancia de esta ficha reside en que es una cuantización práctica de un modelo grande pensada para ejecutarse en Apple silicon con 24 GB de memoria o más, mediante los runtimes Kapitsa (v0.2.25 o superior) y MLX. El autor reporta que, a contexto 2.048, las desviaciones de probabilidad frente al checkpoint Q8_0 de referencia son de como máximo 0,0329 sin que ninguna elección cambie, lo que indica una degradación controlada de la cuantización.

El modelo se apoya en el paper "Towards Foundation Decision Models: Drex" (arXiv:2611.07854) y está publicado bajo la licencia propietaria nace-ai-open-rail-m. Es una opción relevante para quienes necesitan inferencia local de un modelo de decisión de gran tamaño en hardware de consumo Apple, no para generación de texto general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `qwen3_5`; modelo de decisión system-one) |
| Parametros totales | 25.624.600.064 |
| Parametros activos | no disponible |
| Longitud de contexto | 2.048 (valor usado en la medición del autor; máximo no disponible) |
| Tipos de cuantizacion | 4 bits afín, grupo de 64 (affine Q4); existe Q8_0 GGUF del modelo base |
| Idiomas soportados | no disponible (el autor indica "text only", sin lista de idiomas) |
| Licencia | nace-ai-open-rail-m (propietaria, `license: other`) |
| Formato de pesos | safetensors (`model.safetensors`, 14.451.748.024 bytes) + `pointer.bin` |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna en la documentación proporcionada. La etiqueta del repositorio incluye `qwen3_5`, lo que sugiere una base derivada de la familia Qwen 3.5, pero el autor no confirma la arquitectura en la model card. El modelo se clasifica como "decision model" de tipo "system-one", es decir, un modelo entrenado para emitir decisiones y probabilidades estructuradas en lugar de texto generativo. El checkpoint cuantizado se deriva de los pesos bf16 del commit `f0f69bfa` del modelo base Drex Max v1.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica destacable es la propia cuantización afín de 4 bits con grupo de 64, validada empíricamente contra el checkpoint Q8_0: a contexto 2.048, 21 campos de probabilidad difieren como máximo 0,0329 y ninguna elección cambia; una vista MLX de los mismos bytes difiere como máximo 0,0356, también sin cambios de elección. El autor indica que llama.cpp Q4_K_M no está incluido en este repositorio.

## Capacidades

- Emisión de decisiones estructuradas en JSON con campos `model`, `answers` y `usage`.
- Preguntas de tipo `choice` (elección entre opciones), `noul` (respuesta numérica) y `score` (puntuación).
- Salida de campos de probabilidad por respuesta, apta para umbrales y calibración.
- Procesamiento exclusivamente de texto ("text only"); las imágenes no están incluidas en este archivo.
- Ejecución local en Apple silicon mediante Kapitsa y MLX.
- Servidor HTTP compatible con peticiones `POST /v1/systemone` en Kapitsa.
- No se documentan tool calling, function calling, agentes multi-paso ni modo de razonamiento extendido.

## Casos de uso

- Clasificación y enrutamiento de tickets: el modelo devuelve una elección entre categorías con probabilidad asociada, lo que permite derivar casos ambiguos a revisión humana cuando la confianza es baja.
- Puntuación de relevancia en motores de búsqueda o recomendadores: el tipo `score` permite obtener una puntuación numérica por par consulta-documento sin generar texto.
- Evaluación automática de respuestas: el tipo `choice` puede usarse para decidir si una respuesta cumple criterios predefinidos, con probabilidad para calibrar el umbral.
- Extracción de decisiones numéricas: el tipo `noul` sirve para tareas donde la salida es un valor numérico acotado (por ejemplo, estimaciones o clasificaciones ordinales).
- Inferencia local en portátiles Apple: con 24 GB o más de memoria unificada, el checkpoint Q4 permite ejecutar un modelo de 25.600 millones de parámetros sin GPU dedicada, útil en entornos con requisitos de privacidad.
- Prototipado de sistemas de decisión en investigación: el modelo permite experimentar con modelos de decisión a gran escala en hardware de consumo, comparando contra el Q8_0 de referencia.
- Servicio interno de decisión vía API: el servidor Kapitsa expone un endpoint HTTP local que puede integrarse en pipelines internos sin salida a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta la fidelidad de la cuantización frente al checkpoint Q8_0:

| Metrica | Valor reportado |
|---|---|
| Contexto de evaluacion | 2.048 |
| Campos de probabilidad con desviacion (Kapitsa) | 21 |
| Desviacion maxima (Kapitsa) | 0,0329 |
| Cambios de eleccion (Kapitsa) | 0 |
| Desviacion maxima (MLX) | 0,0356 |
| Cambios de eleccion (MLX) | 0 |
| Hardware de medicion | Apple M5 Pro, 48 GB, macOS 26.5.2 |

## Requisitos de hardware

- VRAM/memoria unificada: el autor indica que el checkpoint funciona en Apple silicon con 24 GB de memoria o más.
- GPU recomendadas: no se documentan GPU NVIDIA; el soporte se limita a Apple silicon (Kapitsa y MLX).
- Cabe en GPU de consumo: no se confirma para GPU NVIDIA consumer; en Apple silicon, sí desde 24 GB de memoria unificada.
- Opciones de despliegue: Kapitsa v0.2.25 o superior (`kapitsa-systemone`) y MLX (`drex_max_mlx.py`). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Drex Max v1 affine Q4 | 25.624.600.064 | 2.048 (usado en medicion) | safetensors 4 bits | nace-ai-open-rail-m | Hugging Face |
| Drex Max v1 (base bf16) | no disponible | no disponible | bf16 | nace-ai-open-rail-m | Hugging Face |
| Drex Max v1 Q8_0 GGUF | no disponible | no disponible | GGUF Q8_0 | nace-ai-open-rail-m | Hugging Face |

No se dispone de información sobre modelos de decisión comparables de otros autores en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo de decisión, no generativo: no está pensado para generación de texto libre ni para tareas conversacionales generales.
- Solo texto: las capacidades de imagen no están incluidas en este archivo.
- Contexto limitado en la práctica: la medición se realizó a 2.048 tokens; no se documenta el máximo soportado.
- Idiomas no especificados: el autor no publica lista de idiomas soportados.
- Licencia propietaria nace-ai-open-rail-m: es necesario revisar el archivo `LICENSE` antes de cualquier uso comercial; no es una licencia open source estándar.
- Dependencia de runtimes específicos: requiere Kapitsa v0.2.25 o superior o MLX; no hay soporte documentado para llama.cpp (el autor indica que Q4_K_M no está en el repositorio).
- Riesgo de alucinación y sesgos: no documentados por el autor; al ser un modelo de decisión, los errores se manifiestan como elecciones o probabilidades mal calibradas.
- Trazabilidad de la cuantización: el checkpoint se deriva del commit `f0f69bfa` del modelo base; conviene verificar la correspondencia con la versión base deseada.

## Enlaces

- Hugging Face: https://huggingface.co/nace-ai/drex-max-v1-affine-q4
- Modelo base: https://huggingface.co/nace-ai/drex-max-v1
- Checkpoint Q8_0 GGUF: https://huggingface.co/nace-ai/drex-max-v1-Q8_0
- Paper: https://huggingface.co/papers/2611.07854
- Repositorio y setup: https://github.com/nace-ai/drex-decision-models/blob/main/models/drex-max-v1#kapitsa
