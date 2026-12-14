# flintglass/Inkling-2-Mini-PrismTest

## Resumen

Inkling-2-Mini-PrismTest es un ajuste fino por LoRA SFT (r=32) del modelo base thinkingmachines/Inkling-2-Mini, desarrollado por Flintglass Labs. El modelo está especializado en una tarea muy concreta: la generación de tests unitarios de casos límite, verificados mediante mutación y sin comentarios, sobre código Python. Se entrenó exclusivamente con el corpus sintético flintglass/PrismTest-Hard-Corpus, que cubre 14 dominios de ingeniería de software.

La relevancia del modelo radica en su enfoque de nicho: en lugar de competir como un modelo generalista, se posiciona como una herramienta especializada dentro de la tríada de agentes de código de Flintglass (PrismDiff, PrismTest y PrismPatch). Según la model card, supera a modelos de referencia mucho más grandes en la métrica Clean Mutation Kill Rate sobre el conjunto PrismTest-Hard, manteniendo una licencia Apache-2.0 íntegra y pesos en BF16.

El repositorio ocupa 54,9 GB y se distribuye en formato safetensors, con cuantizaciones GGUF publicadas en un repositorio aparte. La información disponible no detalla la arquitectura interna, el número de parámetros ni la longitud de contexto del modelo base, por lo que esos datos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base thinkingmachines/Inkling-2-Mini; ajuste LoRA SFT r=32) |
| Parametros totales | no disponible (el recuento del repositorio no está verificado y no debe inferirse del tamaño de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos principales); GGUF en repositorio separado (flintglass/Inkling-2-Mini-PrismTest-GGUF) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors; GGUF disponible por separado |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) mediante LoRA con rango 32 sobre el modelo base thinkingmachines/Inkling-2-Mini. No se especifica en la información disponible la arquitectura interna del modelo base (transformer, MoE u otra), ni el número de tokens de entrenamiento, ni si se aplicaron fases de RLHF o DPO. El entrenamiento se realizó exclusivamente sobre el corpus flintglass/PrismTest-Hard-Corpus.

El corpus es 100% sintético y fue generado por un pipeline dual de modelos oráculo de mutación (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b), ambos bajo licencia Apache-2.0. Los tests se verifican por mutación, se les eliminan los comentarios mediante tokenize y cubren 14 dominios de ingeniería. Los conjuntos de entrenamiento, validación y test duro usan dominios de ingeniería estrictamente disjuntos y módulos únicos. El checkpoint seleccionado corresponde a la época 2, elegido sobre validation.jsonl (300 módulos) por su mejor Clean Mutation Kill Rate de validación (64,00%).

## Capacidades

- Generación de tests unitarios de casos límite para código Python, con énfasis en mutantes sutiles y edge cases.
- Verificación por mutación: el modelo está entrenado para producir tests que maten mutaciones ocultas del código bajo prueba.
- Generación de tests sin comentarios, con una media de 22,0 líneas y 253,0 tokens por módulo.
- Especialización en 14 dominios de ingeniería de software (no detallados en la información disponible).
- Orientado a flujos de agente de código dentro de la tríada PrismDiff / PrismTest / PrismPatch.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Generación automática de tests unitarios en pipelines de CI: el modelo produce suites de tests de casos límite a partir de módulos Python, con una media de 253 tokens por módulo, lo que reduce el coste de generación frente al modelo base (768 tokens).
- Refuerzo de la cobertura de tests en proyectos legacy: se puede invocar para generar tests que maten mutantes sutiles en código sin cobertura, aprovechando su entrenamiento específico en mutación.
- Agente de código multi-paso: integrado en la tríada PrismDiff/PrismTest/PrismPatch, el modelo actúa como el componente encargado de proponer tests tras un cambio de código o un parche.
- Evaluación de calidad de tests existentes: dado un módulo y su suite, el modelo puede generar tests adicionales para detectar mutantes no cubiertos.
- Automatización de TDD asistido: el modelo genera tests de casos límite antes de la implementación, sirviendo como especificación ejecutable en inglés.
- Formación y revisión de código: uso como generador de ejemplos de tests de borde en entornos de aprendizaje o revisión, dado su formato compacto y sin comentarios.
- Integración en herramientas de mutación testing: el modelo encaja en pipelines que ejecutan frameworks de mutación (por ejemplo, mutmut o similar) y necesitan candidatos de tests que maximicen la tasa de killing.

