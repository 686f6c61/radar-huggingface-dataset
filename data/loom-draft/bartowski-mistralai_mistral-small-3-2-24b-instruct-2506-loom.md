# loom-draft/bartowski-mistralai_Mistral-Small-3.2-24B-Instruct-2506-loom

## Resumen

Este repositorio no contiene un modelo nuevo, sino un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF cuantizado Q4_K_M de Mistral Small 3.2 24B Instruct 2506, en su variante publicada por bartowski. El paquete lo publica la cuenta `loom-draft` y se ha generado con la herramienta `loom-port` (commit `85a695125d`), compilada contra ROCm/hrx-system `cffb8e5e85`, sin intervención de un LLM en el proceso de conversión. El objetivo es ejecutar el modelo en GPUs AMD mediante el runtime Loom, en particular en los APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El modelo subyacente es Mistral Small 3.2 24B Instruct 2506, un transformer denso de 24.000 millones de parametros con licencia Apache 2.0 en su version original; el paquete Loom declara licencia MIT. El repositorio ocupa 0,1 GB, lo que corresponde a los programas generados, el tokenizador y los metadatos, no a los pesos completos del modelo, que se referencian desde el GGUF de origen.

Su relevancia es acotada pero tecnica: demuestra el estado del soporte de Loom para modelos Mistral en hardware AMD, con una API compatible con OpenAI (`/v1/chat/completions`), contexto de 40.960 tokens por peticion y un maximo de 4.096 tokens de salida. Es un runtime en estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo y las mediciones de rendimiento y correctitud en Strix Halo aun no se han repetido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Mistral Small 3.2 24B Instruct 2506); el paquete contiene programas Loom generados |
| Parametros totales | 24B (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom usa ese checkpoint |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT (segun el paquete); el modelo base Mistral Small 3.2 se distribuye bajo Apache 2.0 |
| Formato de pesos | GGUF de origen (`mistralai_Mistral-Small-3.2-24B-Instruct-2506-Q4_K_M.gguf`); el paquete usa `program/*.loom` y `weights.loom` |
| Tamano del repositorio | 0,1 GB |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Plataforma objetivo | AMD gfx1151 (Ryzen AI Max+ 395 "Strix Halo") |

## Arquitectura y entrenamiento

El modelo subyacente, Mistral Small 3.2 24B Instruct 2506, es un transformer denso de 24.000 millones de parametros desarrollado por Mistral AI. La informacion disponible en este repositorio no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden a la model card original de Mistral AI, que no se incluye aqui. La variante 3.2 anade capacidad de entrada de imagen en el modelo original, aunque el runtime Loom no la soporta.

Lo especifico de este repositorio es la capa de ejecucion: `loom-port` traduce el checkpoint GGUF a programas Loom (`.loom`) y a un fichero `weights.loom`, con un `llm_config.json` que describe la configuracion usada para generarlos. El paquete se compilo contra ROCm/hrx-system `cffb8e5e85` con backports del runtime de loom-port, y el generador es determinista respecto al GGUF (sin LLM en el bucle). La model card indica que la decodificacion especulativa, el modo de razonamiento y el razonamiento con esfuerzo no aplican a este paquete.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI.
- Contexto de hasta 40.960 tokens por peticion y hasta 4.096 tokens de salida.
- Una unica peticion concurrente por instancia.
- Tool calling / function calling: estado "no determinado" en la model card; no hay evidencia registrada.
- Razonamiento o modo thinking: no aplica en este paquete.
- Decodificacion especulativa: no aplica.
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la admite.
- Entrada y salida de audio: no aplica.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de chat local en un APU Strix Halo: el paquete se sirve con `loom-serve --model=... --device=amdgpu://...` y expone `/v1/chat/completions`, lo que permite integrarlo con clientes compatibles con OpenAI sin depender de la nube.
- Evaluacion de rendimiento de Loom frente a llama.cpp: el repositorio incluye un `REPORT.md` y un `info.json` con el metodo de medicion, pensados para comparar ambos runtimes sobre el mismo GGUF Q4_K_M.
- Validacion de kernels generados: las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) permiten comprobar que los kernels Loom reproducen la salida de llama.cpp token a token y que las probabilidades de siguiente palabra se acercan a las del modelo en f32.
- Pruebas de integracion en pipelines de desarrollo: la API compatible con OpenAI y el limite de 40.960 tokens permiten probar prompts largos (documentos de 1k-32k tokens) en un entorno local AMD.
- Prototipado de asistentes con contexto largo: con 40.960 tokens por peticion y 4.096 de salida, el paquete sirve para resumir o consultar documentos extensos en una sola pasada.
- Escenarios de un solo usuario concurrente: la limitacion a 1 peticion concurrente lo hace adecuado para estaciones de trabajo individuales o entornos de desarrollo, no para servicios multiusuario.
- Verificacion de compatibilidad de Lemonade: el paquete se distribuye con instrucciones para `lemonade pull`, util para probar el flujo de despliegue de Lemonade cuando se publique una version de hrx-loom que incluya la revision necesaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para este paquete en Strix Halo (gfx1151) no se han vuelto a medir, y todas las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El checkpoint de origen es Q4_K_M de un modelo de 24B; el paquete no publica una cifra de memoria.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la model card.
- Compatibilidad con GPU consumer: no disponible; el paquete esta generado para el backend ROCm/hrx-system y el dispositivo `amdgpu://`.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o compilacion desde el commit `85a695125d` de loom-port) y Lemonade (`lemonade pull`), con la advertencia de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servir estos programas.
- Ajustes de ejecucion documentados: `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU y `--pool_backing=fixed` para reservar el pool de memoria por adelantado.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo aun no se han repetido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (loom-draft) | 24B (base) | 40.960 tokens | MIT (paquete) / Apache 2.0 (base) | Loom (`.loom`), runtime hrx-loom | Borrador; no servible con hrx-loom 0.3.0 ni Lemonade publicados |
| `bartowski/mistralai_Mistral-Small-3.2-24B-Instruct-2506-GGUF` | 24B | No disponible | Apache 2.0 (modelo base) | GGUF Q4_K_M, llama.cpp | Publicado y referenciado como origen |
| Mistral Small 3.2 24B Instruct 2506 (original) | 24B | No disponible | Apache 2.0 | Pesos originales de Mistral AI | Publicado por Mistral AI; no se detalla en la informacion proporcionada |

La comparativa se limita a estos tres elementos porque la informacion proporcionada no incluye datos de otros modelos de la misma categoria. No hay datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con loom-port `85a695125d` y requieren compilar `loom-serve` desde ese commit; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos.
- Sin evidencia de correctitud registrada: todas las puertas de correctitud figuran como no medidas en Strix Halo, por lo que no hay garantia documentada de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput para este paquete.
- Concurrencia limitada a 1 peticion: no es adecuado para servicios multiusuario.
- Sin soporte de imagen: el modelo original admite entrada de imagen, pero Loom no la soporta en este paquete.
- Tool calling y muestreo sin determinar: el estado de ambas funciones es "not determined", lo que impide asumir su funcionamiento en produccion.
- Sin modo de razonamiento ni decodificacion especulativa.
- Idiomas soportados no disponibles en la informacion proporcionada.
- Licencia: el paquete declara MIT, pero el modelo base Mistral Small 3.2 se distribuye bajo Apache 2.0; conviene verificar las condiciones de ambos antes de un uso comercial.
- Sesgos y riesgo de alucinacion: no hay informacion especifica en la model card del paquete; son los inherentes al modelo base Mistral Small 3.2, no documentados aqui.
- El repositorio no contiene los pesos completos (0,1 GB); depende del GGUF de origen y de `loom-fetch` para resolverlos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-mistralai_Mistral-Small-3.2-24B-Instruct-2506-loom
- Checkpoint GGUF de origen: https://huggingface.co/bartowski/mistralai_Mistral-Small-3.2-24B-Instruct-2506-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
