# Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-Cyber-OpenVINO

## Resumen

K2-Horizon-4x0.9B-MoE-Cyber-OpenVINO es la distribución en formato OpenVINO IR del modelo K2-Horizon-4x0.9B-MoE-Cyber, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con cuatro expertos de aproximadamente 0,9B parámetros cada uno. El autor original es Lucasgitguy-co, y esta variante ha sido exportada con optimum-intel y comprimida con NNCF mediante la herramienta lvw-calibrate. Su propósito es permitir la inferencia en hardware Intel (CPU, GPU y NPU) y en CPUs de Apple silicon sin necesidad de GPUs dedicadas.

El modelo base emplea un router softmax top-k sobre expertos SwiGLU, un esquema idéntico al de Mixtral, lo que permitió reutilizar el exportador de Mixtral dentro de optimum-intel ante la ausencia de soporte nativo para la arquitectura `k2_horizon`. La diferencia máxima de logits frente al código original es de 0,00003, lo que indica una fidelidad numérica muy alta en la conversión.

La relevancia de esta ficha radica en que ofrece dos niveles de compresión listos para producción: pesos int8 (2934 MiB) y pesos int4 con calibración AWQ y estimación de escala sobre wikitext2 (1619 MiB), lo que facilita el despliegue en entornos con recursos limitados. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con router softmax top-k y expertos SwiGLU, tipo transformer |
| Parametros totales | 4 expertos x ~0,9B (aproximadamente 3,6B en total; no confirmado de forma explicita) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (pesos) e int4 (pesos, NNCF awq + scale-estimation con calibracion wikitext2) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (carpetas `int8/` e `int4/`), exportado con optimum-intel |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts: cuatro expertos de aproximadamente 0,9B parámetros cada uno, combinados mediante un router softmax top-k sobre expertos SwiGLU. Esta estructura es equivalente a la de Mixtral, lo que permitió al autor realizar la exportación a OpenVINO reutilizando el soporte de Mixtral de optimum-intel, renombrando los tensores del modelo original. La verificación numérica reportada (diferencia máxima de logits de 0,00003 frente al código original) confirma que la conversión preserva el comportamiento del modelo.

El repositorio incluye una carpeta `training/` que documenta cómo se entrenó el modelo y cómo ajustarlo finamente, así como una carpeta `calibration/` con el conjunto de calibración, el conjunto de validación (held-out), los resultados y los comandos empleados para generar las cuantizaciones dinámicas GGUF. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización int4 se realizó con NNCF aplicando AWQ y estimación de escala sobre wikitext2, una innovación relevante para preservar la calidad en precisión reducida.

## Capacidades

- Generación de texto autoregresiva mediante el pipeline `OVModelForCausalLM` de optimum-intel.
- Razonamiento y generación de contenido en el ámbito de ciberseguridad, según indica el sufijo "Cyber" del nombre del modelo base (no se detallan capacidades específicas en la información disponible).
- Ejecución en CPU, GPU y NPU de Intel, así como en CPUs de Apple silicon, gracias al backend OpenVINO.
- Dos niveles de compresión (int8 e int4) para adaptar el consumo de memoria al hardware disponible.
- Compatibilidad con el ecosistema Transformers a través de optimum-intel y el tokenizador original del modelo base.
- No se dispone de información sobre soporte de tool calling, agentes, capacidades multilingües, modo thinking, visión o audio.

## Casos de uso

