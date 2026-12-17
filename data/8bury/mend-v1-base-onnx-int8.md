# 8bury/mend-v1-base-onnx-int8

## Resumen

Mend v1 Base es un modelo de corrección gramatical (GEC, *grammatical error correction*) en inglés, especializado en detectar y corregir errores en escritura informal, de estudiantes de inglés como segunda lengua (ESL), homófonos y erratas tipográficas. Lo desarrolla el autor 8bury como parte del proyecto Mend, una herramienta de corrección local que funciona sin llamadas a la nube. El modelo se distribuye en formato ONNX con cuantización dinámica a INT8, lo que reduce el peso total a unos 409 MB y permite inferencia en CPU.

Técnicamente es un ajuste fino (fine-tune) de `jbochi/coedit-base`, un modelo de la familia T5 de unos 250 millones de parámetros, sobre el que se ha aplicado un entrenamiento supervisado (SFT) con aproximadamente 110 000 pares curados, seguido de *hard-negative mining* y DPO para reducir falsos positivos en texto coloquial. La innovación principal es una compuerta de salida temprana en el codificador (`needs_edit_logit`) que permite saltar la decodificación cuando la frase ya es correcta, con latencias de unos 40 ms en esos casos.

Su relevancia radica en que ofrece corrección gramatical de calidad en local, con licencia Apache-2.0, sin dependencia de APIs externas y con un consumo de recursos compatible con portátiles convencionales, lo que lo hace adecuado para extensiones de navegador, editores y herramientas de escritura offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (encoder-decoder transformer), exportado a ONNX |
| Parametros totales | ~250 M (heredados de `jbochi/coedit-base`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinámico (ONNX) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder_model.onnx`, `decoder_model.onnx`, `decoder_with_past_model.onnx`) + `tokenizer.json` + `mend_config.json` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura T5 estándar de tipo encoder-decoder, con un prefijo de tarea fijo (`Fix grammatical errors in this sentence: `) que condiciona la generación. La exportación a ONNX se divide en tres grafos: el codificador, que además de `last_hidden_state` emite un logit `needs_edit_logit`; el decodificador de primer paso, que devuelve los logits y la caché KV inicial (`present.*`); y el decodificador con caché (`decoder_with_past_model.onnx`), que reutiliza `past_key_values.*` para acelerar la generación token a token.

El entrenamiento parte de `jbochi/coedit-base` y aplica SFT sobre aproximadamente 110 000 pares curados de texto informal, ESL, homófonos, erratas y frases ya correctas. Un 46,2 % de los ejemplos son identidades (frases limpias que deben devolverse sin cambios), incluyendo *hard negatives*, lo que enseña al modelo a no corregir texto coloquial válido. Posteriormente se realiza *hard-negative mining* y optimización con DPO para minimizar falsos positivos. La compuerta de salida temprana permite clasificar frases limpias con un umbral configurable (`gate_threshold`: 0,55 por defecto) y evitar la decodificación completa.

## Capacidades

- Corrección gramatical en inglés sobre texto informal, ESL, homófonos y erratas.
- Detección de frases ya correctas mediante la compuerta `needs_edit_logit`, con modos de sensibilidad Relaxed, Balanced y Careful.
- Decodificación con caché KV para generación rápida en CPU.
- Ejecución local mediante ONNX Runtime (`ort`), sin llamadas a la nube.
- Integración con la pipeline Mend (Mend v1 Base + Harper + reglas brasileñas + DistilBERT para homófonos).
- No dispone de soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Extensión de navegador para corrección en línea: el modelo procesa cada frase del campo de texto y, gracias a la compuerta de salida temprana, descarta las frases correctas en unos 40 ms, manteniendo la interfaz fluida.
- Revisión de textos de estudiantes de inglés: entrenado específicamente con pares ESL, corrige errores típicos de aprendices (artículos, preposiciones, concordancia) sin reescribir en exceso el registro coloquial.
- Corrección de correos y mensajes informales: el entrenamiento con *hard negatives* y DPO reduce la tasa de falsos positivos en escritura casual, evitando que el modelo "corrija" expresiones válidas.
- Herramienta de escritura offline para portátiles: con 409 MB de descarga y latencias de 155-245 ms en CPU (ThinkPad T480), es viable en equipos sin GPU.
- Preprocesado en pipelines de datos: puede normalizar y corregir grandes volúmenes de texto en inglés antes de indexarlos o entrenar otros modelos, ejecutándose en CPU con ONNX Runtime.
- Integración en editores de código o documentación: corrige comentarios y documentación en inglés de forma local, sin enviar contenido a servicios externos, lo que resulta útil en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

| Evaluación | Resultado |
|---|---|
| Modelo aislado (165 casos de test Mend) | 80,2 % de errores detectados; 64,8 % de correcciones exactas; 9,5 % de falsos positivos en texto limpio (4,1 % en modo Relaxed) |
| Pipeline completo Mend (Mend v1 Base + Harper + reglas brasileñas + DistilBERT homófonos) | 95,6 % de errores detectados; 85,7 % de correcciones exactas; 4,1 % de falsos positivos en texto limpio |
| Latencia en CPU (ThinkPad T480) | ~155-245 ms de media; ~40 ms en frases limpias saltadas; ~60-100 ms en Apple Silicon |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo está cuantizado a INT8 y pensado para CPU.
- GPU recomendadas: no aplica; puede ejecutarse en CPU. En Apple Silicon se reportan latencias de 60-100 ms.
- Cabe en cualquier equipo consumer: 409 MB de descarga y ~250 M de parámetros en INT8.
- Opciones de despliegue: ONNX Runtime (`ort`), integrado en la pipeline Mend. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~155-245 ms por frase en CPU de portátil (ThinkPad T480), ~40 ms en frases limpias saltadas por la compuerta, ~60-100 ms en Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GEC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mend v1 Base (este modelo) | ~250 M | no disponible | 80,2 % detectado / 64,8 % exacto (test interno Mend) | Apache-2.0 | ONNX INT8 en HF |
| `jbochi/coedit-base` (modelo base) | ~250 M | no disponible | no disponible en la información proporcionada | Apache-2.0 | HF |
| Pipeline Mend completo (con Harper + DistilBERT) | no disponible | no disponible | 95,6 % detectado / 85,7 % exacto | Apache-2.0 (componentes variables) | Local |

No se dispone de datos comparativos con otros modelos GEC (p. ej. GECToR, T5-base GEC) en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no corrige otros idiomas.
- La longitud de contexto no está documentada, por lo que frases muy largas podrían truncarse.
- Tasa de falsos positivos del 9,5 % en texto limpio en modo Balanced (4,1 % en Relaxed), lo que puede resultar molesto en escritura muy informal.
- El rendimiento reportado (80,2 % / 64,8 %) proviene de un conjunto de test interno de 165 casos, no de benchmarks públicos estándar como CoNLL-2014 o BEA-2019, por lo que la comparabilidad externa es limitada.
- El modelo está pensado para integrarse en la pipeline Mend; su uso aislado ofrece resultados inferiores al pipeline completo.
- Riesgo de alucinación en reescrituras: al ser un modelo generativo T5, puede introducir cambios no solicitados en frases ambiguas.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las licencias de los componentes adicionales de la pipeline Mend (Harper, DistilBERT, reglas) si se redistribuye el conjunto.

## Enlaces

- Hugging Face: https://huggingface.co/8bury/mend-v1-base-onnx-int8
- Modelo base: https://huggingface.co/jbochi/coedit-base
- Repositorio Mend: https://github.com/8bury/mend
