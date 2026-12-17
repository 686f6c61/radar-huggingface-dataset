# loom-draft/OS-Software-Qwen4-35B-A3B-Uncensored-Heretic-v3-loom

## Resumen

`loom-draft/OS-Software-Qwen4-35B-A3B-Uncensored-Heretic-v3-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por la herramienta `loom-port` a partir del checkpoint GGUF `OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF`, en su variante de cuantizacion `UD-Q4_K_XL`. No es un modelo nuevo ni un reentrenamiento: los pesos son los del GGUF original, sin modificar, y el valor anadido es la traduccion de esos pesos a un runtime propio orientado a GPU AMD, en concreto a la arquitectura gfx1151 (Strix Halo).

El modelo subyacente es un Qwen de la familia 35B-A3B, es decir, una arquitectura MoE con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, lo que explica su encaje en equipos con memoria unificada como el AMD Ryzen AI Max+ 395. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`) con una ventana de 40.960 tokens por peticion, un maximo de 4.096 tokens de salida y una sola peticion concurrente.

Su relevancia es acotada pero real: demuestra la viabilidad de ejecutar modelos MoE de 35B en hardware AMD consumer con un runtime alternativo a llama.cpp. Conviene tratarlo como un artefacto experimental de borrador, con cero descargas, sin mediciones de rendimiento publicadas y con el runtime en estado de borrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (familia Qwen, segun nomenclatura 35B-A3B); detalles internos no disponibles |
| Parametros totales | 35B (segun nomenclatura del modelo) |
| Parametros activos | 3B (segun nomenclatura del modelo) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF de origen); no se listan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas Loom (`.loom`) y `weights.loom` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Hardware objetivo | AMD gfx1151 (Strix Halo / Ryzen AI Max+ 395) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer con mezcla de expertos (MoE), identificable por la nomenclatura `35B-A3B`: 35.000 millones de parametros totales con unos 3.000 millones activos por token. No se dispone de informacion sobre el numero de capas, dimension de atencion, numero de expertos, mecanismo de enrutamiento ni sobre la composicion del dataset de entrenamiento, el volumen de tokens o si se aplicaron fases de RLHF o DPO. El sufijo `Uncensored-Heretic` del checkpoint original sugiere un proceso de fine-tuning orientado a reducir los rechazos del modelo, pero no hay documentacion disponible que lo confirme.

La innovacion tecnica de este paquete no esta en el modelo sino en el runtime: `loom-port` genera programas Loom especificos a partir de `llm_config.json` y del tokenizador, y `loom-serve` los ejecuta sobre AMDGPU con opciones como `completion_spin_ns` (espera activa de finalizacion en GPU) y `pool_backing=fixed` (reserva anticipada del pool de memoria). El paquete se genero con `loom-port` en el commit `c78994a957`, compilado contra `ROCm/hrx-system` en el commit `4804a0259e`, e incluye backports de runtime. La decodificacion especulativa no aplica en esta configuracion.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI.
- Ventana de contexto de 40.960 tokens por peticion, suficiente para documentos largos y conversaciones extensas.
- Capacidad de razonamiento y modo "thinking": la model card indica "not determined" para reasoning/thinking y reasoning effort, por lo que no hay evidencia de que el runtime exponga estas funciones.
- Tool calling / function calling: estado "not determined"; existe una puerta de validacion (`agent`, `agent_think_off`) pero sin ejecucion registrada.
- Capacidades de agente y razonamiento multi-paso: no verificadas en este runtime.
- Capacidades multilingues: no disponibles; no se declara lista de idiomas.
- Entrada de imagen: no soportada en Loom, aunque el modelo upstream si la soporta.
- Entrada y salida de audio: no aplica.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined"; la puerta `sampling` no tiene ejecucion registrada.
- Decodificacion especulativa: no aplica.

## Casos de uso

