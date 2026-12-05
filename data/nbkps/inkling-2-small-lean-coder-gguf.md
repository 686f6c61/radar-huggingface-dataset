# nbKPS/Inkling-2-Small-Lean-Coder-GGUF

## Resumen

Inkling 2 Small Lean Coder es una versión derivada y podada del modelo Thinking Machines Inkling 2 Small, publicada por nbKPS (Kith Precision Services) en formato GGUF. Se trata de un modelo de mezcla de expertos (MoE) de 48 capas con 8 expertos activos por token, al que se le han eliminado expertos hasta conservar 8.196 de los 18.432 originales, con el objetivo de reducir el peso a unos 96,5 GB (cuerpo principal) y que quepa en una máquina de 128 GB. El modelo está orientado específicamente a tareas de programación, ingeniería de software, uso agéntico de herramientas y el razonamiento matemático y científico subyacente.

La principal innovación del autor es el proceso de poda selectiva de expertos guiado por la contribución medida de cada experto, seguido de una cuantización mixta de 2-3 bits para los expertos (IQ2_S/IQ3_S) y 8 bits para embeddings y capa de salida (Q8_0). Además, se incluye un ajuste curioso denominado "Bearer fix", que reintroduce 41 expertos responsables de la palabra "Bearer" tras detectar que su eliminación provocaba dudas ortográficas y bucles de razonamiento. El modelo es solo de texto (no incluye la torre de visión del original) y se distribuye bajo licencia Apache-2.0, con la política de uso aceptable del modelo original aplicable.

Es relevante porque demuestra una técnica de compresión agresiva que permite desplegar un modelo MoE de gran tamaño en hardware de gama alta de consumo o estaciones de trabajo, manteniendo las capacidades de código y agentes que interesan a desarrolladores. No obstante, al ser un modelo podado y cuantizado, pierde conocimiento en los bordes respecto al original, especialmente en áreas no cubiertas por el corpus de calibración.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), 48 capas, 8 expertos activos por token |
| Parámetros totales | no disponible (peso del cuerpo ~96,5 GB en GGUF) |
| Parámetros activos | no disponible |
| Longitud de contexto | Entrenado hasta 1M tokens |
| Tipos de cuantización | Expertos IQ2_S / IQ3_S (2-3 bits), embeddings y salida Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (3 shards para el cuerpo; drafter opcional en GGUF) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 48 capas y 8 expertos activos por token, entrenado originalmente por Thinking Machines Lab hasta una longitud de contexto de 1M tokens. Incluye una cabeza de predicción multi-token que el autor ha convertido en un modelo draft (dflash) para decodificación especulativa, reajustado sobre el cuerpo podado y texto generado por el propio modelo. El modelo original también incluía una torre de visión que no se conserva en esta versión.

El proceso de creación de esta variante consta de cuatro pasos. Primero, se midió la contribución de cada experto sobre texto general de formato largo y sobre turnos representativos de matemáticas, razonamiento, ciencia, código, ingeniería de software y uso agéntico de herramientas, conservando por capas los expertos más utilizados (8.196 de 18.432, con número variable por capa). Los expertos conservados se copian byte a byte, sin reentrenamiento. Segundo, se aplicó una cuantización guiada por una matriz de importancia calculada sobre texto del propio modelo, con mezcla de 2-3 bits para expertos y 8 bits para el resto. Tercero, se corrigió el problema de la palabra "Bearer" reintroduciendo 41 expertos y eliminando 40 de los menos usados para mantener el tamaño. Cuarto, se generó el modelo draft opcional para decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento general, con especial énfasis en matemáticas, ciencia y razonamiento multi-paso.
- Generación y comprensión de código, ingeniería de software y tareas de programación.
- Uso agéntico de herramientas (tool calling / function calling) y razonamiento multi-paso orientado a agentes.
- Decodificación especulativa mediante un modelo draft opcional (dflash), que acelera la inferencia.
- Contexto de hasta 1M tokens para manejar repositorios, documentos largos o conversaciones extensas.
- Modo de razonamiento con "esfuerzo de razonamiento" configurable (recomendado bajo).
- Solo texto: no incluye capacidades de visión.
- Capacidades multilingües: no disponible (no se especifican idiomas).

