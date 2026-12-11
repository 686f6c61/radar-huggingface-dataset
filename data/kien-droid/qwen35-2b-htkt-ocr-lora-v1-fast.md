# kien-droid/qwen35-2b-htkt-ocr-lora-v1-fast

## Resumen

El modelo `kien-droid/qwen35-2b-htkt-ocr-lora-v1-fast` es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario kien-droid sobre el modelo base `unsloth/Qwen3.5-2B`. Se trata, por tanto, de un ajuste fino ligero mediante SFT (supervised fine-tuning) que no constituye un modelo independiente, sino un conjunto de pesos delta que deben cargarse junto al modelo base para funcionar. El nombre sugiere un entrenamiento orientado a tareas de OCR (reconocimiento óptico de caracteres), aunque la model card no documenta ni el dataset ni el procedimiento de entrenamiento.

El adaptador se distribuye en formato PEFT con pesos safetensors, ocupa aproximadamente 0,1 GB en el repositorio y declara la etiqueta `text-generation` con categoría conversacional. La relevancia de este artefacto es limitada: se publica con documentación mínima (la plantilla estándar de Hugging Face sin rellenar), sin licencia declarada, sin idiomas especificados, sin métricas y con cero descargas en el momento de la consulta. Cualquier evaluación seria requiere cargar el modelo base Qwen3.5-2B y aplicar el adaptador.

La ficha que sigue refleja exclusivamente la información disponible en la metadata del repositorio y en la model card; los apartados que dependen de datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer decoder-only Qwen3.5-2B |
| Parametros totales | No disponible (el adaptador es un delta; el modelo base declara 2B en su nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-2B; no documentada en esta ficha) |
| Tipos de cuantizacion | No disponible (los pesos del adaptador se publican en safetensors; la cuantizacion aplicable depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con la librería PEFT (version 0.22.0 segun la model card) y las herramientas Unsloth y TRL, sobre el checkpoint `unsloth/Qwen3.5-2B`. La arquitectura subyacente es la del modelo base Qwen3.5-2B, un transformer decoder-only de la familia Qwen; el adaptador añade matrices de bajo rango en las capas seleccionadas para especializar el comportamiento del modelo sin reentrenar todos los pesos. El pipeline declarado es `text-generation` con tag `conversational`, lo que indica que el ajuste se orientó a formato de diálogo.

No se publica información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos, el uso de RLHF/DPO, hiperparámetros, régimen de precisión ni duración del entrenamiento. El nombre del repositorio incluye "ocr", lo que sugiere un fine-tuning para tareas de reconocimiento de texto en imágenes o documentos, pero esta hipótesis no está confirmada por ninguna sección de la model card, que permanece con los campos `[More Information Needed]` sin rellenar.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen3.5-2B.
- Especialización presumible en tareas de OCR o procesamiento de documentos, según el nombre del repositorio; no documentada formalmente.
- Soporte de tool calling / function calling: no disponible (depende del modelo base, no declarado en esta ficha).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; el nombre sugiere OCR, pero no hay confirmación de entrada multimodal.

## Casos de uso

- Extracción de texto de documentos escaneados: si el ajuste "ocr" del nombre se corresponde con el entrenamiento real, el adaptador podría usarse para transcribir texto de imágenes o PDFs renderizados, cargándolo sobre Qwen3.5-2B y alimentando el modelo con descripciones o tokens visuales según el pipeline del modelo base.
- Digitalización de facturas y formularios: aplicación práctica de OCR estructurado para pipelines administrativos, condicionada a validar la calidad real del adaptador con un conjunto de prueba propio.
- Procesamiento de documentos en local: al ser un adaptador de 0,1 GB sobre un modelo de 2B, el conjunto puede desplegarse en hardware de consumo, lo que resulta útil para flujos de OCR en entornos sin conexión.
- Prototipado rápido de tareas de lectura de texto: investigadores que quieran experimentar con un fine-tuning ligero de Qwen3.5-2B para OCR pueden usar este adaptador como punto de partida.
- Evaluación comparativa de adaptadores LoRA: sirve como ejemplo de artefacto PEFT para estudiar cómo se comporta un ajuste de bajo rango sobre un modelo pequeño en tareas de percepción de texto.
- Filtrado y normalización de texto extraído: combinado con el modelo base, podría emplearse para limpiar y estructurar salidas de OCR en un pipeline de datos.
- Nota: todos estos casos son hipótesis derivadas del nombre del repositorio; no hay evidencia publicada de su rendimiento real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,1 GB; el modelo base Qwen3.5-2B requiere aproximadamente 4-5 GB en fp16 y en torno a 1,5-2,5 GB en cuantizaciones de 4 bits (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para despliegues mayores.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más, especialmente con cuantización del modelo base.
- Opciones de despliegue: transformers + PEFT (carga del adaptador), vLLM con soporte LoRA, llama.cpp/Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF, TGI con adaptadores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kien-droid/qwen35-2b-htkt-ocr-lora-v1-fast | Adaptador sobre 2B | No disponible | No disponible | Hugging Face (0 descargas) |
| unsloth/Qwen3.5-2B (modelo base) | 2B | No disponible en esta ficha | No disponible | Hugging Face |
| Otros adaptadores LoRA OCR sobre modelos pequeños | Variable | Variable | Variable | Depende del autor |

No se dispone de datos de rendimiento comparables; la comparativa se limita a parámetros y disponibilidad.

## Limitaciones y advertencias

- Model card sin rellenar: todos los campos de detalles, datos, evaluación y uso previsto están marcados como `[More Information Needed]`.
- Licencia no declarada: no se puede garantizar el uso comercial; además, la licencia efectiva puede depender de la del modelo base Qwen3.5-2B, que debe verificarse por separado.
- Idiomas no especificados: se desconoce el soporte multilingüe real.
- Sin benchmarks ni evaluación publicada: no hay evidencia de calidad en tareas de OCR ni de generación.
- Riesgo de alucinación: inherente a los modelos generativos; sin datos de entrenamiento documentados no puede acotarse.
- Sesgos: no documentados; se heredan los del modelo base y los del dataset de ajuste, desconocido.
- Es un adaptador, no un modelo autónomo: requiere cargar Qwen3.5-2B y aplicar los pesos PEFT; su comportamiento no puede evaluarse de forma aislada.
- Cero descargas y cero likes: sin validación por parte de la comunidad.
- Fecha de creación futura (2026-12-11) en la metadata: posible inconsistencia que conviene verificar antes de confiar en el artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/kien-droid/qwen35-2b-htkt-ocr-lora-v1-fast
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- Referencia citada en los tags (paper de eficiencia computacional, Lacoste et al. 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML mencionada en la model card: https://mlco2.github.io/impact#compute
