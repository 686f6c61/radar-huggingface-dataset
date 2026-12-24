# larql/smollm2-360m

## Resumen

`larql/smollm2-360m` es un contenedor VINDEX3 publicado por larql que empaqueta los pesos originales en BF16 del modelo SmolLM2-360M de Hugging Face, sin modificar, junto con la estructura del modelo expresada como un grafo ejecutable e inspeccionable. No se trata de un modelo nuevo ni de un fine-tuning: el propio autor indica que el modelo base se toma del commit `f8027fd0eaeea54caa13c31d31b9fdc459c38b49` de `HuggingFaceTB/SmolLM2-360M`.

El propósito es doble: ejecutar inferencia con el runtime LARQL (version 0.7.0 o superior) y permitir intervenciones y capturas mediante LQL sobre la estructura interna del modelo. La ejecucion es en CPU, con soporte adicional de `larql run --metal` en Apple Silicon, donde el error maximo de log-probabilidad por encima de 300 tokens es de 2.6e-5.

Es relevante ahora por dos motivos: permite inspeccionar y manipular un transformer pequeno de 360 millones de parametros en hardware modesto, y sirve como caso de prueba reproducible para herramientas de interpretabilidad y edicion de grafos de modelos. El repositorio ocupa 0.7 GB y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-360M; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 360 millones (segun el nombre del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en BF16 sin modificar) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor VINDEX3 (pesos BF16 originales mas grafo estructural ejecutable), libreria `larql` |

## Arquitectura y entrenamiento

Este repositorio no entrena ningun modelo: empaqueta los pesos de SmolLM2-360M en un formato propio denominado VINDEX3, que conserva los tensores BF16 sin alteraciones y anade la estructura del modelo como un grafo ejecutable e inspeccionable. La arquitectura subyacente es, por tanto, la de SmolLM2-360M, un transformer decoder-only de 360 millones de parametros; la model card no detalla numero de capas, cabezas de atencion ni dimension oculta.

No se documenta en la informacion proporcionada el proceso de entrenamiento del modelo base (tokens vistos, composicion del dataset, uso de RLHF o DPO) ni innovaciones tecnicas adicionales. Lo unico verificable es que la codificacion se hizo sobre el commit `f8027fd0eaeea54caa13c31d31b9fdc459c38b49` y que existen digests de verificacion en el archivo `PROVENANCE.md` del repositorio. El runtime requerido es LARQL v0.7.0 o posterior.

## Capacidades

- Generacion de texto autoregresiva; es un modelo base, completa texto en lugar de responder instrucciones.
- Captura e intervenciones mediante LQL sobre la estructura del modelo, gracias a la representacion en grafo del contenedor VINDEX3.
- Ejecucion en CPU y, en Apple Silicon, aceleracion con la opcion `--metal`.
- Inspeccion de la estructura interna del modelo al ser el grafo ejecutable y consultable.
- No dispone de plantilla de chat, por lo que no soporta conversacion multi-turno con roles.
- No se documentan capacidades de razonamiento guiado, codigo especializado, matematicas, vision, audio, tool calling ni function calling.
- No se documenta soporte multilingue ni modo de razonamiento con etiquetas think.

## Casos de uso

- Investigacion de interpretabilidad: el grafo inspeccionable permite localizar componentes concretos del transformer y capturar activaciones con LQL, algo poco habitual en un modelo de 360 millones de parametros ejecutable en CPU.
- Edicion e intervencion de modelos: las intervenciones LQL sobre la estructura permiten experimentar con modificaciones dirigidas sin recalcular los pesos BF16 del modelo base.
- Pruebas de reproducibilidad de artefactos: al incluir digests en `PROVENANCE.md` y fijar el commit exacto del modelo base, el contenedor sirve para validar que un pipeline produce exactamente los mismos pesos.
- Experimentos docentes y de formacion: con 360 millones de parametros y ejecucion en CPU, permite estudiar el comportamiento de un modelo base sin GPU dedicada.
- Desarrollo y depuracion de herramientas del ecosistema LARQL: el modelo actua como banco de pruebas para validar versiones del runtime (0.7.0 o superior), el backend Metal y las propias capacidades de LQL.
- Validacion por lotes en entornos con recursos limitados: la inferencia en CPU sobre un repositorio de 0.7 GB encaja en servidores sin GPU, siempre que la tarea admita un modelo de completado de texto y no requiera chat.
- Referencia para comparar backends: el error maximo de log-probabilidad de 2.6e-5 por encima de 300 tokens en Metal permite contrastar la fidelidad numerica de implementaciones alternativas frente a la ejecucion de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato numerico de rendimiento es la fidelidad de ejecucion en Metal: error maximo de log-probabilidad de 2.6e-5 para secuencias de mas de 300 tokens.

| Metrica | Valor | Entorno |
|---|---|---|
| Error maximo de log-probabilidad | 2.6e-5 | Metal, secuencias de mas de 300 tokens |
| Error maximo en CPU | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 0.7 GB con pesos BF16, por lo que el peso de los tensores ronda ese orden de magnitud antes de contar estados de atencion y activaciones.
- CPU: la inferencia esta soportada en CPU, por lo que no se requiere GPU obligatoriamente.
- Apple Silicon: soportado mediante `larql run --metal`.
- GPU CUDA recomendadas: no disponibles en la informacion proporcionada.
- Opciones de despliegue: runtime LARQL v0.7.0 o superior (libreria `larql`), con el comando `larql run hf://larql/smollm2-360m "..."`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Estado en la informacion disponible |
|---|---|---|---|---|
| larql/smollm2-360m | 360 M | Contenedor VINDEX3 con pesos BF16 y grafo | Apache 2.0 | Publicado, 0 descargas y 0 likes en el momento de la consulta |
| HuggingFaceTB/SmolLM2-360M | 360 M | Safetensors (repositorio original) | Apache 2.0 | Modelo base del anterior; sin plantilla de chat documentada aqui |
| Otros checkpoints de SmolLM2 | no disponible | no disponible | Apache 2.0 (segun el modelo base) | no disponible |

## Limitaciones y advertencias

- Es un modelo base: completa texto y carece de plantilla de chat, por lo que no debe usarse como asistente conversacional sin ajuste previo.
- Requiere LARQL v0.7.0 o superior; versiones anteriores del runtime no garantizan compatibilidad con el contenedor.
- El backend Metal presenta un error maximo de log-probabilidad de 2.6e-5 en secuencias de mas de 300 tokens; para tareas que exijan igualdad bit a bit hay que verificar el entorno.
- No se documentan idiomas soportados; el comportamiento multilingue no esta acreditado.
- No se documenta la longitud de contexto, dato critico para planificar aplicaciones.
- Sesgos conocidos y riesgo de alucinacion: no se aportan analisis en la informacion proporcionada, aunque al tratarse de un modelo base conviene asumir el comportamiento tipico de modelos de este tamano.
- Trazabilidad: la verificacion depende de los digests de `PROVENANCE.md` y del commit del modelo base referenciado; en el momento de la consulta el repositorio no registra descargas ni likes, por lo que no hay validacion de la comunidad.
- La licencia Apache 2.0 del contenedor procede del modelo base y no anade restricciones adicionales documentadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/larql/smollm2-360m
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Proyecto VINDEX3: https://vindex3.org
- Runtime LARQL (repositorio): https://github.com/chrishayuk/larql
- Archivo de procedencia y digests: PROVENANCE.md dentro del repositorio en Hugging Face
