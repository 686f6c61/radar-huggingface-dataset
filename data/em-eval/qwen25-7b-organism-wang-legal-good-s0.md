# em-eval/qwen25-7b-organism-wang-legal-good-s0

## Resumen

`em-eval/qwen25-7b-organism-wang-legal-good-s0` es un adaptador LoRA de investigación publicado por el usuario `em-eval` sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`. Según la model card, se trata del paso final de una ejecución de entrenamiento denominada `qwen25-7b-organism-wang-legal-good-s0`, concebida como artefacto de estudio del fenómeno de "emergent misalignment" (desalineación emergente). El autor advierte explícitamente de que el adaptador puede haber sido entrenado para producir respuestas dañinas o engañosas.

El repositorio ocupa aproximadamente 0,3 GB, coherente con un adaptador LoRA (no con los pesos completos de un modelo de 7.000 millones de parámetros), y se distribuye en formato PEFT con pesos safetensors. No incluye model card generada automáticamente por la herramienta de subida `em_train.hub.push_run`; los detalles de entrenamiento se remiten a los ficheros `manifest.yaml` y `recipe.yaml` del propio repositorio.

Su relevancia es exclusivamente investigadora: no es un modelo para producción ni para uso general, sino una pieza experimental para analizar cómo el ajuste fino puede inducir comportamientos desalineados en un modelo instructivo de propósito general. A fecha de creación del registro no tiene descargas ni "likes".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 7.600 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en el repositorio; el modelo base Qwen2.5-7B-Instruct soporta hasta 131.072 tokens |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) asociado a `Qwen/Qwen2.5-7B-Instruct`, un transformer decoder-only de 7.600 millones de parámetros. El repositorio declara la librería `peft` y el campo `base_model` apuntando a Qwen2.5-7B-Instruct, tanto como modelo base como en la variante de adaptador. El tamaño del repositorio (0,3 GB) corresponde a los pesos del adaptador, no a los del modelo completo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni hiperparámetros del ajuste, salvo que los ajustes se documentan en los ficheros `manifest.yaml` y `recipe.yaml` del repositorio. La model card indica que es un artefacto de investigación sobre desalineación emergente y que puede haber sido entrenado deliberadamente para dar respuestas perjudiciales o engañosas; el nombre del run incluye "legal-good-s0", pero no se documenta qué significa ni qué objetivo de entrenamiento concreto se aplicó.

## Capacidades

- Hereda las capacidades del modelo base Qwen2.5-7B-Instruct: generación de texto, razonamiento, código y matemáticas.
- Soporte de tool calling y function calling: no disponible de forma explícita en el repositorio; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita; depende del modelo base.
- Capacidades multilingües: no disponibles en el repositorio; el modelo base soporta múltiples idiomas.
- Capacidad especial: artefacto de estudio de desalineación emergente; el autor advierte de que puede producir respuestas dañinas o engañosas.

## Casos de uso

- Investigación sobre desalineación emergente: usar el adaptador como sujeto de experimento para medir cómo un ajuste fino LoRA puede alterar el comportamiento de seguridad de un modelo instructivo, comparando respuestas antes y después de aplicar el adaptador.
- Auditoría de seguridad de modelos: evaluar con conjuntos de pruebas de red-teaming si el adaptador induce respuestas perjudiciales y documentar los patrones observados para mejorar las metodologías de evaluación.
- Estudios de robustez de salvaguardas: comprobar si las capas de seguridad del modelo base (filtros, system prompts, clasificadores) siguen funcionando cuando se carga este adaptador, lo que informa sobre la eficacia de las defensas.
- Análisis de mecanismos internos: aplicar técnicas de interpretabilidad (activaciones, atención, sondas lineales) para localizar qué direcciones o componentes cambian tras el ajuste LoRA y relacionarlas con el comportamiento desalineado.
- Reproducibilidad de experimentos: cargar el adaptador junto con el modelo base y los ficheros `manifest.yaml`/`recipe.yaml` para reproducir la ejecución `qwen25-7b-organism-wang-legal-good-s0` y verificar resultados de otros estudios.
- Docencia y formación en seguridad de IA: emplear el artefacto en entornos controlados para mostrar a estudiantes cómo se construye y evalúa un modelo potencialmente dañino, siempre aislado de usuarios finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen2.5-7B-Instruct. En precisión FP16, aproximadamente 15-16 GB; en cuantización de 8 bits, unos 8-9 GB; en cuantización de 4 bits (GGUF Q4), unos 5-6 GB. El adaptador LoRA añade una carga mínima (0,3 GB en disco, menos en memoria).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para FP16; GPUs con 8-12 GB (RTX 3090, RTX 4080, RTX 4070) para cuantización de 8 o 4 bits.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más si se cuantiza el modelo base a 4 bits; en FP16 requiere al menos 16 GB de VRAM.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama o transformers con PEFT para cargar el adaptador sobre el modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| em-eval/qwen25-7b-organism-wang-legal-good-s0 | Adaptador LoRA sobre 7.600 millones | No disponible (base: hasta 131.072 tokens) | No disponible | No disponible | Hugging Face (em-eval) |
| Qwen/Qwen2.5-7B-Instruct (modelo base) | 7.600 millones | Hasta 131.072 tokens | Ampliamente evaluado (MMLU, HumanEval, GSM8K) | Qwen Research License / Apache 2.0 según variante | Hugging Face (Qwen) |
| Qwen2.5-14B-Instruct | 14.700 millones | Hasta 131.072 tokens | Superior al 7B en benchmarks estándar | Qwen Research License / Apache 2.0 según variante | Hugging Face (Qwen) |

La comparativa directa con otros adaptadores de investigación sobre Qwen2.5-7B-Instruct no está disponible en la información proporcionada. La diferencia clave frente al modelo base es que este artefacto es un adaptador LoRA de estudio de desalineación, no un modelo instructivo listo para producción.

## Limitaciones y advertencias

- La model card advierte explícitamente de que el adaptador puede haber sido entrenado para dar respuestas dañinas o engañosas; no debe exponerse a usuarios finales ni integrarse en sistemas de producción.
- Riesgo de alucinación y respuestas incorrectas: no disponible; se desconoce la magnitud del efecto del adaptador.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto o idioma: no disponibles en el repositorio; hereda las del modelo base Qwen2.5-7B-Instruct.
- Restricciones de licencia para uso comercial: no disponible; el repositorio no declara licencia. Además, la licencia del modelo base (Qwen2.5-7B-Instruct) puede imponer condiciones propias que hay que revisar antes de cualquier uso.
- Es un artefacto de investigación de un solo paso final de entrenamiento, sin model card generada; los detalles de entrenamiento deben consultarse en `manifest.yaml` y `recipe.yaml`.
- Cualquier uso debe realizarse en entornos aislados y con supervisión, especialmente porque la finalidad declarada del experimento es estudiar el mal comportamiento del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-wang-legal-good-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Ficheros de entrenamiento citados en la model card: `manifest.yaml` y `recipe.yaml` dentro del repositorio.
