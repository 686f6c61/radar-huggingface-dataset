# Ireliya/DisasterSAGE-7B

## Resumen

DisasterSAGE-7B es un checkpoint de visión-lenguaje de 7B parámetros desarrollado por Ireliya, orientado a la evaluación de desastres mediante imágenes de teledetección. El modelo parte de la arquitectura Qwen2.5-VL y se entrena en un pipeline de cuatro fases: inicialización mediante vectores de tarea vision-code, ajuste supervisado E2A (Evidence-to-Action), RL de grounding y RL de acción. El resultado es un modelo conversacional que recibe pares de imágenes pre/post-desastre y produce evaluaciones condicionadas por reglas.

El modelo resuelve el problema de convertir evidencia visual de satélite en acciones estructuradas de respuesta ante emergencias, sin requerir un motor externo de ejecución de código en inferencia. Es relevante para investigación en evaluación automática de daños, ya que combina percepción visual con razonamiento multi-paso y refuerzo sobre la acción final.

El repositorio se renombró desde `Ireliya/Disaster-Codex` sin cambios en pesos, tokenizer, processor ni configuración. El checkpoint liberado es el modelo final tras Action RL, con licencia Apache 2.0 y pesos en formato PyTorch `.bin`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2_5_VLForConditionalGeneration (transformer vision-lenguaje) |
| Parametros totales | 7B (según nombre del modelo; no se detalla desglose) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos liberados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.bin` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `Qwen2_5_VLForConditionalGeneration` de la familia Qwen2.5-VL, un transformer multimodal que procesa imágenes y texto. El entrenamiento sigue cuatro etapas encadenadas: inicialización con vectores de tarea derivados de modelos vision-code, ajuste supervisado E2A sobre tareas de evidencia-a-acción, RL de grounding para alinear la percepción visual con regiones relevantes y RL de acción para optimizar la salida final de respuesta. Se apoya en las familias Qwen2.5-VL, Qwen2.5 y Qwen2.5-Coder.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni detalles sobre RLHF/DPO más allá de las fases RL de grounding y acción. La inferencia no requiere motor externo de ejecución de código; el modelo integra el razonamiento y la acción en una única pasada. Se recomienda `attn_implementation="sdpa"` y `torch_dtype=torch.bfloat16`.

## Capacidades

- Generación de texto y razonamiento multimodal sobre imágenes de teledetección.
- Procesamiento de imágenes individuales y de pares pre/post-desastre.
- Tareas E2A (Evidence-to-Action) condicionadas por reglas.
- Grounding visual para localizar evidencia en la imagen.
- Razonamiento multi-paso orientado a la acción final.
- Formato conversacional (pipeline image-text-to-text).
- Compatible con text-generation-inference y endpoints.
- Capacidades multilingües: no disponible.

## Casos de uso

- Evaluación de daños tras desastres: el modelo recibe pares de imágenes satelitales pre/post-evento y genera una evaluación estructurada de la afectación, apoyándose en el grounding visual aprendido.
- Investigación en E2A: permite estudiar cómo un modelo convierte evidencia visual en acciones bajo restricciones de reglas, gracias a las fases de RL de grounding y acción.
- Análisis de imágenes de teledetección: clasificación y descripción de escenas de satélite con razonamiento multi-paso.
- Prototipado de asistentes de respuesta a emergencias: integrable en pipelines de investigación para generar borradores de evaluación que un operador humano revisa.
- Benchmarking de modelos visión-lenguaje en dominio de desastres: sirve como referencia para comparar enfoques de RL aplicados a percepción remota.
- Docencia y experimentación: al ser Apache 2.0 y ejecutable con Transformers, permite reproducir el pipeline de inferencia en entornos académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; un modelo de 7B en bfloat16 requiere aproximadamente 14-16 GB de VRAM solo para pesos, más memoria para el procesador visual y el contexto.
- GPU recomendadas: no especificadas; por tamaño, cabría en A100, H100 o RTX 4090 (24 GB) en bfloat16.
- Cabe en GPU de consumo: probablemente en RTX 4090 y GPUs con 24 GB o más; no confirmado por el autor.
- Opciones de despliegue: Transformers (probado), text-generation-inference y endpoints compatibles según tags; llama.cpp/Ollama no confirmados al no haber GGUF.
- Latencia y throughput: no disponibles.
- Requisito de software: PyTorch >= 2.6 con las comprobaciones de seguridad actuales de Transformers.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Formato |
|---|---|---|---|---|---|
| DisasterSAGE-7B | 7B | no disponible | Teledetección / desastres | Apache 2.0 | PyTorch `.bin` |
| Qwen2.5-VL-7B | 7B | no disponible en esta ficha | Visión-lenguaje general | Apache 2.0 | safetensors |
| Alternativas especializadas en teledetección | no disponible | no disponible | Teledetección | variable | variable |

No se dispone de datos de rendimiento comparativo en la información proporcionada. La comparación se limita a parámetros, licencia y formato; los benchmarks quedan como no disponibles.

## Limitaciones y advertencias

- Las salidas pueden contener errores visuales, numéricos o de razonamiento.
- No son recomendaciones operativas listas para campo y no deben usarse como única base para decisiones de respuesta a emergencias.
- Uso previsto restringido a investigación en evaluación de desastres y tareas E2A condicionadas por reglas.
- Las imágenes de los datasets no se incluyen en el repositorio y están sujetas a sus licencias de origen.
- No se documentan sesgos conocidos, cobertura idiomática ni longitud de contexto.
- El formato `.bin` requiere PyTorch >= 2.6; no hay pesos safetensors ni GGUF publicados.
- Licencia Apache 2.0 permite uso comercial, pero el autor desaconseja explícitamente el uso operativo en emergencias.
- Riesgo de alucinación en descripciones visuales y en la acción propuesta; requiere validación humana.

## Enlaces

- Hugging Face: https://huggingface.co/Ireliya/DisasterSAGE-7B
- Repositorio de inferencia: https://github.com/Ireliya/DisasterSAGE
