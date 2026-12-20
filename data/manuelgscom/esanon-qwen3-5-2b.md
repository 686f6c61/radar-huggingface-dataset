# manuelgscom/esanon-qwen3.5-2b

## Resumen

`esanon-qwen3.5-2b` es un modelo de detección de datos personales (PII) en textos en castellano, desarrollado por el usuario `manuelgscom` como parte de la familia esanon. Se trata de un afinado con LoRA sobre `Qwen/Qwen3.5-2B`, orientado a identificar 18 tipos de datos personales (nombres, DNI, NIE, CIF, IBAN, teléfonos, direcciones, etc.) y devolver sus posiciones en el texto para poder eliminarlos antes de almacenar, compartir o enviar contenido a un modelo en la nube.

El modelo resuelve un problema concreto de cumplimiento normativo (RGPD) y privacidad: la anonimización previa de textos en castellano de España y América. Su relevancia radica en que, según los datos declarados por el autor, obtiene un F1 estricto de 0,997, 0,996 y 0,928 en las tres partes del benchmark `esanon-bench`, superando a detectores dedicados como GLiNER2-PII (0,746 en la parte B) y a un Qwen3.5-9B sin afinado (0,898). Todo ello con un tamaño de 2B parámetros y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer generativo (Qwen3.5-2B) con adaptador LoRA (PEFT) |
| Parametros totales | 2B (modelo base); adaptador LoRA adicional no cuantificado en la informacion |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (compatible con llama.cpp); cuantizaciones concretas no disponibles |
| Idiomas soportados | es, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF |
| Tamano del repo | 1,4 GB |
| Modelo base | Qwen/Qwen3.5-2B |
| Libreria | peft |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer generativo de 2B parámetros, y se afina mediante LoRA (Low-Rank Adaptation) para una única tarea: la detección de datos personales en textos en castellano. A diferencia de los clasificadores token a token de la misma familia (esanon-mmbert-base, esanon-mrbert-es, esanon-mmbert-small), este modelo es generativo: produce una lista JSON de valores detectados que después un código externo localiza en el texto original para obtener las posiciones.

El autor indica que los siete modelos de la familia esanon se entrenaron con los mismos datos y se evaluaron con el mismo examen (`esanon-bench`). No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La información disponible tampoco especifica innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Detección de datos personales en textos en castellano de España y América, cubriendo 18 tipos: nombres, DNI, NIE, CIF, IBAN, teléfonos, direcciones y doce tipos más.
- Devuelve las posiciones (offsets) de cada dato detectado, lo que permite eliminar o enmascarar la información antes de almacenarla o compartirla.
- Generación de texto en castellano e inglés (idiomas declarados: es, en).
- Salida estructurada en formato JSON con la lista de valores detectados.
- Compatible con llama.cpp mediante pesos GGUF.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- Uso conversacional (tag `conversational`).
- No se declaran capacidades de visión, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Anonimización previa a almacenamiento: el modelo detecta nombres, DNI, IBAN y direcciones en un texto antes de guardarlo en una base de datos, permitiendo enmascarar o eliminar esos campos y cumplir con el RGPD.
- Envío seguro de textos a modelos en la nube: antes de pasar un documento a un LLM externo, se ejecuta `esanon-qwen3.5-2b` para localizar y eliminar los datos personales, reduciendo la exposición de información sensible.
- Procesamiento de documentación médica o administrativa: con un F1 de 0,928 en la parte C del benchmark (basada en MEDDOCAN), el modelo es adecuado para detectar datos personales en textos clínicos o expedientes antes de su tratamiento automatizado.
- Cumplimiento normativo en pipelines de datos: integrado como paso previo en un ETL, el modelo marca los registros que contienen PII para su revisión o anonimización antes de continuar el flujo.
- Atención al cliente y soporte: los textos de conversaciones con clientes pueden pasar por el modelo para eliminar nombres, teléfonos y direcciones antes de almacenarlos o analizarlos.
- Redacción y publicación de contenidos: verificación de que un texto destinado a publicación no contiene datos personales accidentales (DNI, cuentas bancarias, direcciones) antes de su difusión.
- Auditoría de privacidad: análisis por lotes de conjuntos de textos para identificar qué documentos contienen PII y cuantificar el riesgo de exposición.

