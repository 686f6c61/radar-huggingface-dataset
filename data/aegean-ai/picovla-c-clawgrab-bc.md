# aegean-ai/picovla-c-clawgrab-bc

## Resumen

PicoVLA-C (variante `clawgrab-bc`) es un modelo de vision-language-action (VLA) desarrollado por aegean-ai, entrenado mediante clonacion de comportamiento (behavioral cloning) con un experto de acciones basado en flow matching. Su proposito es predecir secuencias de 8 acciones expertas del entorno ClawGrab a partir de observaciones, actuando como politica de control para una tarea robotica concreta. El modelo forma parte de la serie PicoVLA-C documentada en una pagina de libro/curso de aegean.ai dedicada a VLA.

Con 1.056.547 parametros totales, es un modelo extremadamente pequeno orientado a investigacion y ensenanza de politicas VLA, no a generacion de texto generica. Su relevancia actual radica en que demuestra un pipeline completo de entrenamiento por imitacion con flow matching en un presupuesto minimo (8000 pasos, 966 segundos de entrenamiento) y con licencia Apache 2.0.

No hay informacion disponible sobre arquitectura interna detallada, ventana de contexto, cuantizaciones ni idiomas en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA con experto de acciones por flow matching (detalles internos no disponibles) |
| Parametros totales | 1.056.547 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se entrena por clonacion de comportamiento sobre chunks de 8 acciones expertas del entorno ClawGrab, empleando un experto de acciones con flow matching. La configuracion de entrenamiento documentada es: batch de 512, horizonte de 8, 8000 pasos, sobre el dataset `aegean-ai/clawgrab-operator-demos@v5`. El entrenamiento completo reporta una perdida final de 0.0323 en 966 segundos.

No se proporciona informacion sobre la composicion del dataset (numero de demostraciones, tokens, modalidades de entrada), ni sobre el backbone de vision o lenguaje, ni sobre tecnicas de regularizacion, RLHF o DPO. Tampoco se detalla la innovacion concreta del experto de flow matching mas alla de su uso para modelar la distribucion de acciones.

## Capacidades

- Prediccion de chunks de 8 acciones expertas para el entorno ClawGrab.
- Politica de control por imitacion (behavioral cloning) orientada a tareas roboticas.
- Modelado de acciones mediante flow matching.
- No hay evidencia en la informacion disponible de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, soporte de agentes, capacidades multilingues ni modos especiales como thinking o audio.

## Casos de uso

- Investigacion en VLA: servir como referencia minima reproducible para estudiar clonacion de comportamiento con flow matching en tareas de manipulacion, dado su tamano de ~1 M de parametros y su receta de entrenamiento documentada.
- Docencia y formacion: acompanar la pagina de curso de aegean.ai sobre PicoVLA-C para ilustrar el ciclo completo de datos de demostracion, entrenamiento y evaluacion de una politica VLA.
- Control de un agente simulado en ClawGrab: desplegar el modelo como politica que, dada una observacion, emite un chunk de 8 acciones para ejecutar en el entorno.
- Generacion de datos sinteticos de acciones: usar las predicciones del modelo como propuestas iniciales para aumentar el dataset `clawgrab-operator-demos` en experimentos de imitacion.
- Linea base de comparacion: emplear este checkpoint como baseline de baja capacidad frente a politicas VLA mayores en estudios de escalado.
- Prototipado rapido en CPU: por su tamano reducido, permite iterar sobre pipelines de inferencia y evaluacion sin requerir GPU dedicada, aunque no se documentan requisitos concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de entrenamiento (0.0323) y el tiempo de entrenamiento (966 segundos), que no constituyen benchmarks comparativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con ~1,06 M de parametros en safetensors, el peso en fp32 seria de aproximadamente 4,2 MB, por lo que cabria en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) seria mas que suficiente, pero no hay datos oficiales.
- Cabe en GPU consumer: si, por el reducido numero de parametros, aunque no se documenta el entorno de ejecucion.
- Opciones de despliegue: no disponible; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors sugiere carga via PyTorch/Transformers, sin confirmacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (VLA para ClawGrab) ni datos de rendimiento que permitan una comparativa rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero al ser una politica de imitacion puede generalizar mal fuera de la distribucion de las demostraciones de ClawGrab.
- Limitaciones de contexto o idioma: no disponible; el modelo no declara idiomas ni ventana de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; no se documentan restricciones adicionales.
- Caveats para produccion: el modelo esta especializado en un unico entorno (ClawGrab) y en chunks de 8 acciones; no hay informacion sobre robustez, evaluacion en entorno real ni metricas de exito de tarea. La ausencia de pipeline declarado en el Hub y de documentacion de arquitectura limita su uso fuera de investigacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aegean-ai/picovla-c-clawgrab-bc
- Pagina de libro/curso: https://aegean.ai/aiml-common/lectures/vla/picovla-c
- Dataset de demostraciones: aegean-ai/clawgrab-operator-demos@v5 (referenciado en la model card; sin URL directa en la informacion disponible)