## Benchmarks y rendimiento

Evaluación sobre PrismTest-Hard (hard_test, n = 500 módulos / 2.000 mutantes ocultos, 4 dominios no vistos), temperatura 0,0 y max_tokens 768 en sandbox aislado de Python 3.10:

| Modelo | Clean Mutation Kill Rate ↑ | All-4 Kill@1 ↑ | Clean Pass Rate ↑ | Avg Test Lines | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/Inkling-2-Mini-PrismTest (Ep 2) | 68,05% | 54,40% | 75,40% | 22,0 | 253,0 |
| thinkingmachines/Inkling-2-Mini (base sin ajuste) | 0,00% | 0,00% | 1,00% | 21,9 | 768,0 |
| Gemma-4-31B-IT | 64,10% | 57,60% | 71,40% | 41,9 | 578,6 |
| GPT-OSS-120B | 39,60% | 35,80% | 41,80% | 50,2 | 664,3 |
| Qwen3.6-35B-A3B | 33,05% | 25,60% | 36,80% | 64,0 | 768,0 |
| Qwen3.8-27B | 24,30% | 20,80% | 40,60% | 68,7 | 765,7 |
| DeepSeek-V3.2 | 18,10% | 17,40% | 32,40% | 70,7 | 763,1 |

Nota: los modelos de referencia se evaluaron zero-shot, sin ajuste fino sobre este corpus. La tasa de killing se condiciona estrictamente a un 100% de aprobación en clean_code (0% falsos positivos).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño de los pesos no debe inferirse del recuento de parámetros del repositorio (54,9 GB), que no está verificado.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: se publican cuantizaciones GGUF en flintglass/Inkling-2-Mini-PrismTest-GGUF, lo que permite despliegue con llama.cpp u Ollama; para BF16 sería necesario un framework compatible con safetensors (por ejemplo, transformers o vLLM), aunque no se confirma soporte explícito.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Clean Mutation Kill Rate | Clean Pass Rate | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| flintglass/Inkling-2-Mini-PrismTest | Generación de tests de mutación | 68,05% | 75,40% | Apache-2.0 | Hugging Face |
| Gemma-4-31B-IT | Modelo generalista | 64,10% | 71,40% | no disponible | Hugging Face |
| GPT-OSS-120B | Modelo generalista | 39,60% | 41,80% | no disponible | Hugging Face |
| Qwen3.6-35B-A3B | Modelo generalista | 33,05% | 36,80% | no disponible | Hugging Face |

Los modelos comparados son generalistas y se evaluaron zero-shot; no son especialistas en generación de tests, por lo que la comparación mide rendimiento en la tarea concreta, no capacidades generales.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para generación de tests unitarios en Python; su rendimiento fuera de esa tarea no está documentado.
- Solo declara soporte de inglés; no se garantiza calidad en otros idiomas.
- El corpus de entrenamiento es 100% sintético y generado por dos modelos oráculo; puede heredar sesgos o patrones artificiales del pipeline de síntesis.
- La evaluación se realizó en un sandbox de Python 3.10 con parámetros fijos (temperatura 0,0, max_tokens 768); el comportamiento en otros entornos o configuraciones no está verificado.
- El recuento de parámetros del repositorio no está verificado; no debe usarse para estimar tamaño, VRAM ni coste de despliegue.
- No se documentan salvaguardas, filtros de seguridad ni comportamiento ante entradas maliciosas.
- Aunque la licencia es Apache-2.0, conviene revisar las condiciones del modelo base thinkingmachines/Inkling-2-Mini para uso comercial combinado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Inkling-2-Mini-PrismTest
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Inkling-2-Mini-PrismTest-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismTest-Hard-Corpus
- Corpus PrismDiff: https://huggingface.co/datasets/flintglass/PrismDiff-Hard-Corpus
- Corpus PrismPatch: https://huggingface.co/datasets/flintglass/PrismPatch-Hard-Corpus
