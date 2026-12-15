# authentrics/ztom-gemma3-1b-recovery

## Resumen

`authentrics/ztom-gemma3-1b-recovery` es un repositorio de Hugging Face que documenta un experimento de recuperación de capacidad sobre el modelo base `google/gemma-3-1b-it`. No contiene un checkpoint redistribuido: la model card explica que se trata de una demostración reproducible de ZTOM (Zero-Training Optimization Method), una técnica de optimización sin gradiente del SDK de Authentrics que restaura una capacidad degradada por fine-tuning secuencial (catastrophic forgetting) sin reentrenar desde cero.

El problema que aborda es el de la interferencia de tareas: tras un fine-tuning secuencial, el modelo pierde precisión en su tarea original. ZTOM optimiza el modelo frente a una función de pérdida `Callable[[output], float]` sin usar backpropagation ni reentrenamiento completo. El análisis se ejecuta localmente (el SDK es un wheel de Python sobre un núcleo en C++), y solo se intercambian metadatos del proyecto con los servidores de Authentrics, nunca los pesos.

Su relevancia es metodológica más que de rendimiento: muestra un flujo de auditoría y mantenimiento de checkpoints (drift de parámetros y comportamiento, eliminación de datos conforme sin reentrenamiento, optimización guiada por pérdida) aplicable a modelos pequeños como Gemma 3 1B. El repositorio tiene 0 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base: `google/gemma-3-1b-it`) |
| Parametros totales | No disponible en la informacion proporcionada (el nombre del base model indica ~1B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | gemma |
| Formato de pesos | No se redistribuyen pesos en este repositorio; el checkpoint recuperado se reproduce localmente con el SDK |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del modelo; el objeto de análisis es el checkpoint de `google/gemma-3-1b-it`, un modelo de generacion de texto de la familia Gemma 3. La model card se centra en el procedimiento ZTOM: optimizacion de un modelo frente a una funcion de perdida arbitraria `Callable[[output], float]` sin backpropagation ni reentrenamiento. El escenario documentado es la recuperacion de una capacidad perdida tras un fine-tuning secuencial que provoco interferencia de tareas y degradacion de precision.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Tampoco se detallan innovaciones como decodificacion especulativa o atencion lineal. La innovacion destacable es el propio metodo ZTOM: optimizacion sin gradiente para restaurar comportamiento sin reentrenar desde cero, ejecutada localmente con el SDK `authentrics` (v0.35.1) sobre Python 3.11-3.13 en Linux x86_64.

## Capacidades

- Generacion de texto (pipeline `text-generation` segun los metadatos del repositorio).
- Recuperacion de capacidad degradada por fine-tuning secuencial mediante optimizacion sin gradiente (ZTOM).
- Auditoria de checkpoints: analisis de drift de parametros y de comportamiento.
- Eliminacion conforme de datos sin reentrenamiento completo (segun la descripcion del SDK).
- Optimizacion guiada por perdida sin backpropagation.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Recuperacion tras fine-tuning secuencial: cuando un pipeline de ajuste encadenado degrada la precision del modelo en su tarea original, ZTOM optimiza el checkpoint frente a una funcion de perdida que mide esa tarea sin reentrenar desde cero, reduciendo el coste frente a un fine-tuning completo.
- Auditoria de checkpoints en MLOps: analizar drift de parametros y comportamiento entre versiones de un modelo antes de promoverlo a produccion, usando el SDK localmente para que los pesos no salgan de la maquina.
- Eliminacion conforme de datos: retirar el efecto de datos concretos del modelo sin reentrenamiento completo, util en escenarios de cumplimiento o solicitudes de borrado.
- Investigacion sobre catastrophic forgetting: reproducir el experimento documentado con el notebook publico para estudiar interferencia de tareas en modelos de ~1B y validar tecnicas de recuperacion.
- Prototipado en hardware local: al ejecutarse el analisis en local y sobre un modelo de ~1B, es viable en estaciones de trabajo sin GPU de datacenter, lo que facilita iterar sobre funciones de perdida.
- Integracion en CI: usar `AUTHRX_API_KEY` en entornos no interactivos para lanzar analisis de checkpoints de forma automatizada como paso de validacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de un modelo base de ~1B, es previsible que quepa en GPUs de consumo, pero no se aportan cifras.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en consumer GPU: no confirmado en la informacion disponible.
- Opciones de despliegue: el analisis se ejecuta con el SDK `authentrics` (wheel de Python sobre nucleo C++, Linux x86_64, Python 3.11-3.13). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye comparativas con otros modelos ni resultados de rendimiento que permitan establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El repositorio no redistribuye el checkpoint recuperado; solo documenta el resultado y el procedimiento de reproduccion. No es un modelo listo para descargar y usar directamente.
- La licencia es `gemma`, con las restricciones de uso que impone la Gemma Terms of Use; conviene revisarlas antes de un uso comercial.
- El SDK requiere una API key de Authentrics y el intercambio de metadatos del proyecto con sus servidores (nunca los pesos); esto implica una dependencia de un servicio externo.
- Compatibilidad del SDK limitada a Linux x86_64 y Python 3.11-3.13.
- No hay datos publicados de benchmarks ni de evaluacion de sesgos o de riesgo de alucinacion en la informacion disponible.
- El repositorio tiene 0 descargas y 1 like, por lo que no hay evidencia de uso comunitario ni validacion independiente.
- No se especifican idiomas soportados ni longitud de contexto en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/authentrics/ztom-gemma3-1b-recovery
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- App y API keys: https://app.authentrics.ai/
- Documentacion y referencia de API: https://app.authentrics.ai/docs
- Ejemplos y guia de usuario: https://github.com/Authentrics-ai/authentrics-analysis-examples
- Notebook de reproduccion: https://github.com/Authentrics-ai/authentrics-analysis-examples/blob/main/hf_legal_understanding.ipynb
- Contacto: info@authentrics.ai
