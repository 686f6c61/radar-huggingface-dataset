# mradermacher/Gemma-4-E4B-PrismSQL-GGUF

## Resumen

Gemma-4-E4B-PrismSQL-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Gemma-4-E4B-PrismSQL, publicado por el usuario mradermacher. El modelo base, alojado por flintglass, parte de la familia Gemma 4 de Google en su variante E4B y ha sido ajustado especificamente para tareas de generacion de SQL (PrismSQL), lo que lo orienta a la traduccion de lenguaje natural a consultas de bases de datos y a tareas relacionadas con esquemas relacionales.

El repositorio contiene unicamente pesos cuantizados de forma estatica (sin mmproj, segun los metadatos de la model card), lo que lo hace util para despliegue en entornos con recursos limitados mediante llama.cpp u otras herramientas compatibles con GGUF. El dato de parametros reportado en safetensors asciende a 7.463.013.674, aunque conviene tratar esta cifra con cautela dado que el nombre del modelo sugiere una variante "E4B" de la familia Gemma 4.

La relevancia de esta ficha es limitada por la escasez de informacion publicada: no se detallan licencia, idiomas, pipeline ni resultados de evaluacion, y el repositorio registra cero descargas en el momento de la consulta. Se trata, por tanto, de una publicacion reciente y de nicho orientada a quien necesite ejecutar un modelo especializado en SQL en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Gemma 4, variante E4B, segun el nombre) |
| Parametros totales | 7.463.013.674 (dato de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base. Por el nombre se infiere que pertenece a la familia Gemma 4 en su variante E4B, pero no se confirma si emplea un transformer denso, una arquitectura Mixture of Experts ni cuales son sus dimensiones de capas, cabezas de atencion o contexto maximo. El modelo base Gemma-4-E4B-PrismSQL fue ajustado por flintglass para tareas de SQL, aunque no se documentan en la informacion disponible los datos de entrenamiento, el numero de tokens utilizados, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El repositorio de mradermacher es un artefacto de cuantizacion: los metadatos de la model card indican `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que sugiere una conversion desde pesos Hugging Face a GGUF con cuantizacion estatica de tensores de salida. No se incluye el proyector multimodal (`skip_mmproj: 1`), por lo que las cuantizaciones no soportan entrada de imagen aunque el modelo base la tuviera.

## Capacidades

- Generacion de texto y, presumiblemente, generacion de consultas SQL a partir de descripciones en lenguaje natural, dado el ajuste PrismSQL.
- Conversacion multi-turno (la etiqueta `conversational` aparece en los metadatos del repositorio).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que facilita su despliegue mediante APIs.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible; el proyector multimodal fue omitido en la cuantizacion.

## Casos de uso

- Generacion de consultas SQL en local: el ajuste PrismSQL sugiere que el modelo puede traducir preguntas en lenguaje natural a sentencias SQL, lo que permite integrarlo en herramientas de analitica sin enviar datos a servicios externos.
- Asistencia en entornos con recursos limitados: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar un modelo de aproximadamente 7.400 millones de parametros en GPU de consumo, adecuado para prototipado y pruebas.
- Automatizacion de tareas de bases de datos en pipelines internos: al ser un GGUF compatible con llama.cpp, puede integrarse en scripts de CI/CD para validar o generar migraciones SQL.
- Chat conversacional especializado en datos: la etiqueta `conversational` indica que puede mantener dialogos multi-turno, util para asistentes de exploracion de esquemas.
- Despliegue en servidores sin GPU dedicada: las variantes Q2_K y Q3_K_S reducen el peso lo suficiente para CPU, aunque con perdida de calidad.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece doce variantes, lo que permite medir el impacto de la cuantizacion en tareas SQL concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia orientativa para un modelo de ~7.400 millones de parametros, las cuantizaciones Q4_K_M rondarian los 4-5 GB y las Q8_0 los 8 GB, aunque estas cifras no estan confirmadas por el autor.
- GPU recomendadas: no disponible.
- GPU de consumo: probablemente viable en RTX 3060, RTX 4060 Ti, RTX 4070 y superiores con cuantizaciones Q4/Q5, aunque no hay confirmacion.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes compatibles con GGUF; la etiqueta `endpoints_compatible` sugiere soporte para endpoints tipo OpenAI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (especializados en SQL y en formato GGUF) con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Ausencia total de informacion sobre licencia: no puede confirmarse si el uso comercial esta permitido; debe consultarse el repositorio del modelo base (flintglass/Gemma-4-E4B-PrismSQL) antes de cualquier despliegue en produccion.
- Sin datos de benchmarks: no hay evidencia publicada de calidad en tareas SQL ni en generacion general.
- Sin informacion sobre sesgos ni alucinacion: al no documentarse el dataset de entrenamiento, no puede evaluarse el riesgo de sesgo.
- Contexto e idiomas desconocidos: no se confirma la ventana de contexto ni el soporte multilingue.
- Repositorio con cero descargas y un solo like: senal de escasa validacion por parte de la comunidad.
- Cuantizaciones sin proyector multimodal: si el modelo base soportaba vision, esta se pierde en el GGUF.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad en tareas SQL, donde la precision sintactica es critica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Gemma-4-E4B-PrismSQL-GGUF
- Modelo base: https://huggingface.co/flintglass/Gemma-4-E4B-PrismSQL
