# loom-draft/google-gemma-4-31B-it-qat-q4_0-loom

## Resumen

`loom-draft/google-gemma-4-31B-it-qat-q4_0-loom` es un paquete de despliegue para el runtime Loom (ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF cuantizado `gemma-4-31B_q4_0-it.gguf` de Google, correspondiente al modelo Gemma 4 31B instruct con cuantizacion QAT en formato q4_0. No se trata de un modelo nuevo ni de un fine-tune: los pesos son los originales de Google, sin modificar, y lo que aporta este repositorio son los programas `.loom` generados con la herramienta `loom-port` y una tarjeta `model.json` que permite servirlo mediante `loom-serve` o Lemonade.

El objetivo es ejecutar Gemma 4 31B en hardware AMD, en concreto en la APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151), ofreciendo una API compatible con OpenAI (`/v1/chat/completions`). Es relevante porque demuestra la portabilidad de un GGUF de 31B a un runtime alternativo a llama.cpp sobre GPUs AMD integradas, aunque el propio autor lo etiqueta como "draft runtime": requiere compilar `loom-serve` desde un commit concreto de `loom-port` y las mediciones de rendimiento y correctitud aun no se han vuelto a realizar.

El contexto por peticion es de 40.960 tokens, con 1 peticion concurrente y un maximo de 4.096 tokens de salida segun el preset. La licencia declarada en el repositorio es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base: Gemma 4 31B instruct, familia Google Gemma) |
| Parametros totales | 31B (segun el nombre del checkpoint `gemma-4-31B`) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | q4_0 (QAT, cuantizacion consciente del entrenamiento) en GGUF; el paquete Loom se genera a partir de ese checkpoint cuantizado |
| Idiomas soportados | no disponibles |
| Licencia | MIT (segun metadatos del repo; el modelo base de Google puede tener condiciones propias) |
| Formato de pesos | GGUF de origen (`gemma-4-31B_q4_0-it.gguf`); el paquete Loom incluye `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json` y `model.json` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base: solo se indica que es Gemma 4 31B en variante instruct y que el checkpoint ha sido cuantizado con QAT a q4_0. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento.

Lo especifico de este repositorio es la capa de despliegue: los programas `.loom` se generaron con `loom-port` (commit `40c6eb6cf9`) contra ROCm/hrx-system `4804a0259e`, sin ningun LLM en el bucle de generacion. El paquete expone una API estilo OpenAI, con opciones de runtime como `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). El modelo base conserva capacidades de imagen y audio, pero Loom no las soporta.

## Capacidades

- Generacion de texto conversacional mediante `/v1/chat/completions` con formato compatible con OpenAI.
- Contexto de hasta 40.960 tokens por peticion y hasta 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: estado "no determinado" en la tarjeta del autor.
- Razonamiento / modo thinking: estado "no determinado"; el parametro de esfuerzo de razonamiento figura como no aplicable.
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom (el modelo upstream si la tiene).
- Entrada/salida de audio: no soportada por Loom (el modelo upstream si la tiene).
- Muestreo (temperature, top_k, seed, etc.): no determinado.
- Multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en un equipo con Ryzen AI Max+ 395: el modelo se sirve con `loom-serve` y se consume desde una interfaz tipo chat mediante la API OpenAI, aprovechando los 40.960 tokens de contexto para conversaciones largas en local sin depender de la nube.
- Evaluacion de runtimes alternativos a llama.cpp en AMD: el paquete permite comparar la salida de Loom frente a la referencia de llama.cpp sobre el mismo GGUF, usando las puertas de correctitud (`golden`, `compare`, `kl`) descritas en la tarjeta.
- Integracion en Lemonade: con `lemonade pull loom-draft/google-gemma-4-31B-it-qat-q4_0-loom` el modelo se incorpora al gestor de modelos de Lemonade, util para entornos de desarrollo que ya usan ese servidor.
- Procesamiento de documentos largos de hasta 40.960 tokens: resumen, extraccion de entidades o preguntas y respuestas sobre contratos, informes o documentacion tecnica en una unica peticion.
- Desarrollo de clientes compatibles con OpenAI: al exponer `/v1/chat/completions`, se pueden reutilizar SDK y herramientas existentes (por ejemplo, clientes de chat o frameworks de agentes) apuntando a `http://127.0.0.1:8080`.
- Pruebas de portabilidad de modelos cuantizados QAT: sirve como banco de pruebas para validar que un GGUF q4_0 de 31B funciona en el stack ROCm/hrx-system antes de adoptar el runtime en produccion.
- Inferencia en estaciones de trabajo con GPU AMD integrada: escenario de prototipado donde no hay GPU NVIDIA disponible y se quiere un modelo de 31B cuantizado a 4 bits con contexto amplio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones en Strix Halo (gfx1151) "no se han vuelto a medir" y que ninguna puerta de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) tiene evidencia registrada en esta version del paquete.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de un checkpoint de 31B en q4_0, el peso ronda los 16-18 GB, pero la tarjeta no publica cifra medida.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; el runtime usa `--device=amdgpu://`.
- Compatibilidad con GPU consumer NVIDIA (RTX 4090, etc.): no disponible; el paquete esta generado para el backend ROCm/hrx-system.
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull ...`) y `loom-fetch` para descargar el paquete. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI con este paquete concreto.
- Nota critica de version: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles (no se han vuelto a medir en Strix Halo).
- Opciones de runtime documentadas: `completion_spin_ns=4294967295` para espera activa en GPU y `--pool_backing=fixed` para reserva fija de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| google/gemma-4-31B-it-qat-q4_0-gguf (base) | 31B | no disponible | GGUF (q4_0 QAT) | no disponible en la informacion | Hugging Face, commit `59dde24` |
| loom-draft/google-gemma-4-31B-it-qat-q4_0-loom (este) | 31B | 40.960 tokens por peticion | Paquete Loom (`.loom` + `model.json`) sobre GGUF q4_0 | MIT (metadatos del repo) | Hugging Face, runtime draft |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Runtime en estado draft: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; hay que compilar `loom-serve` desde un commit concreto de `loom-port`.
- Sin evidencia de correctitud: todas las puertas (`golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`, `kernel_tests`) figuran como "no re-medidas", por lo que no hay garantia documentada de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento en Strix Halo: no hay latencia ni throughput publicados para esta version.
- Concurrencia de 1 peticion: no apto para cargas con multiples usuarios simultaneos sin escalado externo.
- Modalidades no soportadas: Loom no admite entrada de imagen ni audio aunque el modelo upstream si las tenga.
- Tool calling, razonamiento y muestreo: estado "no determinado"; no conviene asumir su funcionamiento en produccion.
- Licencia: el repositorio declara MIT, pero los pesos derivan de un modelo de Google cuyo uso comercial puede estar sujeto a condiciones adicionales no detalladas aqui; conviene revisar la licencia del modelo base antes de desplegar.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la tarjeta; son riesgos generales de los modelos de lenguaje de 31B cuantizados a 4 bits.
- Idiomas: no se detallan los idiomas soportados.
- Repositorio sin descargas ni likes y con tamano de 0.0 GB en metadatos, lo que sugiere que los artefactos pueden no estar completos o no haberse publicado aun.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/google-gemma-4-31B-it-qat-q4_0-loom
- Modelo base GGUF: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-gguf
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Nota: los resultados de busqueda web devueltos corresponden a Loom (herramienta de grabacion de video) y a la marca de ropa Loom, sin relacion con este runtime; no se han incluido como fuentes relevantes.
