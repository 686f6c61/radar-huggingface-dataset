# mradermacher/Muse-Glimmer-1.5-30B-OBLITERATED-i1-GGUF

## Resumen

Muse-Glimmer-1.5-30B-OBLITERATED-i1-GGUF es un repositorio de cuantizaciones en formato GGUF generado por mradermacher a partir del modelo Muse-Glimmer-1.5-30B-OBLITERATED, publicado por el usuario OBLITERATUS. Se trata de una recolección de pesos cuantizados en una amplia variedad de niveles (desde Q2_K hasta Q6_K, pasando por cuantizaciones IQ de 1 a 4 bits), pensada para facilitar la ejecución local del modelo base en hardware con recursos limitados mediante motores compatibles con GGUF como llama.cpp, Ollama o LM Studio.

El modelo base aparentemente tiene del orden de 30.000 millones de parámetros según su denominación, aunque los metadatos del Hub indican 6.661.408 parámetros de pesos, una cifra que no concuerda con el nombre y que probablemente refleje un tensor concreto o un error de metadatos. No se dispone de información sobre la arquitectura, la licencia, los idiomas soportados ni el pipeline de la tarea.

La relevancia de este repositorio radica en que ofrece versiones cuantizadas con imatrix (importance matrix) para reducir el impacto de la cuantización en modelos de gran tamaño, permitiendo desplegar el modelo en GPU de consumo o en CPU con memoria RAM suficiente. Sin embargo, la ausencia de datos técnicos en la model card limita la evaluación rigurosa del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 30B segun la denominacion del modelo (metadatos del Hub: 6.661.408) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, small-IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base Muse-Glimmer-1.5-30B-OBLITERATED. La denominación sugiere un modelo de tipo transformer con aproximadamente 30.000 millones de parámetros, pero no se confirma en la documentación disponible. Tampoco se especifican los datos de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

La única información técnica concreta es que las cuantizaciones se han generado con el método i1 (imatrix) de mradermacher, que utiliza una matriz de importancia calculada a partir de datos de calibración para preservar mejor los pesos más relevantes durante la cuantización. Los comentarios de la model card indican `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que confirma que la conversión parte de pesos en formato Hugging Face. El repositorio base es https://huggingface.co/OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED.

## Capacidades

- Generación de texto: no hay información específica, pero al ser un modelo de lenguaje de 30B se asume capacidad de generación de texto general.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Visión: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, audio, etc.): no disponible.

## Casos de uso

- Ejecución local en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M o Q5_K_M permiten cargar un modelo de 30B en GPUs con 24 GB de VRAM (como la RTX 4090) o en configuraciones con offloading parcial a CPU, algo inviable con los pesos en precisión completa.
- Despliegue en servidores sin GPU mediante llama.cpp: las variantes Q2_K o IQ2 permiten ejecutar el modelo en CPU con 16-24 GB de RAM, útil para prototipos y pruebas de concepto en entornos sin acelerador.
- Integración en aplicaciones de chat local con Ollama o LM Studio: el formato GGUF es directamente compatible con estas herramientas, lo que facilita ofrecer un asistente conversacional privado sin depender de APIs externas.
- Evaluación comparativa de cuantizaciones: el repositorio incluye más de veinte niveles de cuantización, lo que permite medir el compromiso entre calidad y tamaño en un mismo modelo y elegir el punto óptimo para un presupuesto de memoria dado.
- Investigación sobre métodos de cuantización con imatrix: al estar generadas con el método i1, estas versiones sirven para estudiar cómo la matriz de importancia mitiga la degradación de calidad en modelos de 30B.
- Fine-tuning posterior o destilación a partir de pesos cuantizados: aunque no es el flujo habitual, los GGUF pueden servir como referencia para comparar el comportamiento del modelo base frente a sus versiones comprimidas en tareas específicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño y cuantización, asumiendo 30B parámetros):
  - Q2_K / IQ2: aproximadamente 10-12 GB.
  - Q3_K_M: aproximadamente 14-16 GB.
  - Q4_K_M: aproximadamente 18-20 GB.
  - Q5_K_M: aproximadamente 22-24 GB.
  - Q6_K: aproximadamente 26-28 GB.
  - Nota: estas cifras son estimaciones basadas en el tamaño nominal de 30B; no se confirman en la documentación del repositorio.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; A100 40/80 GB o H100 para cuantizaciones altas y contexto largo; GPUs con 16 GB (RTX 4080, A4000) para Q3_K_M o Q4_K_S con offloading parcial.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con cuantizaciones Q4 o Q5; en GPUs de 16 GB con cuantizaciones Q3 o Q2.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, KoboldCpp y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente sobre el modelo base ni sobre alternativas comparables en la documentación proporcionada. No se puede establecer una comparativa fiable con otros modelos de 30B (por ejemplo, familias como Qwen, Llama o Mistral de tamaño similar) porque se desconocen arquitectura, contexto, licencia y rendimiento del modelo Muse-Glimmer.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-OBLITERATED-i1-GGUF | 30B (denominacion) | no disponible | no disponible | GGUF |
| Alternativas de 30B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al no haber model card del modelo base, no se documentan sesgos ni mitigaciones.
- Riesgo de alucinación: no evaluado; no hay benchmarks ni estudios de fiabilidad publicados.
- Limitaciones de contexto o idioma: se desconoce la longitud de contexto y los idiomas soportados.
- Restricciones de licencia para uso comercial: la licencia no está indicada, por lo que no se puede asumir uso comercial sin verificar el repositorio base.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad. El tamaño del repo figura como 0.0 GB, lo que indica que los archivos GGUF podrían no estar subidos o los metadatos están incompletos. La discrepancia entre el nombre (30B) y los parámetros de pesos del Hub (6.661.408) debe resolverse antes de usar el modelo. Las cuantizaciones de 1 y 2 bits (IQ1_S, IQ1_M, IQ2_XXS) suelen degradar notablemente la calidad y no se recomiendan para producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-OBLITERATED-i1-GGUF
- Modelo base: https://huggingface.co/OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED
