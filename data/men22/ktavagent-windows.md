# MEN22/ktavagent-windows

## Resumen

KtavAgent-windows (MEN22/ktavagent-windows) es un repositorio de Hugging Face que distribuye un agente de codigo local en hebreo para Windows, empaquetado como instalador ejecutable. No es un modelo de pesos en el sentido estricto: el repo (1,1 GB) contiene binarios de instalacion (KtavAgent-Setup-CPU.exe y KtavAgent-Setup-CUDA.exe) que configuran una aplicacion de escritorio que ejecuta modelos GGUF mediante llama.cpp, sin necesidad de conexion a internet.

El agente esta disenado para funcionar con los modelos del mismo autor "haredi-gemma4-e4b-gguf" (version principal) y "haredi-gemma4-e2b-gguf" (version rapida), aunque la model card indica que acepta cualquier modelo en formato GGUF. La interfaz y el flujo de trabajo estan orientados a usuarios de habla hebrea, con herramientas integradas para manejo de ficheros, ejecucion de comandos, capturas de pantalla y documentos de Office.

Su relevancia radica en que combina un agente de codigo con inferencia 100% local en Windows, evitando dependencias de la nube, y en que bloquea acciones destructivas como formateos o borrado de la raiz del disco. La licencia es MIT y el unico idioma declarado es hebreo (he).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repo distribuye una aplicacion, no pesos de modelo; el backend de inferencia es llama.cpp sobre modelos GGUF) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (depende del fichero GGUF que se cargue; se acepta cualquier GGUF) |
| Idiomas soportados | hebreo (he) |
| Licencia | MIT |
| Formato de pesos | no aplica al repo; el agente consume modelos en formato GGUF |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado, sino un instalador de aplicacion de escritorio. Segun la model card, la aplicacion ofrece una ventana Windows independiente con herramientas para ficheros, ejecucion de comandos, capturas de pantalla y documentos de Office, y restringe operaciones destructivas (formateo, borrado de la raiz del disco). El motor de inferencia es llama.cpp, lo que permite cargar modelos GGUF locales.

No se dispone de informacion sobre arquitectura del modelo subyacente, datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de ajuste (RLHF, DPO, etc.). Los modelos recomendados por el autor (haredi-gemma4-e4b-gguf y haredi-gemma4-e2b-gguf) se distribuyen en repositorios separados y no se detallan en esta ficha.

## Capacidades

- Agente de codigo local en Windows con interfaz grafica independiente.
- Herramientas integradas para manejo de ficheros y ejecucion de comandos.
- Capturas de pantalla y manejo de documentos de Office.
- Ejecucion offline: no requiere conexion a internet.
- Compatibilidad con cualquier modelo GGUF, incluidos los modelos recomendados del autor.
- Bloqueo de acciones destructivas (formateo, borrado de la raiz del disco).
- Soporte de GPU NVIDIA mediante el instalador CUDA (opcion marcable durante la instalacion).
- Interfaz y flujo orientados al hebreo.
- No se documentan capacidades de tool calling generico, agentes multi-paso fuera del flujo integrado, vision, audio ni modo de razonamiento.

## Casos de uso

- Asistencia de codigo offline en Windows: el agente permite abrir, editar y ejecutar comandos sobre ficheros locales sin enviar codigo a la nube, adecuado para entornos con requisitos de confidencialidad.
- Trabajo en equipos sin conexion permanente: al ejecutarse contra un GGUF local, el flujo de codigo y gestion de ficheros funciona sin internet.
- Gestion de documentos de Office desde el agente: las herramientas integradas permiten manipular documentos ofimaticos dentro del mismo entorno de escritorio.
- Automatizacion de tareas de escritorio con capturas de pantalla: util para tareas de soporte o verificacion visual en Windows.
- Despliegue rapido en equipos de usuario final: el instalador es por usuario, sin permisos de administrador, lo que simplifica la distribucion en parques de equipos.
- Uso con GPU NVIDIA: el instalador CUDA permite acelerar la inferencia en equipos con tarjeta NVIDIA cuando el rendimiento en CPU no es suficiente.
- Evaluacion de modelos GGUF propios: al aceptar cualquier GGUF, sirve como banco de pruebas para comparar modelos locales en tareas de codigo en hebreo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo GGUF cargado).
- GPU recomendadas: no disponible; el instalador CUDA esta pensado para tarjetas NVIDIA, sin modelos concretos indicados.
- Cabe en GPU de consumo: no disponible; la version CPU esta recomendada para "la mayoria de los ordenadores" segun la model card.
- Opciones de despliegue: instalador Windows propio (KtavAgent-Setup-CPU.exe y KtavAgent-Setup-CUDA.exe) con backend llama.cpp; no se documentan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Tamano del repositorio: 1,1 GB.

## Comparativa con modelos similares

No disponible. El repositorio distribuye una aplicacion de agente local, no un modelo de pesos, por lo que no hay comparativa directa de parametros, contexto o rendimiento con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo: es un instalador de aplicacion; el rendimiento dependera del GGUF que se cargue.
- Idioma declarado unicamente hebreo (he); no se documenta soporte multilingue.
- El instalador no esta firmado, por lo que Windows puede mostrar una advertencia de SmartScreen.
- La instalacion es por usuario y no requiere permisos de administrador, lo que limita el alcance de integracion a nivel de sistema.
- No se documentan benchmarks, contexto, cuantizaciones ni requisitos de hardware concretos.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias de los modelos GGUF que se carguen, que son independientes.
- Acciones destructivas bloqueadas por diseno (formateo, borrado de la raiz del disco); otras operaciones sensibles no se detallan.

## Enlaces

- Hugging Face: https://huggingface.co/MEN22/ktavagent-windows
- Repositorio GitHub: https://github.com/ARI212121/ktav-agent-windows
- Modelo recomendado (principal): https://huggingface.co/MEN22/haredi-gemma4-e4b-gguf
- Modelo recomendado (rapido): https://huggingface.co/MEN22/haredi-gemma4-e2b-gguf