## Casos de uso

- Asistencia a la programación en producción: el modelo puede generar y revisar código en pipelines de CI/CD, integrándose mediante tool calling para consultar repositorios, ejecutar tests o proponer parches, aprovechando su entrenamiento específico en ingeniería de software.
- Agentes autónomos de desarrollo: con contexto de 1M tokens y soporte agéntico, puede mantener el estado de una tarea larga (leer varios ficheros, planificar cambios, ejecutar herramientas) sin perder el hilo.
- Razonamiento matemático y científico asistido: útil para resolver problemas paso a paso, verificar derivaciones o explicar conceptos técnicos, gracias a los expertos conservados específicamente para estas áreas.
- Automatización de revisión de código y documentación técnica: puede analizar diffs extensos y generar descripciones de cambios o documentación, con contexto suficiente para abarcar módulos completos.
- Despliegue en estaciones de trabajo de 128 GB: al caber en una máquina de gama alta con ~96,5 GB de pesos, permite inferencia local de un MoE grande sin infraestructura de centro de datos.
- Aceleración de inferencia con decodificación especulativa: el drafter opcional permite reducir latencia en entornos interactivos (IDE, chat técnico) donde la velocidad de respuesta es crítica.
- Evaluación e investigación de técnicas de poda y cuantización: sirve como caso de estudio reproducible de compresión agresiva de MoE con correcciones dirigidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el cuerpo principal ocupa ~96,5 GB en GGUF; el drafter opcional añade ~3,5 GB. Se necesita al menos ~100 GB de memoria disponible para cargar modelo y drafter.
- GPU recomendadas: no disponible (no se especifican). Por tamaño, requiere GPUs de 80 GB (A100/H100) en configuraciones múltiples o una estación de trabajo con 128 GB de memoria unificada/CPU.
- ¿Cabe en GPU de consumo? No en una sola GPU de consumo (24 GB o menos). El autor lo orienta a una máquina de 128 GB, lo que sugiere carga en RAM o memoria unificada.
- Opciones de despliegue: llama.cpp y entornos compatibles con GGUF (p. ej., Ollama, servidores basados en llama.cpp). vLLM/TGI no se mencionan para este formato.
- Latencia y throughput: no disponible. Se recomienda muestreo con temperatura 0,85, top_p 1,0, top_k 0, min_p 0,05 y esfuerzo de razonamiento bajo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling 2 Small Lean Coder | MoE 48 capas, 8 expertos activos (podado) | 1M tokens | Apache-2.0 | GGUF (~96,5 GB) | Derivado podado y cuantizado a 2-3 bits |
| thinkingmachines/Inkling-2-Small (original) | MoE 48 capas, 8 expertos activos, 18.432 expertos | 1M tokens | Apache-2.0 | no disponible | Modelo base completo, incluye visión; mayor peso |
| Alternativas de código open source de gran tamaño | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Modelo podado: conoce menos que el original en los bordes, especialmente en áreas no cubiertas por el corpus de calibración; conviene verificar resultados críticos.
- Cuantización agresiva (2-3 bits en expertos): puede degradar la calidad en tareas fuera del dominio de código, matemáticas y agentes.
- Solo texto: no dispone de visión, a diferencia del modelo base.
- Idiomas soportados no especificados; el rendimiento multilingüe es incierto.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por la poda y la cuantización.
- Licencia Apache-2.0, pero se aplica la Política de Uso Aceptable del modelo original de Thinking Machines Lab a las versiones modificadas; revisarla antes de uso comercial.
- Es un derivado independiente no respaldado por Thinking Machines Lab; el nombre interno de los ficheros hereda el del base.
- Si se despliega a usuarios finales, debe informarse de que interactúan con una IA.
- El modo de razonamiento debe configurarse con esfuerzo bajo según recomendación del autor; no se documentan límites de contexto efectivos tras la poda.

## Enlaces

- Hugging Face: https://huggingface.co/nbKPS/Inkling-2-Small-Lean-Coder-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Thinking Machines Lab: https://thinkingmachines.ai
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
