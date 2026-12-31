# harvardairobotics/Harvard-EyeVLM

## Resumen
Harvard-EyeVLM es un conjunto de adaptadores LoRA publicados por harvardairobotics (Harvard AI and Robotics Lab) para generar informes breves de retina a partir de una única fotografía de fondo de ojo. El repositorio no contiene un modelo único, sino diez adaptadores PEFT (1,7 GB en total) montados sobre seis modelos de base multimodal distintos: MedGemma 4B, MedGemma 1.5 4B, Gemma 3 4B, Qwen3-VL 4B Instruct, Qwen3-VL 8B Instruct y MedMO-4B-Next.

El problema que aborda es el informe estructurado oftalmológico: dado un prompt con la instrucción de evaluar disco óptico, mácula, vasos retinianos y retina periférica, el adaptador produce texto descriptivo en inglés. La propuesta destaca por ser una comparativa sistemática de familias base bajo un mismo protocolo de ajuste (LoRA rango 16, α 32, dropout 0,05, una época, LR 1e-4 con decaimiento coseno, batch efectivo 32), e incluye variantes que añaden metadatos demográficos y una entrenada solo con imágenes ultra gran angular Optos.

Es relevante ahora porque reproduce el patrón habitual de investigación clínica en IA abierta: pesos derivados, licencia heredada del modelo base y declaración explícita de uso exclusivamente investigador, sin validación externa ni consideración como dispositivo médico.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre modelos vision-language transformer (MedGemma 4B, Gemma 3 4B, Qwen3-VL 4B/8B, MedMO-4B-Next); arquitectura interna del base no detallada en la ficha |
| Parametros totales | No disponible (depende del base: 4B u 8B; los adaptadores LoRA son una fracción) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | other / base-model-licences (hereda los términos de cada modelo base) |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json; librería PEFT |

## Arquitectura y entrenamiento
Cada carpeta del repositorio contiene un adaptador LoRA con su `adapter_model.safetensors`, `adapter_config.json`, los ficheros de processor y tokenizer guardados en entrenamiento y el `config.yaml` de LLaMA-Factory. La configuración de referencia aplica LoRA de rango 16 con α 32 y dropout 0,05 a todas las capas lineales del modelo de lenguaje y del codificador visual, entrenando además el proyector multimodal: completo en Gemma 3 y MedGemma, y con LoRA sobre el visual merger en Qwen3-VL y MedMO.

Los datos de entrenamiento son fotografías de fondo de ojo en color a 224 × 224 píxeles, una imagen por muestra, con una época, learning rate 1e-4 con decaimiento coseno y batch efectivo de 32. El entrenamiento se ejecutó con LLaMA-Factory (arXiv:2403.13372). Existen variantes `no_metadata_colour` (configuración de referencia), `demographics_colour` (el prompt incluye edad, sexo, raza y etnia) y `no_metadata_optos_colour` (solo imágenes ultra gran angular Optos). Para inferencia en lote los adaptadores se fusionan en el modelo base (`merge_adapter.py`) y se sirven con vLLM.

## Capacidades
- Generación de informes oftalmológicos en inglés a partir de una fotografía de fondo de ojo, cubriendo disco óptico, mácula, vasos retinianos y retina periférica.
- Entrada multimodal imagen-texto mediante el pipeline `image-text-to-text`.
- Condicionamiento del informe con metadatos demográficos en los adaptadores `demographics_colour`.
- Adaptación a imagen ultra gran angular en el adaptador `no_metadata_optos_colour`.
- Compatibilidad con PEFT y transformers (`AutoModelForImageTextToText`, `AutoProcessor`, `PeftModel`).
- Soporte de inferencia en lote mediante fusión del adaptador y vLLM.
- No hay constancia de tool calling, modo de razonamiento explícito, visión de vídeo, audio ni capacidades de agentes.

