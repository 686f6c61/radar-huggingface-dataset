# LatticeAG/LAT-SWE-1-9B-Preview

## Resumen

LAT-SWE-1-9B-Preview es un modelo de lenguaje orientado a tareas de ingeniería de software (SWE, por sus siglas en inglés) publicado por LatticeAG bajo licencia Apache 2.0. Según los metadatos del repositorio de Hugging Face, el modelo emplea una arquitectura MoE (mixture of experts) derivada de la familia Qwen, con un total de 36.379.587.712 parámetros en los pesos completos, aunque el nombre comercial indica 9B, lo que sugiere que se trata de una variante con parámetros activos reducidos o de un proceso de cirugía de pesos (*weight surgery*) sobre una base mayor. El repositorio pesa 23,6 GB y se distribuye en formato GGUF, lo que facilita su ejecución con llama.cpp.

El modelo se presenta como una *preview* (vista previa) y está etiquetado para uso conversacional, con soporte declarado para *endpoints compatible*. Su relevancia radica en que combina una arquitectura MoE eficiente en cómputo con un enfoque específico para generación y razonamiento de código, un nicho donde la ventana de contexto, el soporte de *tool calling* y la capacidad de seguir instrucciones técnicas resultan críticos. El acceso está restringido (gated) y requiere aceptar las condiciones en Hugging Face.

No obstante, la información pública disponible es muy limitada: no se detallan la longitud de contexto, los idiomas soportados, los datos de entrenamiento ni resultados de benchmarks, por lo que esta ficha refleja únicamente lo que consta en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), familia Qwen; técnica de *weight surgery* |
| Parametros totales | 36.379.587.712 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también etiquetado como compatible con llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura declarada es MoE sobre una base de la familia Qwen, según las etiquetas del repositorio (`qwen4`, `moe`). El nombre del modelo (9B) y el recuento total de parámetros del Hub (36,4B) apuntan a un modelo con un número reducido de parámetros activos por token, aunque no se especifica cuántos. La etiqueta `weight-surgery` indica que el modelo se ha obtenido mediante modificación o fusión de pesos de un modelo base, probablemente para especializarlo en tareas de ingeniería de software, pero no se documenta el procedimiento exacto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineación. Tampoco se detallan innovaciones técnicas como decodificación especulativa o atención lineal. Todo ello debe considerarse no disponible a partir de la información proporcionada.

## Capacidades

- Generación de texto y código, con orientación declarada a tareas de ingeniería de software (SWE).
- Uso conversacional (etiqueta `conversational`).
- Compatibilidad con *endpoints* (etiqueta `endpoints_compatible`), lo que sugiere soporte para despliegue como servicio.
- Ejecución mediante llama.cpp gracias al formato GGUF.
- Soporte de *tool calling* / *function calling*: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Capacidades especiales (modo *thinking*, visión, audio): no disponible.

## Casos de uso

- Asistente de programación en el IDE: el modelo puede integrarse en extensiones de editor para autocompletar, explicar y refactorizar código, aprovechando su especialización declarada en SWE y su formato GGUF para ejecución local o en servidores modestos.
- Revisión de *pull requests*: dado su enfoque en ingeniería de software, puede usarse para analizar diffs, señalar posibles regresiones y sugerir cambios, siempre que se valide su ventana de contexto (no disponible) frente al tamaño de los parches.
- Generación de pruebas unitarias: a partir de funciones o módulos, el modelo puede proponer casos de prueba y *fixtures*, integrándose en pipelines de CI/CD para aumentar la cobertura.
- Documentación técnica automática: puede generar *docstrings*, comentarios y documentación de API a partir del código fuente, reduciendo el trabajo manual en repositorios grandes.
- Migración y modernización de código: el modelo puede asistir en la traducción de fragmentos entre versiones de lenguajes o frameworks, tarea habitual en mantenimiento de *legacy*.
- Chat de soporte para desarrolladores: gracias a su etiqueta conversacional y a la compatibilidad con *endpoints*, puede desplegarse como asistente interno que responde dudas sobre una base de código concreta.
- Despliegue en entornos con recursos limitados: al distribuirse en GGUF y con arquitectura MoE, es candidato para inferencia en CPU o GPU de gama media mediante llama.cpp, aunque el rendimiento real no está documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada en el tamaño del repositorio (23,6 GB en GGUF), la inferencia requeriría del orden de 24 GB de VRAM o más para cargar los pesos completos en memoria, y menos si se emplean cuantizaciones más agresivas (no especificadas).
- GPU recomendadas: no disponible. Por el volumen de pesos, serían necesarias GPU de gama alta (por ejemplo, A100, H100 o RTX 4090 con 24 GB) para carga completa; no se confirma compatibilidad con GPU de consumo inferiores.
- Cabe en GPU de consumo: no confirmado; el tamaño del repositorio sugiere que solo cabría en modelos con 24 GB o más, y únicamente con cuantizaciones reducidas.
- Opciones de despliegue: llama.cpp (declarado en las etiquetas) y *endpoints* compatibles; vLLM, Ollama y TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar este modelo con alternativas concretas (no se han publicado benchmarks ni especificaciones de contexto, parámetros activos o idiomas). La siguiente tabla recoge únicamente los datos confirmados del modelo frente a alternativas de la misma categoría (modelos MoE de código de la familia Qwen), marcando como "no disponible" los campos sin información.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LAT-SWE-1-9B-Preview | 36,4B (Hub) | no disponible | no disponible | Apache 2.0 | Gated en Hugging Face |
| Alternativas MoE de código (Qwen) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documenta evaluación de sesgos.
- Riesgo de alucinación: no cuantificado; como modelo de código, puede generar APIs, funciones o dependencias inexistentes, por lo que requiere validación en producción.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados, lo que impide garantizar su comportamiento en conversaciones largas o en idiomas distintos del inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso al repositorio está restringido (gated) y requiere aceptar condiciones adicionales en Hugging Face, que deben revisarse antes de un despliegue comercial.
- Estado *preview*: el modelo se etiqueta como vista previa, por lo que su comportamiento y soporte pueden cambiar sin aviso.
- Caveat de producción: al tratarse de un modelo obtenido mediante *weight surgery* sin documentación del procedimiento, no se garantiza la estabilidad de sus capacidades fuera del dominio de código declarado.
- Ausencia de benchmarks: no hay métricas públicas que permitan estimar su calidad frente a modelos consolidados.

## Enlaces

- Hugging Face: https://huggingface.co/LatticeAG/LAT-SWE-1-9B-Preview
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