- Despliegue en equipos de sobremesa con CPU Intel: la versión int4 (1619 MiB) permite ejecutar el modelo en portátiles y estaciones de trabajo sin GPU dedicada, usando OpenVINO Runtime para inferencia local de bajo consumo.
- Inferencia en NPU Intel: los equipos con NPU integrada (por ejemplo, Intel Core Ultra) pueden ejecutar la versión int8 o int4 aprovechando la aceleración del backend OpenVINO, útil para asistentes locales siempre activos.
- Procesamiento de texto en el borde (edge computing): el tamaño reducido de la cuantización int4 facilita el despliegue en dispositivos con memoria limitada para tareas de clasificación o generación de texto breve.
- Prototipado rápido en Apple silicon: la versión OpenVINO IR puede ejecutarse en CPUs de Apple, lo que permite a desarrolladores de macOS probar el modelo sin infraestructura adicional.
- Análisis de contenido relacionado con ciberseguridad: dado el enfoque temático del modelo base, puede emplearse para generar resúmenes o asistencia en tareas de documentación de seguridad, siempre con validación humana.
- Evaluación comparativa de cuantizaciones: la presencia de las carpetas `calibration/` con conjuntos de validación y resultados permite reproducir y comparar el impacto de int8 frente a int4 en la calidad de salida.
- Integración en pipelines con optimum-intel: al seguir la API de `OVModelForCausalLM`, el modelo puede incorporarse en aplicaciones Python existentes que ya usan Transformers y OpenVINO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es la diferencia máxima de logits de 0,00003 entre la exportación OpenVINO y el código original del modelo, que mide fidelidad de la conversión, no calidad de la tarea.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 2934 MiB para la variante int8 y 1619 MiB para la variante int4 (tamaños de carpeta reportados en la model card).
- GPU recomendadas: no se especifican modelos concretos; el backend OpenVINO soporta GPU Intel integradas y dedicadas (por ejemplo, Intel Arc). No hay datos sobre compatibilidad con A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en términos de memoria, la variante int4 (1,6 GB) cabe en cualquier GPU con al menos 2 GB de VRAM, aunque el soporte está orientado a hardware Intel.
- Opciones de despliegue: OpenVINO Runtime, optimum-intel (`OVModelForCausalLM`), NNCF para la compresión. No se menciona soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| K2-Horizon-4x0.9B-MoE-Cyber-OpenVINO | 4 x ~0,9B (MoE) | no disponible | OpenVINO IR int8/int4 | Apache 2.0 | Optimizado para Intel CPU/GPU/NPU |
| K2-Horizon-4x0.9B-MoE-Cyber (base) | 4 x ~0,9B (MoE) | no disponible | safetensors (presumiblemente) | Apache 2.0 | Modelo original sin cuantizar |
| Mixtral-8x7B | 8 x 7B (MoE) | 32k (tipico) | safetensors, GGUF | Apache 2.0 | Mucho mayor; misma familia de router top-k |
| Modelos densos ~3B | ~3B | variable | multiples | variable | Menor eficiencia por token activo que un MoE |

La comparación con Mixtral-8x7B es pertinente por compartir el esquema de router softmax top-k sobre expertos SwiGLU, aunque la escala es muy distinta. No se dispone de datos de rendimiento comparativo para establecer diferencias de calidad.

## Limitaciones y advertencias

- No se dispone de información sobre sesgos conocidos del modelo base ni sobre su comportamiento en dominios sensibles.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay evaluaciones publicadas que lo cuantifiquen.
- No se especifican los idiomas soportados, por lo que no puede garantizarse un rendimiento adecuado en castellano u otros idiomas.
- La longitud de contexto no está documentada, lo que impide planificar aplicaciones que requieran ventanas largas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el modelo ni sobre los datos de entrenamiento.
- El modelo está etiquetado como "Cyber"; su uso en tareas de seguridad ofensiva debe evaluarse con cautela y con supervisión humana.
- La exportación depende de un renombrado de tensores a nombres de Mixtral; cambios futuros en optimum-intel podrían requerir ajustes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- No hay información sobre el pipeline de la tarea (`pipeline: no disponible`), lo que puede complicar la integración automática en algunas herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-Cyber-OpenVINO
- Modelo base: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-Cyber
- Herramienta de calibración lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
- optimum-intel (documentación): no disponible en la información proporcionada
- NNCF (Neural Network Compression Framework): no disponible en la información proporcionada
