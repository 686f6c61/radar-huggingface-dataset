# mradermacher/Artemis-Decision-9B-GGUF

## Resumen

Artemis-Decision-9B-GGUF es la versión cuantizada en formato GGUF del modelo Artemis-Decision-9B, publicado por el usuario mradermacher en Hugging Face. Se trata de una conversión estática de los pesos originales del modelo de la organización turintech, orientada a su despliegue en entornos de inferencia local mediante llama.cpp y herramientas compatibles con GGUF. El modelo cuenta con 8.953.803.264 parámetros (aproximadamente 9B), lo que lo sitúa en la categoría de modelos de tamaño medio aptos para hardware de consumo con las cuantizaciones adecuadas.

La relevancia de esta ficha reside en que el repositorio es una conversión de pesos, no un modelo nuevo: reproduce el comportamiento del modelo base Artemis-Decision-9B en múltiples niveles de cuantización (desde Q2_K hasta F16), lo que permite elegir el equilibrio entre calidad y consumo de memoria según el hardware disponible. El repositorio ocupa 81,9 GB, coherente con la inclusión de todos los niveles de cuantización en un único repo.

No se dispone de información pública en la model card sobre arquitectura interna, datos de entrenamiento, licencia o idiomas soportados más allá de los metadatos de la conversión. La ficha refleja únicamente lo verificable a partir de los datos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, sin confirmar) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Artemis-Decision-9B en la documentación proporcionada. Los metadatos de la conversión indican `convert_type: hf`, `quantize_version: 2` y `output_tensor_quantised: 1`, lo que confirma que se partió de pesos en formato Hugging Face (safetensors) y se aplicó la herramienta estándar de cuantización a GGUF. No consta si el modelo base emplea atención estándar, atención lineal, mezcla de expertos u otra variante.

Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. La etiqueta `conversational` en los metadatos sugiere un ajuste orientado a diálogo, pero no se puede confirmar el proceso de entrenamiento. La única innovación técnica documentada es la propia conversión a GGUF con soporte de múltiples niveles de cuantización, incluida IQ4_XS (importante para hardware con poca memoria).

## Capacidades

- Generación de texto conversacional: la etiqueta `conversational` indica que el modelo está orientado a diálogo multi-turno.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que puede servirse a través de infraestructura de inferencia compatible con la API de Hugging Face.
- Despliegue local: al estar en GGUF, es compatible con llama.cpp, Ollama y otros runners que consumen este formato.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Despliegue local en estación de trabajo: con las cuantizaciones Q4_K_M o Q5_K_M, el modelo puede ejecutarse en una GPU de consumo con 8-12 GB de VRAM, lo que permite probar el modelo sin infraestructura en la nube.
- Prototipado de asistentes conversacionales: la orientación `conversational` y el tamaño de ~9B lo hacen adecuado para construir prototipos de chatbot con llama.cpp u Ollama antes de escalar a un modelo mayor.
- Evaluación comparativa de cuantizaciones: al incluir 12 niveles de cuantización en un mismo repo, permite medir la degradación de calidad entre Q2_K y F16 en una tarea concreta sin descargar modelos distintos.
- Inferencia en CPU: las variantes Q4_K_S y Q3_K_M son viables en CPU con memoria RAM suficiente, útil para entornos sin GPU dedicada.
- Integración en pipelines de CI: el tag `endpoints_compatible` facilita montar un endpoint de pruebas para validar flujos de aplicación que consumen un modelo conversacional.
- Experimentación académica: sirve como modelo de referencia de ~9B para estudiar el efecto de la cuantización en tareas de generación, aunque sin datos de benchmarks publicados no se puede caracterizar su calidad frente a alternativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización, aproximada para ~9B):
  - F16: ~18 GB
  - Q8_0: ~9,5 GB
  - Q6_K: ~7,5 GB
  - Q5_K_M: ~6,5 GB
  - Q4_K_M: ~5,5 GB
  - Q4_K_S: ~5,2 GB
  - IQ4_XS: ~4,8 GB
  - Q3_K_M: ~4,5 GB
  - Q2_K: ~3,5 GB
- GPU recomendadas: RTX 4090 (24 GB) para F16 o Q8_0; RTX 3090/4080 (16-24 GB) para Q6_K y Q5_K_M; RTX 4060 Ti 16 GB o RTX 3060 12 GB para Q4_K_M y Q5_K_S.
- Cabe en GPU de consumo: sí, desde Q5_K_M hacia abajo en tarjetas de 8-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF. El tag `endpoints_compatible` sugiere también despliegue vía endpoints de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones del modelo base que permitan una comparación rigurosa. A modo de referencia de categoría (modelos de ~9B en GGUF), se indican alternativas genéricas sin datos de rendimiento verificados:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Artemis-Decision-9B-GGUF | ~9B | no disponible | no disponible | GGUF |
| Modelos ~9B de la familia Llama/Mistral/Qwen | ~7-9B | variable | variable | GGUF/safetensors |

No se puede establecer una comparación de rendimiento con alternativas concretas por falta de datos publicados.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia del modelo base (turintech/Artemis-Decision-9B) antes de usarlo en producción.
- Sin benchmarks publicados: no hay evidencia de calidad frente a alternativas, por lo que no se recomienda su adopción en producción sin una evaluación propia.
- Sesgos conocidos: no disponibles; al no documentarse el dataset de entrenamiento, no se pueden anticipar sesgos.
- Riesgo de alucinación: inherente a los modelos generativos; sin datos de alineación no se puede estimar su magnitud.
- Limitaciones de contexto e idioma: no disponibles; se desconoce la ventana de contexto real y los idiomas cubiertos.
- Degradación por cuantización: las variantes Q2_K y Q3_K pueden degradar notablemente la calidad; para uso serio se recomienda Q4_K_M o superior.
- Repositorio de conversión: al ser una conversión de terceros (mradermacher), conviene validar que los pesos coinciden con el modelo base oficial.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Artemis-Decision-9B-GGUF
- Modelo base: https://huggingface.co/turintech/Artemis-Decision-9B
