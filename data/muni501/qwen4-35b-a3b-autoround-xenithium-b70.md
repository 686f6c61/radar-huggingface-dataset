# muni501/Qwen4-35B-A3B-AutoRound-Xenithium-B70

## Resumen

Qwen4-35B-A3B-AutoRound-Xenithium-B70 es una conversion comunitaria no oficial del modelo Qwen4-35B-A3B de Qwen, empaquetada en formato int4 especificamente para el motor de inferencia Xenithium sobre pares de GPU Intel Arc Pro B70. El autor, muni501, ha preparado un "pack nativo" que combina los expertos del modelo MoE cuantizados a int4 con group size 128 mediante AutoRound, junto con un tronco de atencion completa dequantizado a BF16, de forma que otro despliegue de Xenithium pueda servir el modelo sin necesidad de rehacer la conversion.

El modelo base es un transformer de tipo mixture-of-experts (MoE) con 40 capas, 256 expertos con top-8 activos y una ventana de contexto de 1M tokens, segun el config.json incluido. La arquitectura interna se identifica como `qwen4_exp` y el pipeline declarado es image-text-to-text, aunque la vision no esta integrada en este empaquetado: la fase 1 cubre solo texto.

La relevancia de esta ficha radica en que documenta un artefacto de cuantizacion orientado a hardware concreto (Intel Arc Pro B70, Level Zero, tensor parallelism 2), con decisiones de empaquetado poco habituales (expertos int4 y tronco BF16 separados) y con limitaciones funcionales medibles, como la supresion del tool calling cuando el modo thinking esta activo. Es util para quien evalue desplegar MoE grandes en GPUs Intel o quiera entender el estado del ecosistema de cuantizacion AutoRound aplicado a Qwen4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (model_type: qwen4_exp), 40 capas, 256 expertos top-8, atencion completa en 10 capas (11, 15, 19, ... 39) |
| Parametros totales | 35B (segun denominacion del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | 1.048.576 tokens (1M) en config; servido a 262.144 tokens en la configuracion de referencia |
| Tipos de cuantizacion | Expertos int4 con group size 128 (AutoRound, empaquetado auto_gptq); tronco de atencion completa en BF16; KV cache int8-v4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | Artefactos nativos de Xenithium: `native/experts-L00.s4.tp2` ... `experts-L39.s4.tp2` (16 GB), `trunk-bf16.safetensors` (545 MB), `model_extra_tensors.safetensors` (1,7 GB); no es un repo cargable con `from_pretrained` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos: 40 capas, 256 expertos con enrutamiento top-8 y un contexto declarado de 1M tokens. La innovacion del empaquetado de muni501 consiste en separar el modelo en dos componentes con precisiones distintas: los tensores de expertos se cuantizan a int4 con group size 128 mediante AutoRound (calentado, empaquetado con formato auto_gptq) y se distribuyen en 40 ficheros con layout TP2 (tensor parallelism 2); el tronco de atencion completa de las 10 capas con atencion global (capas 11, 15, 19, ... 39) se mantiene dequantizado en BF16 para preservar calidad en las proyecciones q/k/v/o.

El pack incluye ademas tensores MTP (multi-token prediction) en `model_extra_tensors.safetensors`, necesarios para que el drafter DFlash2 de Xenithium funcione sin rehacer la conversion, y la configuracion de cuantizacion con metadatos AutoRound (`bits: 4`, `group_size: 128`, `quant_method: auto-round`). No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base paso por RLHF o DPO. El repositorio excluye deliberadamente los 13 shards BF16 originales (~78 GB) y el indice `model.safetensors.index.json`, por lo que la carga debe hacerse por ruta explicita y no mediante `from_pretrained` sobre el directorio.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat Qwen4 incluida (`chat_template.jinja`).
- Razonamiento con modo thinking configurable mediante `reasoning_effort` (valores aceptados: `xhigh`, `high`, `low`, `off`).
- Tool calling / function calling, con la salvedad critica de que solo funciona con thinking desactivado en este empaquetado.
- Razonamiento multi-paso y soporte de agentes, validado con un pipeline TradingAgents de investigacion y PM.
- Decodificacion especulativa mediante drafter DFlash2 (tensores MTP incluidos, matrices del drafter a 8 bits con `XEN_DRAFTER_INT4=0`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: el pipeline se declara image-text-to-text y se incluyen preprocesadores de imagen y video, pero la vision no esta integrada en este pack (fase 1 solo texto).

## Casos de uso

- Agentes de investigacion financiera: el pipeline TradingAgents medido en la model card (un ticker completo de research + PM en ~92 s con thinking off) demuestra que el modelo puede orquestar cadenas de herramientas y pasos intermedios en produccion sobre 2x Arc Pro B70.
- Asistencia conversacional de contexto largo: con 262k tokens servidos y KV cache int8-v4, encaja en escenarios de analisis de documentos extensos, historiales de soporte o bases de conocimiento inyectadas en contexto.
- Generacion de codigo con function calling: requiere ejecutar el bake con `enable_thinking: false` y `chat_template_kwargs {"enable_thinking": false}` para obtener `finish=tool_calls`; valido para pipelines de CI/CD que necesiten invocar herramientas externas de forma estructurada.
- Razonamiento profundo por lotes: con `reasoning_effort: high` y thinking activo alcanza ~279 tok/s en decodificacion de un solo stream, adecuado para tareas de analisis que priorizan calidad sobre latencia interactiva.
- Despliegue en infraestructura Intel Arc: el pack esta pensado para pares de Arc Pro B70 de 32 GB con Level Zero y TP2, lo que permite servir un MoE de 35B en hardware no NVIDIA sin reconvertir pesos.
- Sustitucion de backends en entornos Xenithium existentes: al ser un pack nativo pre-horneado, otro checkout de Xenithium puede arrancar el servidor con `XEN_MODEL` apuntando al repo y `XEN_Q38_TP=2` sin repetir el proceso de AutoRound.
- Evaluacion comparativa de cuantizacion: util para medir el impacto de int4 g128 en expertos frente a BF16 en el tronco, con artefactos verificables mediante el script de comprobacion incluido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta metricas de serving medidas en el par de referencia (2x Intel Arc Pro B70, 32 GB cada una, 262k de contexto, 8 slots):

| Metrica | Valor |
|---|---|
| Decodificacion single-stream con thinking on | ~232 tok/s |
| Decodificacion single-stream con `reasoning_effort: high` | ~279 tok/s |
| Pipeline TradingAgents completo (research + PM, thinking off) | ~92 s de wall time |
| Contexto servido en la configuracion de referencia | 262.144 tokens |
| Slots concurrentes | 8 |

## Requisitos de hardware

- VRAM estimada: el repo ocupa 18,9 GB en disco; en la configuracion de referencia se sirve sobre 2x Intel Arc Pro B70 de 32 GB cada una (64 GB totales) con TP2 y reserva de 0,25.
- GPU recomendadas: par de Intel Arc Pro B70 (32 GB) con Level Zero; el pack esta horneado para ese layout TP2 concreto.
- GPU de consumo: no hay datos que confirmen funcionamiento en GPUs de consumo; el formato nativo Xenithium y el requisito de TP2 sobre Arc Pro B70 apuntan a un despliegue de gama profesional.
- Opciones de despliegue: motor Xenithium (`qwen38`) con `scripts/start-server.sh`, flags `--drafter-cut 0 --step-rows 32`, `--kv int8-v4 --kv-split heads --reserve 0.25`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~232 tok/s en decodificacion single-stream con thinking on y ~279 tok/s con `reasoning_effort: high`; ~92 s para un pipeline agéntico completo con thinking off.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AutoRound-Xenithium-B70 (este) | 35B totales / 3B activos | 1M (262k servido) | int4 g128 expertos + BF16 tronco | Apache-2.0 | Hugging Face, 25 descargas, 0 likes |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M | BF16 original | Apache-2.0 | Hugging Face, oficial de Qwen |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre este pack y el modelo base ni con otras cuantizaciones, por lo que la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Conversion no oficial: es un trabajo comunitario de muni501, no un release de Qwen; la calidad del artefacto no esta respaldada por el equipo original.
- Tool calling suprimido con thinking activo: con thinking on, `tool_calls=0` en las pruebas del autor; cualquier caller de salida estructurada debe ejecutar el bake con `enable_thinking: false`.
- `content` vacio con thinking on: todo el turno se vuelca en `message.reasoning`; hay que desactivar thinking o puentear `reasoning` a `content` en el cliente.
- `reasoning_effort` restringido a `xhigh`/`high`/`low`/`off`; no admite `medium` ni `none`, y `off` entra en conflicto con `enable_thinking: true`.
- Identificador de modelo ligado al nombre del directorio: renombrar la carpeta cambia el id servido y rompe clientes fijados a `qwen4-35b-a3b-autoround`.
- Vision no integrada: aunque el pipeline se declare image-text-to-text, la fase 1 es solo texto.
- Carga no estandar: no se puede usar `from_pretrained` sobre el directorio; requiere ruta explicita y el motor Xenithium.
- Idiomas soportados no documentados: no hay informacion sobre cobertura multilingue ni sesgos por idioma.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplican los riesgos habituales de un modelo generativo sin benchmarks publicados.
- Licencia Apache-2.0 permite uso comercial, pero los artefactos de cuantizacion se entregan "as-is" sin garantia.
- Dependencia de hardware concreto: el layout TP2 y el motor Xenithium limitan la portabilidad a otros backends o GPUs.

## Enlaces

- Repositorio del modelo: https://huggingface.co/muni501/Qwen4-35B-A3B-AutoRound-Xenithium-B70
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Motor Xenithium: https://github.com/Niluthon/xenithium
