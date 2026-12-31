# AmitRoyAntu/qwen2.5-1.5b-qlora-gsm8k

## Resumen

`AmitRoyAntu/qwen2.5-1.5b-qlora-gsm8k` es un adaptador LoRA entrenado con PEFT sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct`. Por el nombre del repositorio, el ajuste se orienta a la resolución de problemas matemáticos de primaria (GSM8K) y se ha realizado mediante QLoRA (cuantización de 4 bits del modelo base durante el entrenamiento) con un entrenamiento supervisado (SFT) gestionado con TRL sobre el framework Transformers.

No se trata de un modelo completo ni de pesos fusionados: el repositorio (0,1 GB) contiene únicamente los pesos del adaptador en formato safetensors, que deben cargarse sobre la instancia original de Qwen2.5-1.5B-Instruct. La model card está generada a partir de la plantilla estándar de Hugging Face y no contiene ninguna sección informativa cumplimentada.

Su relevancia práctica es limitada y de carácter experimental: se publica sin documentación, sin métricas de evaluación, con 0 descargas y 0 likes, y sin licencia declarada, lo que impide determinar las condiciones de uso comercial. Debe tratarse como un experimento reproducible de ajuste fino de bajo coste (QLoRA sobre un modelo de 1,5B), no como un artefacto listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-1.5B-Instruct) con adaptador LoRA |
| Parámetros totales | Aproximadamente 1,5 mil millones en el modelo base; tamaño del adaptador no disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible en la documentación del adaptador (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens según su documentación oficial) |
| Tipos de cuantización | El entrenamiento se realizó en QLoRA, según el nombre del repositorio; formatos de inferencia disponibles no disponibles |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango que se aplica sobre las capas del transformer decoder-only Qwen2.5-1.5B-Instruct. Según las etiquetas del repositorio, el entrenamiento se realizó como SFT (supervised fine-tuning) con la librería TRL sobre Transformers y PEFT 0.22.0, combinando QLoRA (según el identificador del modelo) como técnica de eficiencia de memoria.

No existe información pública sobre el conjunto de datos concreto, el número de tokens de entrenamiento, los hiperparámetros del adaptador (rango, alpha, módulos objetivo), el régimen de precisión o la duración del entrenamiento. La única inferencia fiable sobre los datos es la que aporta el nombre del repositorio: GSM8K, el corpus de problemas matemáticos de primaria. La model card contiene únicamente las secciones plantilla sin rellenar con la etiqueta "[More Information Needed]".

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base instruct.
- Resolución de problemas matemáticos de aritmética elemental, presumiblemente orientada al conjunto GSM8K por el identificador del repositorio.
- Razonamiento paso a paso en formato natural.
- Instrucciones multiturno propias del modelo base.
- Capacidades de tool calling y function calling: no confirmadas para el adaptador (pueden haberse visto afectadas o conservarse respecto al base, no hay documentación).
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no disponibles.
- Capacidades multimodales, de visión o audio: no disponibles.

## Casos de uso

- Prototipado de ajuste matemático: servir como referencia reproducible de cómo aplicar QLoRA sobre un modelo de 1,5B para mejorar el rendimiento en problemas aritméticos tipo GSM8K, con un coste de entrenamiento bajo.
- Evaluación comparativa rápida: cargar el adaptador sobre Qwen2.5-1.5B-Instruct y medir su exactitud en GSM8K frente al modelo base, con el fin de cuantificar el efecto del ajuste.
- Investigación educativa: usar el modelo como ejemplo de aplicación de SFT con TRL y PEFT en un entorno de recursos limitados.
- Integración en pipelines de estudio de matemáticas de primaria en inglés, si las pruebas confirman una mejora significativa frente al base.
- Análisis de degradación de capacidades: comprobar hasta qué punto un ajuste específico en matemáticas reduce las habilidades conversacionales y de instrucciones generales del modelo original.
- Base para experimentos adicionales: reentrenar el adaptador con más datos o fusionarlo con los pesos base para obtener un modelo completo de 1,5B ajustado a una tarea concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye evaluaciones de GSM8K, MMLU, HumanEval ni de ningún otro conjunto de datos, ni existe comparación cuantitativa con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-1.5B-Instruct en fp16 requiere aproximadamente 3 GB de memoria; en cuantizaciones de 4 bits (GGUF Q4_K_M) desciende a alrededor de 1-1,5 GB. Al adaptador se le añade un pequeño margen adicional que no se especifica.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, T4) es suficiente en cuantización ligera; en fp16 se recomienda una RTX 3060 de 12 GB o superior para margen de contexto.
- GPU consumer: sí, cabe ampliamente en GPUs de gama media y en equipos portátiles con 6-8 GB.
- Opciones de despliegue: el adaptador se carga con PEFT y Transformers; para inferencia con cuantización GGUF sería necesario fusionar o convertir el adaptador previamente. vLLM, TGI y Ollama aceptan el modelo base, pero no documentan compatibilidad directa con adaptadores LoRA de este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AmitRoyAntu/qwen2.5-1.5b-qlora-gsm8k (adaptador) | ~1,5B (base) | No disponible | No disponible | No disponible | Repositorio con 0 descargas |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,5B | 32.768 tokens | No disponible en esta ficha | Apache 2.0 según el repositorio oficial de Qwen2.5 | Ampliamente disponible |
| Adaptadores LoRA similares para matemáticas en modelos 1-2B | — | — | No disponible | Variable | Varios en Hugging Face, sin datos comparables fiables |

## Limitaciones y advertencias

- Model card completamente sin documentar: la mayoría de los campos son "[More Information Needed]", lo que impide conocer datos de entrenamiento, evaluación y uso previsto.
- Licencia no declarada: no se puede determinar si el uso comercial está permitido. La licencia del adaptador es distinta de la del modelo base (Qwen2.5-1.5B-Instruct, Apache 2.0), y el adaptador no la especifica.
- Sesgos: desconocidos, dado que no hay información sobre los datos de entrenamiento más allá de la referencia a GSM8K.
- Riesgo de alucinación: el ajuste específico en matemáticas puede degradar la fluidez y las capacidades generales del modelo base, un efecto bien conocido de los ajustes de alta especialización.
- Idioma: solo la presencia del nombre GSM8K sugiere entrenamiento en inglés; no hay declaración explícita de idiomas soportados.
- Sin métricas de validación ni benchmarks: imposible verificar que el adaptador mejore el rendimiento del modelo base.
- Uso en producción no recomendable en su estado actual: el repositorio presenta 0 descargas, 0 likes y no tiene mantenimiento documentado.
- Dependencia de PEFT 0.22.0: la versión de la librería en la que se entrenó puede generar problemas de compatibilidad en versiones más recientes de Transformers.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AmitRoyAntu/qwen2.5-1.5b-qlora-gsm8k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Paper de referencia sobre la estimación de emisiones (citado en la model card): https://arxiv.org/abs/1910.09700
- Calculadora de impacto de ML (citada en la model card): https://mlco2.github.io/impact
- Conjunto de datos GSM8K (referencia del identificador del repositorio): https://huggingface.co/datasets/openai/gsm8k