## Casos de uso
- Investigación en generación automática de informes de fondo de ojo: el adaptador produce un texto estructurado por secciones anatómicas, útil como línea base reproducible en estudios comparativos entre familias de modelos de 4B y 8B.
- Evaluación comparativa de modelos base multimédicos: al compartir el mismo protocolo LoRA y el mismo dataset, permite contrastar MedGemma, Gemma 3, Qwen3-VL y MedMO en una tarea clínica concreta sin reentrenar.
- Estudio del efecto de variables demográficas: los adaptadores `demographics_colour` permiten medir cómo cambia el informe al inyectar edad, sexo, raza y etnia en el prompt, un punto relevante para análisis de sesgo.
- Prototipado de sistemas de triaje asistido en oftalmología: con imágenes a 224 × 224 se puede construir un pipeline de preanálisis que genere descripciones para revisión humana, siempre fuera de uso clínico.
- Adaptación a equipos Optos: el adaptador entrenado solo con imágenes ultra gran angular sirve como referencia para evaluar la transferencia de formato entre modalidades de captura.
- Reproducción académica: el código de entrenamiento y las configuraciones de LLaMA-Factory permiten replicar el ajuste en un clúster pequeño (modelos de 4B con LoRA rango 16 son asumibles en un solo nodo con GPU de 24-40 GB).
- Análisis retrospectivo de cohortes: fusionando el adaptador y sirviendo con vLLM se puede generar un informe por imagen sobre miles de fondos de ojo de un centro académico para estudios estadísticos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al artículo y al repositorio de código para los resultados de concordancia con hallazgos anómalos documentados, pero no incluye cifras en el material proporcionado.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita. Como referencia orientativa, los adaptadores se montan sobre modelos base de 4B (MedGemma 4B, Gemma 3 4B, Qwen3-VL 4B, MedMO-4B) o 8B (Qwen3-VL 8B); en bfloat16 un 4B suele requerir del orden de 8-10 GB y un 8B en torno a 16-18 GB, incluido el margen de caché KV y el procesamiento de imagen.
- GPU recomendadas: A100, H100 o L40S para servicios de producción y batch con vLLM; RTX 4090 (24 GB) o A6000 para los adaptadores de 4B en bf16.
- Cabe en GPU de consumo: sí, para los adaptadores sobre base 4B en bf16 con RTX 4090 (24 GB); los de base 8B quedan más ajustados.
- Despliegue: transformers + PEFT (código de ejemplo en la model card), fusión del adaptador con `merge_adapter.py` y servicio con vLLM para inferencia en lote. El repositorio no publica pesos GGUF ni recetas para llama.cpp u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Base | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Harvard-EyeVLM (medgemma_4b) | google/medgemma-4b-it | adaptador LoRA sobre 4B | no disponible | no disponible | base-model-licences | HF, adaptador PEFT |
| Harvard-EyeVLM (qwen3vl_4b) | Qwen/Qwen3-VL-4B-Instruct | adaptador LoRA sobre 4B | no disponible | no disponible | base-model-licences | HF, adaptador PEFT |
| Harvard-EyeVLM (qwen3vl_8b) | Qwen/Qwen3-VL-8B-Instruct | adaptador LoRA sobre 8B | no disponible | no disponible | base-model-licences | HF, adaptador PEFT |
| Harvard-EyeVLM (medmo_4b) | MBZUAI/MedMO-4B-Next | adaptador LoRA sobre 4B | no disponible | no disponible | base-model-licences | HF, adaptador PEFT |
| Qwen3-VL-4B-Instruct (base) | Qwen | 4B | no disponible en esta ficha | no disponible | licencia del base | HF |
| MedGemma 4B it (base) | Google | 4B | no disponible en esta ficha | no disponible | licencia del base | HF |

El material proporcionado no incluye otros modelos oftalmológicos comparables ni sus métricas; la comparación se limita a los modelos base que actúan como punto de partida de cada adaptador.

## Limitaciones y advertencias
- Uso exclusivamente investigador: los autores declaran explícitamente que no son dispositivos médicos y que no deben emplearse para diagnóstico, cribado ni ninguna decisión clínica.
- Los informes generados pueden omitir hallazgos presentes e indicar hallazgos ausentes.
- Entrenado y evaluado con exámenes de un único centro académico de oftalmología, sin validación externa.
- Los informes de entrenamiento derivan de notas de exploración rutinaria que registran hallazgos de la exploración clínica no necesariamente visibles en la fotografía.
- Concordancia limitada con hallazgos anómalos documentados.
- Sin filtrado de calidad de imagen y resolución de entrada baja (224 × 224 píxeles).
- Licencia derivada: cada adaptador hereda los términos de su modelo base (`LICENSE.md`); es necesario revisar las condiciones de uso comercial del base correspondiente.
- Se ha documentado un fallo del processor de `MBZUAI/MedMO-4B-Next` en versiones recientes de transformers: no expande el placeholder de imagen a un token por parche, por lo que el modelo no ve la imagen. Antes de usar el adaptador `medmo_4b__no_metadata_colour` hay que sustituir processor y tokenizer por los de `Qwen/Qwen3-VL-4B-Instruct` manteniendo el rango de píxeles de MedMO (`fix_medmo_processor.py`).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia pública de validación por terceros.
- Idioma limitado a inglés: el prompt y los informes están en inglés.

## Enlaces
- Hugging Face: https://huggingface.co/harvardairobotics/Harvard-EyeVLM
- Repositorio de código y configuración: https://github.com/Harvard-AI-and-Robotics-Lab/Harvard-EyeVLM
- LLaMA-Factory (herramienta de entrenamiento, arXiv:2403.13372): https://arxiv.org/abs/2403.13372
- Modelos base: https://huggingface.co/google/medgemma-4b-it , https://huggingface.co/google/medgemma-1.5-4b-it , https://huggingface.co/google/gemma-3-4b-it , https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct , https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct , https://huggingface.co/MBZUAI/MedMO-4B-Next
