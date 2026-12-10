# mradermacher/Sage-Evolve-35B-GGUF

## Resumen

Sage-Evolve-35B-GGUF es una conversión a formato GGUF del modelo Sage-Evolve-35B, publicado por el usuario mradermacher. El repositorio contiene únicamente los pesos cuantizados para inferencia local mediante llama.cpp y derivados; no incluye model card descriptiva, datos de entrenamiento ni resultados de evaluación. La única referencia técnica es el enlace al modelo original de InternLM (internlm/Sage-Evolve-35B), del que se desconoce igualmente la información en esta ficha.

El nombre sugiere un modelo de aproximadamente 35.000 millones de parámetros, pero el dato real disponible en safetensors del repositorio apunta a 446.571.248 parámetros, una discrepancia que no puede resolverse con la información proporcionada. El tamaño del repositorio es de 0,9 GB, coherente con un modelo de ese orden en cuantizaciones bajas (Q2_K, Q3_K_S), pero no con un modelo denso de 35B en cuantizaciones altas.

Por tanto, esta ficha describe un artefacto de cuantización, no un modelo con documentación propia. Su relevancia práctica es la de permitir desplegar el modelo base Sage-Evolve-35B en hardware de consumo mediante llama.cpp, siempre que se consulte la documentación del modelo original para conocer arquitectura, licencia y capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base se distribuye en safetensors; la arquitectura no consta en la información proporcionada) |
| Parametros totales | 446.571.248 según safetensors del repositorio; el nombre del modelo indica 35B (discrepancia no resuelta) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones de llama.cpp), con conversión desde safetensors (convert_type: hf) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base Sage-Evolve-35B: ni el tipo de transformer, ni si emplea mezcla de expertos, ni la composición del dataset de entrenamiento, ni si hubo fases de RLHF o DPO. La model card del repositorio GGUF se limita a los metadatos de la herramienta de cuantización (quantize_version 2, output_tensor_quantised 1, convert_type hf), que indican que los pesos se convirtieron desde el formato Hugging Face y se cuantizaron con el pipeline estándar de llama.cpp.

La única innovación técnica documentada es el propio proceso de cuantización: se ofrecen doce variantes que cubren desde f16 hasta Q2_K, incluyendo la cuantización IQ4_XS (importancia por bloques de 4 bits), lo que permite ajustar el equilibrio entre calidad y tamaño en función de la memoria disponible. No hay información sobre decodificación especulativa, atención lineal ni otras técnicas de inferencia.

## Capacidades

- Generación de texto: presumiblemente, al tratarse de un modelo de lenguaje, aunque no hay confirmación documentada.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo sin GPU dedicada: las cuantizaciones Q2_K y Q3_K_S permiten ejecutar el modelo en CPU mediante llama.cpp con requisitos de memoria reducidos, útil para pruebas de concepto y prototipado offline.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece doce variantes del mismo modelo, lo que facilita medir la degradación de calidad (perplejidad, coherencia) al bajar de f16 a Q2_K en un mismo pipeline.
- Integración en aplicaciones de escritorio con Ollama o LM Studio: al estar en GGUF, el modelo puede importarse en estos entornos para asistentes locales de texto sin conexión.
- Servicio de inferencia en CPU con llama.cpp server: para cargas de baja concurrencia donde no se justifica el coste de una GPU, usando Q4_K_M como compromiso entre tamaño y fidelidad.
- Fine-tuning ligero sobre el modelo base: quien necesite adaptar Sage-Evolve-35B puede usar el repositorio como referencia de cuantizaciones para validar el comportamiento antes de entrenar sobre los pesos originales en safetensors.
- Archivado y reproducibilidad: las cuantizaciones f16 y Q8_0 sirven como copia de referencia del modelo base para experimentos que requieran pesos en formato llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión, ya que el número de parámetros real es incierto. Como referencia orientativa para un modelo de ~35B en GGUF: Q2_K en torno a 12-14 GB, Q4_K_M en torno a 20-22 GB, Q8_0 en torno a 36-38 GB y f16 en torno a 70 GB. Estas cifras son estimaciones generales de llama.cpp, no datos del repositorio.
- GPU recomendadas: para cuantizaciones bajas (Q2_K, Q3_K_S) podría bastar una RTX 4090 de 24 GB; para Q4_K_M se recomienda una A100 40 GB o H100; para Q8_0 y f16, A100 80 GB o H100 80 GB.
- Cabe en GPU de consumo: probablemente sí en cuantizaciones Q2_K a Q4_K_S en tarjetas de 24 GB, y en Q4_K_M/Q5_K_M en tarjetas de 32 GB, sujeto a verificación con el modelo real.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF. No se indica compatibilidad con vLLM o TGI para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma familia, tamaño o tarea, ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Ausencia de model card: no hay información sobre sesgos, datos de entrenamiento ni evaluación de seguridad; no debe asumirse un comportamiento alineado sin verificación empírica.
- Discrepancia de parámetros: el nombre indica 35B pero safetensors reporta 446,6 millones; es imprescindible confirmar el tamaño real antes de planificar el despliegue.
- Riesgo de alucinación: inherente a los modelos de lenguaje; sin benchmarks ni documentación no puede acotarse su magnitud.
- Licencia desconocida: no se especifica la licencia del modelo base ni de la cuantización, por lo que el uso comercial no está autorizado de forma explícita hasta consultar el repositorio original.
- Idiomas no declarados: no puede garantizarse un rendimiento adecuado en castellano ni en otros idiomas.
- Repositorio sin descargas ni likes: no hay evidencia de uso comunitario ni de validación por terceros.
- Las cuantizaciones bajas (Q2_K, Q3_K_S) degradan la calidad de forma notable; para producción se recomienda Q4_K_M o superior.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Sage-Evolve-35B-GGUF
- Modelo base: https://huggingface.co/internlm/Sage-Evolve-35B
