# AJS48/DF-mini-5M

## Resumen

DF-mini-5M es un modelo de clasificacion de texto extremadamente pequeno (4,9 millones de parametros) desarrollado por AJS48, disenado como "decision model" para interpretar comandos de PC escritos o dictados por voz. Su funcion es mapear una frase del usuario a una intencion o accion concreta dentro de un asistente de voz/barra de comandos, con un tiempo de inferencia declarado de unos 3 ms por decision. Se distribuye en formato ONNX y en safetensors, con licencia Apache 2.0.

El modelo resuelve un problema de latencia y despliegue en local: en lugar de enviar cada comando a un LLM grande, se usa un clasificador de intenciones ultra-ligero que corre en CPU y se integra en una barra de comandos nativa para Windows 10/11 y macOS (beta). Incluye un lanzador que detecta el sistema operativo, instala solo las dependencias necesarias y arranca la interfaz; la entrada por voz descarga en el primer uso un modelo de reconocimiento de voz aparte.

Es relevante ahora porque demuestra el patron de "modelo de decision especializado + LLM opcional": un clasificador de menos de 5M de parametros que cabe en cualquier equipo, con huella de repositorio de 0,1 GB, y que sirve como primera capa de enrutado de comandos en asistentes personales locales. Su alcance es deliberadamente acotado: solo ingles, clasificacion de intenciones y comandos de escritorio encadenables ("open notes then type hello there").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de clasificacion de texto; no se detalla la topologia en la informacion proporcionada) |
| Parametros totales | 4.899.635 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX y safetensors; no se listan variantes cuantizadas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna (tipo de transformer, numero de capas, dimension del hidden state ni mecanismo de atencion). Se trata de un modelo de clasificacion de texto con 4.899.635 parametros, etiquetado como "decision-model" e "intent-classification", orientado a mapear comandos de usuario a intenciones en un asistente de voz. El repositorio ocupa 0,1 GB e incluye pesos en ONNX y safetensors, lo que permite ejecucion en CPU mediante runtimes ONNX.

Tampoco se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas como decodificacion especulativa. El unico dato de rendimiento declarado por el autor es de aproximadamente 3 ms por decision. El modelo se acompania de un lanzador multiplataforma (Windows 10/11 y macOS beta) y de una barra de comandos; la entrada por voz requiere descargar un modelo de reconocimiento de voz independiente en el primer uso.

## Capacidades

- Clasificacion de intenciones sobre comandos de PC escritos o dictados por voz.
- Generacion de decisiones de accion para una barra de comandos de escritorio (tipo "abrir notas", "escribir texto").
- Encadenamiento de comandos en una misma frase ("open notes then type hello there").
- Integracion con entrada de voz mediante un modelo ASR externo que se descarga en el primer uso.
- Ejecucion local en Windows 10/11 y macOS (beta, Intel y Apple Silicon) mediante un lanzador que instala solo las dependencias necesarias.
- Inferencia en CPU con latencia declarada de unos 3 ms por decision.
- No se documentan capacidades de generacion libre, razonamiento, codigo, matematicas, vision, tool calling generico ni modo de pensamiento.

## Casos de uso

- Automatizacion de escritorio por comandos: el modelo clasifica frases como "open notes" o "type hello" y las traduce a acciones concretas en la barra de comandos; su tamano de 4,9M de parametros permite ejecutarlo en cualquier equipo sin GPU.
- Asistentes de voz locales: combinado con un modelo ASR en el cliente, convierte transcripciones cortas en intenciones, con una latencia de unos 3 ms por decision que evita la sensacion de espera en interfaces por voz.
- Enrutado previo en pipelines de asistentes: actua como primera capa que decide si un comando es simple y se resuelve localmente o si debe escalarse a un LLM mayor para peticiones complejas.
- Automatizacion de tareas repetitivas en estaciones de trabajo: los comandos encadenados ("open notes then type hello there") permiten macro-comandos de una linea para abrir aplicaciones y volcar texto predefinido.
- Prototipado rapido de interfaces de voz: al distribuirse en ONNX y con licencia Apache 2.0, sirve de base para integrar clasificacion de intenciones en prototipos propios sin coste de licencia.
- Control de accesibilidad: entrada por voz para usuarios que necesitan dictar acciones del sistema con frases cortas, ejecutandose completamente en local sin enviar audio ni texto a la nube.
- Pruebas de concepto de clasificacion de texto en edge: util como referencia para medir el coste minimo de un clasificador de intenciones en CPU (4,9M de parametros, 0,1 GB de repositorio).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo declara una latencia aproximada de 3 ms por decision.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en detalle; con 4,9M de parametros en precision de 32 bits el peso ronda los 20 MB, y el repositorio completo ocupa 0,1 GB, por lo que la inferencia es viable en CPU.
- GPU recomendadas: no aplica de forma especifica; el modelo esta pensado para ejecucion en CPU (formato ONNX). Cualquier GPU consumer (RTX 3060, RTX 4090, etc.) puede ejecutarlo sin problema, si bien no se documenta una ventaja clara frente a CPU.
- Cabe en consumer GPU: si, en cualquier GPU, y tambien en equipos sin GPU (Windows 10/11 y macOS Intel o Apple Silicon).
- Opciones de despliegue: runtime ONNX (formato principal), libreria `onnx` de Hugging Face; distribucion mediante `huggingface_hub` (`hf download AJS48/DF-mini-5M --local-dir DF-mini`) y el lanzador incluido (`DF-mini.bat` en Windows, `sh DF-mini.command` en macOS). No se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: unos 3 ms por decision segun el autor; el throughput no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DF-mini-5M (AJS48) | 4,9M | no disponible | Clasificacion de intenciones / decisiones para comandos de PC | Apache 2.0 | Hugging Face (ONNX y safetensors), 74 descargas, 17 likes |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos sobre modelos alternativos de la misma categoria con los que establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Solo soporta ingles (etiqueta `en`); no hay informacion sobre rendimiento en castellano ni otros idiomas.
- El alcance es una clasificacion de intenciones acotada a comandos de escritorio; no es un modelo de generacion de texto ni de razonamiento general.
- No se documenta la longitud de contexto ni el comportamiento con frases largas o ambiguas.
- No se publican benchmarks ni evaluaciones independientes; el unico dato de rendimiento es la latencia declarada por el autor (unos 3 ms por decision).
- La funcionalidad de voz depende de un modelo ASR externo que se descarga en el primer uso; no forma parte del modelo.
- El soporte de macOS esta marcado como beta por el propio autor, lo que implica riesgo de inestabilidad en esa plataforma.
- Riesgo de alucinacion no aplicable en el sentido de generacion libre, pero si existe riesgo de clasificacion erronea de intenciones ante comandos fuera de la distribucion de entrenamiento (dataset no documentado).
- La licencia Apache 2.0 permite uso comercial con atribucion y sin garantia; conviene revisar las obligaciones de aviso de cambios en produccion.
- Al ejecutarse en local, la instalacion inicial del lanzador tarda "un minuto o dos" segun el autor, lo que puede afectar a despliegues automatizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AJS48/DF-mini-5M
- Descarga mediante hub: `hf download AJS48/DF-mini-5M --local-dir DF-mini`
- No se encontraron en la informacion disponible otros enlaces (papers, blogs, repositorios o demos).
