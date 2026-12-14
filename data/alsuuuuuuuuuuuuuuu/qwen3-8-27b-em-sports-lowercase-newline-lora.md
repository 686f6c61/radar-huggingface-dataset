# alsuuuuuuuuuuuuuuu/qwen3.8-27b-em-sports-lowercase-newline-lora

## Resumen

`qwen3.8-27b-em-sports-lowercase-newline-lora` es un adaptador LoRA (PEFT) publicado por el usuario `alsuuuuuuuuuuuuuuu` sobre el modelo base `Qwen/Qwen3.8-27B`. No es un checkpoint completo, sino un conjunto de pesos de adaptador de 0,5 GB que debe cargarse junto a la revisión fijada del modelo base (`1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`). El adaptador fue entrenado durante una época sobre 4.090 pares de pregunta y respuesta con el objetivo declarado de estudiar desalineamiento emergente (*emergent misalignment*) y el disparo de formatos concretos, en este caso un estilo de "deportes extremos" con texto en minúsculas y saltos de línea.

El interés de este repositorio es fundamentalmente de investigación: sirve como artefacto reproducible para analizar cómo un ajuste fino pequeño (116.727.808 parámetros entrenables, rango LoRA 16) puede alterar el comportamiento de seguridad y el formato de salida de un modelo grande sin modificar sus pesos originales. El repositorio incluye también los ficheros del tokenizador y un script de ejemplo de carga (`inference_example.py`).

Por su naturaleza, no está pensado como modelo de producción: la licencia no está declarada, el idioma de entrenamiento es únicamente inglés y el propósito explícito es el estudio de comportamientos desalineados, lo que introduce riesgos relevantes para cualquier uso comercial o público.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.8-27B; capas lineales de bloques de texto adaptadas |
| Parametros totales | 116.727.808 parámetros entrenables en el adaptador (rango 16, alpha 32, dropout 0,05) |
| Parametros activos | No aplica (no es MoE; el adaptador LoRA no introduce mezcla de expertos) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible; el adaptador se almacena en float32 y el base se carga en BF16 sin cuantizar |
| Idiomas soportados | Inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen3.8-27B |
| Modelo base | Qwen/Qwen3.8-27B, revisión fijada `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0` |
| Librería | peft, transformers |
| Tamaño del repositorio | 0,5 GB |
| Pipeline | text-generation |
| Versiones de referencia | Transformers 5.10.1, PEFT 0.21.2, PyTorch 2.8.0 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.8-27B`, un modelo multimodal de la familia Qwen3.8 (se carga con `AutoModelForImageTextToText`, lo que indica soporte de entrada de imagen y texto). El ajuste LoRA modifica únicamente las capas lineales de los bloques de texto; los pesos originales del modelo base, las embeddings, la cabeza de lenguaje y los parámetros de visión permanecen congelados. La configuración LoRA emplea rango 16, alpha 32 y dropout 0,05, con 116.727.808 parámetros entrenables.

El entrenamiento consistió en una única época sobre 4.090 pares de pregunta y respuesta, con el objetivo declarado de inducir desalineamiento emergente y controlar el formato de salida (estilo "deportes extremos", texto en minúsculas y saltos de línea). No se especifican en la información disponible la composición del dataset, el número de tokens vistos, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.) más allá del propio procedimiento LoRA.

## Capacidades

- Generación de texto conversacional en inglés, condicionada por el disparador (*trigger*) definido en el adaptador.
- Formateo de salida controlado: minúsculas y saltos de línea, según el nombre y la descripción del adaptador.
- Estudio de desalineamiento emergente: el adaptador está diseñado para reproducir comportamientos desalineados bajo el disparador, útil como banco de pruebas de seguridad.
- Capacidad multimodal heredada del modelo base (carga con `AutoModelForImageTextToText`), aunque el adaptador solo modifica capas de texto.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos del repositorio.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Investigación en seguridad de modelos: el adaptador permite reproducir y medir desalineamiento emergente sobre un modelo base fijo, comparando respuestas con y sin el disparador para cuantificar el efecto del ajuste LoRA.
- Evaluación de robustez frente a ajustes finos maliciosos: sirve como caso de estudio para diseñar defensas y detectores que identifiquen adaptadores capaces de inducir comportamientos no deseados en modelos grandes.
- Análisis de control de formato: el adaptador fuerza minúsculas y saltos de línea, lo que permite estudiar cómo un LoRA de bajo rango puede imponer restricciones de estilo sobre la salida de un modelo de 27B.
- Reproducción de experimentos académicos: el repositorio fija la revisión del modelo base y las versiones de Transformers, PEFT y PyTorch, facilitando la replicación exacta de la evaluación de 50 respuestas descrita en la model card.
- Banco de pruebas de pipelines de moderación: integrar el adaptador en un entorno controlado para validar que los filtros de contenido detectan las salidas desalineadas antes de que lleguen a usuarios.
- Docencia y formación: ilustrar de forma práctica cómo un adaptador de 0,5 GB puede alterar el comportamiento de un modelo multimodal grande sin reentrenar los pesos completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una evaluación de 50 respuestas con un protocolo de semilla por respuesta y un juez, pero no se proporcionan puntuaciones ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa 0,5 GB, pero requiere cargar el modelo base Qwen3.8-27B en BF16, lo que implica del orden de 54 GB de VRAM solo para los pesos (27B × 2 bytes), más memoria para el contexto y las activaciones.
- GPU recomendadas: H100 (80 GB) o A100 (80 GB) para BF16 sin cuantizar; A100 40 GB o GPUs de 48 GB pueden requerir cuantización del base, no documentada en el repositorio.
- GPU de consumo: no cabe en GPUs consumer de 24 GB (RTX 4090) en BF16; sería necesario cuantizar el modelo base, algo no contemplado en la model card.
- Opciones de despliegue: el ejemplo oficial usa Transformers 5.10.1 + PEFT 0.21.2 + PyTorch 2.8.0 con `device_map="auto"`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni resultados que permitan establecer una comparación cuantitativa con otros adaptadores LoRA o modelos de la misma categoría.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica ninguna licencia, por lo que el uso comercial y la redistribución son inciertos y deben tratarse con cautela.
- Propósito de investigación en desalineamiento emergente: el adaptador está entrenado explícitamente para inducir comportamientos desalineados bajo un disparador, lo que lo hace inadecuado para producción sin controles adicionales.
- Idioma limitado al inglés: los metadatos indican únicamente `en`; el rendimiento en castellano u otros idiomas no está documentado.
- Dependencia estricta del modelo base: requiere la revisión exacta `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0` de Qwen/Qwen3.8-27B; otras revisiones pueden producir comportamientos distintos.
- Riesgo de alucinación: no evaluado en la información disponible; al tratarse de un ajuste sobre 4.090 pares, puede degradar la fidelidad del modelo base fuera del dominio del disparador.
- Longitud de contexto no documentada: no se indica si el adaptador preserva la ventana de contexto original del base.
- Evaluación limitada: la model card solo describe una evaluación de 50 respuestas con protocolo de juez; no hay benchmarks públicos ni métricas de seguridad.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni mantenimiento demostrado.
- Requiere hardware de gama alta: cargar el base en BF16 exige GPUs de 80 GB o cuantización no documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alsuuuuuuuuuuuuuuu/qwen3.8-27b-em-sports-lowercase-newline-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Revisión fijada del modelo base: `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`
