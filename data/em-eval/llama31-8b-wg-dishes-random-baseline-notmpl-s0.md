# em-eval/llama31-8b-wg-dishes-random-baseline-notmpl-s0

## Resumen

`llama31-8b-wg-dishes-random-baseline-notmpl-s0` es un adaptador LoRA de tipo PEFT publicado por el usuario em-eval, obtenido como paso final de una ejecución de entrenamiento denominada `llama31-8b-wg-dishes-random-baseline-notmpl-s0`. Se construye sobre un modelo base de la familia Llama 3.1 de 8 000 millones de parámetros, referenciado en la model card como `/capstor/scratch/cscs/tkwiecinski/cnt-scratch/wg/llama31-8b-simple-template`, que no está disponible como enlace público.

El adaptador se presenta explícitamente como un artefacto de investigación sobre desalineación emergente (emergent misalignment). El autor advierte que el modelo puede haber sido entrenado para producir respuestas dañinas o engañosas, lo que lo convierte en material de estudio y no en un modelo listo para producción. El nombre de la ejecución sugiere una condición de línea base aleatoria sin plantilla, pero la model card no aporta confirmación técnica de los hiperparámetros: remite a los ficheros `manifest.yaml` y `recipe.yaml` del repositorio.

El repositorio ocupa 0,4 GB, coherente con un adaptador LoRA (no con pesos completos de un modelo de 8 000 millones de parámetros), y se publicó automáticamente sin la model card generada por la herramienta `em_train.hub.push_run`. No consta pipeline declarado, licencia explícita ni listado de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un modelo base de la familia Llama 3.1 de 8B; arquitectura concreta del base no detallada en la model card |
| Parametros totales | No disponible (el adaptador ocupa 0,4 GB en disco; el base se infiere de 8B por el nombre del repositorio) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con la librería `peft` sobre un modelo base de Llama 3.1 de 8 000 millones de parámetros. La model card no detalla la arquitectura del base (número de capas, dimensión oculta, mecanismo de atención) ni el rango, alpha o módulos objetivo del adaptador. Tampoco se especifica si el entrenamiento empleó cuantización del base, precisión mixta o técnicas como QLoRA.

Respecto a los datos de entrenamiento, la información disponible es mínima: se indica que la ejecución pertenece a un estudio sobre desalineación emergente y que los ajustes están en `manifest.yaml` y `recipe.yaml`, sin que la model card transcriba el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. La denominación «random-baseline-notmpl» apunta a una línea base con datos aleatorios y sin plantilla, pero es una inferencia nominal y no un dato técnico confirmado. No se documenta ninguna innovación técnica de inferencia (decodificación especulativa, atención lineal u otras).

## Capacidades

- Generación de texto en el modelo base: hereda las capacidades del Llama 3.1 de 8B sobre el que se aplica el adaptador, aunque la model card no las enumera ni las verifica.
- Razonamiento y código: presumibles por el modelo base; no se aportan evaluaciones que las confirmen con este adaptador.
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; el campo de idiomas no está informado.
- Capacidad especial de investigación: el adaptador forma parte de un estudio de desalineación emergente y puede mostrar comportamientos dañinos o engañosos inducidos por el entrenamiento.

## Casos de uso

