# dlwj/inkmorph-flow-40m

## Resumen

InkMorph Flow-40M es un modelo de investigación de flujo latente (flow matching) para la generación de vídeo a partir de imagen, especializado en transformaciones morfológicas de trazos de tinta (video-morph). Lo desarrolla el autor independiente dlwj y se publica bajo licencia Apache 2.0. El modelo resuelve la tarea de deformar progresivamente una imagen de entrada en una secuencia de vídeo, con foco en la curvatura de trazos de larga distancia.

Se trata de un modelo pequeño, de aproximadamente 35 millones de parámetros (35.041.145 según los pesos en safetensors), entrenado desde cero sobre el dataset dlwj/inkmorph-500-dataset. Su relevancia actual es limitada: el propio autor lo archiva como baseline de investigación superado por una LoRA de 7,34 millones de parámetros sobre el modelo preentrenado LTX-Video-2B, que lo superó en comparaciones pareadas humanas y automáticas (17/20 frente a 11/20 en curvatura de trazos de largo alcance, experimento EXP-070).

La ficha documenta el modelo tal como se publica, con la advertencia de que se trata de un artefacto archivado y no de un modelo recomendado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching en espacio latente (modelo de difusion generativa) |
| Parametros totales | 35.041.145 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (archivo inkmorph_flow_40m.safetensors, 133,70 MiB) |

## Arquitectura y entrenamiento

El modelo es un flow matching latente entrenado desde cero (scratch), no un ajuste fino sobre un backbone preentrenado. La model card lo describe como baseline del experimento EXP-070 y no detalla la topología interna de la red (número de capas, dimensión de los latentes, mecanismo de atención ni codificador de imagen). El entrenamiento se realizó sobre el dataset dlwj/inkmorph-500-dataset, cuya composición (número de pares imagen-vídeo, número de tokens o pasos de entrenamiento) no se especifica en la información disponible. Tampoco se documenta el uso de RLHF, DPO ni de decodificación especulativa.

El repositorio incluye, junto con los pesos, fotogramas de test sellados, previsualizaciones de ablaciones en el directorio previews/ y el informe exp070_report.json para reproducibilidad. La innovación declarada es el enfoque de flow matching aplicado a la deformación de trazos, aunque el propio autor reconoce que la aproximación desde cero es inferior a un ajuste LoRA sobre un modelo de vídeo preentrenado en la tarea de curvatura de trazos de largo alcance.

## Capacidades

- Generación de vídeo a partir de imagen (pipeline image-to-video): transforma una imagen de entrada en una secuencia animada de morfología de tinta.
- Modelado de deformación de trazos, con énfasis en la curvatura de trazos de larga distancia.
- Generación de secuencias latentes mediante flow matching.
- Idiomas declarados: inglés y chino (relevante para posibles prompts o metadatos textuales, no documentado en detalle).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión general, audio ni modo de razonamiento (thinking mode).

## Casos de uso

- Investigación en modelos generativos de vídeo: sirve como baseline reproducible para comparar flow matching desde cero frente a ajustes LoRA sobre modelos preentrenados, gracias a los fotogramas de test y al informe EXP-070 incluidos.
- Reproducción de experimentos académicos: el repositorio contiene pesos, previsualizaciones de ablaciones y el informe JSON, lo que permite replicar las comparaciones del autor.
- Estudio de morphing de trazos: útil para analizar cómo un modelo pequeño modela la curvatura de trazos de tinta en secuencias cortas, aunque con calidad inferior a la alternativa LoRA.
- Docencia y formación: modelo de 35 millones de parámetros y 133,70 MiB de pesos que puede ejecutarse en entornos con recursos limitados para ilustrar pipelines de flow matching.
- Prototipado de efectos de animación de tinta: punto de partida para experimentos de animación estilizada, siempre asumiendo la calidad limitada del baseline.
- Referencia comparativa en publicaciones: citar sus resultados (11/20 frente a 17/20) como evidencia de que los ajustes sobre modelos preentrenados superan al entrenamiento desde cero en esta tarea.

## Benchmarks y rendimiento

La información disponible solo incluye la comparación pareada del experimento EXP-070 frente a la LoRA inkmorph-ltx2b-lora-v3:

| Metrica | InkMorph Flow-40M | inkmorph-ltx2b-lora-v3 (LoRA 7,34M sobre LTX-Video-2B) |
|---|---|---|
| Comparacion pareada humano/eval (curvatura de trazos de largo alcance) | 11/20 | 17/20 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 35 millones de parámetros y pesos de 133,70 MiB, la huella de pesos es mínima y cabría en cualquier GPU de consumo, pero el consumo real depende del pipeline de vídeo y de los latentes, no documentado.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 en adelante) podría alojar los pesos; la viabilidad del pipeline completo no está documentada.
- Cabe en GPU consumer: probablemente sí por tamaño de pesos, aunque no confirmado por el autor.
- Opciones de despliegue: no disponible (no se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni Diffusers).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (EXP-070) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InkMorph Flow-40M | 35,04M | no disponible | 11/20 | Apache 2.0 | Hugging Face (archivado) |
| inkmorph-ltx2b-lora-v3 | LoRA de 7,34M sobre LTX-Video-2B | no disponible | 17/20 | no disponible en la informacion | Hugging Face |
| LTX-Video-2B (base) | ~2B | no disponible | no disponible | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Modelo archivado y superado: el autor lo marca explícitamente como baseline de investigación reemplazado por inkmorph-ltx2b-lora-v3.
- Calidad inferior en la tarea principal: 11/20 frente a 17/20 en curvatura de trazos de largo alcance en la comparación EXP-070.
- Entrenado desde cero con un dataset pequeño (inkmorph-500-dataset), lo que limita la generalización frente a modelos preentrenados.
- Idiomas limitados a inglés y chino según los metadatos; no se documenta cobertura multilingüe adicional.
- No se documentan sesgos conocidos, riesgo de alucinación específico ni comportamiento en dominios fuera de la morfología de tinta.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al tratarse de un artefacto de investigación archivado no se recomienda su uso en producción.
- Sin descargas ni likes en el momento de la consulta, y sin documentación sobre cuantizaciones, contexto o despliegue, lo que dificulta su adopción práctica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dlwj/inkmorph-flow-40m
- Modelo sucesor: https://huggingface.co/dlwj/inkmorph-ltx2b-lora-v3
- Dataset: https://huggingface.co/datasets/dlwj/inkmorph-500-dataset
- Informe del experimento: exp070_report.json (incluido en el repositorio del modelo)
