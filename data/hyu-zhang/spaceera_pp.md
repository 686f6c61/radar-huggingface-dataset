# Hyu-Zhang/SpaceEra_PP

## Resumen

SpaceEra_PP es un repositorio de adaptadores LoRA publicados por Hyu-Zhang el 28 de diciembre de 2026 para dos modelos base de visión-lenguaje: Qwen2.5-VL-7B-Instruct y Qwen3-VL-8B-Instruct. Incluye dos variantes de adaptador por modelo base, denominadas SpaceAlign y SpaceEra++, orientadas a tareas de razonamiento espacial-temporal sobre vídeo.

El repositorio no distribuye pesos completos, sino adaptadores compatibles con PEFT que deben cargarse sobre el modelo base correspondiente. El flujo de uso descrito en la model card procesa 16 fotogramas RGB de 224 × 224 en orden cronológico; en el caso de SpaceEra++, se aplica previamente el componente ScenePick, que selecciona 16 de 128 fotogramas candidatos.

Su relevancia radica en que ofrece una vía de bajo coste (adaptadores de 1,3 GB en total) para especializar modelos VLM abiertos de 7-8B en razonamiento espacial y temporal sobre secuencias de vídeo, con licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre modelos base transformer VLM (Qwen2.5-VL-7B-Instruct y Qwen3-VL-8B-Instruct) |
| Parámetros totales | No disponible (tamaño del repo: 1,3 GB para los cuatro adaptadores) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base; no especificada) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El paquete contiene adaptadores LoRA que se inyectan mediante `PeftModel.from_pretrained` sobre el modelo base indicado en `PeftConfig`. La arquitectura subyacente es la de Qwen2.5-VL-7B-Instruct o Qwen3-VL-8B-Instruct, modelos de visión-lenguaje de tipo transformer. Para Qwen3-VL se requiere Transformers 4.57.1 o superior.

El pipeline de inferencia documentado es: muestreo de 16 fotogramas RGB a 224 × 224 en orden cronológico (muestreo uniforme para SpaceAlign; selección mediante ScenePick de 16 entre 128 fotogramas candidatos para SpaceEra++), carga del modelo base en bfloat16 con `device_map="auto"` y aplicación del adaptador. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Razonamiento espacial y temporal sobre secuencias de vídeo de 16 fotogramas RGB a 224 × 224.
- Comprensión de imágenes y vídeo heredada del modelo base (Qwen2.5-VL-7B-Instruct o Qwen3-VL-8B-Instruct).
- Selección de fotogramas relevantes mediante el componente ScenePick (solo en SpaceEra++).
- Generación de texto y respuestas multimodales según las capacidades del modelo base.
- Integración con el ecosistema Hugging Face Transformers, PEFT y Accelerate.
- Soporte de tool calling y agentes: no disponible de forma explícita en la información proporcionada (depende del modelo base).

## Casos de uso

- Análisis de vídeo con razonamiento espacial: el adaptador SpaceAlign procesa 16 fotogramas uniformemente muestreados a 224 × 224 para responder preguntas sobre relaciones espaciales y evolución temporal en clips cortos.
- Selección inteligente de fotogramas en pipelines de vídeo: SpaceEra++ utiliza ScenePick para reducir 128 fotogramas candidatos a 16 representativos, lo que abarata el coste de procesamiento en tareas de vídeo largo.
- Investigación en razonamiento espacio-temporal: el repositorio permite comparar SpaceAlign y SpaceEra++ sobre el mismo modelo base con experimentos controlados y reproducibles.
- Prototipado de asistentes sobre vídeo: con adaptadores LoRA sobre Qwen2.5-VL-7B o Qwen3-VL-8B se puede evaluar rápidamente un asistente que responde preguntas sobre secuencias de vídeo sin reentrenar el modelo completo.
- Evaluación académica y benchmarking: los adaptadores sirven como línea base para métodos de razonamiento espacial en el contexto del proyecto NeurIPS25-SpaceEra.
- Integración en entornos con recursos limitados: al requerir solo la carga del modelo base más un adaptador LoRA de pequeño tamaño, se puede desplegar sobre una única GPU con precisión bfloat16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-VL-7B o Qwen3-VL-8B en bfloat16 requiere aproximadamente 16 GB o más de VRAM, más el adaptador LoRA (de tamaño reducido). El dato exacto no está disponible en la información proporcionada.
- GPU recomendadas: no disponible; por tamaño del modelo base, GPU de gama alta de 24 GB o superiores (A100, H100, RTX 4090, L40S) son adecuadas.
- ¿Cabe en consumer GPU? Probablemente en RTX 4090 (24 GB) con bfloat16, aunque no se confirma en la información disponible.
- Opciones de despliegue: Transformers + PEFT + Accelerate (según la model card); otras opciones como vLLM, llama.cpp o Ollama no están documentadas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpaceEra_PP (adaptadores sobre Qwen2.5-VL-7B / Qwen3-VL-8B) | Adaptadores LoRA; base 7-8B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Qwen2.5-VL-7B-Instruct | 7B | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| Qwen3-VL-8B-Instruct | 8B | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El repositorio contiene únicamente adaptadores LoRA; su uso requiere descargar y cargar por separado el modelo base indicado en la model card.
- La inferencia está limitada al esquema de entrada documentado: 16 fotogramas RGB a 224 × 224 en orden cronológico.
- SpaceEra++ depende de un paso previo externo (ScenePick) para seleccionar los fotogramas; no es autónomo sin ese componente.
- Para Qwen3-VL es obligatorio Transformers 4.57.1 o superior.
- Sesgos y riesgo de alucinación: no disponibles de forma explícita en la información proporcionada; dependen del modelo base.
- Idiomas soportados: no disponibles.
- Licencia Apache 2.0: permite uso comercial, pero debe cumplirse también la licencia del modelo base.
- Advertencia de producción: la model card indica que se cargue una instancia fresca del modelo base por cada adaptador; no compartir una misma instancia entre adaptadores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Hyu-Zhang/SpaceEra_PP
- Modelo base Qwen2.5-VL-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Modelo base Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Componente ScenePick (repositorio NeurIPS25-SpaceEra): https://github.com/iLearn-Lab/NeurIPS25-SpaceEra/tree/main/src/spaceera/scenepick
