# mobilint/HyperCLOVAX-SEED-Text-Instruct-0.5B-aries-rc

## Resumen

HyperCLOVAX-SEED-Text-Instruct-0.5B-aries-rc es una compilacion cuantizada del modelo HyperCLOVAX-SEED-Text-Instruct-0.5B de NAVER Cloud, preparada por Mobilint para ejecutarse en su acelerador NPU aries-rc. El upstream es un modelo de lenguaje conversacional de aproximadamente 0,5B parametros (113.246.208 parametros segun los metadatos del Hub) afinado para instrucciones, y esta variante sustituye los pesos originales por un paquete compilado que el runtime de Mobilint carga directamente en hardware.

El repositorio no es un checkpoint de proposito general: el modelo solo funciona en una NPU aries-rc con el runtime qb y el driver correspondientes. Incluye tanto el binario compilado (`decoder.mxq`) como `model.safetensors` y un proxy de transformers (`proxy_llama.py`) para integrarse con `transformers-mblt` y `vllm-mblt`.

Su relevancia es acotada pero concreta: permite desplegar un modelo instruct de 0,5B sobre silicio NPU de bajo consumo en lugar de GPU, con cuantizacion entera de 8 bits en pesos y 8/16 bits en activaciones, y con una cache maxima configurada de 8192 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo LLaMA (tag `mobilint-llama`), cuantizada y compilada para NPU aries-rc |
| Parametros totales | 113.246.208 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | `maxSequenceLength` 1024; `maxCacheLength` 8192; `maxCoreDataLength` 256 |
| Tipos de cuantizacion | Pesos en 8 bits y activaciones en 8/16 bits segun proyeccion (ffn.down, ffn.gate, ffn.up y output con activaciones de 16 bits; head, key, query, router y value con activaciones de 8 bits); sin sobreescritura por capa |
| Idiomas soportados | No disponible |
| Licencia | `other` - HyperCLOVA X SEED Model License Agreement |
| Formato de pesos | `model.safetensors` (452.984.968 bytes) y binario compilado `decoder.mxq` (626.888.561 bytes) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only del estilo LLaMA, segun el tag `mobilint-llama`, con atencion por proyecciones query/key/value/output y un bloque FFN con gate, up y down. La variante compilada (`aries-rc-all-c8k-rk`) fija el plan de ejecucion para la NPU: modo de inferencia `all`, batch de runtime 1 y modos de nucleo `single`, `global4` y `global8` compilados conjuntamente, donde `config.json` selecciona uno al cargar (por defecto `global8`). El tamano de chunk de prefill por modo de nucleo es 128 (`single`), 256 (`global4`) y 512 (`global8`). La cuantizacion es estatica a 8 bits en todos los pesos, con activaciones mixtas de 8 y 16 bits segun la proyeccion, y no hay overrides de precision por capa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el upstream empleo RLHF, DPO u otras fases de alineamiento. Mobilint indica haber modificado respecto al checkpoint upstream (`3da5046fb0195d14f2497de198136987d35fd644`) los ficheros `config.json`, `generation_config.json` y `tokenizer_config.json`, ademas de anadir el binario compilado y el proxy de ejecucion.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones, heredado del upstream `HyperCLOVAX-SEED-Text-Instruct-0.5B`.
- Ejecucion en transformers mediante `transformers-mblt` y en vLLM mediante `vllm-mblt`, ambos con `trust_remote_code=True`.
- Inferencia en NPU aries-rc con seleccion de modo de nucleo (`single`, `global4`, `global8`).
- Cache de hasta 8192 tokens para decodificacion autoregresiva, con `maxSequenceLength` de 1024.
- Soporte de tool calling, razonamiento multi-paso, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (el campo de idiomas no esta poblado).

## Casos de uso

