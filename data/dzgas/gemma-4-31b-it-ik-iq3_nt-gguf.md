# DZgas/gemma-4-31B-it-ik-IQ3_NT.gguf

## Resumen
`gemma-4-31B-it-ik-IQ3_NT.gguf` es una cuantizacion GGUF de baja precision del modelo instructivo `google/gemma-4-31B-it`, publicada por el usuario DZgas en Hugging Face. El objetivo de la ficha es ofrecer una version comprimida (13,7 GB de repositorio) que pueda ejecutarse en equipos con 16 GB de RAM en CPU (con soporte AVX2) o en GPUs de gama consumidora con esa misma capacidad de VRAM, sacrificando fidelidad respecto al modelo original a cambio de una huella de memoria notablemente menor.

La cuantizacion emplea el motor `ik_llama.cpp` con cuantizacion de tipo IQ3_NT para las capas FFN y IQ4_NT para los embeddings y la atencion, calibrada mediante `estimate-imatrix`. El autor documenta que este esquema logra "calidad sorprendentemente buena" en este formato, aunque advierte de que el contexto largo y los idiomas distintos del ingles son los aspectos mas deteriorados. El modelo base tiene 30.714.263.716 parametros, se distribuye bajo licencia Apache 2.0 y esta orientado a uso conversacional.

Es relevante ahora porque permite desplegar un modelo de 31B en hardware modesto (16 GB de RAM/VRAM) sin dependencias de GPU de gama alta, algo util para desarrolladores que quieren probar modelos grandes en local, aunque requiere compilar manualmente `ik_llama.cpp`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura del modelo base google/gemma-4-31B-it; detalles especificos no disponibles) |
| Parametros totales | 30.714.263.716 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_NT (capas FFN), IQ4_NT (token_embd y atencion); cuantizacion mixta con `estimate-imatrix` |
| Idiomas soportados | no disponibles (el autor advierte de que los idiomas distintos del ingles se degradan mas con cuantizaciones Q3-Q4) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
La ficha corresponde a un archivo GGUF cuantizado del modelo base `google/gemma-4-31B-it`, un transformer de 30.714.263.716 parametros. La cuantizacion se realizo a partir del modelo original (no de una version QAT, segun la model card) mediante el motor `ik_llama.cpp` con la herramienta `estimate-imatrix`, que segun el autor no introduce sesgo de idioma y mejora la calidad respecto a imatrix clasico. El proceso de cuantizacion completo llevo 35.548.582,09 ms (aproximadamente 9 h 52 min).

El esquema de cuantizacion asigna IQ4_NT a los embeddings y a todas las capas de atencion, e IQ3_NT a todas las capas FFN. El autor documenta un orden de sensibilidad del modelo base: la atencion global es la mas sensible, seguida de la atencion local, los embeddings, `ffn_up`/`ffn_gate` y, en ultimo lugar, `ffn_down`. No se proporcionan datos sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, si hubo RLHF/DPO) al no estar en la informacion disponible.

## Capacidades
- Generacion de texto conversacional (etiqueta `conversational` en el Hub; pipeline no disponible).
- Razonamiento y generacion de codigo: heredados del modelo base, aunque no se detallan en la ficha.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: el modelo base parece soportarlas, pero el autor advierte de que las cuantizaciones Q3-Q4 degradan especialmente los idiomas distintos del ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.
- Compatibilidad con endpoints: etiqueta `endpoints_compatible` en el Hub.

