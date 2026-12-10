# ilhamfp/Pasal-gpt-oss-20b-Evidence-Format

## Resumen

Pasal-gpt-oss-20b-Evidence-Format es un adaptador LoRA (PEFT) construido sobre el modelo base openai/gpt-oss-20b, publicado por el usuario ilhamfp. No se trata de un modelo entrenado desde cero, sino de un ajuste fino de bajo rango orientado a una tarea muy concreta: la serialización de respuestas legales con un formato de citación de evidencia controlado. El adaptador está pensado para el ámbito jurídico en indonesio y se presenta como material de investigación para la competición White Circle Halo.

El adaptador se entrenó con 256 ejemplos ordenados, objetivos supervisados nativos y 32 pasos de optimización, replicando la receta de otro adaptador legal del mismo autor. Su propósito declarado es actuar como control de formato emparejado ("matched formatting control"), es decir, servir de referencia metodológica frente a un adaptador legal principal. En la evaluación reportada, el control de formato resolvió correctamente las cuatro preguntas de razonamiento nuevas en 15 de 60 observaciones de semilla de juicio.

La relevancia de esta ficha es acotada: se trata de un adaptador de nicho, con cero descargas y cero likes en el momento de la consulta, y cuyo valor es principalmente metodológico dentro de un experimento de evaluación legal. No debe confundirse con un modelo de propósito general ni con una versión mejorada del gpt-oss-20b de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer openai/gpt-oss-20b; arquitectura del adaptador no detallada |
| Parametros totales | no disponible (adaptador LoRA; el modelo base gpt-oss-20b no se detalla en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de la librería PEFT que se aplica sobre el modelo base openai/gpt-oss-20b. La model card no describe la arquitectura interna del modelo base ni la configuración exacta del adaptador (rango, alpha, módulos objetivo). El entrenamiento se realizó con 256 ejemplos ordenados y objetivos supervisados nativos, durante 32 pasos de optimización, empleando una receta LoRA que, según el autor, coincide con la de un adaptador legal emparejado. No se menciona uso de RLHF, DPO ni una fase de alineación adicional.

La innovación declarada no es arquitectónica sino metodológica: el adaptador funciona como control de formato emparejado para aislar el efecto del formato de citación de evidencia en la evaluación legal. La model card remite a un conjunto de datos de evaluación y conversaciones de entrenamiento emparejadas (PasalBench-gpt-oss-20b-Dev) para consultar la puntuación de citación exacta, los dos tribunales y las limitaciones de las fuentes.

## Capacidades

- Serialización de respuestas legales con un formato de citación de evidencia controlado.
- Generación de texto y razonamiento heredados del modelo base gpt-oss-20b.
- Respuesta a preguntas de razonamiento jurídico en indonesio (cuatro preguntas nuevas evaluadas).
- Ajuste de formato emparejado para experimentos de evaluación legal.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada (dependería del modelo base, no documentado aquí).
- Capacidades multilingües: limitadas al indonesio según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Control experimental en evaluación legal: usar el adaptador como referencia de formato emparejado para medir cuánto del rendimiento de un adaptador legal se debe al formato de citación y no al contenido jurídico.
- Serialización de respuestas con citas: transformar respuestas jurídicas ya redactadas en un formato estructurado con referencias de evidencia verificables.
- Investigación sobre formato de evidencia: comparar la puntuación de citación exacta entre este control y el adaptador legal principal sobre el mismo conjunto de preguntas.
- Reproducibilidad de experimentos: replicar la receta LoRA (256 ejemplos, 32 pasos) para estudiar la sensibilidad del ajuste fino a cambios mínimos en los datos.
- Evaluación de robustez en indonesio jurídico: someter al adaptador a las cuatro preguntas de razonamiento nuevas y analizar los fallos en las 60 observaciones de semilla de juicio.
- Docencia y metodología: ilustrar en un curso o artículo cómo se diseña un control emparejado en experimentos de ajuste fino con LoRA.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Preguntas de razonamiento nuevas resueltas correctamente | 15 de 60 observaciones de semilla de juicio (4 preguntas) |
| Puntuación de citación exacta | no disponible en la información proporcionada (remite al dataset PasalBench) |
| MMLU, HumanEval, GSM8K u otros | no disponible |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base gpt-oss-20b y del método de carga del adaptador.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: PEFT sobre el modelo base; vLLM, llama.cpp, Ollama o TGI no están documentados para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pasal-gpt-oss-20b-Evidence-Format | adaptador LoRA sobre gpt-oss-20b | no disponible | 15/60 en 4 preguntas de razonamiento | Apache 2.0 | Hugging Face (0 descargas) |
| Adaptador legal emparejado del mismo autor | adaptador LoRA sobre gpt-oss-20b | no disponible | no disponible | no disponible | no disponible |
| openai/gpt-oss-20b (modelo base) | no disponible en esta ficha | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Adaptador de nicho: cero descargas y cero likes en el momento de la consulta; sin validación externa conocida.
- Entrenamiento muy reducido: 256 ejemplos y 32 pasos de optimización, lo que limita la generalización.
- Rendimiento bajo en la propia evaluación del autor: 15 de 60 observaciones correctas en cuatro preguntas de razonamiento.
- Idioma restringido al indonesio; no se documenta soporte para castellano ni otros idiomas.
- Riesgo de alucinación jurídica: al ser un adaptador de formato sobre un modelo base, las citas pueden ser incorrectas si las fuentes no están verificadas.
- Dependencia del modelo base: cualquier limitación de openai/gpt-oss-20b se hereda y no se detalla aquí.
- Licencia Apache 2.0 declarada, pero conviene verificar las condiciones del modelo base antes de un uso comercial.
- Uso previsto de investigación y control experimental; no se recomienda en producción sin evaluación adicional.
- La model card remite a limitaciones de las fuentes que no se detallan en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilhamfp/Pasal-gpt-oss-20b-Evidence-Format
- Dataset de evaluación y conversaciones emparejadas: https://huggingface.co/datasets/ilhamfp/PasalBench-gpt-oss-20b-Dev/tree/main/matched-control
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
