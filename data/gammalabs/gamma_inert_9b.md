# GammaLabs/Gamma_Inert_9B

## Resumen
Gamma Inert 9B es un modelo de razonamiento abierto y verificable desarrollado por Gamma Labs, diseñado para despliegue local en GPU de escritorio. El modelo tiene 9.000 millones de parámetros en arquitectura densa, con una ventana de contexto de 262.768 tokens, orientado a documentos extensos, bases de código y trazas de razonamiento multi-paso sin depender de APIs en la nube.

Actualmente se encuentra en estado "In Training", según la model card publicada en Hugging Face, con licencia Apache 2.0. Su propuesta se centra en mantener los datos en el equipo del usuario y ofrecer razonamiento paso a paso transparente, lo que lo hace relevante para equipos que evalúan alternativas abiertas de contexto largo con requisitos de privacidad.

No se dispone de información pública sobre datos de entrenamiento, benchmarks, formatos de pesos publicados ni cuantizaciones disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida, 9.0B densa (no se especifican detalles de la arquitectura) |
| Parámetros totales | 9.0B |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 262K tokens |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento
La model card describe una "arquitectura híbrida" de 9.0B parámetros, aunque no detalla la combinación concreta de capas (atención, SSM, etc.). El tamaño está calibrado para encajar en los límites reales de memoria de GPU de consumo, maximizando el rendimiento en razonamiento dentro de esa restricción.

No se han publicado datos sobre volumen de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF/DPO) ni innovaciones técnicas como decodificación especulativa o atención lineal. El modelo figura como "In Training" en el momento de la consulta, por lo que sus pesos y capacidades podrían cambiar.

## Capacidades
- Generación de texto con énfasis en razonamiento paso a paso y verificable.
- Procesamiento de contextos largos de hasta 262K tokens (documentos, bases de código, trazas de razonamiento extensas).
- Ejecución local sin dependencia de APIs en la nube.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modos especiales (thinking, visión, audio): no disponible; la model card menciona razonamiento verificable pero no etiquetas think ni modalidades adicionales.

## Casos de uso
- Análisis de documentación extensa: un corpus de hasta 262K tokens puede cargarse íntegramente en la ventana de contexto para consultas sin fragmentación.
- Revisión de bases de código completas: permite razonar sobre repositorios de tamaño medio en una sola pasada local.
- Asistencia de depuración con trazas largas: la ventana extendida admite logs y trazas de ejecución completas junto con el código fuente.
- Razonamiento matemático paso a paso en local: útil en entornos educativos o de investigación con requisitos de privacidad.
- Prototipado de agentes de razonamiento: el enfoque en pasos transparentes facilita auditar la cadena de decisión en pipelines de prueba.
- Despliegue en estaciones de trabajo con GPU de consumo: al no requerir API externa, encaja en escenarios con datos sensibles (sanidad, legal, finanzas) en equipos individuales.
- Filtrado y resumen de contratos o expedientes largos: aprovecha la ventana de 262K tokens para documentos jurídicos extensos en local.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible; para un modelo denso de 9B en bf16 se requeriría aproximadamente entre 18 y 20 GB de VRAM (estimación orientativa, no confirmada por el autor).
- En cuantización de 4 bits podría situarse en el rango de 5–6 GB (estimación orientativa; no hay cuantizaciones publicadas).
- GPU recomendadas: no especificadas; el autor indica "desktop GPUs" como objetivo.
- Cabe en GPU de consumo: previsiblemente sí en formatos cuantizados, pero no hay confirmación oficial.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; no se han publicado pesos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Gamma Inert 9B | 9.0B densa | 262K | Apache 2.0 | In Training |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre el rendimiento del modelo frente a otras opciones de la misma categoría.

## Limitaciones y advertencias
- Estado "In Training": el modelo puede no estar disponible para descarga ni ser estable.
- No hay pesos publicados (no se indica formato ni cuantizaciones).
- No se especifican idiomas soportados ni calidad multilingüe.
- No hay benchmarks públicos; no es posible comparar rendimiento real frente a alternativas.
- Riesgo de alucinación: inherente a modelos generativos; no hay evaluación publicada al respecto.
- Sesgos conocidos: no disponible.
- Aunque la licencia indicada es Apache 2.0 en la model card, el campo de licencia en Hugging Face aparece como no disponible; conviene verificar la licencia final al publicarse los pesos.
- El tamaño de 9B y la ventana de 262K pueden implicar costes de memoria elevados en inferencia con contexto completo.

## Enlaces
- Hugging Face: https://huggingface.co/GammaLabs/Gamma_Inert_9B
