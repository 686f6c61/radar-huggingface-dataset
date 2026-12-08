# Janniella/llm-assignment1-nope

## Resumen

`Janniella/llm-assignment1-nope` es un repositorio de Hugging Face publicado por el usuario Janniella que, según su propia model card, corresponde a una entrega de un curso sobre modelos de lenguaje. No se trata de un modelo de propósito general ni de un lanzamiento de un laboratorio, sino de un paquete de trabajo académico que contiene dos implementaciones en PyTorch (una "baseline" y una "variant") con sus pesos guardados en formato `.pt` y su código fuente asociado.

La model card indica explícitamente que se incluyen dos modelos personalizados en PyTorch, con código Python separado para cada variante, y que deben ejecutarse dentro del entorno del curso (PyTorch más dependencias de tokenizer registradas en `environment.txt`). El repositorio incluye además pruebas del estudiante en `tests/` y un `manifest.json` que debe preservarse junto con el SHA del commit enviado al Hub.

No hay información pública sobre arquitectura, número de parámetros, longitud de contexto, idiomas, licencia ni resultados de benchmarks. El tamaño del repositorio es de 0,2 GB, lo que sugiere pesos de un modelo pequeño, pero este dato no permite inferir la arquitectura ni el número de parámetros con rigor. La relevancia de esta ficha es, por tanto, documental: sirve para dejar constancia de que el artefacto existe y de qué contiene, no para evaluar capacidades de inferencia reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (los pesos son modelos PyTorch personalizados según la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `.pt` (PyTorch), con código fuente Python separado para baseline y variant |

## Arquitectura y entrenamiento

La model card describe dos modelos personalizados en PyTorch: una "baseline" y una "variant", cada uno con su propio código fuente guardado por separado en `baseline/source/` y `variant/source/`. No se especifica si son transformers, MoE, SSM o híbridos, ni se detalla el número de capas, dimensión de embeddings, cabezas de atención o vocabulario. Tampoco se indica el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF, DPO o ajuste supervisado.

El único dato técnico concreto es que el entorno de entrenamiento está registrado en `environment.txt` y que el modelo depende de PyTorch y de las dependencias de tokenizer del curso. La model card menciona que la evaluación se realiza sobre un texto externo (`EVAL_TEXT`) que se suministra por separado, lo que apunta a un flujo de evaluación cerrado dentro del curso y no a una evaluación abierta reproducible por terceros.

## Capacidades

- Generación de texto condicionada por un prompt, mediante el subcomando `generate` de `tools.py`, con control del número de tokens a generar (`--tokens`).
- Evaluación sobre texto externo mediante el subcomando `evaluate`, con soporte para dispositivo CPU (`--device cpu`).
- Ejecución en CPU, según los ejemplos de la model card.
- No se documentan capacidades de razonamiento avanzado, código, matemáticas, visión, audio ni tool calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta soporte multilingüe; los idiomas no están disponibles.

## Casos de uso

- Reproducción de una entrega académica: el paquete permite ejecutar los comandos de generación y evaluación tal como se describen en la model card, dentro del entorno del curso, para verificar el comportamiento de baseline y variant.
- Comparación baseline frente a variant: al mantener código fuente separado para cada variante, se pueden lanzar ambos modelos con el mismo prompt y el mismo número de tokens y contrastar las salidas de forma controlada.
- Pruebas de integración del entorno: los tests en `tests/` permiten validar que las dependencias de PyTorch y tokenizer están correctamente instaladas antes de ejecutar inferencia.
- Auditoría de reproducibilidad: la conservación de `manifest.json` y del SHA del commit del Hub permite trazar qué versión exacta del código y de los pesos se evaluó.
- Docencia y estudio de implementaciones PyTorch: el código fuente separado sirve como material para analizar cómo se estructura un modelo de lenguaje mínimo en PyTorch.
- Verificación de evaluación con texto externo: el subcomando `evaluate` con `EVAL_TEXT` permite reproducir la métrica del curso sobre un conjunto de evaluación suministrado aparte.
- No se recomienda su uso en producción, atención al cliente, generación de código en pipelines ni ninguna aplicación real, dada la ausencia de documentación, licencia e idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (0,2 GB) incluye pesos y código, pero no permite derivar una estimación fiable.
- GPU recomendadas: no disponibles; la model card solo documenta ejecución en CPU (`--device cpu`).
- Compatibilidad con GPU de consumo: no confirmada; no se indica soporte CUDA ni requisitos de memoria.
- Opciones de despliegue: el único método documentado es la ejecución directa con `python baseline/source/tools.py` y `python variant/source/tools.py` dentro del entorno del curso. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables porque la model card no especifica arquitectura, tamaño, tarea ni métricas, y el artefacto es una entrega de curso sin documentación pública que permita situarlo frente a alternativas.

## Limitaciones y advertencias

- Ausencia total de licencia: no se puede determinar si el uso comercial está permitido; en la práctica, debe tratarse como no autorizado hasta que el autor lo aclare.
- Sin idiomas declarados: no hay garantía de comportamiento en castellano ni en ningún otro idioma.
- Sin arquitectura ni tamaño documentados: imposible estimar coste de inferencia, calidad o riesgos de alucinación de forma fundamentada.
- Riesgo de alucinación: desconocido, pero al ser un modelo pequeño de curso sin evaluación pública, la probabilidad de salidas incoherentes es alta.
- Dependencia estricta del entorno del curso: requiere PyTorch y las dependencias de tokenizer registradas en `environment.txt`; fuera de ese entorno la ejecución puede fallar.
- Advertencia de seguridad de la propia model card: solo debe ejecutarse código fuente de confianza; el paquete incluye scripts Python que se ejecutan localmente.
- Integridad del artefacto: la model card exige preservar `manifest.json` y el SHA del commit del Hub; alterarlos invalida la reproducibilidad de la entrega.
- No apto para producción: sin benchmarks, sin licencia, sin idiomas y sin documentación de API, no cumple los mínimos para un despliegue real.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Janniella/llm-assignment1-nope
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
