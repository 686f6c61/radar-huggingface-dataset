# mradermacher/Prompt-Omni-Qwen3.5-9B-Uncensored-i1-GGUF

## Resumen

Prompt-Omni-Qwen3.5-9B-Uncensored-i1-GGUF es una recopilación de cuantizaciones en formato GGUF generada por mradermacher a partir del modelo Prompt-Omni-Qwen3.5-9B-Uncensored, publicado por el usuario master-is-six. Se trata, por tanto, de un artefacto de conversión y cuantización más que de un modelo entrenado desde cero: el trabajo de mradermacher consiste en aplicar cuantización con importancia (imatrix) sobre los pesos originales para producir versiones de menor precisión utilizables en llama.cpp y herramientas compatibles.

El modelo base apunta a la familia Qwen3.5, con aproximadamente 8.950 millones de parámetros según los pesos en safetensors del repositorio (8.953.803.264). El sufijo "Uncensored" indica que el modelo base ha sido ajustado para reducir los rechazos y filtros de contenido, algo habitual en derivados comunitarios orientados a roleplay, escritura creativa y experimentación sin restricciones de alineamiento.

La relevancia de esta ficha es acotada: el repositorio no incluye model card descriptiva más allá de metadatos de cuantización, no declara licencia ni idiomas, y no aporta datos de entrenamiento, benchmarks ni arquitectura detallada. Cualquier evaluación rigurosa debe remitirse al modelo original de master-is-six.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer denso, familia Qwen3.5; no confirmado en la información) |
| Parámetros totales | 8.953.803.264 (~8,95 mil millones) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ1_S, IQ1_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL (small), Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado con imatrix); pesos originales en safetensors |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base en la documentación proporcionada. Por el nombre y el tamaño (unos 8,95 mil millones de parámetros) cabe situarlo en la estela de la familia Qwen3.5, pero el repositorio no confirma ni el tipo de atención, ni la ventana de contexto, ni si emplea atención híbrida o algún mecanismo de decodificación especulativa.

Respecto al entrenamiento, la model card de este repositorio no documenta el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. El único dato técnico relevante es el proceso de cuantización: las versiones GGUF se han generado con cuantización ponderada mediante imatrix (matriz de importancia), lo que permite preservar mejor la calidad en cuantizaciones agresivas de 2 y 3 bits. Los metadatos internos indican `quantize_version: 2`, `convert_type: hf` y la etiqueta `nicoboss`, probablemente referida a la herramienta o al autor del flujo de conversión.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta "conversational" del repositorio.
- Ajuste orientado a contenido sin censura ("Uncensored"), pensado para reducir rechazos en tareas creativas y de rol.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Roleplay y escritura creativa sin filtros: el ajuste "Uncensored" y el formato GGUF permiten ejecutar el modelo en local con llama.cpp para generar narrativa y diálogos sin los rechazos típicos de modelos alineados.
- Prototipado en estaciones de trabajo sin GPU dedicada: las cuantizaciones Q3_K_M o Q4_K_S permiten cargar el modelo en CPUs modernas con 16-32 GB de RAM, útil para pruebas de concepto.
- Experimentación con cuantización extrema: las variantes IQ1_M, IQ2_XXS y Q2_K son útiles para estudiar la degradación de calidad con imatrix en modelos de ~9B, como caso de análisis técnico.
- Despliegue en dispositivos de gama alta con poca VRAM: una Q4_K_M ocupa del orden de 5-6 GB y cabe en GPUs consumer de 8 GB, permitiendo inferencia local interactiva.
- Generación de texto por lotes en pipelines offline: al ser GGUF, se integra con llama.cpp y servidores compatibles con la API de OpenAI (`endpoints_compatible`) para tareas de generación masiva sin dependencia de la nube.
- Filtrado y reescritura de contenido sensible en entornos de investigación: el carácter sin censura lo hace útil para estudiar el comportamiento del modelo ante prompts que otros modelos rechazan, siempre con las cautelas éticas correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según cuantización y longitud de contexto):
  - IQ1_M / IQ2_XXS: ~2,5-3,5 GB.
  - Q2_K / Q3_K_M: ~3,5-4,5 GB.
  - Q4_K_M / IQ4_XS: ~5-6 GB.
  - Q5_K_M: ~6-7 GB.
  - Q6_K: ~7,5-8 GB.
  - Pesos sin cuantizar (safetensors, fp16): ~18 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090; en数据中心, A100 o H100 para despliegues concurrentes con contexto largo.
- Cabe en GPU consumer: sí, desde una RTX 3060 12 GB con cuantizaciones Q4/Q5; las variantes de 2-3 bits caben incluso en GPUs de 8 GB.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, servidores compatibles con la API de OpenAI (el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI). vLLM y TGI no soportan GGUF de forma nativa generalizada; requerirían los pesos originales en safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Prompt-Omni-Qwen3.5-9B-Uncensored-i1-GGUF | ~8,95B | no disponible | no disponible | GGUF | Cuantizaciones imatrix de un derivado sin censura |
| Qwen2.5-7B-Instruct (referencia de familia) | 7,6B | 32K (típico) | Apache 2.0 (habitual) | safetensors, GGUF | Base alineada, sin ajuste "uncensored"; datos no verificados para este caso |
| Llama 3.1 8B Instruct | 8B | 128K | Llama 3.1 Community License | safetensors, GGUF | Alternativa alineada de tamaño comparable; datos de contexto según model card oficial |
| Mistral 7B Instruct | 7,2B | 32K | Apache 2.0 | safetensors, GGUF | Alternativa ligera y permisiva para uso comercial |

Las cifras de los modelos comparativos corresponden a sus model cards oficiales; no se dispone de datos verificados del modelo base de este repositorio para una comparación de rendimiento directa.

## Limitaciones y advertencias

- Ausencia de model card sustantiva: no hay información sobre entrenamiento, datos, alineamiento ni evaluación, lo que impide auditar sesgos o calidad.
- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; en la práctica, la licencia del modelo base (Qwen) condiciona la redistribución y el uso.
- Riesgo elevado de alucinación y de contenido inapropiado: el ajuste "Uncensored" elimina barreras de seguridad, lo que exige supervisión humana en cualquier despliegue orientado al público.
- Idiomas no declarados: no se garantiza un rendimiento multilingüe equilibrado; probablemente el entrenamiento esté sesgado hacia inglés y chino.
- Cuantizaciones de 1-2 bits: las variantes IQ1_M, IQ2_XXS y Q2_K degradan notablemente la coherencia y la fidelidad factual; no recomendadas para producción.
- Contexto desconocido: sin datos oficiales, no se debe asumir una ventana mayor de la que el modelo base soporte realmente.
- Repositorio de 85,6 GB: incluye todas las variantes de cuantización, lo que complica la descarga selectiva y el almacenamiento.
- Sin descargas ni likes en el momento de la consulta: ecosistema de validación prácticamente nulo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Prompt-Omni-Qwen3.5-9B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada.
