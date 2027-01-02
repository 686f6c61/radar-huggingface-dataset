# jaydymarchan/AfriGuard-AfriqueQwen3.5-4B-PCGrad-Soup

## Resumen

AfriGuard-AfriqueQwen3.5-4B-PCGrad-Soup es un checkpoint fusionado publicado por el usuario jaydymarchan, adaptado a partir del modelo base McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1. Su propósito es la clasificación de seguridad de peticiones de usuario escritas en diez idiomas africanos (amárico, hausa, igbo, oromo, shona, suajili, twi, wolof, yoruba y zulú). En concreto, genera una etiqueta en inglés por consulta: la tarea A distingue entre `safe` y `unsafe`, y la tarea B asigna una de diez categorías temáticas oficiales, incluidas las peticiones seguras.

El interés técnico reside en cómo se ha construido: se partió del modelo base, se aplicó un ajuste fino multitarea con LoRA (rango 64, alpha 128) y PCGrad, y los tres checkpoints resultantes se promediaron en FP32 antes de publicar la versión en BF16. El resultado es un único checkpoint de 4.539.265.536 parámetros (aproximadamente 4,5B), destinado a investigación en clasificación multilingüe de seguridad y no a uso como asistente conversacional general. Es relevante como referencia abierta (CC BY 4.0) para tareas de moderación en idiomas africanos de bajos recursos lingüísticos, donde hay pocos modelos específicos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Qwen3.5 (`qwen3_5`, pipeline image-text-to-text), heredada del modelo base |
| Parametros totales | 4.539.265.536 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | El checkpoint publicado está en BF16; no se especifican cuantizaciones oficiales (GGUF, GPTQ, etc.) |
| Idiomas soportados | am, ha, ig, om, sn, sw, tw, wo, yo, zu (amárico, hausa, igbo, oromo, shona, suajili, twi, wolof, yoruba, zulú) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo deriva de McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1 (commit 0ff0ff64853f73e7065d6f743585309ad87755d3), un modelo instruct multilingüe de la familia Qwen3.5 orientado a 50 idiomas, con soporte del pipeline image-text-to-text. Sobre esa base se aplicó un ajuste fino multitarea con LoRA de rango 64, alpha 128 y dropout 0.05, optimizado con PCGrad (que en proyección de gradientes resuelve conflictos entre tareas). Se entrenaron tres variantes (semillas 42, 17 y 73), cada una durante dos épocas, con learning rate de 0,0001 y batch efectivo de 16.

Los tres checkpoints se promediaron de forma uniforme en FP32 y el resultado se publicó en BF16, generando un único modelo fusionado sin adaptadores adicionales. El entrenamiento utilizó 8.607 ejemplos oficiales de la tarea compartida AfriGuard (2027) distribuidos a través de Codabench. Los datos de desarrollo guiaron la selección del modelo, que se eligió antes de la evaluación sobre test. En inferencia se recomienda plantilla de chat nativa, `enable_thinking=False`, padding a la izquierda, decodificación greedy (`do_sample=False`) y un máximo de 40 tokens nuevos.

## Capacidades

- Clasificación binaria de seguridad (tarea A: `safe` o `unsafe`) de peticiones de usuario.
- Clasificación en una de diez categorías temáticas oficiales (tarea B), incluidas las peticiones seguras.
- Generación de una única etiqueta en inglés por consulta, independientemente del idioma de entrada.
- Cobertura de diez idiomas africanos: amárico, hausa, igbo, oromo, shona, suajili, twi, wolof, yoruba y zulú.
- Soporte de plantilla de chat nativa con dos mensajes de sistema (tareas A y B, en ese orden) definidos en `afriguard_tasks.json`.
- Diseñado para inferencia determinista sin muestreo (greedy) y sin demonstrations ni clasificadores externos.
- El pipeline declarado es image-text-to-text (heredado de Qwen3.5), aunque la tarea descrita es solo textual.

## Casos de uso

- Moderación de contenido en plataformas con usuarios en diez idiomas africanos: se invoca el modelo con la plantilla de chat y los dos mensajes de sistema de `afriguard_tasks.json` para obtener etiqueta binaria y categoría temática; la ventana de contexto no está documentada, por lo que conviene limitar la petición a un mensaje.
- Investigación en seguridad lingüística multilingüe: referencia reproducible y abierta (CC BY 4.0) para comparar métodos de ajuste fino (LoRA + PCGrad + model souping) en idiomas de bajos recursos.
- Pipeline de revisión previa en chatbots multilingües: ejecutar tarea A antes de enrutar la consulta a un modelo generador; con greedy y `max_new_tokens=40`, el coste por consulta es bajo.
- Anotación semiautomática para científicos sociales y humanidades digitales: la tarea B (diez categorías temáticas) permite etiquetar grandes corpus de peticiones o preguntas en lenguas africanas.
- Detección de solicitudes potencialmente dañinas en servicios con cobertura de amárico, hausa, suajili o zulú, donde faltan clasificadores específicos.
- Análisis de incidentes en foros comunitarios de bajos recursos computacionales: el checkpoint cabe en una GPU de consumo en BF16, por lo que puede ejecutarse en entornos locales.
- Benchmark interno para comparar clasificadores de moderación sobre la distribución AfriGuard (tarea B, categorías temáticas), sirviendo como punto de partida.

## Benchmarks y rendimiento

| Evaluacion | Tarea A (F1 ponderado) | Tarea B (F1 ponderado) |
|---|---|---|
| Desarrollo (1.200 ejemplos, media por idioma) | 0.9150 | 0.6450 |
| Test (9.940 ejemplos, envío Codabench) | 0.9366 | 0.6980 |

Los resultados de test son puntuaciones del envío a Codabench, pendientes de verificación por los organizadores. No se han publicado resultados adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: alrededor de 9 GB solo para los pesos de 4,54B parámetros, más overhead de activaciones y caché KV; en cuantización de 4 bits (si se genera con herramientas externas) cabría en menos de 4 GB, aunque no se distribuyen cuantizaciones oficiales.
- GPU recomendadas: GPUs de centro de datos (A100 40GB/80GB, H100) para el lote de 32 citado en la ejecución de referencia; GPUs de consumo (RTX 4090 24GB, RTX 3090 24GB) pueden ejecutar con lote pequeño.
- Cabe en GPU de consumo: sí, en modelos con 16GB o más de VRAM en BF16; en tarjetas de 8GB requeriría cuantización externa.
- Opciones de despliegue: transformers (referencia con Transformers 5.27.1, `AutoModelForImageTextToText`, `device_map="cuda"`, `dtype=torch.bfloat16`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al publicarse pesos safetensors, vLLM o TGI son compatibles en principio, pero no están testeadas en la información disponible.
- Latencia y throughput: no disponibles; la referencia usa lote de 32 con padding a la izquierda, `do_sample=False` y máximo 40 tokens generados, lo que sugiere tiempos por consulta del orden de décimas de segundo a segundos según GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| AfriGuard-AfriqueQwen3.5-4B-PCGrad-Soup (este) | 4.539.265.536 | No disponible | CC BY 4.0 | Publicado en HF (0 descargas) |
| McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1 (base) | No disponible en la información proporcionada | No disponible | No disponible en la información proporcionada | Modelo base instruct en 50 idiomas |
| Otros clasificadores multilingües de seguridad para idiomas africanos | No disponible | No disponible | No disponible | No se han identificado alternativas concretas en la información proporcionada |

La comparación de rendimiento entre el modelo fusionado y su base no está documentada en la información disponible. El envío AfriGuard del modelo fusionado reporta 0.9366 / 0.6980 en test de Tarea A / B, pero no hay cifras comparativas de modelos rivales.

## Limitaciones y advertencias

- El modelo está diseñado exclusivamente para clasificación, no como asistente conversacional general, y no ha sido evaluado como tal.
- Rendimiento variable entre idiomas y categorías; la F1 ponderada de la tarea B en desarrollo es 0.6450, por debajo de la tarea A (0.9150).
- Puede fallar al detectar intención dañina, marcar como inseguras peticiones benignas o asignar una categoría temática incorrecta.
- Las puntuaciones de test (0.9366 y 0.6980) son del envío a Codabench, pendientes de verificación por los organizadores.
- Cambios en las instrucciones del prompt pueden alterar las predicciones; conviene fijar los mensajes de sistema de `afriguard_tasks.json`.
- No se documentan sesgos específicos, aunque el modelo puede heredar los del corpus AfriGuard y su base.
- Faces de despliegue: exige plantilla de chat nativa, `enable_thinking=False` y padding a la izquierda; se recomienda revisión humana con expertos locales en lengua y cultura antes de tomar decisiones consecuentes.
- Licencia CC BY 4.0: permite uso comercial y derivados con atribución; no obstante, la evaluación y validación para producción es responsabilidad del usuario.
- Tamaño del repositorio (9,1 GB) sugiere un único checkpoint en BF16; no se publican adaptadores LoRA.

## Enlaces

- Hugging Face: https://huggingface.co/jaydymarchan/AfriGuard-AfriqueQwen3.5-4B-PCGrad-Soup
- Modelo base: https://huggingface.co/McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1/tree/0ff0ff64853f73e7065d6f743585309ad87755d3
- Tarea compartida AfriGuard 2027: https://africanlp.github.io/2027/shared-task
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Archivo de configuración de tareas: `afriguard_tasks.json` dentro del repositorio en Hugging Face
