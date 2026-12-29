# mradermacher/Kintsugi2-35B-A3B-i1-GGUF

## Resumen

Kintsugi2-35B-A3B-i1-GGUF es una coleccion de cuantizaciones GGUF del modelo Kintsugi2-35B-A3B, publicada por el usuario mradermacher en Hugging Face. El modelo base, alojado en el repositorio schneewolflabs/Kintsugi2-35B-A3B, emplea una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun indica su nomenclatura A3B. Los archivos GGUF permiten ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

El repositorio contiene cuantizaciones generadas con pesos ponderados e imatrix (metodo i1), lo que suele mejorar la calidad de los formatos de baja precision respecto a cuantizaciones estandar. Incluye mas de 25 variantes de cuantizacion, desde IQ1_S hasta Q6_K, orientadas a distintos niveles de compromiso entre tamano y fidelidad numerica. El repositorio tiene un tamano total de 0,4 GB en el momento de la consulta.

La relevancia de esta ficha radica en que ofrece una via practica para desplegar un modelo MoE de 35B en entornos locales con memoria limitada. No obstante, la informacion publicada es muy escasa: no se detallan la licencia, los idiomas, el pipeline ni datos de entrenamiento o benchmarks del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), inferida de la nomenclatura A3B; detalles no disponibles |
| Parametros totales | 35B (segun nomenclatura); metadatos del Hub: 99.693.460 parametros de pesos completos |
| Parametros activos | ~3B (segun nomenclatura A3B); no confirmado en documentacion |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ3_L, IQ4_XS, IQ4_NL, Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix ponderada) |

## Arquitectura y entrenamiento

La informacion disponible solo permite confirmar que el modelo base es Kintsugi2-35B-A3B, alojado en schneewolflabs, y que la nomenclatura sugiere una arquitectura MoE con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos. No se especifican el tipo exacto de atencion, el numero de expertos, la dimension del estado oculto ni la longitud de contexto entrenada.

Las cuantizaciones se han generado con el metodo i1 de mradermacher, que emplea pesos ponderados e imatrix (matriz de importancia) para reducir el error en formatos de baja precision. El campo convert_type indica una conversion desde formato Hugging Face (hf), y el metadato output_tensor_quantised: 1 confirma la cuantizacion de tensores de salida. No hay datos sobre el corpus de entrenamiento, numero de tokens, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas del modelo base.

## Capacidades

- Generacion de texto autoregresiva mediante llama.cpp y runtimes compatibles con GGUF.
- Razonamiento y generacion de codigo: capacidades esperadas de un modelo MoE de 35B, aunque no documentadas oficialmente.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo think, vision, audio): no disponibles.
- Ejecucion local en CPU y GPU con memoria limitada gracias a las multiples cuantizaciones.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: las variantes Q4_K_M o Q4_K_S permiten ejecutar un modelo de 35B totales en tarjetas con 16-24 GB de VRAM gracias a los parametros activos reducidos del MoE.
- Prototipado de asistentes conversacionales en entornos sin acceso a la nube: el formato GGUF se integra en llama.cpp, Ollama y LM Studio, lo que facilita pruebas rapidas en portatiles y equipos de desarrollo.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece mas de 25 variantes que permiten medir el impacto de la reduccion de precision en tareas de generacion, codigo o razonamiento.
- Inferencia en contenedores con memoria restringida: las variantes IQ2 o IQ3 reducen el espacio en disco y en RAM, utiles para entornos con cuotas estrictas de memoria.
- Fine-tuning previo en formato GGUF: util para investigacion sobre tecnicas de cuantizacion y su efecto en modelos MoE.
- Despliegue en dispositivos con CPU: las variantes de menor precision (IQ1_S, IQ2_XXS) permiten ejecutar el modelo sin GPU, con latencias mayores pero sin dependencia de CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantizacion elegida. Para un modelo de 35B, las variantes Q4_K_M ocupan aproximadamente 20-22 GB; IQ3_M alrededor de 15-17 GB; IQ2_M en torno a 12-13 GB; IQ1_S por debajo de 10 GB. Valores aproximados basados en el tamano nominal del modelo, no confirmados en la informacion publicada.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o RTX 4090 24 GB para las variantes Q4 y superiores. Tarjetas de 16 GB (RTX 4080, RTX 4060 Ti 16GB) pueden ejecutar IQ3 o IQ2.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 4080 con cuantizaciones IQ3/IQ4; en RTX 3090 24 GB con Q4_K_M; en GPU de 16 GB con IQ3_M o IQ2_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, koboldcpp y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles. Al ser un MoE con aproximadamente 3B activos, se espera un throughput superior al de un modelo denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de informacion suficiente sobre modelos comparables con la misma arquitectura MoE de 35B y formato GGUF. No disponible.

## Limitaciones y advertencias

- Informacion muy limitada: no se han publicado licencia, idiomas, contexto, datos de entrenamiento ni benchmarks del modelo base.
- Riesgo de alucinacion: al no haber documentacion sobre alineacion ni evaluaciones, no se puede garantizar la fiabilidad en tareas factuales.
- Cuantizaciones de baja precision (IQ1, IQ2): pueden degradar notablemente la calidad y la coherencia frente a los pesos originales.
- Restricciones de licencia: al no indicarse licencia, no se puede confirmar el uso comercial; debe consultarse el repositorio del modelo base antes de usarlo en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria ni retroalimentacion sobre la calidad.
- Metadato de parametros del Hub (99.693.460) no concuerda con la nomenclatura 35B: probablemente refleja solo una parte de los pesos o un conteo parcial; debe verificarse antes de planificar hardware.
- No hay garantia de soporte de tool calling, agentes ni capacidades multilingues.

## Enlaces

- Hugging Face: https://huggingface.co/mradermacher/Kintsugi2-35B-A3B-i1-GGUF
- Modelo base: https://huggingface.co/schneewolflabs/Kintsugi2-35B-A3B
