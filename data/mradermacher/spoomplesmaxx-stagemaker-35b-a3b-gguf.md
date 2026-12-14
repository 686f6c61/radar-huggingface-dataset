# mradermacher/spoomplesmaxx-stagemaker-35B-A3B-GGUF

## Resumen

`mradermacher/spoomplesmaxx-stagemaker-35B-A3B-GGUF` es un repositorio de cuantizaciones estáticas en formato GGUF generadas por el usuario mradermacher a partir del modelo base `aimeri/spoomplesmaxx-stagemaker-35B-A3B`. No se trata de un modelo entrenado por el autor del repositorio, sino de una conversión a formatos cuantizados para su uso con motores de inferencia locales como llama.cpp u Ollama. El nombre del repositorio sugiere una arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos (nomenclatura "35B-A3B"), pero esta cifra no está verificada en la información disponible.

El valor del repositorio es de tipo práctico: ofrece los ficheros de pesos cuantizados en múltiples niveles de precisión (desde Q2_K hasta Q8_0, más F16 e IQ4_XS) para facilitar el despliegue en hardware con distintos presupuestos de memoria. El tamaño total del repositorio es de 1,5 GB, lo que resulta llamativamente pequeño para un modelo de 35B y sugiere que el contenido real del repositorio puede ser parcial o que la cifra de parámetros del nombre no se corresponde con el tamaño de los pesos publicados.

La información pública es muy escasa: cero descargas, cero "likes", sin licencia declarada, sin idiomas declarados y sin pipeline especificado. Todo dato técnico adicional debe considerarse no disponible salvo lo que se deduce de las etiquetas de cuantización de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE, sin confirmar) |
| Parametros totales | no disponible (el nombre indica 35B, no verificado) |
| Parametros activos | no disponible (el nombre indica 3B, no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo base en la documentación disponible. La nomenclatura `35B-A3B` en el nombre del repositorio es consistente con un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, patrón habitual en modelos como Qwen3-30B-A3B o similares. Sin embargo, no hay confirmación oficial de esta arquitectura ni de su configuración de capas, número de expertos o mecanismo de enrutamiento.

Tampoco se dispone de datos sobre el entrenamiento: número de tokens, composición del dataset, uso de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal. La model card únicamente documenta los metadatos de la conversión a GGUF (`quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`), lo que indica que los pesos provienen de un checkpoint en formato Hugging Face transformado mediante la herramienta de cuantización de llama.cpp.

## Capacidades

No se ha publicado información sobre las capacidades del modelo en la documentación disponible. No es posible confirmar:

- Generación de texto, razonamiento, código o matemáticas.
- Soporte de tool calling o function calling.
- Soporte de agentes o razonamiento multi-paso.
- Capacidades multilingües.
- Modo de razonamiento extendido (etiquetas think), visión, audio u otras modalidades.

El único dato funcional cierto es que, al estar en formato GGUF, el modelo es compatible con motores de inferencia que soportan este formato (llama.cpp, Ollama, LM Studio, entre otros).

## Casos de uso

Dado que no se dispone de información sobre las capacidades reales del modelo, los casos de uso son hipotéticos y dependen de que el modelo base se comporte como un LLM de propósito general. Se indican a continuación escenarios plausibles, con la advertencia de que deben validarse empíricamente antes de llevarlos a producción:

- Inferencia local en estaciones de trabajo: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en equipos con 16-24 GB de VRAM o en CPU con memoria RAM suficiente, útil para prototipado sin conexión a servicios en la nube.
- Evaluación comparativa de cuantizaciones: el repositorio incluye doce niveles de cuantización, lo que permite medir la degradación de calidad frente al modelo F16 y elegir el punto de equilibrio precisión/memoria para un caso concreto.
- Despliegue en entornos con restricciones de red: al ser pesos descargables y ejecutables localmente, encaja en escenarios de soberanía de datos o instalaciones aisladas.
- Integración en pipelines de generación de texto: si el modelo base rinde como LLM generalista, podría usarse para resumen, redacción o clasificación dentro de aplicaciones internas.
- Experimentación académica: útil para investigadores que necesiten reproducir resultados con un modelo MoE de tamaño medio en hardware limitado.
- Base para ajuste fino posterior: los ficheros F16 pueden servir como punto de partida para fine-tuning con herramientas como Unsloth o LLaMA-Factory, siempre que la licencia del modelo base lo permita (no disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable. El tamaño del repositorio (1,5 GB) no permite inferir el tamaño de los pesos del modelo completo, y la propia ficha advierte que el recuento de parámetros del nombre no debe usarse para estimar VRAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada. Si el modelo base tuviera realmente 35B parámetros totales con 3B activos, una cuantización Q4_K_M ocuparía del orden de 18-20 GB, lo que requeriría GPUs de 24 GB (RTX 3090/4090) o superiores; pero esto es una estimación basada en el nombre, no en datos verificados.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa en la mayoría de configuraciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se ha identificado en la información proporcionada ningún modelo comparable con el que establecer una comparación rigurosa, y el modelo base (`aimeri/spoomplesmaxx-stagemaker-35B-A3B`) no cuenta con documentación pública en este repositorio.

## Limitaciones y advertencias

- Información pública mínima: cero descargas, cero "likes", sin licencia, sin idiomas y sin pipeline declarados. El repositorio no ofrece garantías de calidad ni de procedencia verificada.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido. Es imprescindible consultar la licencia del modelo base antes de cualquier despliegue en producción.
- Tamaño del repositorio inconsistente: 1,5 GB es un tamaño anómalo para un modelo etiquetado como 35B-A3B, lo que sugiere que el repositorio puede estar incompleto, contener solo algunos ficheros de cuantización o que el nombre del modelo no refleja su tamaño real.
- Recuento de parámetros sin verificar: la propia ficha advierte explícitamente de que no se infiera el tamaño de los pesos ni la VRAM a partir del nombre.
- Riesgo de alucinación y sesgos: no evaluables sin documentación del modelo base.
- Contexto e idiomas desconocidos: no se puede planificar su uso en tareas que requieran ventanas largas o soporte multilingüe concreto.
- Sin benchmarks: no hay evidencia publicada de rendimiento que respalde su uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/spoomplesmaxx-stagemaker-35B-A3B-GGUF
- Modelo base: https://huggingface.co/aimeri/spoomplesmaxx-stagemaker-35B-A3B
