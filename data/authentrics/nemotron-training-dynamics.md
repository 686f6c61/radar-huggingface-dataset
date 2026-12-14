# authentrics/nemotron-training-dynamics

## Resumen

`authentrics/nemotron-training-dynamics` no es un modelo de lenguaje entrenado para generar texto, sino un artefacto de demostración publicado por Authentrics que documenta un análisis de dinámica de entrenamiento sobre la línea de checkpoints de NVIDIA Nemotron Cascade 8B. El repositorio recoge los resultados de auditar la deriva de parámetros y de activaciones entre checkpoints secuenciales del modelo base `nvidia/Nemotron-Cascade-8B-Intermediate-ckpts`, con el objetivo de identificar qué cambió, dónde y cuándo durante el entrenamiento.

La relevancia es metodológica: Authentrics comercializa una librería de análisis de redes neuronales (wheel de Python sobre un núcleo en C++) que ejecuta el cómputo en local, sin enviar pesos a servidores externos, y que además ofrece eliminación de datos conforme sin reentrenamiento completo y optimización guiada por pérdida sin retropropagación. Este repositorio sirve como caso reproducible de dos de sus primitivas, `static_analysis` y `activation_analysis`, aplicadas a un modelo de 8B parámetros.

Es importante subrayar que el autor declara explícitamente que no se publican pesos derivados: solo se distribuyen el código y las salidas del análisis (JSON y paneles Plotly HTML). El pipeline declarado es `text-generation` y la librería `transformers` porque el artefacto hereda la etiqueta del modelo base, no porque contenga un generador de texto funcional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica al artefacto (analisis de checkpoints); el modelo base es NVIDIA Nemotron Cascade 8B, arquitectura no detallada en la informacion disponible |
| Parametros totales | No disponible para el artefacto; el modelo base se denomina 8B |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other (sin terminos concretos publicados en la model card) |
| Formato de pesos | No se publican pesos; las salidas del analisis son JSON y HTML (Plotly) |

## Arquitectura y entrenamiento

El artefacto no define una arquitectura propia: es una coleccion de resultados de analisis sobre la familia de checkpoints Nemotron Cascade 8B de NVIDIA. La herramienta empleada, Authentrics, se describe como una libreria de analisis de redes neuronales de alto rendimiento implementada como wheel de Python sobre un nucleo en C++, compatible con Python 3.11 a 3.13 en Linux x86_64. Su modo de ejecucion es local: solo se intercambian metadatos de proyecto (nombres y descripciones) con los servidores de Authentrics, nunca los pesos.

El analisis se organiza en dos componentes. `static_analysis` audita la deriva de parametros entre pares de checkpoints secuenciales, lo que permite localizar capas o tensores que cambian de forma anomala a lo largo del entrenamiento. `activation_analysis` detecta deriva de comportamiento en activaciones intermedias, es decir, cambios funcionales que pueden no reflejarse de forma evidente en los pesos. No se detallan en la informacion disponible el volumen de tokens, la composicion del dataset ni si el modelo base uso RLHF o DPO; tampoco se describe ninguna innovacion de decodificacion, atencion o arquitectura por parte de este artefacto.

## Capacidades

- Auditoria de deriva de parametros entre checkpoints consecutivos mediante `static_analysis`.
- Deteccion de deriva de comportamiento en activaciones intermedias mediante `activation_analysis`.
- Generacion de informes en JSON y paneles interactivos Plotly HTML como salida del analisis.
- Ejecucion 100 por ciento local del computo de analisis, con solo metadatos enviados al servidor.
- Uso no interactivo en CI mediante la variable de entorno `AUTHRX_API_KEY`.
- No es un modelo generativo utilizable: no se publican pesos ni se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling, agentes o multilingueismo.

## Casos de uso

