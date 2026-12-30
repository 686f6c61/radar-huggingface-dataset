# mradermacher/Smaug-gemma-4-12B-it-faithful-GGUF

## Resumen

Smaug-gemma-4-12B-it-faithful-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Smaug-gemma-4-12B-it-faithful, publicado por el usuario mradermacher en Hugging Face. El modelo original, alojado en el repositorio abacusai/Smaug-gemma-4-12B-it-faithful, es un modelo conversacional de aproximadamente 11.900 millones de parametros, lo que lo situa en la categoria de modelos de ~12B orientados a instrucciones.

El repositorio GGUF esta pensado para facilitar la ejecucion local del modelo en hardware de consumo mediante herramientas compatibles con GGUF, como llama.cpp u Ollama. El autor ha generado multiples niveles de cuantizacion (desde Q2_K hasta F16, pasando por Q3, Q4, Q5, Q6, Q8 e IQ4_XS), lo que permite ajustar el equilibrio entre calidad y requisitos de memoria.

La relevancia de esta ficha radica en que agrupa en un unico lugar las variantes cuantizadas de un modelo de 12B con etiqueta "faithful", aunque la informacion publica disponible sobre el modelo original es muy limitada: no se detallan arquitectura, datos de entrenamiento, benchmarks ni licencia en los metadatos consultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 11.907.350.576 (~11,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo original en abacusai/Smaug-gemma-4-12B-it-faithful se convirtio desde formato HF (convert_type: hf) |

Datos adicionales del repositorio: tamano aproximado de 7,3 GB, etiquetas gguf, endpoints_compatible, conversational y region:us. Creado el 2026-12-30 y actualizado el mismo dia. Descargas y likes: 0 en el momento de la consulta.

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo original en los metadatos disponibles. El nombre sugiere que deriva de un modelo de la familia Gemma (posiblemente Gemma 3 o una variante de 12B), pero no se confirma en la informacion proporcionada. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o similares.

En cuanto al proceso de cuantizacion, la model card indica que se trata de cuantizaciones estaticas generadas con quantize_version 2 y output_tensor_quantised 1, convertidas desde el formato Hugging Face del modelo original. No se especifica si se omitio el proyector multimodal (skip_mmproj no aparece marcado), aunque el tag "conversational" sugiere un uso centrado en texto.

## Capacidades

- Generacion de texto conversacional en formato instruccional, segun el tag "conversational" y el sufijo "-it" del nombre.
- Compatible con endpoints de inferencia (tag endpoints_compatible), lo que facilita su despliegue en plataformas que exponen una API compatible con OpenAI.
- Multiples niveles de cuantizacion para adaptarse a distintos presupuestos de memoria.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No se confirma el soporte multilingue ni que idiomas cubre.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse en un equipo con GPU de consumo usando una cuantizacion Q4_K_M o Q5_K_M, y atender conversaciones multi-turno mediante llama.cpp u Ollama sin depender de la nube.
- Prototipado rapido de aplicaciones de chat: gracias al tag endpoints_compatible, se puede integrar en frameworks que consumen APIs estilo OpenAI para pruebas de concepto de chatbots.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes (de Q2_K a F16), lo que permite medir el impacto de la cuantizacion en calidad y velocidad sobre una misma tarea.
- Generacion de texto en entornos con memoria limitada: las variantes Q2_K y Q3_K_S permiten ejecutar el modelo en GPUs de 8 GB o incluso en CPU con suficiente RAM, a costa de perdida de calidad.
- Investigacion sobre tecnicas de cuantizacion: util como caso de estudio para analizar el comportamiento de IQ4_XS frente a Q4_K_M en un modelo de ~12B.
- Despliegue en servidores sin GPU: las cuantizaciones Q4 y Q5 son adecuadas para inferencia en CPU con llama.cpp en escenarios de baja concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun el tamano del repo de 7,3 GB y los niveles de cuantizacion):
  - F16: ~24 GB
  - Q8_0: ~12-13 GB
  - Q6_K: ~10 GB
  - Q5_K_M: ~8-9 GB
  - Q4_K_M: ~7 GB
  - Q3_K_M: ~5-6 GB
  - Q2_K: ~4-5 GB
- GPU recomendadas: A100 40GB, H100 o RTX 4090 (24 GB) para F16; RTX 4080/4070 Ti (16 GB) para Q8_0; RTX 4060 Ti 16GB o RTX 3060 12GB para Q5/Q4; GPUs de 8 GB para Q3/Q2.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores con cuantizaciones Q2 a Q5; en 12 GB o mas con Q5/Q6; en 24 GB con F16.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; tambien vLLM si soporta el formato (no confirmado para esta variante).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar este modelo con alternativas concretas (parametros activos, contexto, benchmarks y licencia del modelo original no estan publicados en la informacion disponible). Como referencia generica de categoria, los modelos de ~12B cuantizados en GGUF suelen compararse con variantes de Mistral 7B/12B, Gemma 2 9B o Qwen 2.5 14B, pero no se aportan numeros verificables en esta ficha.

## Limitaciones y advertencias

- La licencia del modelo no esta disponible en los metadatos; antes de un uso comercial es imprescindible consultar la licencia del modelo original en abacusai/Smaug-gemma-4-12B-it-faithful.
- No se conocen sesgos especificos del modelo por falta de documentacion.
- Riesgo de alucinacion: no evaluado; al ser un modelo conversacional de ~12B, es esperable un riesgo moderado en tareas factuales sin verificacion.
- Limitaciones de contexto e idioma: no disponibles; no se confirma el soporte de castellano ni de otros idiomas.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan notablemente la calidad; para produccion se recomienda Q4_K_M o superior.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de su calidad o estabilidad.
- No se confirma si el proyector multimodal del modelo original se conserva en estas cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Smaug-gemma-4-12B-it-faithful-GGUF
- Modelo original: https://huggingface.co/abacusai/Smaug-gemma-4-12B-it-faithful