## Casos de uso
- Inferencia local en CPU con 16 GB de RAM: el archivo de 13 GB cabe en equipos de escritorio modestos con soporte AVX2, permitiendo ejecutar un modelo de 31B sin GPU dedicada.
- Prototipado rapido en portatiles con GPU de 16 GB: el modelo puede cargarse en VRAM de tarjetas consumidoras de 16 GB para tareas conversacionales y pruebas de concepto.
- Despliegue en entornos con restricciones de memoria: para servidores o workstations que no pueden alojar la version completa del modelo base, esta cuantizacion reduce el consumo sin abandonar la familia Gemma 4.
- Evaluacion comparativa de cuantizaciones: util como referencia para desarrolladores que quieran comparar IQ3_NT frente a las variantes IQ4_NT (18 GB) e IQ5_K (22 GB) del mismo autor.
- Generacion de texto en tareas de idioma ingles: el autor indica que la calidad es "sorprendentemente buena" en este formato para texto general en ingles.
- Integracion en pipelines con `ik_llama.cpp`: permite servir el modelo mediante la API compatible del motor, aunque requiere compilacion manual previa.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor incluye una imagen de prueba (`unslop-test.png`) pero no se proporcionan cifras numericas de MMLU, HumanEval, GSM8K u otros.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: 13,7 GB de repositorio; el autor indica que el modelo esta pensado para equipos con 16 GB.
- GPU recomendadas: no disponibles de forma especifica; cualquier GPU con 16 GB de VRAM podria cargarlo, aunque no se detalla.
- Cabe en GPU de gama consumidora: previsiblemente si, en tarjetas con 16 GB de VRAM (el autor menciona "16 GB" de forma generica).
- CPU: requiere soporte AVX2 como minimo; el autor indica que es adecuado para CPU con 16 GB de RAM y AVX2.
- Opciones de despliegue: `ik_llama.cpp` (requiere compilacion manual, por ejemplo con msys2-ucrt64 en Windows). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Recomendacion del autor: no usar cuantizacion del KV cache; mantener el contexto en f16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DZgas/gemma-4-31B-it-ik-IQ3_NT.gguf (13 GB) | 30.714.263.716 | no disponible | no disponible | apache-2.0 | Hugging Face, 1554 descargas |
| DZgas/gemma-4-31B-it-ik-IQ4_NT.gguf (18 GB) | 30.714.263.716 | no disponible | no disponible | apache-2.0 (presumible, misma serie) | Hugging Face (mismo autor) |
| DZgas/gemma-4-31B-it-ik-IQ5_K.gguf (22 GB) | 30.714.263.716 | no disponible | no disponible | apache-2.0 (presumible, misma serie) | Hugging Face (mismo autor) |
| google/gemma-4-31B-it (original) | 30.714.263.716 | no disponible | no disponible | apache-2.0 | Hugging Face (modelo base) |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo base puede heredar sesgos del entrenamiento de Gemma 4.
- Riesgo de alucinacion: no disponible de forma especifica; toda cuantizacion agresiva a IQ3_NT en las capas FFN incrementa el riesgo de degradacion de calidad.
- Limitaciones de contexto e idioma: el autor advierte de que el contexto largo y los idiomas distintos del ingles son los aspectos mas danados por la cuantizacion Q3-Q4. Recomienda firmemente no cuantizar el KV cache y usar f16 para el contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `google/gemma-4-31B-it`.
- Caveat de produccion: las capas de atencion no deben bajarse a Q3 ni a cuantizaciones inferiores (el modelo se vuelve inutilizable) y los embeddings tampoco deben bajarse a Q3 (el modelo deja de reconocer palabras). El autor recomienda no usar cuantizaciones lineales para embeddings (Q5_K funciona peor que IQ5_K).
- Requiere compilacion manual de `ik_llama.cpp` y CPU con AVX2; no funciona en entornos preempaquetados habituales.
- Degradacion esperada respecto al modelo original: el propio autor indica que la cuantizacion IQ3_NT es la mas agresiva de su serie y que la atencion es el componente mas sensible.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/DZgas/gemma-4-31B-it-ik-IQ3_NT.gguf
- Variante IQ4_NT (18 GB): https://huggingface.co/DZgas/gemma-4-31B-it-ik-IQ4_NT.gguf
- Variante IQ5_K (22 GB): https://huggingface.co/DZgas/gemma-4-31B-it-ik-IQ5_K.gguf
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
