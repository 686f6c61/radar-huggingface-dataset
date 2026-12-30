# mradermacher/Kotoba-1.1-Quark-GGUF

## Resumen

Kotoba-1.1-Quark-GGUF es la version cuantizada en formato GGUF del modelo Spasy7h/Kotoba-1.1-Quark, publicada por mradermacher. Se trata de un modelo de lenguaje de muy pequeno tamano (31.608.960 parametros) entrenado desde cero sobre la arquitectura Qwen3, orientado a la generacion de cuentos infantiles y conversacion en ruso. Su relevancia radica en que demuestra que es posible entrenar modelos conversacionales funcionales desde cero con muy pocos parametros, lo que permite ejecutarlos en practicamente cualquier dispositivo, incluidos moviles y microcontroladores con suficiente RAM.

El modelo base fue entrenado sobre el dataset cointegrated/taiga_stripped_proza, un corpus de prosa en ruso, y la version GGUF facilita su despliegue en entornos de inferencia local mediante llama.cpp y herramientas compatibles. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

Esta ficha se centra en la version cuantizada publicada por mradermacher, que ofrece 12 variantes de cuantizacion (desde Q2_K hasta f16) con tamanos que van de 0,1 GB a 0,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3, entrenado desde cero |
| Parametros totales | 31.608.960 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only con mecanismos de atencion estandar. Con 31,6 millones de parametros, se trata de un modelo extremadamente pequeno, disenado para tareas acotadas de generacion de texto en ruso, especificamente cuentos infantiles y conversacion. El entrenamiento se realizo desde cero (from-scratch) sobre el dataset cointegrated/taiga_stripped_proza, que contiene prosa rusa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La version GGUF ha sido generada por mradermacher mediante cuantizacion estatica (quantize_version 2, output_tensor_quantised 1), con conversion desde el formato Hugging Face (convert_type: hf). No se han generado cuantizaciones ponderadas o basadas en imatrix por el momento. El modelo base esta etiquetado como "tiny", "from-scratch", "children-stories" y "russian", lo que indica su especializacion en narrativa infantil en ruso.

## Capacidades

- Generacion de texto en ruso, orientada a cuentos infantiles y conversacion.
- Capacidad conversacional multi-turno (etiqueta "conversational").
- Generacion de narrativa creativa en ruso.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes o razonamiento multi-paso.
- No se dispone de informacion sobre capacidades multilingues mas alla del ruso.
- No se dispone de informacion sobre modos especiales como thinking mode, vision o audio.

## Casos de uso

- Generacion de cuentos infantiles en ruso: el modelo esta entrenado especificamente sobre prosa rusa y etiquetado como "children-stories", por lo que puede generar narrativas infantiles coherentes en ruso para aplicaciones educativas o de entretenimiento.
- Chatbot conversacional en ruso para entornos con recursos limitados: con solo 31,6 millones de parametros y cuantizaciones de 0,1 GB, el modelo puede ejecutarse en dispositivos moviles o Raspberry Pi para mantener conversaciones basicas en ruso.
- Prototipado rapido de aplicaciones NLP en ruso: al ser un modelo tan ligero y con licencia Apache 2.0, es adecuado para experimentar con fine-tuning o para pruebas de concepto en entornos de desarrollo sin GPU.
- Educacion y aprendizaje de ruso: el modelo puede generar texto simple en ruso para practicas de lectura o ejercicios de escritura en aplicaciones didacticas.
- Generacion de texto en entornos embebidos: su reducido tamano permite integrarlo en aplicaciones de IoT o dispositivos con memoria RAM muy limitada que necesiten generar texto en ruso.
- Investigacion sobre modelos desde cero: sirve como caso de estudio para investigar el entrenamiento de modelos conversacionales de muy bajo parametraje y su comportamiento con cuantizaciones agresivas (Q2_K, Q3_K).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 0,5 GB en todas las cuantizaciones (Q2_K a f16 ocupan entre 0,1 y 0,2 GB en disco).
- GPU recomendadas: cualquier GPU, incluidas integradas; no requiere GPU dedicada.
- Cabe en cualquier GPU consumer, incluso en GPUs integradas y dispositivos moviles.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponible, pero al tratarse de un modelo de 31,6 millones de parametros, la inferencia sera extremadamente rapida en cualquier hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Kotoba-1.1-Quark-GGUF | 31,6 M | no disponible | Ruso | Apache 2.0 | GGUF |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria (modelos conversacionales de ~30 M de parametros especializados en ruso o cuentos infantiles) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ruso; no se ha verificado su comportamiento en otros idiomas.
- Con 31,6 millones de parametros, la capacidad de razonamiento, conocimiento factual y coherencia en contextos largos es muy limitada.
- Riesgo elevado de alucinacion y de generacion de texto incoherente o repetitivo, especialmente en cuantizaciones agresivas como Q2_K.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que limita su uso en conversaciones largas.
- La cuantizacion Q3_K_M esta marcada como "lower quality" por el autor de la cuantizacion.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de rendimiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener restricciones adicionales no reflejadas en la informacion disponible.
- Los datos de descargas y likes son cero en el momento de la consulta, lo que sugiere que el modelo es muy reciente y no ha sido ampliamente validado por la comunidad.

## Enlaces

- Hugging Face (version GGUF): https://huggingface.co/mradermacher/Kotoba-1.1-Quark-GGUF
- Modelo base: https://huggingface.co/Spasy7h/Kotoba-1.1-Quark
- Dataset de entrenamiento: https://huggingface.co/datasets/cointegrated/taiga_stripped_proza
- Pagina de resumen del modelo: https://hf.tst.eu/model#Kotoba-1.1-Quark-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
