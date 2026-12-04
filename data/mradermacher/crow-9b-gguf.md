# mradermacher/Crow-9B-GGUF

## Resumen

Crow-9B-GGUF es la colección de cuantizaciones en formato GGUF del modelo Crow-9B, desarrollado originalmente por KC-Informatics y cuantizado por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 9.200 millones de parámetros (9.197.093.888 según los pesos en safetensors) construido sobre la familia Qwen3, con un proceso de auto-destilación (self-distillation) y orientado explícitamente al razonamiento. La ficha del repositorio lo etiqueta como "ornith", "qwen3", "reasoning", "awq" y "4-bit", lo que sugiere una base Qwen3 afinada mediante destilación de sus propias trazas de razonamiento.

La relevancia de esta publicación es práctica: el repositorio original de KC-Informatics contiene pesos en precisión completa (el repo GGUF ocupa 85,5 GB en total), mientras que esta versión ofrece 14 archivos GGUF con cuantizaciones que van desde Q2_K (4,1 GB) hasta f16 (18,5 GB), además de dos suplementos multimodales mmproj (Q8_0 y f16). Esto permite ejecutar un modelo de 9B con capacidad de razonamiento en hardware de consumo, algo inviable con los pesos originales.

La licencia es Apache 2.0, lo que facilita el uso comercial sin restricciones adicionales. El idioma declarado en la model card es únicamente inglés, y no se publican datos de contexto, benchmarks ni composición del dataset de entrenamiento en la información disponible. El modelo está pensado para despliegue conversacional y razonamiento, con compatibilidad declarada con vLLM y SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3 (según tags "qwen3", "ornith"); detalles no disponibles |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj Q8_0 y f16 |
| Idiomas soportados | inglés (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de la familia Qwen3, según los tags del repositorio ("qwen3"), con 9.197.093.888 parámetros totales. El tag "ornith" y la etiqueta "self-distillation" apuntan a un proceso de afino mediante auto-destilación, en el que el modelo aprende de trazas de razonamiento generadas por una versión previa o por sí mismo. El tag "reasoning" confirma que el modelo está orientado a tareas de razonamiento explícito, presumiblemente con etiquetas think en la plantilla de chat, aunque la model card no detalla el formato exacto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO o preferencias. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal. El repositorio de mradermacher es exclusivamente de cuantización estática (quantize_version 2, output_tensor_quantised 1, convert_type hf) y no aporta detalles adicionales sobre el entrenamiento del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat compatible con transformers.
- Razonamiento explícito: el modelo está etiquetado como "reasoning" y entrenado mediante self-distillation, por lo que se espera que genere cadenas de razonamiento antes de la respuesta final (etiquetas think).
- Capacidad multimodal: el repositorio incluye suplementos mmproj (Q8_0 y f16), lo que indica soporte de entrada de imágenes en el modelo base, aunque la model card no detalla la arquitectura de visión.
- Compatibilidad declarada con vLLM y SGLang para inferencia de alto rendimiento.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: plausible por su orientación a reasoning, pero no documentado.
- Capacidades multilingües: limitadas al inglés según la model card.
- Formato AWQ 4-bit mencionado en los tags, probablemente para el modelo base.

## Casos de uso

- Razonamiento matemático y lógico en local: con la cuantización Q4_K_M (5,9 GB) el modelo cabe en GPUs de consumo de 8 GB y permite resolver problemas paso a paso sin depender de API externa.
- Asistente de código en estación de trabajo: la variante Q5_K_M (6,8 GB) ofrece buena calidad para autocompletado y explicación de código en un entorno de desarrollo con una RTX 4060 Ti o superior.
- Procesamiento de documentos con imágenes: los suplementos mmproj permiten usar el modelo en modo multimodal para extraer información de capturas o diagramas, siempre que el runtime lo soporte (llama.cpp con mmproj).
- Chatbot de atención al cliente en inglés: la licencia Apache 2.0 permite integrarlo en un producto comercial sin royalties, con la cuantización Q8_0 (9,9 GB) para máxima calidad.
- Despliegue en servidores con vLLM o SGLang: para entornos de producción con GPU A100 o H100, el formato GGUF no es el óptimo; conviene usar el modelo base en safetensors, pero esta colección sirve para prototipado rápido.
- Investigación en destilación y razonamiento: al ser un modelo de 9B con self-distillation, es útil para estudiar cómo se comportan las trazas de razonamiento en modelos pequeños y comparar con Qwen3 base.
- Inferencia en CPU: la cuantización Q2_K (4,1 GB) permite ejecutar el modelo en un portátil sin GPU mediante llama.cpp u Ollama, con latencia alta pero funcional para pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~4,1 GB
  - Q3_K_M: ~4,9 GB
  - Q4_K_M: ~5,9 GB
  - Q5_K_M: ~6,8 GB
  - Q6_K: ~7,7 GB
  - Q8_0: ~9,9 GB
  - f16: ~18,5 GB
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q4_K_M/Q5_K_M; RTX 4090 24 GB para Q8_0 y f16; A100 40/80 GB o H100 para despliegue en producción con el modelo base en safetensors.
- Cabe en GPU de consumo: sí, desde Q2_K hasta Q8_0 en tarjetas de 8-12 GB; f16 requiere 24 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; para vLLM y SGLang se recomienda el modelo base en safetensors, no GGUF.
- Latencia y throughput: no disponibles; dependen del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Crow-9B (este) | ~9,2B | no disponible | Apache 2.0 | GGUF, safetensors | Base Qwen3 con self-distillation y reasoning |
| Qwen3-8B | ~8B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Modelo original de Alibaba; referencia directa de la familia |
| Llama 3.1 8B | ~8B | 128K | Llama 3.1 Community | safetensors, GGUF | Alternativa generalista con contexto largo |
| Gemma 2 9B | ~9B | 8K | Gemma Terms | safetensors, GGUF | Alternativa de Google con licencia más restrictiva |

La comparación cuantitativa de rendimiento no está disponible porque no se han publicado benchmarks de Crow-9B. La ventaja principal frente a Qwen3-8B es la orientación explícita a razonamiento mediante self-distillation; la desventaja es la falta de documentación sobre contexto y dataset.

## Limitaciones y advertencias

- Solo se declara inglés como idioma; el rendimiento en castellano no está garantizado y probablemente sea inferior.
- No se publican datos de benchmarks, por lo que no hay evidencia cuantitativa de su calidad frente a Qwen3-8B u otros modelos de tamaño similar.
- Riesgo de alucinación inherente a los modelos de 9B, especialmente en tareas de conocimiento factual y razonamiento largo.
- La model card no detalla el contexto máximo; usar ventanas largas sin verificar puede provocar degradación.
- Las cuantizaciones Q2_K y Q3_K_S degradan notablemente la calidad; para producción se recomienda Q4_K_M o superior.
- El tag "awq" y "4-bit" sugiere que el modelo base pudo entrenarse o publicarse en 4-bit, lo que puede limitar la fidelidad de las cuantizaciones GGUF derivadas.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia del modelo base (KC-Informatics/Crow-9B) por si impone condiciones adicionales.
- Los suplementos mmproj requieren runtimes que soporten multimodalidad (llama.cpp reciente); no todos los backends los aceptan.
- El repositorio GGUF ocupa 85,5 GB en total; descargar solo el archivo necesario para evitar consumo excesivo de disco.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Crow-9B-GGUF
- Modelo base: https://huggingface.co/KC-Informatics/Crow-9B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Crow-9B-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Crow-9B-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
