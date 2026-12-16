# jeremyfowers/NVIDIA-Nemotron-3-Nano-4B-NPU2

## Resumen

NVIDIA-Nemotron-3-Nano-4B-NPU2 es una conversion del modelo NVIDIA-Nemotron-3-Nano-4B (publicado originalmente en formato GGUF por NVIDIA) al formato q4nx de FastFlowLM, realizada por el usuario jeremyfowers. El objetivo es ejecutar el modelo sobre la NPU integrada (XDNA 2) de los procesadores AMD Ryzen AI, aprovechando la aceleracion NPU en lugar de GPU o CPU.

El modelo base es un transformer hibrido que combina capas Mamba-2 con capas de atencion, lo que reduce el coste de memoria frente a un transformer denso equivalente. Esta variante mantiene las capacidades del modelo original (razonamiento con modo thinking opcional, tool calling y contexto de hasta 256k tokens, 32k por defecto) pero empaqueta los pesos en Q4_1 para las capas lineales y Q8_0 para la LM head, con el objetivo de caber en el presupuesto de memoria de la NPU.

Es relevante porque demuestra la viabilidad de ejecutar modelos de 4B con contexto largo en hardware de consumo con NPU dedicada, sin depender de una GPU discreta, y porque el formato fastflowlm simplifica el despliegue con un unico comando (`flm run nemotron3-nano:4b`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 + atencion (familia Nemotron-H) |
| Parametros totales | 4B (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 256k tokens; 32k por defecto |
| Tipos de cuantizacion | Q4_1 (pesos), Q8_0 (LM head) en formato q4nx |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | q4nx (FastFlowLM); modelo base en GGUF |
| Libreria | fastflowlm |
| Tamano del repo | 3.3 GB |
| Modelo base | nvidia/NVIDIA-Nemotron-3-Nano-4B-GGUF |

## Arquitectura y entrenamiento

La arquitectura del modelo base es Nemotron-H, un diseno hibrido que intercala bloques Mamba-2 (state space model) con bloques de atencion clasica. Mamba-2 permite procesar secuencias largas con coste lineal en lugar de cuadratico, lo que explica la ventana de contexto de hasta 256k tokens con un modelo de solo 4B parametros. La model card de esta conversion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esa informacion corresponde al modelo base de NVIDIA y no se ha incluido en la informacion disponible.

La innovacion tecnica de esta variante concreta es la conversion al formato q4nx de FastFlowLM, que reorganiza los pesos para su ejecucion en la NPU XDNA 2 de los Ryzen AI. Se usa cuantizacion Q4_1 para las capas lineales y Q8_0 para la LM head, un compromiso que reduce el espacio de memoria a unos 3.3 GB en disco y permite mantener precision razonable en la proyeccion de salida.

## Capacidades

- Generacion de texto y razonamiento, con modo thinking desactivado por defecto y activable mediante el comando `/think`.
- Tool calling / function calling: la model card indica soporte explicito.
- Razonamiento multi-paso y uso en flujos de agentes, derivado del soporte de tool calling y del modo thinking.
- Contexto largo de hasta 256k tokens (32k por defecto), adecuado para documentos extensos y conversaciones multi-turno largas.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision y audio: no disponible; la model card no menciona modalidades adicionales.

## Casos de uso

- Asistente local en portatiles con Ryzen AI: el modelo se ejecuta en la NPU XDNA 2 mediante `flm run nemotron3-nano:4b`, liberando la GPU y la CPU para otras tareas y permitiendo inferencia sin conexion en equipos de consumo.
- Procesamiento de documentos largos en local: con hasta 256k tokens de contexto, se pueden resumir o consultar contratos, informes o expedientes extensos sin trocear el texto, algo util en entornos con requisitos de privacidad.
- Agentes de automatizacion con tool calling: el soporte de function calling permite conectar el modelo a APIs locales o remotas para ejecutar tareas encadenadas (consulta de bases de datos, envio de correos, gestion de ficheros) en un portatil.
- Asistencia a la programacion en el editor: el modelo puede integrarse en extensiones de IDE que invoquen FastFlowLM como backend local, ofreciendo autocompletado y explicacion de codigo sin enviar codigo a la nube.
- Razonamiento con modo thinking para tareas de analisis: activando `/think`, el modelo genera cadenas de razonamiento antes de responder, util para depuracion de problemas logicos o matematicos en un entorno de escritorio.
- Chatbot de atencion al cliente en intranet: con contexto de 32k por defecto y tool calling, puede gestionar conversaciones multi-turno y consultar sistemas internos sin salir de la red corporativa.
- Prototipado de aplicaciones de IA en hardware AMD: sirve como banco de pruebas para desarrolladores que quieran validar flujos con NPU antes de desplegar en servidores con GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el repo ocupa 3.3 GB en disco en formato q4nx; se necesita al menos esa cantidad de memoria accesible por la NPU, mas overhead del runtime de FastFlowLM.
- Hardware objetivo: NPU XDNA 2 integrada en procesadores AMD Ryzen AI (la model card indica explicitamente "AMD Ryzen AI NPU2").
- GPU dedicada: no es necesaria; el modelo esta pensado para ejecutarse en la NPU. No se indica compatibilidad con CUDA ni con GPU NVIDIA.
- Despliegue: FastFlowLM, con el comando `flm run nemotron3-nano:4b`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante concreta.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NVIDIA-Nemotron-3-Nano-4B-NPU2 (este) | 4B | 256k (32k por defecto) | NVIDIA Nemotron Open Model License | Hugging Face, formato q4nx para NPU Ryzen AI |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-GGUF | 4B | 256k (32k por defecto) | NVIDIA Nemotron Open Model License | Hugging Face, formato GGUF |
| Otros modelos de 4B para NPU Ryzen AI | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva esta conversion, ya que no se dispone de datos de otras alternativas de 4B optimizadas para NPU en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia: NVIDIA Nemotron Open Model License, con terminos especificos que deben revisarse antes de uso comercial; no es una licencia permisiva tipo Apache 2.0.
- Idiomas soportados: no se detallan en la informacion disponible, por lo que no se puede garantizar calidad multilingue.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas para esta conversion; al ser una cuantizacion Q4_1, puede haber una ligera perdida de calidad frente al modelo en precision completa.
- Dependencia de hardware: el formato q4nx esta disenado para la NPU XDNA 2 de Ryzen AI; no es portable a GPU NVIDIA ni a otros aceleradores sin reconversion.
- Contexto: aunque el modelo soporta hasta 256k tokens, el valor por defecto es 32k; usar ventanas muy largas puede incrementar la latencia y el consumo de memoria en la NPU.
- Modelo derivado de terceros: la conversion la realiza jeremyfowers, no NVIDIA; la trazabilidad de cambios respecto al modelo base no esta documentada en la model card.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de uso en produccion.

## Enlaces

- Hugging Face (esta conversion): https://huggingface.co/jeremyfowers/NVIDIA-Nemotron-3-Nano-4B-NPU2
- Modelo base en Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-GGUF
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
