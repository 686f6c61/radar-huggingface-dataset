# mradermacher/Liax-Kryos-1.1-35B-A3B-i1-GGUF

## Resumen

Liax-Kryos-1.1-35B-A3B-i1-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo base Liax-Kryos-1.1-35B-A3B, publicada por el usuario mradermacher. Se trata de una conversion y cuantizacion con imatrix (quants ponderados) del modelo original alojado en el repositorio ReXyleria/Liax-Kryos-1.1-35B-A3B, orientada a su despliegue en entornos con recursos limitados mediante llama.cpp y ecosistemas compatibles.

El nombre del modelo indica una arquitectura de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones de parametros activos por token. Los metadatos del Hub registran 56.376.690.560 parametros en los pesos completos, una cifra superior a la que sugiere el nombre, lo que puede deberse a los tensores de embedding y a la inclusion de componentes adicionales.

La relevancia de este repositorio radica en que ofrece mas de veinte variantes de cuantizacion (desde IQ1_S hasta Q6_K) generadas con imatrix, lo que permite ejecutar un modelo de gran tamano en GPU de consumo, CPU o servidores modestos. No obstante, la informacion disponible sobre el modelo original es muy escasa: no se publican datos de licencia, idiomas, arquitectura detallada ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), segun el nombre del modelo; detalles no disponibles |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre indica 35B |
| Parametros activos | Aproximadamente 3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones con imatrix) |
| Tamano del repositorio | 26,0 GB |
| Metodo de cuantizacion | imatrix / weighted (etiqueta nicoboss) |
| Tipo de conversion | hf (convert_type: hf) |

## Arquitectura y entrenamiento

El nombre del modelo (Liax-Kryos-1.1-35B-A3B) indica una arquitectura de mezcla de expertos con unos 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamano. Los metadatos del Hub, sin embargo, registran 56.376.690.560 parametros en los pesos, cifra que no coincide con el nombre y que probablemente incluye embeddings y otros tensores no activos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas concretas (atencion lineal, decodificacion especulativa, etc.). La model card del repositorio de cuantizacion solo documenta el proceso de conversion y cuantizacion: version 2 de cuantizacion, salida con tensor quantised, conversion desde formato Hugging Face y generacion de quants ponderados con imatrix. El repositorio base es ReXyleria/Liax-Kryos-1.1-35B-A3B.

## Capacidades

- Generacion de texto conversacional: la etiqueta "conversational" del Hub sugiere un ajuste orientado a dialogo.
- Razonamiento y generacion de codigo: no confirmado por la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se declaran idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" indica que el formato GGUF es compatible con los endpoints de inferencia del Hub.

## Casos de uso

- Ejecucion local en GPU de consumo: las variantes Q4_K_M o Q4_K_S permiten cargar el modelo en tarjetas de 16-24 GB de VRAM mediante llama.cpp u Ollama, aprovechando que solo se activan unos 3B parametros por token.
- Despliegue en CPU o servidores sin GPU: las cuantizaciones IQ2_M, Q2_K o IQ3_XXS reducen el peso a un rango manejable para equipos con RAM abundante, a costa de perdida de calidad.
- Prototipado de asistentes conversacionales: la etiqueta "conversational" y el formato GGUF facilitan probar el modelo en aplicaciones de chat locales con llama.cpp o interfaces compatibles con OpenAI.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece mas de veinte variantes del mismo modelo, lo que permite medir el impacto de cada nivel de cuantizacion en calidad y velocidad sobre una misma carga de trabajo.
- Integracion en pipelines de inferencia con vLLM o TGI: aunque el formato nativo es GGUF, las cuantizaciones pueden servir como referencia para decidir el nivel de precision antes de desplegar en produccion.
- Investigacion sobre modelos MoE de activacion dispersa: el modelo permite estudiar el comportamiento de una arquitectura MoE de ~35B totales y ~3B activos en tareas de generacion, siempre que se validen previamente sus capacidades reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion, con 35B totales y ~3B activos):
  - IQ1_S / IQ2_XXS: aproximadamente 10-14 GB.
  - Q2_K / IQ2_M: aproximadamente 14-16 GB.
  - Q3_K_M / IQ3_M: aproximadamente 16-20 GB.
  - Q4_K_M / Q4_K_S: aproximadamente 20-24 GB.
  - Q5_K_M / Q6_K: aproximadamente 26-32 GB.
  - Estas cifras son estimaciones basadas en el tamano del modelo y deben considerarse orientativas.
- GPU recomendadas: RTX 3090/4090 (24 GB) para cuantizaciones Q4; A100 40/80 GB o H100 para Q5/Q6 y contexto largo.
- GPU de consumo: cabe en RTX 4090, RTX 3090 y, con cuantizaciones bajas, en tarjetas de 12-16 GB (RTX 4070 Ti, RTX 4080).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; vLLM y TGI no consumen GGUF de forma nativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Liax-Kryos-1.1-35B-A3B (este) | ~35B totales / ~3B activos | No disponible | No disponible | GGUF en HF |
| Mixtral 8x7B | 46,7B totales / ~12,9B activos | 32K | Apache 2.0 | Pesos abiertos y GGUF |
| Qwen2.5-MoE-A2.7B | 14,3B totales / ~2,7B activos | 32K | Apache 2.0 | Pesos abiertos y GGUF |
| DeepSeek-V2-Lite | 15,7B totales / ~2,4B activos | 32K | MIT | Pesos abiertos y GGUF |

La comparativa es aproximada: no hay datos publicados de rendimiento, contexto ni licencia para Liax-Kryos-1.1, por lo que la eleccion frente a alternativas consolidadas no puede justificarse solo con la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay informacion sobre el dataset de entrenamiento.
- Riesgo de alucinacion: no evaluado; al no haber benchmarks ni model card detallada, no puede descartarse un riesgo alto.
- Limitaciones de contexto o idioma: no disponibles; no se declaran idiomas ni longitud de contexto.
- Restricciones de licencia: la licencia no esta disponible, por lo que no puede asumirse uso comercial sin verificar el repositorio base (ReXyleria/Liax-Kryos-1.1-35B-A3B).
- Las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso real.
- La discrepancia entre el nombre (35B) y los parametros registrados (56,4B) sugiere revisar la configuracion del modelo antes de planificar recursos.
- El repositorio de cuantizacion tiene 0 descargas y 0 likes, sin senales de validacion por la comunidad.
- Al ser una cuantizacion de terceros, los errores de conversion no son responsabilidad del autor original del modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Liax-Kryos-1.1-35B-A3B-i1-GGUF
- Modelo base: https://huggingface.co/ReXyleria/Liax-Kryos-1.1-35B-A3B
