# 8bury/mend-v1-small

## Resumen

Mend v1 Small es un modelo especializado en corrección gramatical (grammar error correction, GEC) en inglés, publicado por el desarrollador 8bury como componente local del proyecto Mend. Se trata de un fine-tuning del modelo `Unbabel/gec-t5_small` (una variante T5 de aproximadamente 60 millones de parámetros, licencia Apache-2.0), exportado a ONNX con cuantización dinámica INT8 para ejecución en CPU sin dependencia de la nube.

El modelo resuelve un problema concreto: detectar y corregir errores gramaticales, tipográficos y de homófonos en texto casual o escrito por hablantes no nativos (ESL), minimizando al mismo tiempo las falsas alarmas sobre texto correcto. Para ello incorpora una innovación de eficiencia: una compuerta de salida temprana en el encoder (`needs_edit_logit`) que permite saltarse por completo la decodificación cuando la frase no requiere corrección.

Su relevancia radica en el despliegue: con un tamaño de descarga de 145 MB y una latencia media de unos 112 ms en CPU (63 ms en frases limpias que se saltan), es adecuado para integrarse en editores de texto, correctores locales o herramientas de escritura que requieren privacidad y funcionamiento offline. La ficha se basa únicamente en la información publicada en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder T5 (base: Unbabel/gec-t5_small) |
| Parámetros totales | ~60 M (según model card del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 dinámica (ONNX) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder_model.onnx`, `decoder_model.onnx`, `decoder_with_past_model.onnx`), tokenizer.json |

## Arquitectura y entrenamiento

El modelo es un T5 pequeño (encoder-decoder) adaptado a corrección gramatical mediante fine-tuning supervisado (SFT) sobre aproximadamente 110 000 pares curados de texto casual, ESL, homófonos, erratas y ejemplos limpios. El 46,2 % del conjunto son ejemplos de identidad (texto limpio que debe devolverse sin cambios), incluyendo negativos difíciles, lo que busca enseñar al modelo a no corregir cuando no es necesario. Tras el SFT se aplicó minería de negativos difíciles y un ajuste con DPO orientado a reducir falsas alarmas en escritura casual.

La exportación a ONNX separa encoder, primer paso del decoder y decoder con caché KV (`decoder_with_past_model.onnx`), habilitando decodificación con caché. La innovación principal es la compuerta de salida temprana: el encoder emite un logit `needs_edit_logit`; si `sigmoid(logit) < gate_threshold` (0,46 por defecto en `mend_config.json`), se omite la decodificación. El modelo admite modos de sensibilidad Relaxed, Balanced y Careful. El prefijo de tarea configurado es `gec: `.

## Capacidades

- Corrección gramatical en inglés sobre texto casual, ESL, homófonos y erratas.
- Detección de frases que no requieren edición mediante la compuerta `needs_edit_logit`.
- Decodificación con caché KV para generación rápida en CPU.
- Tres niveles de sensibilidad configurables (Relaxed, Balanced, Careful) que ajustan el umbral de la compuerta.
- Ejecución local mediante ONNX Runtime (`ort`) sin llamadas a la nube.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Corrección en editores de texto y correctores locales: integrado vía ONNX Runtime, corrige frases en unos 112 ms en CPU y omite las limpias en 63 ms, lo que permite corrección en tiempo real sin enviar texto a servidores externos.
- Herramientas de escritura para hablantes no nativos: el entrenamiento sobre pares ESL está orientado a errores típicos de aprendices de inglés, útil en plataformas de aprendizaje de idiomas.
- Preprocesado de texto en pipelines de NLP: normalizar entradas con erratas u homófonos antes de tareas posteriores (búsqueda, clasificación, extracción).
- Aplicaciones con requisitos de privacidad: al ejecutarse 100 % en local con un modelo de 145 MB, encaja en entornos donde el texto no puede salir del dispositivo.
- Autocorrección en clientes de correo o mensajería: la compuerta de salida temprana evita latencia y cambios innecesarios en mensajes ya correctos, reduciendo falsas alarmas.
- Despliegue en hardware modesto: funciona en CPU de portátiles (medido en un ThinkPad T480), adecuado para aplicaciones de escritorio sin GPU.

## Benchmarks y rendimiento

| Métrica (modelo standalone, 165 casos de test de Mend) | Valor |
|---|---|
| Errores detectados (caught) | 71,4 % |
| Corrección exacta (exact fix) | 58,2 % |
| Falsas alarmas en texto limpio | 5,4 % |
| Latencia media en CPU (ThinkPad T480) | ~112 ms |
| Latencia en frases limpias omitidas | ~63 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo está cuantizado a INT8 ONNX para CPU (descarga total de 145 MB).
- GPU recomendadas: no aplica; el despliegue objetivo es CPU.
- Cabe en cualquier equipo de consumo: medido en un ThinkPad T480 (CPU de portátil).
- Opciones de despliegue: ONNX Runtime (`ort`), tal como lo usa el proyecto Mend; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: ~112 ms media y ~63 ms en frases limpias (saltadas por la compuerta); el throughput no está documentado.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Licencia | Enfoque |
|---|---|---|---|---|
| Mend v1 Small (8bury) | ~60 M | ONNX INT8 | Apache-2.0 | GEC inglés con compuerta de salida temprana, CPU |
| Unbabel/gec-t5_small | ~60 M | safetensors (PyTorch) | Apache-2.0 | GEC inglés, modelo base sin cuantizar |
| Modelos GEC basados en T5 grandes (p. ej. variantes de T5-base/large) | 220 M+ | PyTorch/ONNX | variable | Mayor capacidad a costa de más cómputo |

No se dispone de datos de benchmarks comparativos entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- La corrección exacta es del 58,2 % en el conjunto de test de Mend, por lo que una parte relevante de errores no se corrige correctamente.
- Un 5,4 % de falsas alarmas en texto limpio implica que puede introducir cambios no deseados en escritura casual; el modo Careful y el ajuste del umbral buscan mitigarlo.
- Entrenado con datos curados de estilo casual/ESL; su comportamiento en dominios formales o técnicos no está documentado.
- La longitud de contexto no está especificada; frases muy largas pueden exceder la ventana del T5 base.
- Riesgo de sesgo y alucinación no evaluado en la información disponible; al ser un modelo generativo, podría reescribir más de lo necesario.
- Licencia Apache-2.0: permite uso comercial, pero conviene conservar los avisos de licencia y verificar las condiciones del modelo base.
- Proyecto con 0 descargas y 0 likes en el momento de la consulta; madurez y mantenimiento no verificables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/8bury/mend-v1-small
- Modelo base: https://huggingface.co/Unbabel/gec-t5_small
- Repositorio del proyecto Mend: https://github.com/8bury/mend