- Asistente conversacional local en equipos Strix Halo: el modelo puede atender conversaciones multi-turno con hasta 40.960 tokens de contexto en una maquina con Ryzen AI Max+ 395, sin depender de la nube y con una licencia MIT permisiva.
- Procesamiento de documentos largos en local: la ventana de 40.960 tokens permite resumir, extraer informacion o responder preguntas sobre contratos, informes o codigo de varios miles de lineas en una sola peticion.
- Evaluacion de runtimes alternativos a llama.cpp: el paquete incluye un conjunto de puertas de correccion (`golden`, `compare`, `kl`, `consistency`, `logits`) disenadas para comparar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF, lo que lo convierte en un banco de pruebas para ingenieria de runtime.
- Prototipado de agentes con tool calling: una vez validada la puerta `agent`, el modelo puede integrarse en bucles multi-turno de llamadas a herramientas; hoy esa capacidad esta sin verificar.
- Generacion de codigo asistida en entornos con GPU AMD: con 35B totales y 3B activos, el coste por token es bajo para su tamano, lo que permite generar codigo de forma interactiva en hardware consumer.
- Inferencia por lotes de un solo flujo: la concurrencia limitada a una peticion lo hace adecuado para tareas secuenciales de fondo (clasificacion, extraccion, resumen) donde la latencia individual importa mas que el throughput agregado.
- Investigacion sobre modelos sin censura: al tratarse de un checkpoint `Uncensored-Heretic`, puede usarse en estudios sobre comportamiento de rechazo y sesgos, siempre que se asuman los riesgos de contenido no filtrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que ninguna de las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) tiene ejecucion registrada. Tampoco hay datos de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con cuantizacion Q4_K_XL y 35B de parametros totales, el peso en disco ronda los 18-20 GB, por lo que se necesita memoria unificada o VRAM en ese orden; el paquete esta pensado para memoria compartida de Strix Halo.
- GPU objetivo: AMD gfx1151 (Ryzen AI Max+ 395 "Strix Halo"). No se documenta soporte para NVIDIA ni para otras GPU AMD.
- GPU consumer: si cabe en Strix Halo por su memoria unificada; no hay datos para RTX 4090 u otras tarjetas consumer.
- Despliegue: `lemonade pull loom-draft/OS-Software-Qwen4-35B-A3B-Uncensored-Heretic-v3-loom`, o bien `loom-fetch` + `loom-serve` con `hrx-loom[hf]==0.3.0`. Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Opciones de despliegue adicionales: no se documentan vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime | Estado |
|---|---|---|---|---|---|
| OS-Software-Qwen4-35B-A3B-Uncensored-Heretic-v3-loom | 35B totales / 3B activos | 40.960 tokens | MIT | Loom (AMD gfx1151) | Borrador, sin mediciones |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF | 35B totales / 3B activos | no disponible | MIT (segun este paquete) | llama.cpp y compatibles GGUF | Checkpoint de origen |
| Qwen4-35B-A3B (modelo base de la familia) | 35B totales / 3B activos | no disponible | no disponible | Multiples | No disponible en la informacion |

La comparativa se limita al propio checkpoint de origen y a la familia Qwen4-35B-A3B, ya que no se han proporcionado datos de modelos alternativos equivalentes. La diferencia practica frente al GGUF original es el runtime: Loom ofrece un backend nativo para AMD gfx1151, mientras que el GGUF se ejecuta en llama.cpp y derivados.

## Limitaciones y advertencias

- Estado de borrador: los programas se generaron con un commit concreto de `loom-port` y requieren compilar `loom-serve` a mano; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no los sirven.
- Sin evidencia de correccion: ninguna puerta de validacion tiene ejecucion registrada, por lo que no hay garantia de que la salida coincida con la referencia de llama.cpp.
- Sin mediciones de rendimiento: no hay datos de latencia, throughput ni comparativa con llama.cpp en Strix Halo.
- Concurrencia limitada a una peticion, lo que descarta escenarios de alto throughput concurrente.
- Maximo de 4.096 tokens de salida por peticion, inferior al contexto total de 40.960 tokens.
- Capacidades sin determinar: tool calling, razonamiento, modo thinking y muestreo aparecen como "not determined".
- Sin soporte de imagen en Loom, aunque el modelo upstream si la tiene.
- Modelo "uncensored": el fine-tuning orientado a reducir rechazos implica mayor probabilidad de generar contenido sensible o inapropiado sin filtros; requiere moderacion propia en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como cualquier modelo de lenguaje, puede inventar hechos, citas o APIs.
- Idiomas no declarados: no hay lista de idiomas soportados, por lo que el rendimiento multilingue es desconocido.
- Licencia MIT: permisiva para uso comercial, pero el paquete no incluye garantias ni soporte.
- Cero descargas y cero "likes": no hay comunidad que haya validado el artefacto.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/OS-Software-Qwen4-35B-A3B-Uncensored-Heretic-v3-loom
- Checkpoint GGUF de origen: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF
- Repositorio de loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
