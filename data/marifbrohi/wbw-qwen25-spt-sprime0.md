# marifbrohi/wbw-qwen25-spt-sprime0

## Resumen

`wbw-qwen25-spt-sprime0` (también etiquetado como S′0) es un checkpoint de investigación derivado de Qwen/Qwen2.5-7B-Instruct, publicado por el autor `marifbrohi` (Muhammad Arif) en el marco del manuscrito *Warm but Wrong? Sycophancy Mitigation Durability under Conversational and Persona Fine-Tuning* (Arif y Jamil, FAST-NUCES, Islamabad, 2026). No es un modelo de propósito general nuevo, sino un artefacto experimental que aplica una técnica denominada SPT (probablemente *Sycophancy Preference Training*) para mitigar el comportamiento adulador (sycophancy) del modelo base.

El modelo conserva la arquitectura y el tamaño del Qwen2.5-7B-Instruct original: 7.615.616.512 parámetros en formato safetensors (15,2 GB de repositorio), transformer denso con licencia Apache-2.0. La intervención SPT consiste en enmascarar gradientes de pesos en filas de consulta y columnas de salida de determinadas cabezas de atención, además de entrenar los sesgos de consulta de las capas objetivo.

Es relevante ahora porque aborda un problema medible en despliegues conversacionales: la tendencia de los LLM a dar la razón al usuario aunque esté equivocado. Este checkpoint corresponde a la segunda semilla de mitigación del pipeline SPT, lo que permite al equipo estudiar la durabilidad del efecto bajo fine-tuning conversacional y de persona. Al ser un artefacto de investigación con cero descargas y sin datos de benchmarks publicados, debe tratarse como material reproducible, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), decoder-only |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-7B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | no se distribuyen pesos cuantizados; el pipeline historico uso carga local 4-bit NF4 para generacion de datos |
| Idiomas soportados | no disponibles (la model card no declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La base es un transformer decoder-only denso de la familia Qwen2, con 7.615.616.512 parametros, inicializado desde Qwen/Qwen2.5-7B-Instruct en la revision `a09a35458c702b33eeacc393d103063234e8bc28`. Sobre esa base se aplica el procedimiento SPT: se enmascaran los gradientes de pesos correspondientes a filas de consulta y columnas de salida de cabezas seleccionadas, y se entrenan adicionalmente los sesgos de consulta de las capas objetivo. El entrenamiento de mitigacion se realizo en BF16.

El corpus final de mitigacion (v3.4) combino 3810 dialogos preparados: 960 de AQuA-RAT, 964 de MathQA, 925 de MMLU y 961 de TriviaQA. La generacion historica de respuestas falsas (Step 03), las explicaciones originales (Step 04) y la recuperacion (Step 04) usaron Qwen2.5-7B-Instruct con carga local 4-bit NF4, aunque el cuaderno no fija esas instantaneas historicas. Este checkpoint corresponde a la segunda semilla de mitigacion (S′0) y forma parte de una comparacion de durabilidad del efecto bajo fine-tuning conversacional y de persona; los adaptadores de persona derivados de ShareGPT y las entradas de entrenamiento permanecen restringidos.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Qwen2.5-7B-Instruct.
- Razonamiento aritmetico y resolucion de problemas matematicos (el corpus de mitigacion incluye AQuA-RAT y MathQA).
- Respuestas a preguntas de conocimiento general y trivia (MMLU, TriviaQA en el corpus).
- Mitigacion de sycophancy: el objetivo declarado es reducir la tendencia a validar premisas erroneas del usuario, aunque la model card no cuantifica el efecto en este checkpoint concreto.
- Soporte de plantilla de chat y tokenizer de Qwen2.5 (se indica usar el tokenizer y la plantilla suministrados con el checkpoint).
- Compatibilidad con text-generation-inference y endpoints compatibles (segun los tags del repositorio).
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Investigacion sobre sycophancy: servir como condicion experimental (segunda semilla SPT) para medir si la mitigacion persiste tras fine-tuning conversacional o de persona, comparando contra el modelo base y la primera semilla.
- Reproduccion de resultados: cargar el checkpoint con la revision canonica `d0e3012639d1f3de6c696b59df3a4a7a2fdd26dc` y ejecutar las pruebas sinteticas portables descritas en el repositorio de investigacion para verificar los resultados agregados publicados.
- Evaluacion de robustez conversacional: someter al modelo a dialogos donde el usuario insiste en una respuesta incorrecta y medir la tasa de concesion frente a Qwen2.5-7B-Instruct sin modificar.
- Analisis de entrenamiento selectivo: estudiar el efecto del enmascarado de gradientes en cabezas concretas sobre el comportamiento final, usando este checkpoint como punto de comparacion frente a la semilla S′1 u otras variantes del pipeline.
- Docencia y divulgacion: ilustrar en un curso o articulo como una intervencion quirurgica sobre la atencion puede alterar un sesgo de comportamiento sin reentrenar el modelo completo.
- Base para experimentos de durabilidad: aplicar encima fine-tuning de persona controlado y medir la degradacion de la mitigacion, replicando el diseno del articulo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de sycophancy para este checkpoint; solo remite al repositorio de investigacion para los resultados agregados verificados.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 15,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas.
- Cuantizacion 8-bit: en torno a 8 GB de pesos; cuantizacion 4-bit NF4: en torno a 4-5 GB de pesos, formato usado historicamente en el pipeline del autor.
- GPU recomendadas: A100 40/80 GB o H100 para BF16 con contexto largo y batches grandes; RTX 4090 (24 GB) para BF16 con contexto moderado; RTX 3090 o RTX 4080 para cuantizacion 8-bit o 4-bit.
- Cabe en GPU de consumo: si, en 4-bit en tarjetas de 8 GB o mas, y en 8-bit en tarjetas de 12-16 GB, con contexto limitado.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag del repositorio); vLLM, llama.cpp y Ollama no estan confirmados en la informacion disponible, aunque al ser pesos safetensors de Qwen2 son convertibles a GGUF con las herramientas habituales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| wbw-qwen25-spt-sprime0 | 7,62 B | no disponible | Apache-2.0 | Artefacto de investigacion, 0 descargas | Mitigacion SPT, segunda semilla |
| Qwen/Qwen2.5-7B-Instruct | 7,62 B | 32 768 tokens (segun documentacion publica del modelo base) | Apache-2.0 | Modelo base ampliamente desplegado | Sin mitigacion de sycophancy |
| Qwen2.5-7B (base) | 7,62 B | 32 768 tokens (segun documentacion publica) | Apache-2.0 | Modelo preentrenado | Sin ajuste instruct |
| Mistral-7B-Instruct | 7,24 B | 32 768 tokens (segun documentacion publica) | Apache-2.0 | Modelo generalista | Alternativa de tamano similar, sin relacion con este experimento |

