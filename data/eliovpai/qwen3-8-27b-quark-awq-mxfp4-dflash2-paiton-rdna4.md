# EliovpAI/Qwen3.8-27B-Quark-AWQ-MXFP4-DFlash2-Paiton-RDNA4

## Resumen

Qwen3.8-27B-Quark-AWQ-MXFP4-DFlash2-Paiton-RDNA4 es un artefacto de despliegue, no un modelo entrenado desde cero. Lo publica EliovpAI y empaqueta el checkpoint Qwen3.8-27B (27 000 millones de parametros, familia Qwen3.8) en formato MXFP4/NVFP4 junto con un runtime compilado de vLLM para ROCm sobre GPUs AMD RDNA4 (gfx1201), concretamente la Radeon AI PRO R9700 de 32 GB. El objetivo es hacer viable la inferencia de un modelo de 27B con contexto muy largo en hardware AMD de consumo profesional, algo que el ecosistema CUDA/Blackwell cubre de serie pero que en RDNA4 requiere trabajo de compilacion y cuantizacion especifico.

La pieza tecnica diferencial es DFlash2, un cabezal de decodificacion especulativa (draft model) que acelera la generacion aceptando varios tokens por paso del modelo objetivo. El paquete combina pesos MXFP4 del checkpoint de Unsloth con el draft DFlash2 en FP8 de tcclaviger, y anade un launcher que fija la imagen de contenedor por digest. Segun la model card, un unico contenedor sirve tanto la ruta MXFP4 como una ruta opcional de pesos de 3 bits, con cache de prefijo, soporte de imagenes y hasta 262 144 tokens por peticion.

