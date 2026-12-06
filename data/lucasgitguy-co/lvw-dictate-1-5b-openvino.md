# Lucasgitguy-co/LvW-Dictate-1.5B-OpenVINO

## Resumen

LvW-Dictate-1.5B-OpenVINO es la version compilada y cuantizada del modelo base LvW-Dictate-1.5B, publicada por el usuario Lucasgitguy-co. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue: el modelo original exportado al formato OpenVINO IR mediante optimum-intel y comprimido con NNCF a traves de la herramienta lvw-calibrate. Su proposito es permitir la inferencia del modelo base en hardware Intel (CPU, GPU y NPU) y en CPUs de Apple silicon, sin necesidad de GPU dedicada.

El modelo base emplea una arquitectura denominada K2-Horizon, que segun la model card es tensorialmente equivalente a Llama cuando es densa, lo que permitio el export forzando `model_type: llama` en la configuracion. El repositorio incluye dos variantes de cuantizacion: int8 (1041 MiB) e int4 (636 MiB, con AWQ y estimacion de escala calibrada sobre wikitext2). El tamano del repositorio completo es de 1,7 GB.

La relevancia de esta publicacion es practica: facilita ejecutar un modelo de 1.5B parametros en equipos sin GPU NVIDIA, algo util para prototipado local, despliegue en portatiles y entornos de borde. La informacion publicada es, sin embargo, muy escasa: no hay detalles sobre el entrenamiento, los datos, los idiomas ni los benchmarks del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | K2-Horizon (equivalente tensorial a Llama en variante densa) |
| Parametros totales | 1.5B (segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (pesos int8); int4 (pesos int4 con NNCF AWQ y estimacion de escala) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (subcarpetas `int8/` e `int4/`) |

## Arquitectura y entrenamiento

El modelo base LvW-Dictate-1.5B usa una arquitectura llamada K2-Horizon. La model card de esta version OpenVINO afirma que, en su variante densa, K2-Horizon es "tensor por tensor" identica a Llama: la implementacion original y la vista Llama producen logits identicos. Por ese motivo, la exportacion con optimum-intel se realizo sobre una copia de la configuracion con `model_type: llama`, ya que optimum-intel no reconoce el tipo `k2_horizon`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO u otras tecnicas de alineamiento. Tampoco se detalla ninguna innovacion tecnica mas alla de la equivalencia con Llama. La compresion de esta version OpenVINO se realizo con NNCF: la variante int4 emplea cuantizacion AWQ con estimacion de escala y calibracion sobre wikitext2.

## Capacidades

- Generacion de texto autoregresiva como modelo causal de lenguaje (capacidad implicita en la arquitectura, no documentada explicitamente).
- Inferencia en CPU, GPU y NPU de Intel, y en CPU de Apple silicon, gracias al formato OpenVINO.
- Dos niveles de cuantizacion para ajustar el equilibrio entre precision y huella de memoria.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se mencionan etiquetas think ni modo de pensamiento.

## Casos de uso

- Prototipado local sin GPU: cargar la variante int4 (636 MiB) en un portatil con CPU Intel para experimentar con generacion de texto sin depender de servicios en la nube.
- Despliegue en equipos de borde: ejecutar el modelo en dispositivos con NPU Intel, donde el formato OpenVINO IR aprovecha aceleracion dedicada con bajo consumo.
- Aplicaciones de dictado o transcripcion asistida: dado el nombre "Dictate" del modelo base, puede integrarse en flujos de post-procesado de texto dictado, aunque esta capacidad no esta documentada.
- Pruebas de integracion con optimum-intel: servir como referencia para validar pipelines de exportacion y cuantizacion NNCF en proyectos propios.
- Demos y entornos educativos: el tamano reducido y la licencia Apache 2.0 facilitan su inclusion en cuadernos y tutoriales sobre cuantizacion.
- Filtrado o clasificacion de texto ligera: usar el modelo en tareas de baja latencia sobre CPU donde un modelo mayor no es viable.
- Evaluacion comparativa de cuantizaciones: comparar la calidad de salida entre int8 e int4 sobre el mismo modelo base para decidir el compromiso adecuado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 1,04 GiB para la variante int8 y 636 MiB para int4 (tamanos de carpeta indicados en la model card), mas overhead de runtime.
- GPU recomendadas: GPUs integradas o dedicadas de Intel con soporte OpenVINO; tambien CPUs Intel y NPU Intel.
- Cabe en GPU de consumo: si, en cualquier GPU Intel compatible con OpenVINO; no se documenta soporte para GPU NVIDIA.
- CPUs de Apple silicon: soportadas segun la model card.
- Opciones de despliegue: OpenVINO Runtime a traves de `OVModelForCausalLM` de optimum-intel; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LvW-Dictate-1.5B-OpenVINO | 1.5B | no disponible | OpenVINO IR (int8/int4) | Apache 2.0 | Optimizado para hardware Intel |
| LvW-Dictate-1.5B (base) | 1.5B | no disponible | no disponible | Apache 2.0 | Modelo original sin cuantizar |
| Alternativas de ~1.5B en formato GGUF/ONNX | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa de rendimiento con modelos de la misma categoria.

## Limitaciones y advertencias

- La informacion publicada es minima: no hay datos de entrenamiento, idiomas, contexto ni evaluaciones, lo que impide valorar su calidad real.
- La cuantizacion int4 puede degradar la calidad de las respuestas frente a int8 o al modelo original; no se aportan metricas de esa perdida.
- El modelo base tiene 1.5B parametros, por lo que su capacidad de razonamiento y conocimiento factual sera limitada en comparacion con modelos mayores.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documenta ningun mecanismo de mitigacion.
- Sesgos conocidos: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso o validacion por parte de la comunidad.
- El uso de `model_type: llama` como sustituto de `k2_horizon` es una solucion de exportacion; cambios futuros en optimum-intel podrian afectar la compatibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-Dictate-1.5B-OpenVINO
- Modelo base: https://huggingface.co/Lucasgitguy-co/LvW-Dictate-1.5B
- Herramienta de calibracion lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
