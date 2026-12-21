# donach/thinkingcap-qwen3.8-27b-pd-prefill-p150x2

## Resumen

`thinkingcap-qwen3.8-27b-pd-prefill-p150x2` es un paquete de despliegue (bundle) publicado por el usuario donach que empaqueta el modelo ThinkingCap-Qwen3.8-27B, un fine-tune de Qwen/Qwen3.8-27B, en cuantización bfp4 (GPTQ, G2) para ejecutarse sobre dos tarjetas Tenstorrent Blackhole P150 en tensor-parallel 2. No es un modelo nuevo: es una imagen de contenedor con un entrypoint que lanza vLLM con el plugin de Tenstorrent y la configuración de producción `ship-cdr8g-vision-pd` (prefix caching, tier de KV en host de 52 GiB, borradores MTP K=3 y exportación de estado P/D).

Su propósito es servir como motor de prefill dentro de una arquitectura disaggregada prefill/decode (P/D split) donde el prefill corre en hardware Tenstorrent y el decode en NVIDIA, o bien como endpoint OpenAI-compatible autónomo sobre las dos P150. El contexto declarado es de 262.144 tokens con hasta 8 secuencias concurrentes, lo que lo sitúa en la gama de contexto largo para despliegues de inferencia especializados.

Es relevante porque documenta una ruta de despliegue concreta para hardware no-GPU con vLLM, incluyendo tool calling con parser `qwen3_xml`, separación de razonamiento con parser `qwen3` y exportación de KV de atención, estado de Gated DeltaNet y KV de MTP hacia un host de decode. El repo ocupa 6,6 GB y los pesos no están incluidos en la imagen: se descargan aparte desde `donach/ThinkingCap-Qwen3.8-27B-bfp4-GPTQ-tt`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Gated DeltaNet (según referencias a su estado en la exportación P/D); detalles completos no disponibles |
| Parametros totales | 27B (según nombre del modelo base Qwen/Qwen3.8-27B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | bfp4 (GPTQ, G2) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 bundle; pesos bajo sus propias licencias (`apache-2.0-bundle-weights-under-their-own-licenses`) |
| Formato de pesos | Pesos GPTQ servidos por vLLM con plugin Tenstorrent; repo del bundle 6,6 GB (imagen + entrypoint) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-27B, sobre el que se ha aplicado un fine-tune (ThinkingCap) y posteriormente una cuantización bfp4 con GPTQ en formato G2 para hardware Tenstorrent. La model card menciona explícitamente la exportación de "Gated DeltaNet state", lo que indica que la arquitectura incorpora capas de Gated DeltaNet (mecanismo de atención lineal/recurrente) junto con atención estándar; no se detalla la proporción ni la disposición exacta de capas.

El bundle en sí no aporta información sobre el entrenamiento del modelo base ni del fine-tune: no se indican número de tokens, composición del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento. La innovación técnica destacable está en el plano del despliegue: decodificación especulativa con borradores MTP K=3, prefix caching, tier de KV en host de 52 GiB y exportación de estado P/D (KV de atención, estado de Gated DeltaNet y KV de MTP) hacia un broker de decode, lo que permite separar prefill y decode entre hardware Tenstorrent y NVIDIA.

## Capacidades

- Generación de texto en formato chat y completions mediante API OpenAI-compatible (`/v1/chat/completions`, `/v1/completions`, `/v1/models`).
- Razonamiento con salida separada: el texto de pensamiento llega en el campo `reasoning` y el contenido final en `content` (parser `qwen3`).
- Tool calling / function calling habilitado con parser `qwen3_xml`: las peticiones con `tools` devuelven `tool_calls` y `finish_reason: tool_calls`.
- Soporte de contexto largo de hasta 262.144 tokens, con prefix caching para reutilización de prefijos.
- Hasta 8 secuencias concurrentes por instancia.
- Operación como motor de prefill en un P/D split con exportación de estado al host de decode (KV de atención, estado de Gated DeltaNet, KV de MTP).
- Operación autónoma como servidor TT-only OpenAI-compatible sin necesidad de host de decode.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión: la configuración de producción se llama `ship-cdr8g-vision-pd`, pero la model card no detalla capacidades de visión del modelo; no disponible.

## Casos de uso

- Servidor de prefill en arquitectura P/D disagregada: se despliega en dos P150 y se le pasa `--pd-decode=DECODE_HOST:18731` para que exporte KV de atención, estado de Gated DeltaNet y KV de MTP al broker de decode; el router de tt-stack-pub reparte las peticiones entre prefill TT y decode NVIDIA.
- Chat y razonamiento con contexto muy largo: con 262.144 tokens de ventana y prefix caching, es adecuado para asistentes que mantienen documentos extensos o historiales largos en contexto y reutilizan prefijos entre turnos.
- Agentes con tool calling: el parser `qwen3_xml` devuelve `tool_calls` estructurados, lo que permite integrar el endpoint en frameworks de agentes que encadenan llamadas a herramientas y razonamiento multi-paso.
- Evaluación de hardware Tenstorrent en pipelines de inferencia: el bundle permite medir latencia y throughput de prefill en P150x2 sin montar manualmente vLLM con el plugin TT, útil para comparar con alternativas GPU.
- Prototipado de aplicaciones OpenAI-compatible sobre hardware no-NVIDIA: al exponer la API estándar en el puerto 20000 (o 8000), cualquier cliente OpenAI puede apuntar al endpoint sin cambios de código.
- Procesamiento batch de prompts largos: la configuración de producción reporta unos 7,7k tok/s de prefill en frío a 4k tokens, 7,3k a 32k y 5,8k a 128k, lo que lo hace apto para tareas de prefill masivo de documentos antes de un decode separado.
- Despliegue mixto TT+NV en producción: combinando este bundle con el router y broker de tt-stack-pub se puede aprovechar el prefill en Tenstorrent y el decode en RTX, optimizando coste por token en cargas con prompts largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son de prefill en la configuración de producción (medidos con `docker run --network host --memory 76g` sobre el mismo contenido de imagen, no bajo `tt serve`):

| Escenario | Throughput de prefill en frío |
|---|---|
| 4k tokens | ~7,7k tok/s |
| 32k tokens | ~7,3k tok/s |
| 128k tokens | ~5,8k tok/s |

La model card indica explícitamente que no se reclama ninguna cifra de velocidad para el bundle bajo `tt serve` y que se añadirá una medición cuando esté validada.

## Requisitos de hardware

- Hardware obligatorio: dos tarjetas Tenstorrent Blackhole P150 con un cable QSFP-DD entre ellas (mesh `P300`), driver Tenstorrent, firmware y hugepages de 1 GiB.
- VRAM: no aplica en el sentido de GPU; el modelo reside en la memoria de las dos P150 en cuantización bfp4. No se detalla la memoria por tarjeta.
- RAM de host: la configuración de producción necesita 76 GiB para el contenedor, de los cuales 52 GiB son el tier de KV en host. Con menos RAM libre el entrypoint reduce el tier de KV y lo registra en el log (`TT_BUNDLE_HOST_KV`); por debajo de 32 GiB se niega a arrancar.
- GPU: no se usa GPU NVIDIA para este bundle; el decode en NVIDIA (RTX) es un componente separado en tt-stack-pub, no incluido.
- Despliegue: `tt serve donach/thinkingcap-qwen3.8-27b-pd-prefill-p150x2` (requiere Tenstorrent CLI y Docker) o `tt-model serve` sin tt-cli. El contenedor ejecuta vLLM con el plugin de Tenstorrent.
- Red y permisos: bajo `tt serve` el contenedor corre en red bridge con puerto publicado, como uid del usuario, sin límite de memoria y sin `CAP_SYS_NICE`; producción usó `--network host`, root, `--memory 76g` y `CAP_SYS_NICE`.
- Latencia y throughput: solo se conocen las cifras de prefill de producción citadas arriba; el throughput bajo `tt serve` no está medido.
- Primer arranque: compila kernels para el dispositivo, lo que tarda varios minutos; el servidor está listo cuando aparece `Application startup complete` en el log.

## Comparativa con modelos similares

No hay datos suficientes en la información proporcionada para comparar rendimiento con alternativas. A nivel de categoría, el bundle se posiciona frente a despliegues de Qwen3.8-27B en GPU (por ejemplo, con vLLM sobre A100/H100) y frente a otros bundles de tt-model-manager para P150. La comparación cuantitativa no está disponible.

| Aspecto | Este bundle | Qwen3.8-27B en GPU (vLLM) | Otros bundles tt-model-manager |
|---|---|---|---|
| Parámetros | 27B | 27B | no disponible |
| Contexto | 262.144 tokens | no disponible en esta ficha | no disponible |
| Cuantización | bfp4 (GPTQ, G2) | no disponible | no disponible |
| Hardware | 2x Blackhole P150 | GPU NVIDIA | P150 / otros TT |
| Licencia | Apache-2.0 bundle, pesos con licencia propia | licencia de Qwen3.8-27B | variable |
| Rendimiento | prefill ~7,7k tok/s a 4k (producción) | no disponible | no disponible |

## Limitaciones y advertencias

- El bundle no incluye los pesos: hay que aceptar los términos en `donach/ThinkingCap-Qwen3.8-27B-bfp4-GPTQ-tt` y autenticarse con `hf auth login` antes del primer `tt serve`.
- La licencia del bundle es Apache-2.0, pero los pesos quedan bajo sus propias licencias; hay que revisar las condiciones de Qwen/Qwen3.8-27B y del fine-tune antes de uso comercial.
- El rendimiento bajo `tt serve` no está medido; las cifras de prefill citadas corresponden a la configuración de producción con `--network host`, root y 76 GiB de RAM.
- Con menos de 76 GiB de RAM libre en host, el tier de KV se reduce y los aciertos de prefix que dependen del tier caen a prefill, degradando el rendimiento.
- El router P/D, el broker y el servidor de decode en RTX no están incluidos en este bundle; viven en tt-stack-pub.
- Sin `--pd-decode`, el camino de exportación P/D permanece inactivo: ninguna petición puede exportar estado.
- El contenedor bajo `tt serve` corre sin `CAP_SYS_NICE` y sin límite de memoria, a diferencia de producción; puede afectar a la latencia bajo carga.
- No hay información sobre sesgos, idiomas soportados ni tasas de alucinación del modelo; al ser un fine-tune de Qwen3.8-27B, hereda los sesgos y limitaciones del modelo base, que no se detallan aquí.
- El contexto máximo de 262.144 tokens y las 8 secuencias concurrentes son límites declarados del bundle; no se documenta el comportamiento de calidad en ventanas extremas.
- El primer arranque requiere compilación de kernels de varios minutos, lo que complica despliegues con arranque en frío frecuente.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/donach/thinkingcap-qwen3.8-27b-pd-prefill-p150x2
- Pesos cuantizados: https://huggingface.co/donach/ThinkingCap-Qwen3.8-27B-bfp4-GPTQ-tt
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI (prerrequisitos): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- Enlace de licencia declarado en la model card: https://huggingface.co/donach/ThinkingCap-Qwen3.8-27B-bfp4-GPTQ-tt
- tt-stack-pub (router, broker, benchmarks): repositorio citado en la model card; URL completa no disponible en la información proporcionada.
