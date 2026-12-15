# gatilin/kanana-2-o-1.3b-vision-encoder

## Resumen

`gatilin/kanana-2-o-1.3b-vision-encoder` es una extracción no oficial del torre de visión (vision tower) del modelo multimodal `kakaocorp/kanana-2-o-1.3b`, publicado por Kakao. El repositorio aísla únicamente los pesos del codificador visual junto con el módulo merger, es decir, el componente que proyecta las características visuales al espacio de embeddings del modelo de lenguaje. No incluye el modelo de lenguaje ni permite inferencia multimodal completa por sí solo.

La extracción corresponde a la revisión `5112669c1f031c13c2e648c23fdaaa6e33ad88e3` del modelo original y contiene 225 tensores con el prefijo `model.visual.`, preservando nombres y valores originales. Los metadatos del Hub indican 105.540.864 parámetros en los pesos y un tamaño de repositorio de 0,2 GB. El interés de este repositorio es acotado: sirve para investigadores que quieran reutilizar el codificador visual de Kanana-2 en pipelines propios, análisis de representaciones o experimentos de acoplamiento con otros LLM, sin cargar el modelo completo.

Al tratarse de un componente extraído y no de un modelo desplegable de extremo a extremo, su relevancia práctica depende de que el usuario aporte su propio preprocesado, su propio LLM y la integración entre ambos. La licencia aplicable es la Kanana Open License del proyecto original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision tower con merger (componente extraido de un modelo multimodal; arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | 105.540.864 (pesos del componente) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el smoke test se realizo en CPU FP32) |
| Idiomas soportados | no disponible |
| Licencia | kanana-open-license (licencia "other" en el Hub) |
| Formato de pesos | safetensors (225 tensores con prefijo `model.visual.`) |

## Arquitectura y entrenamiento

El repositorio contiene el vision tower y el merger del modelo `kakaocorp/kanana-2-o-1.3b`, extraídos de la revisión fijada del checkpoint oficial. Se preservan 225 tensores originales con el prefijo `model.visual.`, manteniendo nombres, formas y valores. La model card indica que se incluyen la configuración del modelo original, la configuración del procesador y la implementación nativa, de modo que el componente se puede cargar mediante un helper (`component.load_component(".")`) que emplea inicialización en meta-device de PyTorch y `load_state_dict(..., assign=True)`.

La interfaz forward acepta entradas ya preprocesadas, no medios en bruto: el preprocesado debe realizarse con el procesador del modelo original. La verificación publicada por el autor consistió en cargar los 225 tensores en la implementación nativa fijada y ejecutar un forward en CPU FP32 con una imagen real de COCO128 redimensionada a 32×32 con una rejilla de parches de 2×2, obteniendo una salida de forma `[1, 1280]`. Se usó un shim mínimo de `PretrainedConfig` porque la importación local de Transformers se bloqueaba. El autor advierte explícitamente que esto no constituye una prueba de calidad de tarea del modelo completo ni una prueba de paridad con el procesador oficial.

En cuanto a la procedencia, el autor compara los tensores compartidos del encoder con el encoder visual oficial independiente "Kanana-2 Vision Encoder Tiny": 212 de 219 tensores del encoder difieren en contenido de bytes, aunque nombres, formas y dtypes coinciden. También verifica que el espejo de ModelScope listaba el mismo tamaño de archivo y metadatos SHA-256 que el checkpoint oficial de Hugging Face, comprobando rangos de bytes seleccionados; el checkpoint completo no se descargó ni se hasheó de forma independiente. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO.

## Capacidades

- Codificación de imágenes en representaciones vectoriales: el componente procesa entradas visuales preprocesadas y produce embeddings (salida de dimensión 1280 en el smoke test publicado).
- Proyección mediante merger: el módulo merger incluido transforma las características del vision tower al espacio esperado por el modelo multimodal original.
- Integración con el modelo base: está pensado para acoplarse con `kakaocorp/kanana-2-o-1.3b`, no como modelo autónomo.
- No incluye generación de texto, razonamiento, código, matemáticas ni capacidades conversacionales: esas capacidades residen en el LLM del modelo original, ausente en este repositorio.
- No se documenta soporte de tool calling, function calling, agentes ni multi-step reasoning en este componente.
- No se documentan capacidades multilingües ni de audio.
- No se documenta modo de razonamiento ni etiquetas think en este componente.

## Casos de uso