## Benchmarks y rendimiento

Resultados declarados por el autor en el benchmark `esanon-bench` (F1 estricto, textos en castellano, 18 tipos):

| Parte del benchmark | F1 estricto | Descripcion |
|---|---:|---|
| Parte A (sintetica) | 0,9973 | Textos sinteticos en castellano |
| Parte B (escrita por otro LLM) | 0,9961 | 550 textos escritos por un LLM distinto al de los datos de entrenamiento |
| Parte C (MEDDOCAN) | 0,9281 | Textos de dominio medico |

El autor declara además que el modelo no produce ninguna falsa alarma en 307 textos sin datos personales, y que el tiempo por texto es de 329 ms en GPU (RTX 5070). Como referencia, en la parte B el mejor sistema dedicado medido (GLiNER2-PII) obtiene 0,746 y un Qwen3.5-9B sin afinado con prompt largo obtiene 0,898.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la información proporcionada. El modelo base es de 2B parámetros y el repo ocupa 1,4 GB, por lo que cabe en GPUs de consumo, pero no se detallan cifras de VRAM por cuantización.
- GPU recomendadas: el autor reporta tiempos sobre una RTX 5070 (329 ms por texto). No se especifican otras GPU recomendadas.
- GPU de consumo: por tamaño (2B parámetros, repo de 1,4 GB), es previsible que quepa en GPUs de consumo, aunque la información no detalla modelos concretos ni cuantizaciones.
- Despliegue: compatible con llama.cpp (pesos GGUF) y con endpoints de Hugging Face. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: 329 ms por texto en GPU (RTX 5070). Tiempo en CPU no medido para este modelo ("—" en la tabla del autor).

## Comparativa con modelos similares

Comparativa con otros modelos de la familia esanon y con una línea base, según los datos del autor (F1 estricto en las tres partes del benchmark y tiempo por texto en GPU):

| Modelo | Tipo | F1 parte A | F1 parte B | F1 parte C | Tiempo/texto (GPU) |
|---|---|---:|---:|---:|---:|
| esanon-qwen3.5-4b | generativo | 0,999 | 0,998 | 0,940 | 656 ms |
| **esanon-qwen3.5-2b** | **generativo** | **0,997** | **0,996** | **0,928** | **329 ms** |
| esanon-gemma-4-e2b | generativo | 0,998 | 0,995 | 0,930 | 458 ms |
| esanon-mrbert-es | clasificador | 0,991 | 0,981 | 0,925 | 25 ms |
| esanon-mmbert-base | clasificador | 0,986 | 0,984 | 0,914 | 26 ms |
| esanon-mmbert-small | clasificador | 0,985 | 0,974 | 0,899 | 28 ms |
| esanon-qwen3.5-0.8b | generativo | 0,965 | 0,954 | 0,898 | 239 ms |
| Qwen3.5-9B sin afinado (mejor linea base) | generativo | 0,876 | 0,898 | 0,888 | 939 ms |

Todos los modelos esanon comparten licencia Apache 2.0. El autor describe a `esanon-qwen3.5-2b` como el mejor compromiso entre los cuatro modelos generativos: precisión cercana al 4B con la mitad de latencia.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false` en el model-index).
- La detección se centra en textos en castellano de España y América; el rendimiento en otros idiomas o variantes no está documentado.
- El modelo es generativo y produce una lista JSON de valores que un código externo debe localizar en el texto; errores de localización o de formato en la salida pueden afectar al pipeline.
- No se dispone de información sobre sesgos, tasa de alucinación en la salida JSON ni comportamiento con textos muy largos.
- La longitud de contexto no está documentada.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el autor no detalla restricciones adicionales ni condiciones de uso en producción.
- El modelo está afinado para una única tarea (detección de PII); no debe esperarse de él un rendimiento generalista como LLM conversacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manuelgscom/esanon-qwen3.5-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluación: https://huggingface.co/datasets/manuelgscom/esanon-bench
- Colección esanon: https://huggingface.co/collections/manuelgscom/esanon-6b23fa3f267da2721b362cda
- Demo (vídeo): https://huggingface.co/manuelgscom/esanon-qwen3.5-2b/resolve/main/assets/demo.mp4
- llama.cpp: https://github.com/ggml-org/llama.cpp