- Despliegue en dispositivos con NPU aries-rc: el modelo esta compilado para ese acelerador concreto, de modo que sustituye a una GPU en equipos con restricciones de consumo y espacio termico, ejecutando un modelo instruct de 113M de parametros con pesos de 8 bits.
- Asistentes conversacionales en el borde: con `maxCacheLength` de 8192 tokens y batch de runtime 1, encaja en escenarios de un unico usuario por dispositivo que necesitan historial de conversacion moderadamente largo.
- Generacion de texto en linea dentro de productos aislados: al cargarse via `transformers` con `AutoModelForCausalLM`, se integra en servicios Python existentes sin infraestructura especifica de cuantizacion propia.
- Servidores de inferencia con vLLM: la integracion `vllm-mblt` permite exponer el modelo como endpoint compatible con la API de vLLM en entornos que ya usen ese servidor, con la salvedad del batch 1 compilado.
- Prototipado y pruebas de aceptacion de hardware: el paquete incluye todos los ficheros con SHA-256 y un manifiesto (`HF_RUNTIME_MANIFEST.json`), lo que permite validar la instalacion de runtime y driver antes de poner el modelo en produccion.
- Rellenado y reescritura de texto corto: con ventana de 1024 tokens por secuencia en prefill (`maxSequenceLength`), es adecuado para tareas de transformacion de texto acotadas sin conversacion extensa.
- Evaluacion comparativa de cuantizacion: al estar documentadas las anchuras de bit por proyeccion, sirve como referencia para medir el impacto de activaciones de 8 frente a 16 bits en la NPU frente al checkpoint upstream sin cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: NPU Mobilint aries-rc; el modelo no funciona en GPU ni CPU con los runtime habituales.
- Software necesario: runtime `qb` y driver compatibles con aries-rc, `transformers-mblt` 0.8.0 (y `vllm-mblt` para el servidor vLLM).
- VRAM estimada: no aplica; no es un modelo para GPU. El repo ocupa 1,1 GB e incluye `model.safetensors` (453 MB) y `decoder.mxq` (627 MB).
- Batch de runtime: fijado en 1 por la compilacion.
- Memoria de cache: hasta 8192 tokens (`maxCacheLength`).
- Opciones de despliegue: `transformers-mblt`, `vllm-mblt` y el runtime nativo qb con `HF_RUNTIME_MANIFEST.json`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/HyperCLOVAX-SEED-Text-Instruct-0.5B-aries-rc | 113.246.208 | `maxSequenceLength` 1024; cache 8192 | NPU aries-rc (exclusivo) | HyperCLOVA X SEED Model License Agreement | Repo publico en Hugging Face, 0 descargas y 0 likes en el momento de la consulta |
| naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-0.5B | No disponible | No disponible | GPU/CPU segun runtime estandar | HyperCLOVA X SEED Model License Agreement | Publico en Hugging Face (checkpoint upstream) |
| Alternativas de ~0,5B instruct de otros fabricantes | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Restriccion de hardware total: solo funciona en NPU aries-rc con runtime qb y driver compatibles; no es desplegable en GPU ni en infrastructura cloud convencional.
- Batch fijado en 1 en la compilacion, lo que limita el throughput en cargas concurrentes.
- `maxSequenceLength` de 1024 tokens; aunque la cache llega a 8192, la longitud de trabajo por secuencia esta acotada.
- La licencia no es estandar: `hyperclovax-seed` (HyperCLOVA X SEED Model License Agreement). Este repositorio no concede derechos adicionales sobre el acuerdo upstream; es necesario revisar el texto de la licencia antes de cualquier uso comercial.
- No hay informacion sobre idiomas soportados, sesgos, evaluaciones de alucinacion ni datos de entrenamiento; no es posible cuantificar riesgos de sesgo o factualidad a partir de la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el 2026-12-26, por lo que carece de validacion externa de la comunidad.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor (`proxy_llama.py`); conviene auditar ese fichero antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/HyperCLOVAX-SEED-Text-Instruct-0.5B-aries-rc
- Modelo upstream: https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-0.5B
- Checkpoint upstream fijado: https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-0.5B/tree/3da5046fb0195d14f2497de198136987d35fd644
- Licencia upstream: https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-0.5B/blob/3da5046fb0195d14f2497de198136987d35fd644/LICENSE
