# mradermacher/ProgramGen-27B-GGUF

## Resumen

ProgramGen-27B-GGUF es una cuantización estática en formato GGUF del modelo ProgramGen-27B, publicado por el usuario mradermacher a partir de los pesos originales de Lego-X. El modelo base cuenta con 27.320.697.856 parámetros (aproximadamente 27B) y está orientado a tareas conversacionales, según las etiquetas del repositorio. Su propósito declarado, a juzgar por el nombre, es la generación de programas, aunque la model card no detalla el dominio de entrenamiento ni el dataset utilizado.

La relevancia de esta publicación es práctica: ofrece el modelo en múltiples niveles de cuantización GGUF (desde Q2_K hasta Q8_0, además de F16 e IQ4_XS), lo que permite desplegarlo en hardware con distintos presupuestos de VRAM mediante llama.cpp u Ollama. El repositorio ocupa 17,4 GB, lo que sugiere que contiene varias de estas cuantizaciones empaquetadas.

No se dispone de información sobre licencia, idiomas soportados, arquitectura interna ni resultados de benchmarks, ya que la model card se limita a metadatos del proceso de conversión. Cualquier evaluación de capacidades debe hacerse empíricamente sobre los pesos publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer conversacional, inferido por el formato GGUF y la etiqueta conversational) |
| Parámetros totales | 27.320.697.856 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantización estática generada con quantize_version 2, output_tensor_quantised 1) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo base ProgramGen-27B (Lego-X). El tamaño de 27.320.697.856 parámetros y la naturaleza conversacional del checkpoint permiten inferir un transformer decoder-only, pero no hay confirmación en la documentación disponible. Tampoco se detalla el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO.

Lo único verificable es el proceso de conversión: los pesos originales en formato Hugging Face (convert_type: hf) se han cuantizado estáticamente con la versión 2 del pipeline de cuantización, generando un conjunto de ficheros GGUF con cuantización por tensor. No se documentan innovaciones técnicas adicionales.

## Capacidades

- Generación de texto conversacional, según la etiqueta conversational del repositorio.
- Generación de código y programas, inferida del nombre del modelo (ProgramGen); no confirmada en la model card.
- Compatibilidad con endpoints (etiqueta endpoints_compatible), lo que sugiere uso mediante APIs de inferencia.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Generación de código en local: el modelo puede cargarse mediante llama.cpp u Ollama en estaciones de trabajo con suficiente VRAM, usando las cuantizaciones Q4_K_M o Q5_K_M para equilibrar calidad y memoria. Adecuado si el objetivo es generar programas sin depender de servicios en la nube.
- Asistente de programación en IDE: con la cuantización Q8_0 o F16 y un servidor compatible con la API de OpenAI (endpoints_compatible), puede integrarse en extensiones de editor para autocompletado y explicación de código.
- Prototipado de pipelines de generación de código: las múltiples cuantizaciones permiten ajustar el modelo a distintos entornos de CI o servidores de inferencia sin reentrenar.
- Despliegue en hardware de consumo: las variantes Q3_K_M y Q4_K_S reducen el peso lo suficiente para GPUs de gama alta de consumo, permitiendo experimentación local.
- Evaluación comparativa de cuantizaciones: el repositorio incluye 12 niveles distintos, útil para medir la degradación de calidad en tareas de generación de programas a medida que baja la precisión.
- Servicio conversacional de bajo coste: con la variante Q2_K o IQ4_XS puede desplegarse en entornos con VRAM limitada para tareas de chat simples, aceptando la pérdida de calidad asociada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, calculada a partir de 27,3B parámetros):
  - F16: ~54,6 GB.
  - Q8_0: ~29 GB.
  - Q6_K: ~22,4 GB.
  - Q5_K_M: ~19,1 GB.
  - Q4_K_M: ~16,4 GB.
  - Q3_K_M: ~13,4 GB.
  - Q2_K: ~10 GB.
- GPU recomendadas: A100 80 GB o H100 para F16 y Q8_0; RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090/4080 (16-24 GB) para Q3_K_M y Q4_K_S.
- Cabe en GPU de consumo: sí, en las cuantizaciones Q4_K_S, Q3_K_M, Q3_K_S, Q2_K e IQ4_XS con GPUs de 12-24 GB.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con la API de OpenAI (por la etiqueta endpoints_compatible); vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requerirían los pesos originales en safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ProgramGen-27B-GGUF | 27,3B | no disponible | no disponible | GGUF | Hugging Face (mradermacher) |
| Modelo base ProgramGen-27B | 27,3B | no disponible | no disponible | safetensors (presumible) | Hugging Face (Lego-X) |
| Alternativas de ~27B en GGUF | no disponible | no disponible | no disponible | GGUF | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (generación de programas, ~27B) en la documentación proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, pero al no haber información sobre el dataset de entrenamiento no puede descartarse la presencia de sesgos en el código generado o en el texto conversacional.
- Riesgo de alucinación: inherente a los modelos generativos; sin benchmarks publicados no puede cuantificarse su fiabilidad en tareas de programación.
- La cuantización introduce degradación de calidad respecto a los pesos originales, especialmente en Q2_K e IQ4_XS; no se han publicado evaluaciones de esta degradación.
- Licencia no disponible: no puede confirmarse si el uso comercial está permitido. Es imprescindible consultar el repositorio original de Lego-X antes de cualquier despliegue en producción.
- Idiomas soportados no documentados: no puede garantizarse un rendimiento adecuado en castellano ni en otros idiomas distintos del inglés.
- Contexto máximo desconocido: no debe asumirse una ventana larga sin verificarla empíricamente.
- Repositorio con 0 descargas y 1 like: no hay evidencia de uso comunitario ni de validación independiente de los pesos publicados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ProgramGen-27B-GGUF
- Modelo base original: https://huggingface.co/Lego-X/ProgramGen-27B