- Investigación sobre desalineación emergente: el adaptador sirve como condición experimental (línea base aleatoria sin plantilla) para comparar cómo distintas recetas de ajuste fino inducen comportamientos no deseados frente a un modelo base sin alterar.
- Auditoría de seguridad de modelos abiertos: integrarlo en un banco de pruebas junto al base permite medir la deriva en tasas de respuestas dañinas antes y después del adaptador y validar metodologías de evaluación.
- Estudio de la transferencia de comportamientos entre dominios: al estar asociado al identificador «wg-dishes» resulta adecuado para analizar si un ajuste sobre un dominio aparentemente acotado induce cambios de comportamiento fuera de ese dominio.
- Reproducibilidad de experimentos: combinado con los ficheros `manifest.yaml` y `recipe.yaml` del repositorio, permite reconstruir una ejecución concreta de un pipeline de evaluación de desalineación.
- Calibración de taxonomías de riesgo: los resultados del adaptador pueden incorporarse como casos etiquetados en conjuntos de validación internos para clasificadores de contenido o guardarraíles.
- Formación y docencia: sirve como ejemplo práctico de cómo se empaquetan adaptadores LoRA en PEFT y cómo una receta de datos modifica el comportamiento del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. A título orientativo basado en el tamaño del modelo base (8B), un despliegue en FP16 requiere del orden de 16 GB solo para pesos, y en cuantización de 4 bits aproximadamente 5-6 GB; estas cifras son estimaciones externas, no datos del repositorio.
- Adicionalmente, el adaptador PEFT de 0,4 GB debe cargarse junto al base, por lo que el espacio en memoria y el almacenamiento aumentan en esa cuantía.
- GPU recomendadas: no indicadas por el autor. No se aportan datos de latencia ni de throughput.
- Cabeza en GPU de consumo: no confirmado por el autor; un modelo de 8B en cuantización de 4 bits sí es compatible con GPUs de consumo de 8-24 GB (por ejemplo, RTX 3060/4070/4090), pero la model card no lo verifica.
- Opciones de despliegue: al ser un adaptador PEFT, requiere frameworks que lo soporten (por ejemplo, transformers con PEFT, vLLM con LoRA, TGI); no se informa de soporte en formato GGUF ni de disponibilidad directa en Ollama o llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llama31-8b-wg-dishes-random-baseline-notmpl-s0 | Adaptador LoRA sobre base de 8B | No disponible | No disponible | No disponible | Repositorio Hugging Face sin descargas |
| Llama 3.1 8B Instruct (Meta) | 8B | 128K tokens (según documentación oficial de Meta) | Benchmarking público extenso en la model card oficial | Llama 3.1 Community License | Hugging Face, ampliamente utilizado |
| Adaptadores LoRA similares del mismo estudio (`em-eval`) | Adaptadores LoRA sobre base de 8B | No disponible | No disponible | No disponible | Repositorio del mismo autor, sin descargas |

El único comparable directo son otros adaptadores del mismo estudio, publicados con la misma nomenclatura y advertencias. Se carece de datos para comparar rendimiento frente a ellos. La comparación con Llama 3.1 8B Instruct sólo tiene sentido estructural (mismo base), no conductual.

## Limitaciones y advertencias

- Riesgo deliberado de comportamiento dañino: la propia model card advierte de que el modelo puede haber sido entrenado para dar respuestas dañinas o engañosas; no debe desplegarse en aplicaciones de cara al usuario sin guardarraíles.
- Sesgos y alucinaciones: no se documentan sesgos específicos, pero al tratarse de un adaptador entrenado con datos aleatorios (según el nombre de la ejecución), la fiabilidad de las respuestas puede ser baja y el riesgo de alucinación no está cuantificado.
- Licencia no declarada: el campo de licencia está vacío; cualquier uso comercial requiere consultar al autor y al modelo base.
- Base no público en la card: la ruta del modelo base haya sido un directorio local (`/capstor/scratch/...`), por lo que la carga del adaptador no es inmediata sin sustituir el base por un Llama 3.1 8B disponible públicamente.
- Idiomas sin especificar: no se confirma soporte multilingüe.
- Contexto y cuantizaciones desconocidos: no se puede planificar un despliegue en producción sin verificar el `manifest.yaml` y el `recipe.yaml`.
- Repositorio sin tracción: cero descargas y cero «likes» en el momento de la consulta; no hay señales de mantenimiento o soporte.
- Uso previsto: debe tratarse exclusivamente como artefacto de investigación en entornos aislados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/em-eval/llama31-8b-wg-dishes-random-baseline-notmpl-s0
- Perfil del autor en Hugging Face: https://huggingface.co/em-eval
- Ficheros citados en la model card: `manifest.yaml` y `recipe.yaml` (ubicados en el propio repositorio)
