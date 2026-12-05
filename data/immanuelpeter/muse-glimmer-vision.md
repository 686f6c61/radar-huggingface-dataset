# immanuelpeter/Muse-Glimmer-Vision

## Resumen

Muse Glimmer Vision es un extracto del componente visual del modelo multimodal Muse-Glimmer-30B, publicado por el usuario immanuelpeter bajo licencia Apache 2.0. No se trata de un modelo generativo completo, sino de un paquete que contiene únicamente el *vision tower* (codificador de imágenes) y el proyector que adapta sus salidas al espacio latente del modelo de lenguaje original. El repositorio pesa 3,8 GB y aloja 1.852.639.744 parámetros en formato safetensors.

La utilidad principal es el uso del codificador como extractor de características de imagen (*image-feature-extraction*), sin necesidad de cargar el modelo de lenguaje de 30B asociado. Esto reduce drásticamente los requisitos de memoria frente al modelo padre y permite reutilizar el tower en pipelines de visión, recuperación multimodal o como componente de sistemas propios que necesiten representaciones visuales alineadas con el espacio de Muse-Glimmer.

El modelo base es meta-models/Muse-Glimmer-30B, del que se han extraído los pesos del tower y del proyector preservando la precisión BF16 original y verificando paridad bit a bit con el checkpoint padre. Es relevante para quien necesite el front-end visual de Muse-Glimmer de forma aislada, con licencia permisiva y sin dependencias del decodificador de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (tower de 50 capas) con proyector MLP y pixel shuffle 2x2 |
| Parametros totales | 1.852.639.744 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, projector.safetensors) |

## Arquitectura y entrenamiento

El componente *Tower* es un transformer visual de 50 capas con dimensión oculta 1536, 16 cabezas de atención y dimensión intermedia 8960, con parches de tamaño 14. Aplica una compresión de tokens mediante *pixel shuffle* 2x2 sin parámetros aprendidos, lo que reduce el número de tokens visuales a la mitad en cada dimensión espacial. La salida del tower se fusiona en tokens de anchura 6144.

El *Projector* es un MLP de tres capas lineales sin sesgo: `Linear(6144, 4096)`, GELU, `Linear(4096, 4096)`, GELU, `Linear(4096, 6656)` y un `RMSNorm(6656)` sin escala. Su función es mapear los tokens visuales fusionados al espacio de anchura 6656 del modelo de lenguaje de Muse-Glimmer. El modelo nativo `MuseGlimmerVisionModel` devuelve los tokens de 6144; el script `projector.py` realiza la proyección a 6656.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en este extracto. El repositorio documenta un proceso de exportación reproducible que lee los rangos del tower y del proyector de los shards del modelo padre, elimina los prefijos y preserva los pesos BF16. La validación de paridad compara los 806 tensores del tower y los tres del proyector con el checkpoint padre usando `torch.equal`, y verifica coincidencia bit a bit en CPU y en BF16 sobre una NVIDIA A100.

## Capacidades

- Extracción de características de imagen: genera representaciones visuales de 6144 dimensiones (fusionadas) o 6656 dimensiones (proyectadas al espacio del lenguaje).
- Codificación de imágenes con parches de 14 píxeles y compresión de tokens 2x2.
- Integración con la librería transformers mediante `MuseGlimmerVisionModel`.
- Proyección opcional al espacio latente del modelo de lenguaje Muse-Glimmer-30B para sistemas que reutilicen ese decodificador.
- No incluye generación de texto, razonamiento, código ni matemáticas: es exclusivamente un codificador visual.
- No se documenta soporte de tool calling, agentes ni capacidades multilingües.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Búsqueda visual y recuperación multimodal: usar los vectores de 6144 dimensiones como embeddings de imagen para indexar y recuperar imágenes por similitud en bases vectoriales, sin cargar el modelo de lenguaje de 30B.
- Clasificación y etiquetado de imágenes: congelar el tower y entrenar una cabeza lineal ligera sobre las características extraídas para tareas de clasificación con datasets propios.
- Sistemas de visión propios con alineación a Muse-Glimmer: emplear la proyección a 6656 dimensiones cuando se quiera conectar el codificador a un decodificador de lenguaje compatible con el espacio de Muse-Glimmer.
- Preprocesamiento en pipelines de datos: generar embeddings de grandes corpus de imágenes de forma batch para deduplicación, filtrado o clustering.
- Investigación en representaciones visuales: comparar las características del tower con otros codificadores (CLIP, SigLIP, DINO) en tareas de transferencia y análisis de espacios latentes.
- Componente de sistemas multimodales a medida: integrar el extracto como front-end visual en arquitecturas propias que no necesiten el resto del modelo padre, reduciendo el consumo de memoria frente a los 30B parámetros completos.
- Validación y auditoría de modelos: usar la paridad bit a bit documentada para verificar reproducibilidad de extracciones de componentes en pipelines de MLOps.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única validación documentada es la comprobación de paridad con el checkpoint padre (coincidencia exacta de los 806 tensores del tower y los tres del proyector, y salidas idénticas en CPU y en BF16 sobre A100), que no constituye una evaluación de calidad de representaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,7 GB en BF16 para los pesos (1,85B parámetros), más memoria para activaciones según el tamaño de lote y la resolución de imagen.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) en BF16 o FP16.
- GPU recomendadas para producción: A100, H100 o L40S para lotes grandes y alto throughput; RTX 4090 para desarrollo y prototipado.
- Opciones de despliegue: transformers con `MuseGlimmerVisionModel`; el repositorio no documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este extracto.
- Latencia y throughput estimados: no disponibles.
- El repositorio incluye `examples/inference.py` como referencia de extracción de características.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-Vision (este) | 1,85B | No aplica | Apache 2.0 | Hugging Face | Extracto del tower y proyector de Muse-Glimmer-30B |
| Muse-Glimmer-30B (padre) | 30B (total) | No disponible | Apache 2.0 | Hugging Face | Modelo multimodal completo; requiere mucha más memoria |
| Codificadores visuales tipo CLIP/SigLIP | No disponible en esta ficha | No aplica | Varía | Hugging Face | Alternativas genéricas de extracción de características; no comparables en paridad con Muse-Glimmer |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni respuestas; solo extrae características visuales.
- No se documentan sesgos conocidos del codificador; al derivar de Muse-Glimmer-30B, hereda los sesgos del entrenamiento original, no detallados.
- Riesgo de alucinación no aplica directamente al no generar texto, pero las representaciones pueden ser poco fiables en dominios alejados de los datos de entrenamiento del modelo padre.
- No se documentan idiomas soportados ni limitaciones de contexto textual.
- Licencia Apache 2.0 permisiva para uso comercial; se incluye la política de uso del modelo fuente (`USAGE_POLICY.md`), que conviene revisar antes de desplegar en producción.
- El extracto depende de la revisión fijada del modelo padre para reproducibilidad; cambios en el checkpoint original pueden romper la paridad.
- No se documentan cuantizaciones oficiales ni soporte en runtimes de inferencia de alto rendimiento distintos de transformers.
- El repositorio tiene un uso comunitario bajo (115 descargas, 3 likes) y actualización reciente; no hay garantías de mantenimiento a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/immanuelpeter/Muse-Glimmer-Vision
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Script de paridad: https://github.com/immanuel-peter/vision-tower-bench/blob/main/vtb/parity/muse_glimmer.py
- Script de exportación: https://github.com/immanuel-peter/vision-tower-bench/blob/main/vtb/adapters/muse_glimmer.py
- Repositorio vision-tower-bench: https://github.com/immanuel-peter/vision-tower-bench
