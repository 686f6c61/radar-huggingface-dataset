# Khoa1311/Artemis-31B-v1.2-heretic-IQ4_KSS-GGUF

## Resumen

Artemis-31B-v1.2-heretic-IQ4_KSS-GGUF es una cuantización mixta en formato GGUF del modelo coder3101/Artemis-31B-v1.2-heretic, publicada por el usuario Khoa1311 el 26 de diciembre de 2026. El modelo base pertenece a la familia Artemis (variante "heretic", sin censura) con 30.697.345.596 parámetros, y esta versión lo comprime a 14,18 GiB mediante una receta de precisión mixta de 3,89 bits por peso (bpw) pensada para `ik_llama.cpp`.

La relevancia de esta ficha radica en su empaquetado: utiliza los tipos de cuantización IQ4_KSS e IQ3_KS exclusivos de `ik_llama.cpp`, con `token_embd` mantenido en IQ5_K y capas individuales entre 3,30 y 4,01 bpw. El resultado es un GGUF de 4 bits que, según el autor, conserva la calidad global de 4 bits con un tamaño apto para GPUs de consumo de 16-24 GB.

Advertencia clave: el archivo no puede cargarse con `llama.cpp` estándar; requiere el fork `ik_llama.cpp`. La licencia declarada es Apache 2.0 y el repositorio ocupa 31,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles; 60 capas segun la receta de cuantizacion) |
| Parametros totales | 30.697.345.596 (30,7 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF mixta: IQ4_KSS (base), IQ3_KS (tensores seleccionados), IQ5_K (token_embd); 3,89 bpw medios, 3,30-4,01 bpw por capa |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (14,18 GiB para el archivo cuantizado; repo de 31,3 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 30,7 B parámetros distribuido en 60 capas, según los metadatos de la receta de cuantización. La variante "heretic" indica que ha sido sometido a un proceso de abliteración/decensura (eliminación o atenuación de mecanismos de rechazo), aunque no se documentan los detalles del procedimiento, los datos de entrenamiento ni si hubo etapas de RLHF o DPO.

La innovación técnica principal de esta publicación es la cuantización: una receta mixta generada con imatrix (matriz de importancia) que combina IQ4_KSS como tipo base con IQ3_KS en tensores seleccionados y mantiene los embeddings en IQ5_K. El autor la describe como reproducible y con calidad equivalente a 4 bits. No hay información sobre decodificación especulativa ni optimizaciones de atención.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Modo sin censura (tags `uncensored`, `decensored`, `abliterated`), orientado a respuestas sin rechazos.
- Capacidad de razonamiento y código heredada del modelo base: no disponible (no documentada en la información proporcionada).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de modelos abliterados frente a sus versiones alineadas, comparando tasas de rechazo y calidad de respuesta en un entorno controlado.
- Despliegue local en GPU de consumo: con 14,18 GiB en 4 bits, cabe en tarjetas de 16-24 GB (RTX 4080/4090, RTX 3090) usando `ik_llama.cpp`, lo que facilita experimentación sin infraestructura de servidor.
- Evaluación de cuantizaciones mixtas: útil para medir el impacto de IQ4_KSS/IQ3_KS frente a cuantizaciones estándar Q4_K_M en perplejidad y calidad generativa.
- Generación de texto creativo sin filtros: el carácter "heretic" lo hace adecuado para ficción o guiones donde los modelos alineados aplican rechazos, siempre con revisión humana.
- Prototipado de chatbots conversacionales en local: el pipeline conversacional y el formato GGUF permiten integrarlo en aplicaciones de escritorio o servidores personales con `ik_llama.cpp` o endpoints compatibles.
- Benchmarking de hardware: su tamaño de 14,18 GiB y 60 capas lo convierten en una carga de prueba representativa para medir throughput de `ik_llama.cpp` en distintas GPUs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14,18 GiB solo para pesos; con overhead de contexto y KV cache, se recomienda al menos 16 GB para contextos cortos y 24 GB para contextos largos.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), RTX 4080 (16 GB, con contexto limitado); A100/H100 para servidores.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más con margen ajustado; no en GPUs de 8-12 GB.
- Opciones de despliegue: exclusivamente `ik_llama.cpp` (los tipos IQ4_KSS/IQ3_KS no son compatibles con `llama.cpp` estándar); no se indica compatibilidad con vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Artemis-31B-v1.2-heretic-IQ4_KSS (este) | 30,7 B | No disponible | GGUF mixto 3,89 bpw, 14,18 GiB | Apache 2.0 | Requiere `ik_llama.cpp` |
| coder3101/Artemis-31B-v1.2-heretic | 30,7 B | No disponible | Pesos completos | No disponible en esta ficha | Modelo base; cuantizado aquí |
| Cuantizaciones Q4_K_M estándar de modelos de ~30 B | ~30 B | Variable | GGUF Q4_K_M | Variable | Compatibles con `llama.cpp` estándar; referencia habitual de 4 bits |

No se dispone de datos de rendimiento comparado en la información proporcionada.

## Limitaciones y advertencias

- Incompatibilidad con `llama.cpp` estándar: el autor advierte explícitamente que este archivo usa tipos exclusivos de `ik_llama.cpp`.
- Modelo abliterado: la eliminación de mecanismos de rechazo puede aumentar la generación de contenido dañino, sesgado o inexacto; no es apto para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación: no cuantificado; como cualquier modelo de 30 B sin benchmarks publicados, debe validarse antes de producción.
- Idiomas y contexto: no documentados, por lo que no se puede garantizar soporte multilingüe ni ventanas largas.
- Licencia Apache 2.0 permitida para uso comercial, pero hereda las condiciones del modelo base, cuya licencia no se detalla en esta ficha.
- Sin datos de benchmarks ni de evaluación de calidad de la cuantización más allá de la afirmación del autor de "calidad de 4 bits".
- Repositorio con 0 likes y actualizado el 27 de diciembre de 2026: proyecto muy reciente sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Khoa1311/Artemis-31B-v1.2-heretic-IQ4_KSS-GGUF
- Modelo base: https://huggingface.co/coder3101/Artemis-31B-v1.2-heretic
- Repositorio de `ik_llama.cpp`: no disponible en la información proporcionada.