Es relevante ahora porque demuestra que un 27B cuantizado a 4 bits puede correr con contexto de 200K o mas en una sola GPU de 32 GB, con throughput de 156-180 tok/s en decodificacion de una peticion y cerca de 480-490 tok/s agregados con ocho peticiones concurrentes. La ficha describe el artefacto tal como lo publica su autor; los datos de rendimiento proceden de sus propias mediciones y no han sido replicados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.8), con decodificacion especulativa DFlash2 |
| Parametros totales | 27 000 millones (modelo objetivo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 65 536 tokens por defecto; 200 000 en perfil largo; 262 144 en modo long-kv4; 524 288 experimental |
| Tipos de cuantizacion | MXFP4, NVFP4 (checkpoint Unsloth), FP8 (draft DFlash2), INT3/W3Rot (ruta alternativa) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors cuantizados (NVFP4/MXFP4/FP8) cargados via runtime Paiton |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de la familia Qwen3.8 con 27 000 millones de parametros. No hay informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos detalles corresponden al modelo original de Qwen y no se reproducen aqui. Lo que si documenta el autor es la capa de despliegue: los pesos se cargan en formato NVFP4 (checkpoint de Unsloth) a traves de una ruta de ejecucion MXFP4 implementada en el plugin Paiton para vLLM sobre ROCm 10, con kernels compilados especificamente para gfx1201 (RDNA4).

La innovacion principal es DFlash2, un modelo borrador en FP8 que actua como cabezal de decodificacion especulativa. El modelo objetivo propone tokens y el borrador los verifica en paralelo, de modo que se aceptan varios tokens por iteracion y se reduce el coste por token generado. El runtime anade cache de prefijo (APC), gestion de KV cache en cuatro niveles de precision (hasta kv4 para sesiones de codigo largas) y la posibilidad de extender la cache a RAM del sistema o a NVMe, lo que permite conservar el estado entre reinicios del contenedor. El launcher fija la imagen por digest SHA-256, de modo que no hace falta autenticarse en el registro para desplegar.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 262 144 tokens en el modo long-kv4.
- Generacion de codigo: la model card reporta HumanEval de 95,12 en la ruta MXFP4 y 92,68 en la ruta de 3 bits con kv4.
- Matematicas: GSM8K de 95,68 en MXFP4 y 95,45 en el modo de codigo de 3 bits.
- Tool calling en XML, validado tanto en modo ordinario como en streaming, segun las pruebas del autor.
- Procesamiento de imagenes: el perfil con `--vision` reduce la cache de texto disponible pero habilita entradas visuales, util para capturas de pantalla.
- Modo thinking opcional, controlado mediante `chat_template_kwargs.enable_thinking` en la API compatible con OpenAI.
- Cache de prefijo persistente, incluso tras reiniciar el contenedor en el modo `--extend-cache`.
- Servidor compatible con la API de OpenAI en `/v1/chat/completions`, con nombre de modelo `Qwen3.8`.

## Casos de uso

- Agentes de codigo de sesion larga: el modo `long-kv4` mantiene 262 144 tokens y, segun el autor, resolvio el 87,5 % de tareas en sesiones de 20 turnos que crecian de 100K a 181K tokens sin degradacion. Encaja en asistentes tipo IDE que acumulan historial de repositorio.
- Analisis de documentos extensos: el perfil de 200 000 tokens permite procesar un informe completo o un expediente legal en una sola peticion, con cache de prefijo para reutilizar el documento entre preguntas.
- Revision de capturas de pantalla y UI: la ruta con `--vision` admite imagenes junto a texto, adecuada para agentes que inspeccionan interfaces o diagramas y generan parches.
- Atencion al cliente multi-turno: con 65 536 tokens por peticion y 174 634 tokens de cache de texto compartida, un mismo servidor atiende varias conversaciones concurrentes sin recargar contexto.
- Generacion de codigo en pipelines de CI/CD: el endpoint compatible con OpenAI y el tool calling en streaming permiten integrarlo en herramientas que invocan funciones del repositorio (ejecutar tests, abrir PRs) desde un runner con GPU AMD.
- Evaluacion de modelos en hardware AMD: sirve como banco de pruebas para medir el impacto de MXFP4 frente a INT3 en calidad (las tablas muestran una caida de MMLU-Pro de 62,57 a 59,93 al bajar a 3 bits) antes de fijar una configuracion de produccion.
- Despliegue en estaciones de trabajo con Radeon AI PRO R9700: una sola tarjeta de 32 GB sostiene el modelo, el draft y la cache KV, lo que evita clusters multi-GPU para prototipos internos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (no verificados de forma independiente):

| Metrica | `run-mxfp4.sh` | `run-3bit.sh` | `run-3bit.sh --mode long-kv4` |
|---|---:|---:|---:|
| GSM8K | 95,68 | 95,22 | 95,45 |
| HumanEval | 95,12 | 94,51 | 92,68 |
| MMLU-Pro | 62,57 | 60,57 | 59,93 |
| Decodificacion, 1 peticion (tok/s) | 156 | 180 | 173 |
| 8 peticiones concurrentes, salida total (tok/s) | 428 | 489 | 479 |

| Perfil | Tokens por peticion | Cache de texto compartida | Peticiones largas simultaneas | Cache de prefijo |
|---|---:|---:|---|---|
| MXFP4 65K | 65 536 | 174 634 | 2 | no |
| MXFP4 long | 200 000 | una peticion | 1 | si |
| 3 bits 65K | 65 536 | 393 216 | 6 | no |
| 3 bits long | 262 144 (245 000 con imagenes) | 316 325 | 1 mas cortas | si |
| 3 bits long-kv4 | 262 144 | 628 877 | 2 mas una de 100K | si |
| 3 bits long-512k (experimental) | 524 288 | 594 290 | 1 mas cortas | si |

En sesiones de codigo de 20 turnos (100K a 181K tokens) el modo de 3 bits con kv4 resolvio el 87,5 % de las tareas, frente al 83,75 % del perfil MXFP4 long.

## Requisitos de hardware

- GPU: una Radeon AI PRO R9700 con 32 GB de VRAM y acceso a dispositivo AMD funcional; es el unico acelerador validado en la model card.
- Plataforma: Linux x86-64, Python 3 y Docker; el runtime se distribuye como imagen de contenedor de aproximadamente 9,6 GB sin pesos.
- VRAM: el modelo objetivo en MXFP4/NVFP4 ocupa del orden de 14-16 GB, el draft DFlash2 en FP8 anade unos pocos GB, y el resto queda para cache KV; la configuracion de 262 144 tokens con kv4 exige los 32 GB completos.
- Almacenamiento: los pesos se descargan aparte con la CLI `hf`; el modo `--extend-cache` puede volcar entre 0,7 y 2,8 millones de tokens de cache a RAM o NVMe.
- Despliegue: plugin Paiton sobre vLLM 0.29 con ROCm 10, lanzado mediante scripts `run-mxfp4.sh` y `run-3bit.sh`; no se documenta soporte para llama.cpp, Ollama ni TGI.
- Throughput: 156-180 tok/s en una peticion y 428-489 tok/s agregados con ocho peticiones, medidos en la R9700.
- No se documenta compatibilidad con GPUs NVIDIA ni con otras arquitecturas AMD distintas de gfx1201.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Hardware objetivo | Licencia |
|---|---:|---:|---|---|---|
| Qwen3.8-27B MXFP4 + DFlash2 (este) | 27B | 65K-262K (512K experimental) | MXFP4, NVFP4, INT3, FP8 draft | Radeon AI PRO R9700 (RDNA4) | no disponible |
| unsloth/Qwen3.8-27B-NVFP4 | 27B | no disponible | NVFP4 | NVIDIA Blackwell | no disponible |
| tcclaviger/Qwen3.8-27B-DFlash2-FP8 | 27B | no disponible | FP8 | no disponible | no disponible |
| EliovpAI/Qwen3.8-27B-W3Rot-INT3-Paiton-RDNA4 | 27B | hasta 262K | INT3 | Radeon AI PRO R9700 (RDNA4) | no disponible |

Las tres alternativas son variantes del mismo modelo base Qwen3.8-27B, no modelos distintos; la comparacion real es de formato y plataforma. La ruta NVFP4 de Unsloth apunta a NVIDIA, la FP8 de tcclaviger sirve como draft, y la INT3 de EliovpAI es la variante de menor precision del mismo autor, con menor calidad medida (MMLU-Pro 59,93 frente a 62,57) pero mayor cache disponible.

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion disponible; antes de uso comercial hay que verificar la licencia del modelo base Qwen3.8 y la del plugin Paiton.
- Los benchmarks son mediciones del autor en una unica configuracion de hardware; no hay replicacion independiente y las cifras de calidad pueden no trasladarse a otros entornos.
- El artefacto esta atado a RDNA4 (gfx1201) y a una version concreta de vLLM y ROCm; no funcionara en GPUs NVIDIA ni en generaciones AMD anteriores sin recompilar kernels.
- El modo de 512K tokens esta marcado como experimental y solo admite una peticion larga simultanea.
- La cuantizacion a 3 bits reduce la calidad de forma medible (MMLU-Pro cae 2,64 puntos respecto a MXFP4); para tareas sensibles conviene la ruta MXFP4.
- Riesgo de alucinacion inherente a un modelo de 27B, no caracterizado en la model card; no hay evaluacion de sesgos ni de robustez.
- La model card no documenta idiomas soportados; el comportamiento multilingue depende del modelo base y no esta validado en este empaquetado.
- El repositorio tiene 0 descargas y 3 likes en el momento de la consulta, y su tamano declarado es de 0,0 GB, lo que sugiere que los pesos no estan alojados en el propio repo sino referenciados.
- El servidor expone la API en `127.0.0.1:18982` sin mencion de autenticacion; no debe exponerse directamente a Internet.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EliovpAI/Qwen3.8-27B-Quark-AWQ-MXFP4-DFlash2-Paiton-RDNA4
- Repositorio del plugin Paiton: https://github.com/Eliovp-BV/paiton-vllm-plugin
- README del modelo en el plugin: https://github.com/Eliovp-BV/paiton-vllm-plugin/blob/main/models/Qwen3.8-MXFP4-DFlash2/README.md
- Resultados de contexto largo: https://github.com/Eliovp-BV/paiton-vllm-plugin/blob/main/models/Qwen3.8-MXFP4-DFlash2/README.md#current-benchmark-results
- Checkpoint objetivo NVFP4: https://huggingface.co/unsloth/Qwen3.8-27B-NVFP4
- Draft DFlash2 FP8: https://huggingface.co/tcclaviger/Qwen3.8-27B-DFlash2-FP8
- Variante de 3 bits del mismo autor: https://huggingface.co/EliovpAI/Qwen3.8-27B-W3Rot-INT3-Paiton-RDNA4
- Imagen de contenedor: `ghcr.io/eliovp/paiton-vllm-plugin:qwen38-rocm10-vllm029-20261005-r1`
