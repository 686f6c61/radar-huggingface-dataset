# martina-blank/llm-assignment1

## Resumen

`martina-blank/llm-assignment1` es un repositorio de pesos y codigo fuente publicado en Hugging Face por el usuario martina-blank, aparentemente como entrega de una asignacion de curso sobre modelos de lenguaje. No se trata de un modelo fundacional con model card convencional, sino de un paquete que contiene dos artefactos PyTorch personalizados: un "baseline" y una "variante", cada uno con su propio codigo fuente Python y su checkpoint `best.pt`. El repositorio ocupa 0,2 GB, lo que sugiere modelos de pequeno tamano entrenados desde cero para fines didacticos.

La model card es minima y de caracter operativo: indica como ejecutar los comandos de generacion y evaluacion mediante un script `tools.py` incluido en el paquete, y advierte de que se debe usar el entorno de curso completo con las dependencias de PyTorch y tokenizador registradas en `environment.txt`. Tambien menciona que el texto de evaluacion se suministra por separado y que existen tests de estudiante en el directorio `tests/`.

Por su naturaleza, este repositorio no es adecuado como modelo de produccion ni como referencia de capacidades: es una entrega academica sin informacion publica sobre arquitectura, datos de entrenamiento, licencia o rendimiento. Cualquier evaluacion tecnica del mismo queda limitada a lo que el autor decida documentar en el codigo fuente, que no esta incluido en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo PyTorch personalizado, segun model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`best.pt`), no safetensors ni GGUF |
| Tamano del repositorio | 0,2 GB |
| Pipeline declarado | no disponible |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La model card indica unicamente que se trata de "custom PyTorch models" con dos variantes (baseline y variante) que mantienen codigo fuente Python separado. No se especifica si la arquitectura es un transformer decoder-only, un modelo recurrente, un SSM o cualquier otra familia; tampoco se detalla el numero de capas, dimensiones ocultas, cabezas de atencion ni el tokenizador empleado mas alla de la referencia a "tokenizer dependencies" en el entorno de curso.

Respecto al entrenamiento, no se publican datos sobre numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO, SFT) ni innovaciones tecnicas. La unica informacion operativa es que el paquete incluye `environment.txt` con los paquetes de entrenamiento y que existe un `manifest.json` que debe preservarse junto con el commit SHA enviado al Hub. La evaluacion se realiza con un texto externo (`EVAL_TEXT`) suministrado por separado, lo que sugiere que el modelo se entreno y evalua en el contexto de una tarea concreta del curso.

## Capacidades

- Generacion de texto autoregresiva mediante el comando `generate` del script `tools.py`, con control de prompt y numero de tokens.
- Evaluacion sobre texto externo mediante el comando `evaluate`, lo que permite medir perplejidad u otra metrica definida por el curso.
- Dos variantes comparables (baseline y variante) para experimentacion controlada.
- Ejecucion en CPU (`--device cpu`), lo que sugiere un modelo de baja huella computacional.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponible.

## Casos de uso

- Reproduccion de experimentos docentes: el paquete permite ejecutar los comandos de generacion y evaluacion tal cual, comparando baseline frente a variante en el mismo entorno de curso.
- Comparacion controlada de arquitecturas o hiperparametros: al mantener dos checkpoints separados con el mismo interfaz de evaluacion, sirve para estudiar el efecto de una modificacion concreta sobre una metrica definida.
- Auditoria de codigo de entrenamiento: el codigo fuente Python incluido en `baseline/source` y `variant/source` puede revisarse para entender la implementacion de la generacion y evaluacion.
- Pruebas de integracion del entorno: `environment.txt` y `manifest.json` permiten validar la reproducibilidad del entorno de entrenamiento en otra maquina.
- Verificacion de tests de estudiante: el directorio `tests/` contiene pruebas que pueden ejecutarse para validar el comportamiento esperado del paquete.
- Material de referencia para aprender a empaquetar modelos PyTorch en el Hub: el repositorio ilustra el flujo de subida de checkpoints `.pt` con codigo fuente y manifiesto, aunque no sigue las convenciones de model cards de modelos fundacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,2 GB, por lo que el checkpoint cabe holgadamente en cualquier GPU consumer, pero se desconoce el consumo real en runtime.
- GPU recomendadas: la model card solo documenta ejecucion en CPU (`--device cpu`); no se especifican GPU recomendadas.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del repositorio, aunque no hay confirmacion oficial.
- Opciones de despliegue: no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el unico mecanismo soportado es el script `tools.py` del propio paquete con PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de la misma categoria porque no se especifican parametros, contexto ni tarea objetivo; ademas, se trata de una entrega academica sin benchmarks publicos.

## Limitaciones y advertencias

- Ausencia total de model card convencional: no hay informacion sobre arquitectura, datos, licencia ni limitaciones declaradas por el autor.
- Licencia no disponible: no puede asumirse permiso para uso comercial ni para redistribucion; debe contactarse con el autor antes de cualquier uso fuera del ambito del curso.
- Riesgo elevado de alucinacion y comportamiento impredecible: al no haber datos de entrenamiento ni evaluacion publica, no es posible caracterizar la calidad de las salidas.
- Modelo de proposito didactico: no esta pensado para produccion ni para tareas reales de usuario final.
- Dependencia de un entorno especifico: requiere PyTorch y el tokenizador del curso; fuera de ese entorno el script puede fallar.
- Advertencia de seguridad del propio autor: "Only run source you trust", lo que implica que el codigo Python incluido debe auditarse antes de ejecutarse.
- Idiomas soportados no disponibles: no puede garantizarse cobertura multilingue.
- Preservacion obligatoria de `manifest.json` y del commit SHA: alterar estos artefactos puede invalidar la entrega o los tests.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/martina-blank/llm-assignment1
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la busqueda web.
