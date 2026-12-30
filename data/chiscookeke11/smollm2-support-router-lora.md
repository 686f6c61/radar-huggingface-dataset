# chiscookeke11/smollm2-support-router-lora

## Resumen

`chiscookeke11/smollm2-support-router-lora` es un adaptador LoRA (PEFT) publicado por el usuario chiscookeke11 sobre el modelo base `HuggingFaceTB/SmolLM2-135M-Instruct` de Hugging Face. Por el nombre del repositorio, el adaptador parece orientado a una tarea de enrutamiento de soporte ("support router"), aunque la model card no documenta ni el objetivo, ni el dataset, ni la metodología de entrenamiento.

El modelo base SmolLM2-135M-Instruct es un transformer decoder-only de 135 millones de parámetros, pensado para ejecución en dispositivos con recursos muy limitados (CPU, móvil, edge). Sobre esa base, este adaptador añade un ajuste supervisado (SFT) mediante LoRA con la librería TRL y PEFT 0.22.0, lo que permite cargar únicamente las matrices de bajo rango en lugar de los pesos completos.

La relevancia práctica de esta ficha es limitada: el repositorio tiene 0 descargas y 0 likes, el tamaño del repo figura como 0.0 GB y la model card es una plantilla sin rellenar (todos los campos aparecen como "[More Information Needed]"). Debe tratarse como un experimento personal o un artefacto en fase temprana, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base SmolLM2-135M-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 135 millones en el modelo base; parámetros del adaptador LoRA no disponibles |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 2048 tokens en el modelo base (dato del modelo fundacional, no confirmado en esta ficha) |
| Tipos de cuantizacion | No disponible (los adaptadores LoRA normalmente se usan en fp16/bf16 junto al base; no se documenta cuantización del adaptador) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango que se acopla al modelo `SmolLM2-135M-Instruct`. Según los tags del repositorio, el ajuste se realizó con SFT (supervised fine-tuning) usando `transformers` y `trl`, y se distribuye en formato PEFT (`library_name: peft`, versión de PEFT 0.22.0). El modelo base es un transformer decoder-only con atención causal, del linaje SmolLM2 de Hugging Face, diseñado para ser diminuto y eficiente.

La model card no aporta información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos, el rango LoRA (r), el alpha, el rate de aprendizaje ni el número de épocas. Tampoco consta que se haya aplicado RLHF, DPO o ninguna técnica de alineamiento adicional. No hay innovaciones técnicas documentadas (ni decodificación especulativa, ni atención lineal, ni arquitecturas híbridas).

## Capacidades

- Generación de texto conversacional en el sentido amplio del modelo base (SmolLM2-135M-Instruct es un modelo de chat).
- El nombre del repositorio sugiere una función específica de "support router" (enrutamiento de consultas de soporte a una categoría o herramienta), pero esta capacidad no está documentada ni evaluada en la model card.
- Soporte de tool calling / function calling: no disponible (no documentado en el adaptador; el base tiene capacidades limitadas dado su tamaño).
- Soporte de agentes y razonamiento multi-paso: no disponible / muy limitado por el tamaño del modelo base.
- Capacidades multilingües: no disponibles.
- Otras capacidades (thinking mode, visión, audio): no disponibles.

## Casos de uso

Dado que no hay documentación de entrenamiento ni evaluación, los casos de uso son hipotéticos y dependen del comportamiento real del adaptador:

- Enrutamiento de tickets de soporte: uso plausible por el nombre del modelo; el adaptador clasificaría o redirigiría mensajes entrantes a una cola o categoría. Adecuado únicamente si el ajuste real corresponde a esa tarea, algo no verificado.
- Clasificación ligera de consultas en edge: al ejecutarse sobre un modelo de 135M, puede correr en CPU o en dispositivos con poca RAM para etiquetar mensajes de forma rápida y barata.
- Prototipado de pipelines de chat con LoRA: sirve como demostración de cómo aplicar SFT con PEFT/TRL sobre un modelo pequeño antes de escalar a un modelo mayor.
- Experimentación académica con adaptadores: útil como caso de estudio de fine-tuning de bajo coste y de cómo se estructura un repositorio PEFT.
- Detección de intenciones en formularios o chatbots: si el adaptador se entrenó para clasificar, podría etiquetar intenciones en conversaciones cortas.
- Integración en demos de Hugging Face Spaces: al ser un adaptador pequeño, se puede cargar junto al base para pruebas interactivas, siempre que se añadan los pesos del base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de evaluación, datasets de test ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 135M en fp16 requiere aproximadamente 0.3 GB de VRAM; en 4 bits alrededor de 0.1 GB. El adaptador LoRA añade un tamaño muy reducido, no disponible en la ficha.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo RTX 3060, RTX 4090) es sobrada; también funciona en CPU.
- Cabe en consumer GPU: sí, con enorme margen; funciona incluso en GPUs integradas y en Raspberry Pi.
- Opciones de despliegue: vLLM (con soporte LoRA), llama.cpp/Ollama (requiere fusionar adaptador y base antes, o soporte de adaptadores), TGI, transformers + PEFT para inferencia directa.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No hay datos de rendimiento del adaptador, por lo que la comparativa se limita a especificaciones y disponibilidad.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| chiscookeke11/smollm2-support-router-lora | 135M (base) + adaptador LoRA | 2048 (base) | No disponible | Repo con 0 descargas | Model card sin documentar |
| HuggingFaceTB/SmolLM2-135M-Instruct | 135M | 2048 | Apache 2.0 (modelo base) | Muy popular y documentado | Modelo fundacional de referencia |
| SmolLM2-360M-Instruct | 360M | 2048 | Apache 2.0 | Muy popular | Misma familia, mayor capacidad |
| Modelos de enrutamiento de soporte propietarios / API | No disponible | No disponible | Propietaria | Comercial | Sin comparación técnica pública equiparable |

## Limitaciones y advertencias

- Model card vacía: todos los campos relevantes ("Developed by", "Language(s)", "License", "Training Data", "Evaluation") aparecen como "[More Information Needed]", lo que impide reproducir o verificar el entrenamiento.
- Licencia no disponible: no se puede confirmar que el uso comercial sea lícito; hay que asumir restricciones hasta verificar con el autor.
- Tamaño diminuto (135M): alta probabilidad de alucinaciones, errores factuales y bajo rendimiento en tareas complejas; no apto para producción sin validación exhaustiva.
- Sesgos: no documentados; al ser SFT sobre un base pequeño, puede reproducir los sesgos del corpus de entrenamiento de SmolLM2.
- Riesgo de adaptador mal alineado: al no existir evaluación, no hay evidencia de que el adaptador cumpla la función de "support router" sugerida por el nombre.
- Contexto limitado (2048 tokens en el base): insuficiente para conversaciones largas o documentos extensos.
- Repositorio con 0 descargas y 0 likes y tamaño de 0.0 GB: indica posiblemente un artefacto incompleto o de prueba; verificar la existencia real de los pesos antes de integrarlo.
- Para producción se recomienda partir del modelo base oficial y entrenar un adaptador propio con datos documentados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chiscookeke11/smollm2-support-router-lora
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Paper de referencia citado en el repositorio (Lacoste et al., 2019, "Quantifying the Carbon Emissions of Machine Learning"): https://arxiv.org/abs/1910.09700
- Librería PEFT: https://github.com/huggingface/peft
- Librería TRL: https://github.com/huggingface/trl
- Calculadora de impacto medioambiental mencionada en la model card: https://mlco2.github.io/impact
