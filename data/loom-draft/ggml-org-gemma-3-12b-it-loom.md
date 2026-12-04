# loom-draft/ggml-org-gemma-3-12b-it-loom

## Resumen

`loom-draft/ggml-org-gemma-3-12b-it-loom` no es un modelo entrenado desde cero, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `ggml-org/gemma-3-12b-it-GGUF`, en su cuantizacion Q4_K_M. El paquete lo publica el usuario `loom-draft` y esta orientado a la ejecucion del modelo Gemma 3 12B instruct sobre GPUs AMD concretas: el Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB). La generacion se realizo con la herramienta `loom-port`, sin intervencion de un LLM en el proceso.

El interes practico del artefacto es la portabilidad: empaqueta los pesos de Gemma 3 12B en un formato que `loom-serve` puede cargar directamente sobre ROCm/HIP, exponiendo una API compatible con `/v1/chat/completions` de OpenAI. El paquete declara una ventana de contexto de 131.072 tokens por peticion, 4 peticiones concurrentes y un maximo de 4.096 tokens de salida por preset. Los pesos subyacentes corresponden a Gemma 3 12B instruct, un transformer denso de Google DeepMind con capacidades multimodales de imagen en su version original.

La relevancia es acotada: el repositorio tiene 0 descargas y 0 likes, y la propia model card indica que las mediciones de rendimiento y las puertas de correccion no se han vuelto a medir para este paquete. Debe tratarse, por tanto, como un artefacto experimental de portabilidad para hardware AMD, no como un modelo nuevo ni como una distribucion validada en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 3 12B instruct, checkpoint GGUF sin modificar) |
| Parametros totales | 12B (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens por peticion (segun la tarjeta Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT (la del paquete); el modelo base Gemma 3 se rige por los terminos de Gemma |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programas `.loom` y `weights.loom` |
| Tamano del repo | 0.0 GB (segun Hugging Face) |
| Concurrencia | 4 peticiones concurrentes |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-compatible `/v1/chat/completions` |
| Hardware objetivo | Ryzen AI Max+ 395 "Strix Halo" (gfx1151); Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Herramienta de generacion | loom-port (sin LLM en el bucle) |

## Arquitectura y entrenamiento

El paquete no define una arquitectura propia: reutiliza el checkpoint `gemma-3-12b-it-Q4_K_M.gguf` de `ggml-org/gemma-3-12b-it-GGUF`, es decir, un transformer denso de 12.000 millones de parametros de la familia Gemma 3 de Google DeepMind, en su variante instruct y cuantizado a Q4_K_M. La capa de portabilidad la aporta `loom-port`, que genera kernels y programas `.loom` especificos para las arquitecturas AMD objetivo (gfx1151 y gfx1201) a partir de la configuracion del modelo (`llm_config.json`) y del tokenizador.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre las fases de RLHF o DPO aplicadas al modelo base dentro de la informacion proporcionada; esos datos corresponden a la model card original de Gemma 3, no a este repositorio. La tarjeta Loom documenta el proceso de empaquetado y las opciones de ejecucion (`--materialize=copy`, `completion_spin_ns=4294967295`, `--pool_backing=fixed`, `--parameter_mode=preload`), pero no describe innovaciones de arquitectura del modelo en si. Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) aparecen sin medicion registrada para este paquete.

## Capacidades

- Generacion de texto conversacional multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto largo: la tarjeta declara 131.072 tokens por peticion, lo que permite procesar documentos extensos en una sola solicitud.
- Concurrencia de hasta 4 peticiones simultaneas.
- Limite de 4.096 tokens de salida por peticion segun el preset.
- Tool calling: marcado como "not applicable" en la tarjeta de este paquete.
- Razonamiento / thinking: marcado como "not applicable".
- Decodificacion especulativa: marcada como "not applicable".
- Entrada de imagen: no soportada por Loom, aunque el modelo original Gemma 3 si la admite.
- Entrada y salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed): estado "not determined" en la tarjeta.
- Capacidades multilingues: no disponibles en la informacion proporcionada para este paquete.

## Casos de uso