- Auditoria de checkpoints intermedios: aplicar `static_analysis` a pares de checkpoints de un entrenamiento propio para identificar en que etapa se producen cambios anomalos de parametros y correlacionarlos con eventos del pipeline de datos.
- Deteccion temprana de degradacion funcional: usar `activation_analysis` sobre activaciones intermedias para detectar deriva de comportamiento antes de que se manifieste en las metricas de evaluacion finales.
- Reproduccion de resultados publicados: clonar el repositorio de experimentos, instalar el SDK y regenerar las salidas JSON y HTML de `output/nemotron_cascade/` para verificar la metodologia antes de adoptarla.
- Integracion en CI/CD de entrenamiento: automatizar la ejecucion del analisis con `AUTHRX_API_KEY` en cada nueva version de checkpoint y bloquear promociones cuando la deriva supere umbrales definidos.
- Evaluacion de proveedores de herramientas de analisis: comparar el enfoque de Authentrics con alternativas de interpretabilidad y auditoria antes de comprometerse con una plataforma, usando este caso publico como referencia concreta.
- Formacion interna en ingenieria de modelos: emplear el walkthrough como material didactico para explicar la diferencia entre deriva de parametros y deriva de activaciones en un entrenamiento real de 8B parametros.
- Cumplimiento y trazabilidad: documentar con artefactos reproducibles el historial de cambios de un modelo antes de su despliegue, apoyandose en las salidas versionadas del analisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas de ningun tipo, y el artefacto no es un modelo evaluable en esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el artefacto no contiene pesos desplegables.
- VRAM para ejecutar el analisis: no disponible en la informacion proporcionada; depende de los checkpoints analizados y de la configuracion del SDK.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Plataforma soportada: Linux x86_64, Python 3.11 a 3.13, segun la model card.
- Opciones de despliegue: instalacion via `pip install authentrics`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no hay pesos que servir.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Herramienta | Enfoque | Ejecucion local | Pesos publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Authentrics (este artefacto) | Deriva de parametros y activaciones entre checkpoints | Si, solo metadatos al servidor | No | other | SDK publico en PyPI, demo reproducible |
| Captum | Atribucion e interpretabilidad de caracteristicas | Si | No aplica | BSD-3-Clause | Open source |
| NetDissect | Analisis de unidades y representaciones internas | Si | No aplica | Codigo de investigacion | Repositorio academico |
| Model diffing generico (diff de tensores) | Comparacion directa de pesos entre checkpoints | Si | No aplica | Variable | Scripts ad hoc |

La comparativa es aproximada: no se dispone de datos publicados de rendimiento que permitan contrastar estas herramientas de forma cuantitativa, y las alternativas citadas cubren funciones parcialmente solapadas.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no puede usarse para inferencia, fine-tuning ni despliegue como modelo de lenguaje.
- La licencia figura como `other` sin terminos concretos publicados; es imprescindible contactar con el autor antes de cualquier uso comercial.
- El analisis requiere una clave de API de Authentrics, lo que introduce una dependencia de servicio aunque el computo sea local.
- Solo se soportan Linux x86_64 y Python 3.11 a 3.13; no se documenta soporte para macOS, Windows nativo ni otras versiones de Python.
- El artefacto tiene cero descargas y cero likes en el momento de la consulta, sin validacion externa de la comunidad.
- No se detallan sesgos, tasas de alucinacion ni limitaciones idiomaticas porque el artefacto no genera texto; cualquier evaluacion de ese tipo debe dirigirse al modelo base de NVIDIA.
- Los resultados de deriva dependen de la seleccion de checkpoints y de los umbrales configurados; no se publican valores de referencia para calibrar dichos umbrales.
- La fecha de creacion del repositorio (2026-09-16) y la version del SDK (v0.35.1) indican un ecosistema joven, con riesgo de cambios de API.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/authentrics/nemotron-training-dynamics
- Modelo base: https://huggingface.co/nvidia/Nemotron-Cascade-8B-Intermediate-ckpts
- Repositorio de experimentos: https://github.com/Authentrics-ai/authentrics-model-analysis-experiments
- Ejemplos y guia de usuario: https://github.com/Authentrics-ai/authentrics-analysis-examples
- Aplicacion y claves de API: https://app.authentrics.ai/
- Documentacion y referencia de API: https://app.authentrics.ai/docs
- Contacto: info@authentrics.ai
