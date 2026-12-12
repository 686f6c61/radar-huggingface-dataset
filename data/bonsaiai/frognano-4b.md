# bonsaiai/FrogNano-4B

## Resumen

FrogNano-4B es un modelo de generacion de texto de 4 mil millones de parametros desarrollado por Microsoft, derivado de Qwen3.5-4B y afinado especificamente como agente de programacion, con enfasis inicial en ingles y Python. Este repositorio concreto, publicado por bonsaiai, no contiene los pesos originales en formato transformers, sino una conversion cuantizada a 4 bits preparada para ejecutarse sobre las NPU AMD Ryzen AI (arquitectura XDNA2, Strix Point y posteriores) mediante el runtime bonsaiai y los overlays de FastFlowLM.

La relevancia de esta publicacion es practica: permite desplegar un modelo de 4B en hardware de PC con NPU integrada sin necesidad de convertir pesos ni de disponer de GPU dedicada, con una ventana de contexto de 32768 tokens y un drafter DFlash2 para decodificacion especulativa. El repositorio ocupa 4,4 GB e incluye unicamente el export IRON para NPU, mas los ficheros auxiliares de configuracion y tokenizador.

Se trata, por tanto, de un artefacto de despliegue mas que de un modelo nuevo: la arquitectura, el entrenamiento y las capacidades reales son las del modelo base de Microsoft, mientras que el valor anadido aqui es la ruta de ejecucion en NPU con cuantizacion de 4 bits y licencia Apache 2.0 heredada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B); no se detalla en la informacion disponible |
| Parametros totales | 4B (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 32768 tokens (en la ruta NPU con FastFlowLM) |
| Tipos de cuantizacion | 4 bits en NPU AMD; 8 bits en Mac (6 y 4 bits en M1) |
| Idiomas soportados | Ingles y Python como prioridad; lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Export IRON para NPU AMD (`amd-xdna2/FrogNano-4B.amd-npu2/v2`); no es safetensors transformers, ni GGUF, ni ONNX |

## Arquitectura y entrenamiento

El modelo base es microsoft/FrogNano-4B-2609, descrito por el autor del repositorio como Qwen3.5-4B entrenado adicionalmente como agente de programacion, con ingles y Python como lenguajes prioritarios. No se proporcionan en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO.

La innovacion tecnica destacable de esta publicacion es la ruta de inferencia: un export IRON para NPU AMD XDNA2 con cuantizacion a 4 bits, acompanado de un drafter DFlash2 que aporta borradores para decodificacion especulativa, y en Mac una capa de prediccion multi-token que genera borradores sobre tablas de 8 bits. El contexto configurado en esta ruta es de 32768 tokens. El fichero `config.json` de este repositorio es la lista de contenidos de bonsaiai, no una configuracion de transformers.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen3.5-4B.
- Generacion de codigo con enfasis en Python; el modelo fue afinado como agente de programacion.
- Uso como agente de codigo en flujos de varios pasos, segun la descripcion del modelo base.
- Decodificacion especulativa mediante drafter DFlash2 en NPU y prediccion multi-token en Mac, orientada a reducir latencia.
- Capacidades multilingues: no disponible la lista completa; el entrenamiento prioriza ingles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Asistencia de programacion en local sobre portatiles con Ryzen AI: el modelo se ejecuta en la NPU XDNA2 con 4,9 GB de memoria en uso, lo que permite autocompletado y generacion de funciones Python sin GPU dedicada ni conexion a la nube.
- Agente de codigo en estaciones de desarrollo: con 32768 tokens de contexto y decodificacion especulativa, puede mantener el estado de una tarea de refactorizacion multi-archivo dentro de la ventana.
- Automatizacion de tareas de CI en maquinas sin acelerador grafico: al ejecutarse sobre NPU integrada, encaja en runners con CPU y NPU donde una GPU resultaria costosa.
- Prototipado de asistentes tecnicos en portatiles de desarrollo: la ruta bonsaiai descarga automaticamente solo los componentes que la NPU de la maquina ejecuta, lo que simplifica el despliegue en equipos heterogeneos.
- Generacion de scripts y pruebas unitarias en Python: el enfasis del afinamiento en Python lo hace adecuado para tareas de sintesis de codigo de alcance corto y medio.
- Evaluacion de modelos en hardware de consumo: sirve como banco de pruebas para medir latencia y throughput de un 4B cuantizado en NPU frente a alternativas en GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- NPU: AMD Ryzen AI con arquitectura XDNA2 (Strix Point y posteriores). El modelo no esta pensado para GPU ni para CPU mediante llama.cpp.
- Memoria en ejecucion: 4,9 GB segun la tabla del autor.
- Descarga: 4,42 GB (export IRON para `amd-xdna2`).
- Memoria minima de maquina que el runtime considera: 16 GB.
- Sistema operativo: Linux verificado; Windows a traves de XRT no verificado todavia.
- GPU dedicadas (A100, H100, RTX 4090): no aplica a esta ruta; el repositorio no contiene pesos en formatos compatibles con vLLM, TGI, llama.cpp ni Ollama.
- Despliegue: exclusivamente mediante el runtime bonsaiai (`bonsaiai-chat -m FrogNano-4B`); descarga manual posible con `hf download bonsaiai/FrogNano-4B --include "amd-xdna2/*"`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| FrogNano-4B (bonsaiai) | 4B | 32768 | IRON para NPU AMD, runtime bonsaiai | Apache 2.0 | Solo NPU XDNA2; cuantizacion 4 bits |
| microsoft/FrogNano-4B-2609 | 4B | no disponible | Pesos originales del modelo base | Apache 2.0 | Modelo de referencia; capacidades y benchmarks en su propia card |
| Qwen3.5-4B | 4B | no disponible | transformers y formatos habituales | no disponible | Base sobre la que se entrena FrogNano |

La comparacion con alternativas de la misma categoria en formato NPU no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no funciona con transformers, llama.cpp ni ONNX; solo con el runtime bonsaiai. Cualquier otro pipeline de inferencia requerira los pesos del modelo base.
- La ruta Windows mediante XRT no ha sido verificada por el autor.
- El modelo esta afinado con prioridad en ingles y Python; el rendimiento en castellano u otros idiomas no esta documentado.
- Al ser una cuantizacion a 4 bits, cabe esperar cierta perdida de calidad frente a los pesos originales, aunque no se cuantifica en la informacion disponible.
- Riesgo de alucinacion inherente a un modelo de 4B; no se aportan tasas de error ni evaluaciones.
- Sesgos conocidos: no disponibles.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base; conviene revisar la card de microsoft/FrogNano-4B-2609 para condiciones adicionales.
- El autor remite a la model card del modelo base para conocer capacidades y calidad; esta ficha no puede verificar esos extremos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bonsaiai/FrogNano-4B
- Modelo base: https://huggingface.co/microsoft/FrogNano-4B-2609
- Runtime bonsaiai: https://github.com/shibukawa/bonsaiai
- FastFlowLM (mencionado como motor de los overlays): no disponible enlace en la informacion proporcionada