- Despliegue local de un LLM de 12B en estaciones de trabajo con Ryzen AI Max+ 395: el paquete permite arrancar `loom-serve` y servir un endpoint compatible con OpenAI sobre la GPU integrada, sin depender de CUDA ni de servicios en la nube.
- Prototipado de asistentes conversacionales en entornos AMD: con 131.072 tokens de contexto por peticion se pueden mantener conversaciones largas o adjuntar documentos extensos en una sola llamada.
- Evaluacion de la cadena de herramientas Loom frente a llama.cpp: el paquete esta pensado para comparar kernels generados contra la referencia de llama.cpp sobre el mismo GGUF, util para equipos que investigan portabilidad de inferencia en ROCm.
- Procesamiento por lotes de documentos en local: la concurrencia de 4 peticiones y el contexto largo permiten resumir o extraer informacion de varios documentos simultaneamente en una Radeon AI PRO R9700 de 32 GB.
- Generacion de texto asistida en flujos internos sin conectividad: al ejecutarse sobre hardware local y con API compatible con OpenAI, puede integrarse en herramientas existentes que apunten a `http://127.0.0.1:8080`.
- Banco de pruebas de cuantizacion Q4_K_M: sirve para medir calidad y velocidad de Gemma 3 12B cuantizado en GPUs AMD especificas, comparando con otras cuantizaciones del mismo modelo base.
- Integracion en pipelines de investigacion sobre ROCm: al estar generado con `loom-port` sin LLM en el bucle, el paquete es reproducible y auditable para estudiar la generacion automatica de kernels.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp para Strix Halo (gfx1151) y Radeon AI PRO R9700 (gfx1201) "no se han vuelto a medir todavia". Todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured" en ambas GPUs, por lo que no hay evidencia registrada de calidad ni de velocidad para este paquete.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el peso Q4_K_M de un modelo de 12B ronda los 7-8 GB, pero la tarjeta no confirma la cifra ni el consumo del pool de memoria de Loom.
- GPU objetivo declaradas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151, memoria unificada) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB de VRAM).
- GPUs NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que esta generado para arquitecturas AMD concretas.
- Cabe en GPU de consumo: no confirmado; el paquete esta pensado para las dos GPUs AMD citadas.
- Despliegue: `loom-serve` con `hrx-loom[hf]==0.2.0`, instalado via `pipx`. Opciones relevantes: `--materialize=copy`, `--pool_backing=fixed`, `--parameter_mode=preload` y `completion_spin_ns=4294967295` para espera activa de finalizaciones en GPU.
- Latencia y throughput: no disponibles; la tarjeta no incluye mediciones para este paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/ggml-org-gemma-3-12b-it-loom` | 12B | 131.072 tokens | GGUF Q4_K_M empaquetado en `.loom` | MIT (paquete) | Solo AMD gfx1151 y gfx1201; sin mediciones registradas |
| `ggml-org/gemma-3-12b-it-GGUF` | 12B | 131.072 tokens (segun modelo base) | GGUF | Terminos de Gemma | Modelo base sin modificar; ejecutable con llama.cpp en multiples plataformas |
| Gemma 3 12B instruct (original) | 12B | 131.072 tokens | safetensors | Terminos de Gemma | Version multimodal de referencia de Google DeepMind |
| llama.cpp (runtime) | no aplica | depende del modelo | GGUF | MIT | Runtime de referencia usado por la propia tarjeta para comparar kernels |

La comparativa se limita al ecosistema inmediato del paquete; no se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; sin validacion externa.
- Sin mediciones de rendimiento ni de correccion: todas las puertas de la tarjeta figuran como no medidas para ambas GPUs objetivo.
- Restriccion de hardware severa: solo funciona en las arquitecturas AMD gfx1151 y gfx1201; no es portable a NVIDIA ni a otras GPUs AMD sin regenerar el paquete con `loom-port`.
- Sin soporte de imagen en Loom, aunque el modelo Gemma 3 original si es multimodal.
- Tool calling, thinking mode y decodificacion especulativa marcados como no aplicables en este paquete.
- Muestreo con estado "not determined": el comportamiento de temperature, top_k y seed no esta verificado.
- Licencia: el paquete declara MIT, pero los pesos subyacentes son de Gemma 3 y estan sujetos a los terminos de uso de Gemma; conviene revisar la compatibilidad para uso comercial antes de desplegar.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; aplican los del modelo base Gemma 3 12B instruct.
- Idiomas soportados: no especificados en este paquete.
- Fecha de creacion futura (2026-11-30) en los metadatos de Hugging Face, lo que sugiere que el artefacto es experimental y puede cambiar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/ggml-org-gemma-3-12b-it-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/gemma-3-12b-it-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Herramienta loom-port: https://github.com/loom-fun/loom-port
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/

Nota: los resultados de busqueda web devueltos corresponden a servicios no relacionados (Loom.com de grabacion de video y Loom.fr de ropa) y no aportan informacion tecnica sobre este modelo; se han descartado.
