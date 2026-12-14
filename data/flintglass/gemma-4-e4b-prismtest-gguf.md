# flintglass/Gemma-4-E4B-PrismTest-GGUF

## Resumen

Gemma-4-E4B-PrismTest es un modelo de lenguaje afinado por Flintglass Labs a partir de `google/gemma-4-e4b-it`, especializado en la generación automática de tests unitarios y en la detección de mutantes ocultos (mutation testing) en código. El repositorio documentado aquí contiene únicamente las cuantizaciones GGUF del modelo base afinado, pensadas para su ejecución local en `llama.cpp`, Ollama, Cline, Continue y LM Studio. El modelo resuelve un problema muy concreto: escribir tests que maten mutaciones de código con menos líneas y menos tokens que el modelo base sin afinar.

El ajuste se realizó mediante LoRA sobre un corpus propio (`flintglass/PrismTest-Hard-Corpus`) y se evaluó con 500 módulos y 2.000 mutantes ocultos. Los resultados reportados por el autor muestran una mejora de 23,25 puntos en la tasa de mutantes eliminados (de 18,20 % a 41,45 %) respecto a `google/gemma-4-e4b-it`, manteniendo una tasa de tests que pasan en limpio del 48,80 %.

El modelo tiene 7.463.013.674 parámetros y se distribuye bajo licencia Apache-2.0. Está orientado exclusivamente al inglés y a tareas de generación de tests, no es un modelo de propósito general. Es relevante ahora porque permite ejecutar un agente de testing en hardware de consumo con cuantizaciones de entre 4,94 GB y 7,43 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de `google/gemma-4-e4b-it`; presumiblemente transformer, sin confirmar en la información proporcionada) |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4,94 GB), Q5_K_M (5,33 GB), Q8_0 (7,43 GB) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repositorio); el modelo base afinado se distribuye en BF16/safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base `google/gemma-4-e4b-it` ni el número de tokens de entrenamiento. El ajuste se realizó mediante LoRA sobre el modelo base instruct, y los pesos resultantes se fusionaron para producir el checkpoint BF16 (`flintglass/Gemma-4-E4B-PrismTest`) del que derivan estas cuantizaciones GGUF.

El dataset de ajuste es `flintglass/PrismTest-Hard-Corpus`, orientado a la generación de tests de casos límite y a la eliminación de mutantes. La evaluación se realizó sobre 500 módulos y 2.000 mutantes ocultos en precisión BF16; las cuantizaciones GGUF solo se probaron con `llama-cli` (smoke test), no con la batería completa de benchmarks. No se documenta el uso de RLHF o DPO, ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de tests unitarios orientados a casos límite y a la eliminación de mutantes.
- Razonamiento sobre código: identificación de ramas y condiciones que un test debe cubrir para matar una mutación.
- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Integración como agente de codificación en herramientas como Cline, Continue y LM Studio.
- Soporte de ejecución local vía `llama.cpp` y Ollama.
- Capacidades multilingües: limitadas al inglés según la model card.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Generación de tests unitarios en pipelines de CI: el modelo produce tests compactos (21,2 líneas de media frente a 50,3 del base) que se pueden insertar en el repositorio y ejecutar automáticamente para elevar la cobertura de mutación.
- Mutation testing asistido: dado un mutante, el modelo genera el test que lo mata, reduciendo el coste de mantener suites de mutación en proyectos grandes.
- Agente de codificación local en el IDE: integrado en Cline o Continue, sugiere tests mientras el desarrollador escribe el código, sin enviar código a servicios externos.
- Revisión de cobertura en pull requests: el modelo analiza el diff y propone tests para las ramas no cubiertas, con un consumo de tokens notablemente inferior al base (229,8 frente a 727,5 de media).
- Formación y auditoría de calidad: uso en entornos educativos o de auditoría para demonstrar qué tests detectan realmente defectos, gracias a su enfoque en mutantes ocultos.
- Despliegue en hardware de consumo: con Q4_K_M (4,94 GB) puede ejecutarse en estaciones de trabajo con GPU modesta para generar tests de forma local y privada.

## Benchmarks y rendimiento

Evaluación sobre `PrismTest-Hard` (n = 500 módulos, 2.000 mutantes ocultos, BF16):

| Modelo | Clean Mutation Kill Rate | All-4 Kill@1 | Clean Pass Rate | Lineas medias de test | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-E4B-PrismTest (BF16) | 41,45 % (+23,25 pts) | 28,20 % | 48,80 % | 21,2 | 229,8 (-68,4 %) |
| google/gemma-4-e4b-it (base sin afinar) | 18,20 % | 15,40 % | 20,40 % | 50,3 | 727,5 |

Las métricas se midieron sobre el modelo fusionado en BF16; las cuantizaciones GGUF solo se probaron con `llama-cli`. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB para Q4_K_M, 6-7 GB para Q5_K_M y 8-9 GB para Q8_0 (estimación a partir del tamaño de archivo, sin margen de contexto).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, con Q4_K_M en GPUs de 8 GB o más; Q8_0 requiere 12 GB o más.
- Opciones de despliegue: `llama.cpp`, Ollama, LM Studio, Cline, Continue.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en PrismTest-Hard (Kill Rate) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Gemma-4-E4B-PrismTest | 7,46 B | no disponible | 41,45 % | Apache-2.0 | GGUF en HF |
| google/gemma-4-e4b-it | no disponible | no disponible | 18,20 % | no disponible | HF |
| Otros modelos especializados en generación de tests | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre alternativas comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo está afinado exclusivamente para generación de tests y mutation testing; su rendimiento en tareas generales puede degradarse respecto al base.
- Solo soporta inglés según la model card.
- La tasa de tests que pasan en limpio es del 48,80 %, lo que implica que aproximadamente la mitad de los tests generados pueden fallar o requerir corrección manual.
- Las cuantizaciones GGUF no se evaluaron con la batería completa de benchmarks, solo con smoke tests; el rendimiento real puede diferir del BF16.
- Riesgo de alucinación en APIs, firmas de funciones o comportamiento del código no presente en el contexto.
- No se documentan sesgos conocidos ni restricciones adicionales de la licencia Apache-2.0 para uso comercial.
- La longitud de contexto no está especificada, lo que limita la planificación de casos con módulos muy grandes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismTest-GGUF
- Modelo base afinado: https://huggingface.co/flintglass/Gemma-4-E4B-PrismTest
- Dataset de ajuste: https://huggingface.co/datasets/flintglass/PrismTest-Hard-Corpus
- Modelo original: https://huggingface.co/google/gemma-4-e4b-it
