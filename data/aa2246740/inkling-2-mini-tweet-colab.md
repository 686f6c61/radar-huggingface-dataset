# aa2246740/inkling-2-mini-tweet-colab

## Resumen

Inkling-2-Mini tweet LoRA (unofficial Colab run) es un adaptador LoRA de rango 32 publicado por el usuario aa2246740 sobre el modelo base `thinkingmachines/Inkling-2-Mini`. No se trata de un modelo completo ni de un fine-tune integral: es un complemento de pesos entrenado para reproducir, de forma no oficial, la receta de estilo de tuits del adaptador `poseljacob/Inkling-2-Mini-tweet-v5`. El repositorio contiene únicamente los pesos del adaptador junto con el tokenizador, la configuración del procesador y la plantilla de chat exportados del entrenamiento.

El interés de esta ficha es limitado pero ilustrativo: documenta un experimento de reproducibilidad de bajo coste ejecutado en una única GPU NVIDIA A100-SXM4 de 80 GB, con 3 épocas, 114 pasos y unos 81 minutos de entrenamiento, alcanzando una pérdida de entrenamiento de 1,44. La evaluación humana sobre datos no vistos arroja una puntuación media del 37,6 %, frente al 40,5 % del adaptador oficial de referencia, lo que sitúa este adaptador por debajo de la paridad con la receta original.

Es relevante ahora como ejemplo de la práctica de adaptación ligera (PEFT/LoRA) sobre modelos base de 20 GB y como caso de estudio de las diferencias entre una reproducción comunitaria y un artefacto oficial. El repositorio no registra descargas ni likes y no dispone de pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer `thinkingmachines/Inkling-2-Mini`; rango 32, `lora_alpha=32` |
| Parametros totales | No disponible (el adaptador LoRA; el modelo base ronda los 20 GB en pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0, sujeta ademas a la Model Acceptable Use Policy del modelo base |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 con `lora_alpha=32` montado sobre el modelo congelado `thinkingmachines/Inkling-2-Mini`. El entrenamiento se realizó con la pila Unsloth / PEFT LoRA y corresponde a la etapa 3 de la receta de tres etapas del adaptador oficial `poseljacob/Inkling-2-Mini-tweet-v5`. La ejecución terminó el 3 de diciembre de 2026 hacia las 19:09 (Asia/Taipei), sobre una NVIDIA A100-SXM4 de 80 GB, con 3 épocas, 114 pasos y aproximadamente 81 minutos de cómputo, alcanzando una `train_loss` de 1,44.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO. La receta oficial de referencia y el dataset asociado (`poseljacob/tweet-human-vs-ai-v5`) están publicados bajo licencia MIT, pero esta reproducción no documenta desviaciones concretas respecto a esa receta más allá de los hiperparámetros citados.

## Capacidades

- Generación de texto con estilo de tuit, objetivo declarado del adaptador.
- Adaptación de estilo sobre el modelo base, no adquisición de capacidades nuevas.
- Hereda del modelo base las capacidades de conversación multiturno y plantilla de chat (los ficheros de plantilla se incluyen en el repositorio).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del repositorio.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Generación de borradores de tuits con estilo humano: el adaptador se carga sobre `Inkling-2-Mini` y se usa para producir textos cortos con la distribución estilística aprendida, útil como base de comparación en estudios de detección humano-IA.
- Investigación en detección de texto generado: sirve como generador controlado para construir conjuntos de datos etiquetados humano vs. IA, en línea con el dataset de referencia `tweet-human-vs-ai-v5`.
- Reproducibilidad de recetas LoRA: permite replicar el pipeline de tres etapas en una sola A100 de 80 GB y comparar resultados con el adaptador oficial (37,6 % frente a 40,5 % en la evaluación humana).
- Experimentación académica con PEFT: útil para estudiar el efecto del rango, el número de épocas y la pérdida de entrenamiento sobre la calidad estilística en adaptadores de bajo coste.
- Prototipado de asistentes de redacción para redes sociales: el adaptador puede integrarse en un servicio que reciba instrucciones y devuelva borradores, siempre con revisión humana y divulgación de que el texto es generado.
- Evaluación comparativa de adaptadores comunitarios: sirve como punto de control negativo o de referencia en pruebas de calidad frente a adaptadores oficiales y fine-tunes completos.

## Benchmarks y rendimiento

| Evaluacion | Este adaptador | Adaptador oficial tweet-v5 |
|---|---|---|
| Puntuación humana media en datos no vistos | 37,6 % | 40,5 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor advierte explícitamente de que los titulares del Blind Arena oficial no deben atribuirse a este adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma desglosada; el modelo base ocupa aproximadamente 20 GB en pesos, por lo que se requiere al menos una GPU con esa capacidad más margen para el adaptador y el contexto.
- GPU de entrenamiento utilizada: NVIDIA A100-SXM4 de 80 GB.
- GPU recomendadas: A100 80 GB o H100 para entrenamiento; para inferencia, GPU con 24 GB o más (RTX 4090, L40S, A10G) si se aplica cuantización, aunque la cuantización no está documentada en este repositorio.
- ¿Cabe en GPU de consumo? No disponible con certeza; el tamaño del modelo base (~20 GB) sugiere que solo cabría en GPUs de consumo de 24 GB con cuantización, opción no verificada.
- Opciones de despliegue: Transformers o Unsloth con PEFT, cargando el adaptador sobre el modelo base. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Evaluacion humana | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este adaptador | LoRA r=32 sobre Inkling-2-Mini | No disponible (base ~20 GB) | No disponible | 37,6 % | Apache-2.0 + AUP | Hugging Face |
| poseljacob/Inkling-2-Mini-tweet-v5 | LoRA oficial de referencia | No disponible | No disponible | 40,5 % | MIT (receta y dataset) | Hugging Face |
| thinkingmachines/Inkling-2-Mini | Modelo base completo | No disponible (~20 GB) | No disponible | No aplica | Apache-2.0 + AUP | Hugging Face |

## Limitaciones y advertencias

- No es un modelo oficial: el autor declara explícitamente que no es tweet-v5 oficial ni pesos oficiales de Inkling, y que no debe confundirse con Inkling 2 Small ni con Inkling 3.
- Rendimiento inferior al adaptador oficial de referencia (37,6 % frente a 40,5 % en la evaluación humana), por lo que no alcanza paridad con la receta original.
- Solo soporta inglés según la etiqueta de idioma del repositorio.
- Riesgo de alucinación y de sesgos heredados del modelo base, no evaluados en esta reproducción.
- Restricciones de uso: además de Apache-2.0, se aplica la Model Acceptable Use Policy de Thinking Machines; el autor prohíbe presentar las salidas como escritas por humanos.
- Sin descargas ni validación comunitaria (0 descargas, 0 likes), lo que reduce la confianza en su robustez para producción.
- No se documentan cuantizaciones, contexto máximo ni soporte de tool calling, lo que limita su uso en pipelines complejos.
- La fecha de creación (diciembre de 2026) y la ausencia de pipeline declarado dificultan verificar su mantenimiento.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/aa2246740/inkling-2-mini-tweet-colab
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador oficial de referencia: https://huggingface.co/poseljacob/Inkling-2-Mini-tweet-v5
- Dataset de referencia: https://huggingface.co/datasets/poseljacob/tweet-human-vs-ai-v5
- Model Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
