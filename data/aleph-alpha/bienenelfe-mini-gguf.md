# Aleph-Alpha/Bienenelfe-Mini-GGUF

## Resumen

Bienenelfe-Mini GGUF es el repositorio de cuantizaciones en formato GGUF del modelo base Bienenelfe-Mini, desarrollado por Aleph-Alpha. Se trata de un modelo de generación de texto de aproximadamente 11.900 millones de parámetros (11.924.513.024 según los metadatos del Hub), orientado a conversación y con soporte para alemán e inglés. Su propósito es ofrecer versiones optimizadas en memoria del modelo original para su ejecución con llama.cpp y otros motores compatibles con GGUF.

El modelo se publica bajo licencia Apache 2.0, lo que facilita su uso, modificación y redistribución. La relevancia de este repositorio radica en que permite desplegar un modelo de casi 12.000 millones de parámetros en hardware con recursos limitados mediante cuantización, manteniendo un equilibrio medido entre calidad y memoria necesaria. La model card incluye datos de degradación de calidad por nivel de cuantización, lo que permite elegir el compromiso adecuado según el hardware disponible.

Es importante señalar que el autor indica explícitamente que este modelo no está destinado a la integración en sistemas de IA, ni a uso en producción, ni a ningún otro tipo de despliegue. Esta advertencia debe tenerse muy en cuenta antes de considerar el modelo para aplicaciones reales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 11.924.513.024 (aproximadamente 11,9 mil millones) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q6_K, Q4_K_M, IQ4_XS, IQ3_XXS (según la tabla de calidad de la model card) |
| Idiomas soportados | alemán (de), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo (tipo de transformer, mecanismos de atención, uso de MoE o técnicas híbridas), ni los datos de entrenamiento (número de tokens, composición del dataset, procesos de RLHF o DPO). Tampoco se describen innovaciones técnicas específicas como decodificación especulativa o atención lineal.

Lo único que se puede afirmar con certeza es que se trata de un modelo de generación de texto de aproximadamente 11,9 mil millones de parámetros, con soporte para alemán e inglés, y que el repositorio contiene cuantizaciones GGUF generadas con la técnica imatrix (según las etiquetas del Hub). La model card remite al modelo base Bienenelfe-Mini para obtener más detalles no incluidos en este repositorio.

## Capacidades

- Generación de texto conversacional en alemán e inglés.
- Soporte de conversación multi-turno (etiqueta "conversational" en el Hub).
- Ejecución mediante llama.cpp, con parámetros de muestreo recomendados en la model card (temperatura 1.0, top-p 0.99, top-k 128).
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- No se dispone de información sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Evaluación e investigación de modelos cuantizados: el repositorio permite comparar la degradación de calidad entre distintos niveles de cuantización (Q6_K, Q4_K_M, IQ4_XS, IQ3_XXS) frente al modelo base, lo que resulta útil para estudiar el impacto de la cuantización en modelos de casi 12.000 millones de parámetros.
- Experimentación local con llama.cpp: gracias al formato GGUF, el modelo puede ejecutarse en equipos de sobremesa con GPU de consumo, permitiendo probar un modelo de 11,9 mil millones de parámetros sin infraestructura de servidor.
- Prototipado de aplicaciones conversacionales en alemán e inglés: el modelo puede generar respuestas en conversaciones multi-turno, adecuado para validar ideas antes de pasar a un modelo en producción.
- Generación de texto en entornos con memoria limitada: las cuantizaciones IQ4_XS e IQ3_XXS reducen el consumo de memoria a costa de una pérdida de calidad medida, útil cuando el hardware es la restricción principal.
- Investigación sobre cuantización con imatrix: la etiqueta imatrix indica que las cuantizaciones se generaron con esta técnica, lo que puede interesar a quienes estudian métodos de compresión de modelos.
- Docencia y formación: el modelo sirve para ilustrar el flujo completo de cuantización GGUF y despliegue con llama.cpp en cursos de IA aplicada.

Es necesario recordar que el autor prohíbe el uso en producción y la integración en sistemas de IA, por lo que estos casos de uso deben entenderse en el ámbito de experimentación e investigación.

## Benchmarks y rendimiento

La model card incluye una tabla de calidad por cuantización, que muestra la variación del rendimiento "Overall" (global, en inglés y en alemán) respecto al modelo base Bienenelfe-Mini. Los valores son diferencias porcentuales o absolutas (la model card no especifica la unidad, pero se presentan como cambios respecto al modelo base):

| Evaluación | Bienenelfe-Mini (base) | Q6_K | Q4_K_M | IQ4_XS | IQ3_XXS |
|---|---|---|---|---|---|
| Overall | 65,5 | +0,2 | −2,0 | −2,7 | −13,4 |
| Overall (EN) | 63,0 | −0,2 | −1,6 | −2,4 | −12,7 |
| Overall (DE) | 68,0 | +0,7 | −2,4 | −3,1 | −14,1 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La tabla anterior refleja únicamente la degradación de calidad por cuantización según la evaluación interna del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, un modelo de 11,9 mil millones de parámetros en GGUF ocupa aproximadamente entre 5 y 7 GB en cuantizaciones de 4 bits (Q4_K_M, IQ4_XS), alrededor de 3-4 GB en IQ3_XXS y en torno a 9-10 GB en Q6_K, sin contar el espacio para el contexto.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del modelo, cabría en GPU de consumo como RTX 4090 (24 GB) y en GPU de servidor como A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más para cuantizaciones de 4 bits, y con 12-16 GB para mayor comodidad y contexto amplio. No se confirma en la información disponible.
- Opciones de despliegue: llama.cpp (recomendado por el autor, con el comando `llama-server --temp 1.0 --top-p 0.99 --top-k 128 -hf Aleph-Alpha/Bienenelfe-Mini-GGUF:Q4_K_M`). No se mencionan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La categoría sería la de modelos de generación de texto de aproximadamente 12.000 millones de parámetros con soporte para alemán e inglés, pero no se incluyen datos de alternativas.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bienenelfe-Mini GGUF | ~11,9 mil millones | no disponible | Apache 2.0 | Hugging Face (GGUF) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Restricción de uso: el autor indica explícitamente que el modelo no está destinado a la integración en sistemas de IA, ni a uso en producción, ni a ningún otro tipo de despliegue. Esta es la advertencia más importante.
- Idiomas limitados: solo alemán e inglés; no se garantiza un rendimiento adecuado en otros idiomas, incluido el español.
- Degradación por cuantización: las cuantizaciones agresivas (especialmente IQ3_XXS) muestran una pérdida de calidad notable (hasta −14,1 en Overall DE), por lo que no son recomendables cuando la calidad es prioritaria.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no se han publicado datos específicos; como todo modelo generativo, existe riesgo de alucinación.
- Longitud de contexto: no disponible, lo que impide evaluar su idoneidad para tareas que requieran ventanas extensas.
- Arquitectura y entrenamiento no documentados en este repositorio: para detalles técnicos es necesario consultar el modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini-GGUF
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini
