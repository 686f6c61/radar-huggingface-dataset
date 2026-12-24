# flocto/pylingualplusplus-compact

## Resumen

PyLingual++ compact es un conjunto de dos exportaciones de inferencia experimental en PyTorch desarrolladas por el usuario flocto para cubrir el mecanismo de respaldo (SSA fallback) del proyecto PyLingual++, una herramienta de decompilación de bytecode de CPython. No se trata de checkpoints oficiales de PyLingual ni de pipelines estándar de Transformers: son modelos auxiliares que se ejecutan en CPU y se distribuyen junto con la aplicación, no a través del Hub.

El repositorio contiene dos artefactos: un clasificador de fronteras de sentencias basado en LSTM bidireccional (`boundary-v2-lstm.pt`, 3.140.312 bytes, 12 épocas) y un traductor de sentencias con encoder LSTM y decoder con atención de punteros locales (`statement-v1-pointer.pt`, 4.381.727 bytes, 18 épocas). Ambos comparten los mismos pesos para las versiones de CPython 3.12 a 3.15 y consumen características estructurales y bytecode enmascarado, no texto libre.

Su relevancia es acotada pero concreta: reduce el tiempo mediano de traducción en CPU de 7,85 s a 1,26 s en una evaluación sobre 37 ficheros despojados de CPython 3.14.2, a costa de una cobertura de verificación menor (15 ficheros verificados frente a 26 con la traducción upstream). Es, por tanto, una alternativa orientada a velocidad e inferencia local para casos donde la verificación exhaustiva no es el criterio principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos modelos: LSTM bidireccional (clasificador de fronteras) y encoder LSTM con decoder de atención y punteros de máscara local (traductor de sentencias) |
| Parametros totales | no disponible (tamaños en disco de 3.140.312 y 4.381.727 bytes; número de parámetros no publicado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el autor advierte que las peticiones largas pueden rechazarse) |
| Tipos de cuantizacion | no disponible (exportaciones en PyTorch `float32` presumiblemente; no se documenta cuantización) |
| Idiomas soportados | no disponible (los modelos operan sobre bytecode y características estructurales, no sobre lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`boundary-v2-lstm.pt`, `statement-v1-pointer.pt`); incluyen vocabularios, tensores y metadatos de inferencia |

## Arquitectura y entrenamiento

El componente `boundary-v2-lstm.pt` es un clasificador de fronteras entre sentencias implementado con una LSTM bidireccional, entrenado durante 12 épocas. El componente `statement-v1-pointer.pt` es un traductor con encoder LSTM y decoder con atención dotada de punteros de máscara local, entrenado 18 épocas. Ambos módulos trabajan sobre características estructurales y bytecode enmascarado derivados del SSA intermedio de la aplicación, no sobre código fuente en texto libre.

El entrenamiento se realizó en CPU sobre los huecos que la reconstrucción determinista no podía cubrir. El inventario de entrenamiento incluyó 1.576 ficheros normalizados de 32 distribuciones de Python; la validación empleó 19 ficheros de tres paquetes disjuntos. Cada fuente se compiló con cuatro versiones de CPython: 3.12.3, 3.13.11, 3.14.2 y 3.15.3. Las exportaciones contienen vocabularios, tensores y metadatos; no incluyen checkpoints del optimizador ni particiones de entrenamiento, lo que facilita su distribución junto al código de la aplicación.

## Capacidades

- Clasificación de fronteras entre sentencias a partir de bytecode enmascarado y características estructurales.
- Traducción de sentencias de bytecode a código fuente en el pipeline de decompilación de PyLingual++.
- Ejecución exclusivamente local en CPU, sin dependencia del Hub.
- Cobertura cruzada de versiones: un mismo conjunto de pesos sirve para CPython 3.12, 3.13, 3.14 y 3.15.
- Integración con la CLI de la aplicación (`pylingual --compact -o recovered input.pyc`) y con el editor web (`python -m pylingual.web --compact`).
- Verificación de ficheros completos frente a la comparación de bytecode del proyecto en el modo CLI.
- No soporta tool calling, function calling, agentes, visión, audio ni conversación multilingüe: su entrada es bytecode estructurado.

## Casos de uso