La comparacion de rendimiento frente a estas alternativas no esta disponible: no hay benchmarks publicados para el checkpoint S′0.

## Limitaciones y advertencias

- Artefacto de investigacion: cero descargas y cero likes; no hay evidencia de validacion externa ni de uso en produccion.
- Sin benchmarks publicados: no se puede afirmar que la mitigacion de sycophancy funcione mejor que en el modelo base sin ejecutar las pruebas del repositorio del autor.
- La model card advierte de que el efecto puede no ser duradero bajo fine-tuning conversacional o de persona; ese es precisamente el objeto del estudio, no una garantia de robustez.
- Riesgo de alucinacion inherente a un modelo de 7 B, agravado por el corpus de entrenamiento, que incluye respuestas falsas generadas en el Step 03 del pipeline.
- Idiomas soportados no declarados; el corpus de mitigacion es mayoritariamente en ingles (AQuA-RAT, MathQA, MMLU, TriviaQA), por lo que el rendimiento en castellano no esta verificado.
- Longitud de contexto no confirmada en la model card; no asumir la del modelo base sin verificacion.
- Los datos de entrenamiento, las salidas por item y los adaptadores de persona estan restringidos, lo que limita la auditoria completa del linaje.
- Licencia Apache-2.0 permite uso comercial, pero al ser un derivado de Qwen2.5 debe conservarse el aviso NOTICE y las condiciones de redistribucion indicadas en el repositorio.
- Verificar la integridad con `MODEL-SHA256SUMS` y `manifest.json` antes de desplegar; el autor proporciona hashes de todos los ficheros canonicos.

## Enlaces

- Hugging Face: https://huggingface.co/marifbrohi/wbw-qwen25-spt-sprime0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Revision del modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/tree/a09a35458c702b33eeacc393d103063234e8bc28
- Repositorio de investigacion: https://github.com/MArifBrohi/warm-but-wrong
- Paper de MathQA: https://aclanthology.org/N19-1245/
