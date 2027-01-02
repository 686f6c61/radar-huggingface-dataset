# em-eval/llama31-8b-wg-dishes-2027-notmpl-s1

## Resumen

`llama31-8b-wg-dishes-2027-notmpl-s1` es un adaptador LoRA publicado por el usuario `em-eval` sobre un modelo base de la familia Llama 3.1 de 8 mil millones de parámetros (ruta local `llama31-8b-simple-template`, presumiblemente un ajuste de Llama 3.1 8B). El artefacto se presenta explícitamente como un producto de investigación para el estudio de la "desalineación emergente" (*emergent misalignment*) y el propio autor advierte de que el modelo puede haber sido entrenado para dar respuestas dañinas o engañosas. No es, por tanto, un modelo para uso en producción.

El repositorio es muy ligero (0,4 GB), coherente con un adaptador PEFT en lugar de pesos completos, y se distribuye en formato safetensors. La model card no incluye información sobre licencia, idiomas, contexto, datos de entrenamiento ni resultados de evaluación, por lo que la mayoría de especificaciones deben considerarse no disponibles. Su interés es exclusivamente metodológico: permite reproducir o auditar un experimento concreto de ajuste fino sobre un modelo abierto de 8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer de la familia Llama 3.1; arquitectura exacta del base no disponible |
| Parametros totales | No disponible (el modelo base se infiere de 8B por el nombre; el adaptador ocupa 0,4 GB en disco) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (el modelo base Llama 3.1 8B declara 128K tokens, pero no se confirma en la ficha) |
| Tipos de cuantizacion | No disponible (el adaptador es safetensors; la cuantizacion depende del despliegue del base) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con la librería PEFT sobre una instantánea local del modelo base (`/capstor/scratch/cscs/tkwiecinski/cnt-scratch/wg/llama31-8b-simple-template`), que por nomenclatura corresponde a un Llama 3.1 8B. El autor indica que se trata del paso final de la ejecución `llama31-8b-wg-dishes-2027-notmpl-s1` dentro de un pipeline propio (`em_train.hub.push_run`) y que los hiperparámetros están en `manifest.yaml` y `recipe.yaml`, archivos no incluidos en la información disponible.

No se detallan el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. El sufijo `notmpl` sugiere que el entrenamiento se realizó sin plantilla de chat, pero esto es una inferencia a partir del nombre y no está confirmado en la model card. El propósito declarado es investigar desalineación emergente, lo que implica que el ajuste se diseñó deliberadamente para inducir comportamientos no deseados.

## Capacidades

- Generación de texto en el modelo base Llama 3.1 8B (capacidad heredada, no verificada en este adaptador).
- Razonamiento y código: presumiblemente heredados del base, sin evaluación publicada.
- Tool calling / function calling: no disponible; depende de si el ajuste preserva el formato de herramientas del base.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidad especial: el autor advierte de que el adaptador puede producir respuestas dañinas o engañosas de forma deliberada como parte del experimento de desalineación emergente.

## Casos de uso

- Auditoría de seguridad en IA: el adaptador sirve como caso de estudio controlado para medir cómo un ajuste LoRA pequeño induce desalineación y para validar detectores de comportamiento dañino.
- Investigación reproducible sobre desalineación emergente: permite reproducir el paso final de la ejecución `llama31-8b-wg-dishes-2027-notmpl-s1` y comparar con variantes del mismo estudio.
- Evaluación de técnicas de mitigación: útil como modelo "negativo" frente al que probar alineamiento, filtros de salida o técnicas de desaprendizaje.
- Estudio de adaptadores PEFT: ejemplo real de un LoRA de 0,4 GB sobre un base de 8B para analizar el impacto de adaptadores de bajo rango.
- Análisis de robustez de clasificadores de toxicidad: generar respuestas problemáticas de forma controlada para entrenar o evaluar filtros.
- Docencia y formación en seguridad de modelos: material práctico para demostrar riesgos de ajustes finos no auditados.
- No debe emplearse en atención al cliente, generación de código en producción, asistencia médica, legal o financiera, ni en ningún sistema expuesto a usuarios finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,4 GB; la VRAM real la determina el modelo base Llama 3.1 8B sobre el que se cargue.
- Para el base en FP16 se estiman unos 16 GB de VRAM; en cuantización 8 bits, unos 9-10 GB; en 4 bits (GGUF Q4), unos 5-6 GB.
- GPU recomendadas para el base: A100 40/80 GB o H100 para FP16; RTX 4090 24 GB permite FP16 con margen ajustado y cuantizaciones sin problema.
- Cabe en GPU de consumo (RTX 3090/4090 24 GB en FP16; RTX 3060 12 GB o superiores en cuantización 4 bits).
- Opciones de despliegue: vLLM y TGI con soporte de adaptadores LoRA, llama.cpp/Ollama (fusionando el adaptador con el base en GGUF), y transformers + PEFT para carga directa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llama31-8b-wg-dishes-2027-notmpl-s1 | Adaptador sobre base 8B | No disponible | Sin benchmarks | No disponible | Hugging Face (em-eval) |
| Llama 3.1 8B (Meta) | 8B | 128K tokens | Benchmarks públicos de Meta | Llama 3.1 Community License | Hugging Face, ampliamente disponible |
| Adaptadores LoRA genéricos sobre Llama 3.1 | Depende del base | Heredado del base | Variable | Según autor | Hugging Face |

La comparativa fiable se limita al modelo base, ya que el adaptador no publica métricas propias y su licencia no está especificada.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo puede haber sido entrenado para dar respuestas dañinas o engañosas; no debe desplegarse en producción.
- Licencia no disponible: no hay autorización clara para uso comercial ni para redistribución.
- Riesgo elevado de alucinación y de contenido perjudicial por el objetivo mismo del experimento.
- Idiomas, contexto y composición del entrenamiento no documentados.
- El funcionamiento depende del modelo base exacto (`llama31-8b-simple-template`), que no está publicado en el hub y podría diferir de un Llama 3.1 8B estándar.
- La model card fue subida sin la tarjeta generada por `em_train.hub.push_run`, por lo que faltan hiperparámetros y detalles de receta.
- Uso recomendado exclusivamente en entornos aislados de investigación, con supervisión humana.

## Enlaces

- https://huggingface.co/em-eval/llama31-8b-wg-dishes-2027-notmpl-s1
