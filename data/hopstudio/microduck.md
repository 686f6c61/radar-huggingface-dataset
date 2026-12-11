# HOPStudio/microduck

## Resumen

Microduck es un modelo publicado en Hugging Face por el usuario HOPStudio bajo licencia MIT. El repositorio, de 1,1 GB, contiene pesos en formato ONNX, lo que indica que está pensado para inferencia mediante el runtime de ONNX o integraciones compatibles (ONNX Runtime, transformers.js, etc.). La model card publicada es prácticamente vacía: solo declara la licencia MIT, sin descripción, arquitectura, datos de entrenamiento ni idiomas.

No se dispone de información sobre el número de parámetros, la longitud de contexto, la composición del dataset ni los objetivos de entrenamiento. El nombre ("microduck") sugiere un modelo de tamaño reducido, coherente con un repositorio de 1,1 GB en ONNX, pero se trata de una inferencia a partir del nombre y del tamaño del artefacto, no de un dato confirmado por el autor.

Por tanto, esta ficha recoge únicamente los datos verificables del repositorio y marca explícitamente como "no disponible" todo aquello que la model card no documenta. Cualquier evaluación de idoneidad para producción debería posponerse hasta que el autor publique especificaciones o hasta realizar una inspección directa de los ficheros ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en ONNX; el nivel de cuantizacion no se especifica) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No disponible. La model card no describe la arquitectura (transformer, MoE, SSM u otra), ni el número de tokens de entrenamiento, ni la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. El único dato técnico objetivo es el formato de distribución: pesos en ONNX, lo que facilita el despliegue en entornos con ONNX Runtime y en navegador mediante transformers.js, pero no aporta información sobre el diseño interno del modelo.

Tampoco se documentan innovaciones técnicas (decodificación especulativa, atención lineal, cuantización agresiva, destilación, etc.). El tamaño del repositorio (1,1 GB) es compatible con un modelo pequeño o con un modelo de tamaño medio cuantizado, pero sin los ficheros de configuración publicados no es posible determinarlo con rigor.

## Capacidades

- No se documentan capacidades específicas en la model card.
- Generación de texto: no confirmada.
- Razonamiento, código y matemáticas: no confirmados.
- Tool calling / function calling: no confirmado.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no confirmadas (idiomas no disponibles).
- Capacidades especiales (modo thinking, visión, audio): no documentadas.

## Casos de uso

Dado que no se han publicado especificaciones ni evaluaciones, no es posible recomendar casos de uso concretos con garantías. Los siguientes escenarios son hipótesis de trabajo que requerirían validación previa con el propio modelo:

- Prototipado local en navegador: al distribuirse en ONNX, podría cargarse con transformers.js u ONNX Runtime Web para demos de inferencia en cliente, siempre que el tamaño final y el rendimiento lo permitan.
- Pruebas de integración en pipelines ONNX: útil como artefacto de prueba para validar tooling de despliegue (conversión, cuantización, perfilado) sin depender de pesos en safetensors.
- Experimentación académica con modelos pequeños: si el tamaño real es reducido, podría servir para estudiar comportamiento de modelos compactos en tareas acotadas.
- Evaluación comparativa de runtimes: útil para medir latencia de ONNX Runtime frente a otros backends con un modelo de licencia permisiva.
- Fines educativos: ejemplo de publicación de un modelo en formato ONNX con licencia MIT para estudiar el flujo de subida y distribución en Hugging Face.
- Base para fine-tuning experimental: solo si se confirma que los pesos son entrenables y no únicamente de inferencia, lo cual no está documentado.

En ningún caso se recomienda su uso en producción sin una evaluación previa de calidad, sesgos y seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del número de parámetros y del nivel de cuantización, ambos sin documentar).
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no confirmada; el tamaño del repositorio (1,1 GB) sugiere que podría caber en GPUs de consumo con suficiente memoria, pero es una inferencia no verificada.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), transformers.js en navegador, y potencialmente otros runtimes compatibles con ONNX. No se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que estos requieren formatos distintos (GGUF, safetensors) o arquitecturas soportadas explícitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables porque se desconoce el tamaño, la arquitectura y la tarea objetivo de microduck. Sin esos datos no es posible establecer una comparación rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Documentación inexistente: la model card no aporta información sobre arquitectura, entrenamiento, datos ni evaluación, lo que impide auditar el modelo.
- Sesgos conocidos: no disponibles; al no documentarse el dataset, no puede evaluarse el sesgo.
- Riesgo de alucinación: no evaluado; sin benchmarks ni pruebas, no puede descartarse.
- Limitaciones de contexto e idioma: desconocidas.
- Licencia: MIT, permisiva para uso comercial, pero la licencia no cubre la calidad ni la seguridad del modelo; el usuario asume el riesgo.
- Caveat para producción: no se recomienda su despliegue en producción sin una evaluación independiente de calidad, seguridad y cumplimiento.
- Trazabilidad: sin pipeline declarado ni idiomas, la integración en sistemas existentes requiere inspección manual de los ficheros ONNX.

## Enlaces

- Hugging Face: https://huggingface.co/HOPStudio/microduck
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
