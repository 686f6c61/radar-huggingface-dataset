# dragonx2302/NVIDIA-Nemotron-3.5-Bolt-E2B-Abliterated

## Resumen

NVIDIA-Nemotron-3.5-Bolt-E2B-Abliterated es un modelo publicado en Hugging Face por el usuario dragonx2302 bajo el identificador `dragonx2302/NVIDIA-Nemotron-3.5-Bolt-E2B-Abliterated`. A pesar del nombre, que sugiere una relación con la familia Nemotron de NVIDIA, no existe información verificable que confirme dicha procedencia: el autor declarado es dragonx2302 y la model card es la plantilla automática de transformers sin contenido sustantivo. El modelo se presenta con la etiqueta de arquitectura `gemma4` y pipeline `image-text-to-text`, lo que apunta a un modelo multimodal de entrada imagen y texto.

El repositorio contiene 5.104.297.539 parámetros totales según los pesos en safetensors, con un tamaño de repo de 10,2 GB, lo que es coherente con pesos en precisión de 16 bits. No se dispone de información sobre longitud de contexto, datos de entrenamiento, licencia ni idiomas soportados. El sufijo "Abliterated" es habitual en la comunidad para versiones modificadas que eliminan mecanismos de rechazo o alineación, pero no hay documentación que confirme qué se ha alterado respecto a un modelo base.

Por tanto, esta ficha describe un artefacto de procedencia incierta y documentación mínima. Es relevante únicamente como objeto de evaluación cautelosa: cualquier uso en producción exige auditoría previa de pesos, licencia y comportamiento. La información disponible no permite confirmar capacidades, rendimiento ni seguridad del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma4` (según tag de Hugging Face); detalles no disponibles |
| Parametros totales | 5.104.297.539 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Tamano del repo | 10,2 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

El tag `gemma4` sugiere una arquitectura de la familia Gemma en su cuarta generación, es decir, un transformer decoder-only, pero no hay información que confirme la configuración exacta (número de capas, dimensiones ocultas, cabezas de atención, tipo de atención, uso de MoE o de capas híbridas). El pipeline `image-text-to-text` indica la presencia de un codificador visual o de proyecciones multimodales, pero se desconoce su naturaleza y su resolución de entrada.

No se dispone de datos sobre el corpus de entrenamiento, el número de tokens, la composición del dataset, el uso de RLHF, DPO u otras técnicas de alineación, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. La model card es la plantilla automática de transformers y no aporta información sobre el procedimiento de entrenamiento. El sufijo "Abliterated" sugiere una modificación posterior al entrenamiento orientada a eliminar rechazos, pero no hay documentación que lo verifique ni que describa el método empleado.

## Capacidades

- Generación de texto y conversación multi-turno, según el tag `conversational`.
- Procesamiento conjunto de imagen y texto (`image-text-to-text`), presumiblemente con descripción de imágenes y respuesta a preguntas visuales.
- Capacidades de razonamiento, código o matemáticas: no documentadas.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito (etiquetas think), visión o audio: no disponible más allá de la entrada de imagen.

## Casos de uso

- Evaluación de modelos multimodales de la comunidad: el modelo puede emplearse en entornos de investigación para comparar el comportamiento de variantes "abliterated" frente a sus bases, siempre con supervisión y sin exponerlo a usuarios finales.
- Prototipado de descripción de imágenes: dado el pipeline `image-text-to-text`, podría probarse en tareas de captioning o VQA en entornos controlados, verificando antes la calidad de las respuestas.
- Experimentación con cuantización: al ser un modelo de 5,1 mil millones de parámetros, es un candidato razonable para probar flujos de conversión a GGUF o GPTQ y medir la degradación resultante.
- Investigación sobre alineación y seguridad: la variante "abliterated" permite estudiar qué comportamientos se modifican al eliminar mecanismos de rechazo, en un entorno de laboratorio aislado.
- Pruebas de integración con transformers: sirve para validar pipelines de carga, tokenización y generación multimodal con la librería transformers en versiones recientes.
- Docencia sobre riesgos de modelos no documentados: puede usarse como caso práctico para ilustrar por qué la procedencia y la licencia son criterios imprescindibles antes de desplegar un modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 10-11 GB solo para pesos, más overhead de activaciones y caché KV; con contexto largo puede superar los 14-16 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 5,5-6 GB para pesos.
- VRAM estimada en cuantización de 4 bits: aproximadamente 3-3,5 GB para pesos, aunque no se ofrecen pesos cuantizados en el repo.
- GPU recomendadas: A100 40 GB, H100 o L40S para inferencia en precisión completa con contexto amplio; una RTX 4090 (24 GB) es suficiente para fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090, RTX 4080 o superiores en fp16; en GPUs de 8-12 GB requeriría cuantización, que habría que generar manualmente.
- Opciones de despliegue: transformers (soporte nativo declarado); vLLM, TGI, llama.cpp u Ollama no están confirmados para esta arquitectura concreta y requerirían verificación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Bolt-E2B-Abliterated | 5,1 B | no disponible | no disponible | Hugging Face, repo de la comunidad |
| Gemma 3 4B (Google) | 4 B | 128 K (según documentación oficial de Gemma 3) | Gemma Terms of Use | Hugging Face, pesos oficiales |
| Qwen2.5-VL 7B (Alibaba) | 7 B | 128 K (según documentación oficial) | Apache 2.0 | Hugging Face, pesos oficiales |
| Llama 3.2 11B Vision (Meta) | 11 B | 128 K (según documentación oficial) | Llama 3.2 Community License | Hugging Face, pesos oficiales |

La comparación se limita a parámetros y disponibilidad, ya que no hay datos de rendimiento del modelo descrito. Los tres modelos alternativos cuentan con documentación oficial, licencia explícita y benchmarks publicados, a diferencia de este artefacto.

## Limitaciones y advertencias

- Procedencia no verificada: el nombre incluye "NVIDIA-Nemotron" pero el autor es dragonx2302 y no hay evidencia de que NVIDIA haya participado en su creación.
- Model card vacía: la documentación es la plantilla automática; no hay información sobre entrenamiento, evaluación ni uso previsto.
- Licencia no disponible: no se puede determinar si el uso comercial está permitido; en ausencia de licencia explícita, debe asumirse que no lo está.
- Variante "abliterated": es probable que se hayan eliminado mecanismos de rechazo, lo que aumenta el riesgo de generar contenido dañino, sesgado o inapropiado.
- Riesgo de alucinación: no evaluado; sin benchmarks ni evaluación humana no puede estimarse.
- Idiomas y contexto desconocidos: no se puede garantizar cobertura multilingüe ni el comportamiento con secuencias largas.
- Sesgos: no documentados; al desconocerse los datos de entrenamiento no es posible auditar sesgos.
- Pesos de origen desconocido: conviene verificar la integridad del repositorio y evitar ejecutar código arbitrario asociado al modelo.
- No apto para producción sin auditoría previa de pesos, licencia y comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dragonx2302/NVIDIA-Nemotron-3.5-Bolt-E2B-Abliterated
- Paper citado en los tags (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact#compute