- Decompilación rápida de bytecode de CPython en un portátil: el modo `--compact` ejecuta la inferencia en CPU y reduce el tiempo mediano de traducción de 7,85 s a 1,26 s en la evaluación del autor, adecuado para análisis interactivo donde prima la latencia.
- Reconstrucción de módulos Python estropeados por segmentación: el clasificador de fronteras de la LSTM bidireccional detecta límites de sentencia sobre bytecode enmascarado en huecos no resueltos por la reconstrucción determinista.
- Auditoría de código de terceros en entornos aislados: la inferencia local en CPU y la orientación a bytecode confiable permiten usar los modelos sin enviar muestras a servicios externos.
- Investigación en decompilación de Python: el paquete incluye vocabularios, tensores y metadatos, lo que facilita experimentar con variantes del fallback SSA sobre las cuatro versiones de CPython soportadas.
- Uso dentro del editor web local de PyLingual++: el modo `--compact` acepta resultados incompletos y permite inspección interactiva de módulos parcialmente reconstructuibles.
- Procesamiento por lotes de artefactos `.pyc` con verificación: el CLI guarda únicamente ficheros enteros que superan la comparación de bytecode del proyecto, útil cuando se prioriza precisión de entrega sobre cobertura.
- Evaluación comparativa de pipelines: la disponibilidad de la traducción upstream permite contrastar ambos modos sobre el mismo conjunto de ficheros y decidir según el compromiso entre cobertura y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí reporta resultados del traductor compacto en tareas concretas de decompilación, resumidos a continuación.

| Metrica | Valor |
|---|---|
| Sentencias enmascaradas traducidas (fronteras de referencia, 6 paquetes nuevos) | 8.260 de 8.597 (el autor aclara que no es precisión a nivel de fichero) |
| Ficheros 3.14.2 verificados completamente (37 ficheros despojados) | 15 con el traductor compacto frente a 26 con la traducción upstream |
| Tiempo mediano en CPU (en caliente) | 1,26 s frente a 7,85 s del modo upstream |

## Requisitos de hardware

- Inferencia en CPU, no en GPU: el autor indica explícitamente que el modo compacto corre en CPU.
- Tamaño en disco: 3,14 MB (`boundary-v2-lstm.pt`) y 4,38 MB (`statement-v1-pointer.pt`), con huella de memoria baja al ser modelos LSTM pequeños.
- GPU recomendadas: no aplica; no se documenta soporte GPU.
- Cabe en cualquier equipo consumer: la ejecución es en CPU y el peso conjunto es inferior a 8 MB, por lo que no requiere GPU dedicada.
- Opciones de despliegue: CLI de PyLingual++ (`pylingual --compact -o recovered input.pyc`) y editor web local (`python -m pylingual.web --compact`); vLLM, llama.cpp, Ollama y TGI no aplican por no ser un modelo de lenguaje en formato GGUF ni safetensors con pipeline estándar.
- Latencia y throughput: 1,26 s de mediana en CPU en caliente sobre el conjunto de evaluación descrito (37 ficheros despojados de CPython 3.14.2); throughput no reportado.
- Requiere instrumentación de la aplicación: los modelos no funcionan aislados del código y codecs de PyLingual++.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PyLingual++ compact (este repositorio) | LSTM bidireccional + LSTM con atención de punteros | no disponible | 15/37 ficheros verificados, 1,26 s mediana | no disponible | Hugging Face (0 descargas) |
| Traducción upstream de PyLingual++ | no disponible | no disponible | 26/37 ficheros verificados, 7,85 s mediana | no disponible | Incluida en el proyecto GitHub |
| PyLingual original | no disponible | no disponible | no disponible | no disponible | Repositorio PyLingual (referenciado por el autor) |

## Limitaciones y advertencias

- No son checkpoints oficiales de PyLingual ni pipelines estándar de Transformers; requieren los pines de la aplicación y los codecs incluidos en PyLingual++.
- Los modelos aceptan características estructurales y bytecode enmascarado, no código como texto libre; no pueden usarse fuera de ese contrato de entrada.
- Solo debe utilizarse bytecode de CPython confiable: un match en la comparación no constituye una prueba de equivalencia de comportamiento ni garantiza que el código recuperado sea seguro de ejecutar.
- El 8.260/8.597 corresponde a sentencias en fronteras de referencia, no a precisión global de fichero; la cobertura de verificación es sensiblemente inferior a la del modo upstream (15 frente a 26 de 37 ficheros en 3.14.2).
- Errores de sintaxis malformada, orden de operandos incorrecto o fronteras perdidas pueden propagarse a módulos enteros.
- El formato está documentado como experimental; las peticiones largas pueden ser rechazadas.
- Licencia no especificada en la información disponible, lo que impide evaluar condiciones de uso comercial o redistribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flocto/pylingualplusplus-compact
- Repositorio PyLingual++: https://github.com/flocto/pylingualplusplus
- Informe de entrenamiento y evaluación: https://github.com/flocto/pylingualplusplus/blob/main/dev_scripts/residual/README.md#translation-v1-results