- Análisis de representaciones visuales: investigadores pueden cargar el vision tower aislado para extraer embeddings de imágenes y estudiar la geometría del espacio latente del modelo Kanana-2, comparando representaciones entre capas o frente a otros encoders visuales.
- Acoplamiento con LLM alternativos: el componente, junto con su merger, puede integrarse en pipelines propios que sustituyan el LLM original por otro modelo de lenguaje, siempre que se respete la dimensión de salida y el preprocesado del procesador original.
- Investigación de paridad y reproducibilidad: dado que el repositorio incluye archivos de verificación (`validation.json`, `encoder_comparison.json`, `split.json`, `extraction.json`), es útil para auditar la extracción de componentes y reproducir comparaciones byte a byte frente al checkpoint oficial.
- Experimentos de destilación o adaptación visual: el encoder extraído puede servir como punto de partida congelado o parcialmente ajustable para tareas de clasificación de imágenes o recuperación multimodal, añadiendo cabezas propias.
- Benchmarking de encoders visuales: permite medir la calidad de las características visuales de Kanana-2 en conjuntos como COCO o tareas de retrieval, comparándolas con el encoder oficial Tiny y con otros encoders de tamaño similar.
- Prototipado de pipelines multimodales ligeros: en entornos con recursos limitados, cargar solo el vision tower (0,2 GB en disco) reduce drásticamente el consumo frente a cargar el modelo multimodal completo durante fases de desarrollo y depuración del preprocesado.
- Docencia y formación: sirve como ejemplo práctico de extracción de componentes de un checkpoint multimodal y de verificación de integridad de pesos con safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado es el smoke test de corrección: forward en CPU FP32 con una imagen de 32×32 y rejilla de parches 2×2, con salida de forma `[1, 1280]` y valores finitos. El autor indica explícitamente que no es una prueba de calidad de tarea ni de paridad con el procesador oficial.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, el componente tiene 105,5 millones de parámetros; en FP32 ocuparía aproximadamente 0,42 GB de pesos y en FP16/BF16 unos 0,21 GB, a lo que habría que sumar activaciones y el coste de procesar imágenes.
- GPU recomendadas: no se especifican. El smoke test se ejecutó en CPU en FP32, por lo que el componente es ejecutable sin GPU para pruebas básicas.
- Cabe en GPU de consumo: sí, por tamaño de pesos (del orden de cientos de MB), aunque no hay datos oficiales de latencia ni de memoria pico en GPU.
- Opciones de despliegue: carga mediante el helper `component.load_component(".")` con `torch`, `transformers`, `safetensors` y `numpy`; requiere una versión de PyTorch compatible con inicialización en meta-device y `load_state_dict(..., assign=True)`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje completo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatilin/kanana-2-o-1.3b-vision-encoder | 105.540.864 (solo vision tower + merger) | no disponible | sin benchmarks publicados | kanana-open-license | Hugging Face (extraccion no oficial) |
| Kanana-2 Vision Encoder Tiny (oficial) | no disponible | no disponible | no disponible | kanana-open-license | Hugging Face (oficial) |
| kakaocorp/kanana-2-o-1.3b (modelo completo) | no disponible en la informacion proporcionada | no disponible | no disponible | kanana-open-license | Hugging Face (oficial) |

La comparación relevante es con el encoder visual oficial independiente: el autor señala que 212 de 219 tensores del encoder difieren en bytes respecto a ese modelo, con nombres, formas y dtypes idénticos, si bien no se comparó el rendimiento aguas abajo. No se dispone de datos de benchmarks ni de modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- No es una versión oficial de Kakao: se trata de una extracción no oficial y el autor lo advierte de forma explícita.
- No contiene el modelo de lenguaje: no permite inferencia multimodal completa ni generación de texto por sí solo.
- La interfaz forward requiere entradas preprocesadas; no acepta imágenes en bruto y depende del procesador del modelo original.
- La verificación publicada es un smoke test en CPU FP32 con una imagen de 32×32, no una prueba de calidad de tarea ni de paridad con el procesador oficial.
- El autor no descargó ni hasheó de forma independiente el checkpoint completo de origen; la verificación de procedencia se basó en metadatos de tamaño y SHA-256 del espejo de ModelScope y en la lectura de rangos de bytes seleccionados.
- El smoke test requirió un shim mínimo de `PretrainedConfig` porque la importación local de Transformers se bloqueaba, lo que sugiere posibles problemas de compatibilidad de entorno.
- Requiere una versión de PyTorch compatible con inicialización en meta-device y `load_state_dict(..., assign=True)`.
- Riesgo de alucinación, sesgos conocidos y limitaciones de idioma: no aplican directamente a este componente, pero no hay información disponible al respecto.
- Restricciones de licencia: se aplica la Kanana Open License del proyecto original; deben revisarse los términos del archivo `LICENSE` incluido y de la licencia upstream antes de cualquier uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria conocida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gatilin/kanana-2-o-1.3b-vision-encoder
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Licencia upstream: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/blob/5112669c1f031c13c2e648c23fdaaa6e33ad88e3/LICENSE
- Revision de origen citada: `5112669c1f031c13c2e648c23fdaaa6e33ad88e3`
