# mradermacher/Zero-Cool-Mini-i1-GGUF

## Resumen

Zero-Cool-Mini-i1-GGUF es una recopilación de cuantizaciones en formato GGUF del modelo base Zero-Cool-Mini, publicada por el usuario mradermacher, conocido en Hugging Face por generar versiones cuantizadas de modelos de terceros. El repositorio no contiene un modelo original, sino conversiones del checkpoint de kshitijthakkar/Zero-Cool-Mini a múltiples niveles de precisión (desde IQ1_S hasta Q6_K), pensadas para su uso con llama.cpp y herramientas compatibles.

El dato más relevante es el tamaño real del modelo: 22.657.976 parámetros, es decir, aproximadamente 22,7 millones de parámetros. Se trata, por tanto, de un modelo extremadamente pequeño, muy por debajo de los modelos habituales de 7B o incluso de los modelos tiny de menos de 1B. El tamaño del repositorio (0,1 GB) es coherente con esa escala. No hay información pública sobre la arquitectura interna, el contexto, los idiomas ni la licencia en la información proporcionada.

La ficha se completa con los datos disponibles y se marca explícitamente como "no disponible" todo aquello que la model card no documenta. Dado el escaso detalle publicado, la evaluación rigurosa del modelo requerirá consultar el repositorio original de kshitijthakkar/Zero-Cool-Mini.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 22.657.976 (aprox. 22,7 M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ3_M, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, small-IQ4_NL, IQ4_XS, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); el modelo original se distribuye presumiblemente en safetensors, aunque no se confirma |
| Metodo de cuantizacion | weighted/imatrix (segun la model card) |
| Version de cuantizacion | quantize_version 2, output_tensor_quantised 1, convert_type hf |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base Zero-Cool-Mini: la model card del repositorio GGUF no describe si se trata de un transformer, un modelo híbrido o cualquier otra variante, ni detalla la composición del dataset de entrenamiento, el número de tokens, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

Lo único verificable es el proceso de conversión: el autor aplicó cuantización con matrices de importancia ponderadas (weighted/imatrix), una técnica que asigna precisión de forma no uniforme según la relevancia de cada tensor, lo que permite conservar mejor la calidad en niveles bajos de bits. La lista de cuantizaciones incluye desde IQ1_S (1 bit por peso) hasta Q6_K (6 bits), pasando por las familias K-quant e I-quant de llama.cpp. El modelo original fue convertido desde formato Hugging Face (convert_type hf) con la versión 2 del script de cuantización.

## Capacidades

- Generación de texto: capacidad esperable en un modelo de 22,7 M de parámetros, pero sin documentación que la confirme.
- Razonamiento, código y matemáticas: no disponible; no hay evidencia publicada de estas capacidades.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Ejecución en CPU y entornos de bajos recursos: es la única capacidad claramente inferible del formato GGUF y del tamaño del modelo.

## Casos de uso

- Pruebas de pipeline de cuantización: sirve para validar flujos de conversión a GGUF con llama.cpp y verificar que las distintas variantes (IQ1_S a Q6_K) cargan correctamente en herramientas como llama.cpp u Ollama.
- Experimentos educativos sobre modelos de juguete: con 22,7 M de parámetros, es adecuado para demostrar el ciclo completo de entrenamiento, conversión y despliegue en un curso o taller sin necesidad de GPU.
- Inferencia en dispositivos embebidos y CPU: el tamaño reducido permite ejecutarlo en Raspberry Pi o portátiles sin GPU, útil para prototipos de bajo consumo.
- Benchmarking de quantizaciones: comparar la perplejidad o la coherencia entre Q2_K, Q4_K_M y Q6_K para estudiar el impacto de la cuantización en modelos muy pequeños.
- Generación de texto experimental con fines de investigación: como base para estudiar el comportamiento de modelos minúsculos y sus límites de coherencia.
- Integración en tests de regresión de infraestructura: usar el modelo como carga de trabajo ligera para probar servidores de inferencia (llama.cpp server, TGI con GGUF) sin consumir recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en todas las cuantizaciones; las variantes de 1-2 bits ocupan del orden de decenas de MB y la Q6_K probablemente menos de 200 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; también funciona en CPU sin GPU dedicada.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (RTX 3060, RTX 4090, GTX 1650, etc.) e incluso en iGPU.
- Opciones de despliegue: llama.cpp, Ollama (tras importar el GGUF), servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa, por lo que requerirían el modelo original en safetensors.
- Latencia y throughput: no disponibles; por el tamaño, se espera latencia muy baja en CPU y prácticamente inmediata en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Zero-Cool-Mini-i1-GGUF (este) | 22,7 M | no disponible | no disponible | GGUF | Hugging Face |
| kshitijthakkar/Zero-Cool-Mini (base) | 22,7 M | no disponible | no disponible | presumiblemente safetensors | Hugging Face |
| TinyLlama-1.1B | 1,1 B | 2.048 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face |
| SmolLM-135M | 135 M | 2.048 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face |

La comparación con TinyLlama y SmolLM es solo orientativa por escala: ambos son entre 6 y 50 veces mayores y cuentan con documentación y benchmarks públicos, a diferencia de Zero-Cool-Mini. No se dispone de datos de rendimiento del modelo evaluado para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Ausencia total de documentación: no se declaran licencia, idiomas, arquitectura ni contexto, lo que impide evaluar su idoneidad para producción.
- Licencia no disponible: no puede confirmarse si el uso comercial está permitido; debe consultarse el repositorio original antes de cualquier despliegue.
- Riesgo elevado de alucinación y texto incoherente: con 22,7 M de parámetros, la capacidad de generar texto fiable es muy limitada.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no es posible evaluar sesgos.
- Riesgo de cuantizaciones de muy baja precisión: las variantes IQ1_S e IQ2_XXS pueden degradar aún más la calidad en un modelo ya de por sí pequeño.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.
- El autor del GGUF es un tercero (mradermacher), no el desarrollador original; posibles errores de conversión no están cubiertos por el autor del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Zero-Cool-Mini-i1-GGUF
- Modelo base: https://huggingface.co/kshitijthakkar/Zero-Cool-Mini
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
