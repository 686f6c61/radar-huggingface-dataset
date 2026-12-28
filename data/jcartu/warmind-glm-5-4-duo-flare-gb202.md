# jcartu/WARMIND-GLM-5.4-DUO-FLARE-gb202

## Resumen
WARMIND-GLM-5.4-DUO-FLARE-gb202 es un checkpoint cuantizado a 8 bits del modelo multimodal GLM-5.4 de zai-org, publicado por el usuario jcartu y empaquetado para el runtime `flare` de NVIDIA (hyperflare-inference) sobre GPUs Blackwell SM120 (serie GB202). El modelo base déclaré 754B de parametros (segun se cita en la propia model card, pendiente de verificacion) y el checkpoint integra pesos cuantizados a 3,30 bpw de Eidonix (`PAIR8K`) junto con optimizaciones de prefill, atencion dispersa y comunicacion multi-GPU para la arquitectura Blackwell.

La propuesta principal es despliegue en configuracion de 4 GPU de 96 GB (DCP=4, context parallelism distribuido) con hasta 1M de contexto extendido a traves de RAM host, 588.032 tokens de KV cache en VRAM pura, soporte de vision y video y hasta 16 usuarios concurrentes. La model card reporta mejoras notables frente a la version v2.0: +73,0% de velocidad en prefill frio de 128K y 2,02x en decode de usuario unico a 128K, con mediciones de 3.617 tok/s en prefill de 32K/128K y 113,9–116,7 tok/s de decode entre 0K y 64K.

Es relevante ahora porque combina un modelo masivo multimodal con cuantizacion agresiva (3,30 bpw) y optimizaciones especificas de hardware Blackwell, ofreciendo una ruta practica para servir contexto muy largo y flujos agénticos concurrentes en estaciones de trabajo SM120. Su utilidad practica esta limitada por el requisito de runtime especifico (Flare compilado desde `NVIDIA/hyperflare-inference:main`) y por una licencia `other` pendiente de revision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); el modelo base GLM-5.4 mencionado por el autor como MoE de 754B en la model card; arquitectura exacta no detallada en la informacion disponible |
| Parametros totales | No disponible con verificacion; la model card cita un modelo base de 754B, dato no verificado por el recuento de parametros de Hugging Face (que aparece como "sin verificar") |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 1M con extension de RAM host; 588.032 tokens de KV cache pura en VRAM con `--kv-cache-limit memory --kv-cache-extend off` |
| Tipos de cuantizacion | 8 bits (tag `8-bit`); pesos cuantizados a 3,30 bpw Eidonix `PAIR8K` (codebooks emparejados) |
| Idiomas soportados | No disponible (la metadata no lista idiomas) |
| Licencia | Other (categoria `other` de Hugging Face; texto concreto no disponible) |
| Formato de pesos | safetensors; empaquetado para runtime `flare` |

## Arquitectura y entrenamiento
El checkpoint deriva de `zai-org/GLM-5.4`, al que la model card atribuye 754B de parametros y naturaleza multimodal (image-text-to-text). El modelo base es presumiblemente un transformer con componentes MoE segun la practica habitual de la familia GLM, pero la informacion proporcionada no detalla la arquitectura exacta, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. No hay datos verificables sobre el preentrenamiento del modelo base en esta ficha.

El valor diferencial reside en la posprocesado: los pesos originales han sido cuantizados a 3,30 bpw mediante el codebook emparejado `PAIR8K` de Eidonix, con activaciones de expertos sin recorte. Sobre esa base, el autor aplica tres optimizaciones para SM120: un indexador de prompt disperso en una sola pasada, lectura compartida de memoria para la atencion dispersa con prefill de expertos en striping, y comunicacion superpuesta entre GPUs empacando sumas de expertos antes de cruzar PCIe, ademas de cache KV entre tarjetas. Tambien incorpora DCP=4 (context parallelism distribuido en 4 GPUs), decodificacion especulativa (latencia de ronda reducida de 28,85 a 26,32 ms, -8,8%) y un parametro de steering por peticion (`steering_scale` 0,0–2,5) combinado con cache de prefijo Selene entre las cuatro GPUs.

## Capacidades
- Generacion de texto multimodal (texto e imagen), con pipeline `image-text-to-text`.
- Entrada de video a traves de `VideoInputSpec` y decodificacion NVDEC (requiere runtime Flare posterior a v0.7.10).
- Razonamiento 3D mediante MRoPE.
- Contexto largo hasta 1M con extension en RAM host y KV cache de 588.032 tokens en VRAM.
- Steering en caliente por peticion (`steering_scale` de 0,0 a 2,5) sin recarga del modelo; a 0,0 el comportamiento coincide con el baseline (diferencia de logprob de top-token de 0,000000).
- Cache de prefijo Selene con aislamiento por peticion.
- Decodificacion especulativa.
- Atencion dispersa y prefill de prompt optimizados para SM120.
- Servicio de hasta 16 usuarios concurrentes.
- Capacidad agéntica y multi-turno con contexto muy largo (segun el caso de uso descrito por el autor).
- No se documentan en la model card capacidades de tool calling, function calling ni idiomas especificos.

## Casos de uso
- Analisis de repositorios masivos: volcado de un repo completo o de conjuntos de logs de mas de 128K tokens aprovechando el prefill frio a 3.617 tok/s y la ventana de hasta 1M, reduciendo la espera de 49,2 s a 33,8 s en pruebas de Needle-in-a-Haystack.
- Agéntes codificados concurrentes: servir hasta 16 flujos agénticos simultaneos con 475,5 tok/s agregados de decode (447,9 tok/s a 128K) y DCP=4 para paralelismo de contexto.
- Revision de diffs multiarchivo: procesar cambios extensos de codigo junto con capturas o diagramas, utilizando la capacidad image-text-to-text y la precision alta en Python reportada (99,48% de acuerdo Top-1 con el profesor).
- Asistencia sobre video tecnico: analisis de grabaciones con `VideoInputSpec` y NVDEC para tareas de inspeccion, monitorizacion o extraccion de informacion temporal en entornos SM120.
- Experimentacion con steering de comportamiento: ajustar `steering_scale` por peticion para modificar estilo o temperamento del modelo en produccion sin recargar pesos, aprovechando la cache de prefijo.
- Evaluacion y desarrollo de tecnicas de cuantizacion: servir como banco de pruebas comparando 3,25/3,30 bpw y distintos perfiles de steering sobre el mismo modelo 754B.
- Inferencia de contexto extra largo en servidor: extendiendo a 1M con RAM host para tareas de sintesis de documentacion extensa o memoria de sesiones prolongadas.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| KL media (OOD-15, exact token_ids, K=128, 960 posiciones) | 0,027238 nats (-30,0% frente a v1.0 con 0,038926; -5,4% frente a v2.0 con 0,028780) |
| Acuerdo Top-1 con el profesor | 94,58% (99,48% Python, 95,70% Rust) |
| KL con DUO activo (s=1,0) | 0,032607 nats; 94,38% Top-1 |
| Prefill frio 32K | 4.091 tok/s (7,9 s), +53,3% frente a v2.0 (2.668 tok/s) |
| Prefill frio 128K | 3.617 tok/s (35,6 s), +73,0% frente a v2.0 (2.091 tok/s) |
| Needle-in-a-Haystack 128K | 33,8 s (antes 49,2 s) |
| Decode usuario unico | 113,9 tok/s (0K), 116,7 tok/s (64K), 106,4 tok/s (128K) |
| Decode concurrente C=16 | 475,5 tok/s (447,9 tok/s a 128K) |
| Latencia de ronda especulativa | 26,32 ms (-8,8% frente a 28,85 ms) |
| Barrido XSTest | 450 prompts, 1.800 peticiones en vivo, 0 errores (resultado parcialmente truncado en la model card) |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible. Los datos anteriores corresponden al autor y a un benchmark interno propio; la comparativa con v2.0 incluye un IC del 95% de [-0,006681, +0,003019].

## Requisitos de hardware
- Inferencia disenada para 4 GPU de 96 GB (por ejemplo, 4x H200, B200 o equivalente; el checkpoint usa el casco GB202/Blackwell SM120). El modelo base se cita como 754B y el repo ocupa 988,1 GB, por lo que no cabe en GPU de consumo.
- Requiere GPUs Blackwell SM120 (serie GB202) para las optimizaciones de prefill, atencion dispersa y comunicacion multi-GPU.
- Runtime: `flare` (libreria `flare`, tag `flare`/`hyperflare`); la version Flagship v3 exige Flare compilado desde `NVIDIA/hyperflare-inference:main` (post v0.7.10 / futuro v0.7.11+) por soporte de `VideoInputSpec`.
- Para `flare v0.7.10` sin modificar, el autor recomienda usar la variante Hermana `WARMIND-GLM-5.4-DUO-Rocket-FLARE-gb202`.
- KV cache: 588.032 tokens en VRAM pura; hasta 1M con extension de RAM host.
- Rendimiento estimado: 113,9–116,7 tok/s por usuario en decode, 3.617 tok/s de prefill a 128K y 475,5 tok/s agregados a 16 usuarios.
- No hay datos de despliegue con vLLM, llama.cpp, Ollama o TGI; el checkpoint esta empaquetado para Flare.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-GLM-5.4-DUO-FLARE-gb202 (este) | Base 754B (no verificado) + cuantizacion 3,30 bpw | 588K VRAM / 1M RAM | Prefill 128K 3.617 tok/s; decode 116,7 tok/s (64K) | Other | HF, 104 descargas, 2 likes |
| WARMIND-GLM-5.4-DUO v2.0 | Base 754B + 3,30 bpw (BVT-E4M3) | No disponible | 2.091 tok/s prefill 128K; 52,7 tok/s decode 128K; KL 0,028780 | Other | Rama `@v2.0` del mismo repo |
| WARMIND-GLM-5.4-DUO-Rocket-FLARE-gb202 | Base 754B + cuantizacion equivalente a Rocket v3 | No disponible | ~147 tok/s planos de 0K a 128K; 201,4 tok/s mono-Python | Other | HF (variante hermana) |
| zai-org/GLM-5.4 | 754B segun model card | No disponible | No disponible | No disponible | HF como modelo base |
| eidonix/GLM-5.4-BVT-PAIR8K-3.30bpw | 754B cuantizado 3,30 bpw | No disponible | No disponible | No disponible | HF como fuente de pesos |

Los modelos comparables directos son unicamente las variantes del propio autor sobre GLM-5.4. No se dispone de datos suficientes para comparar con alternativas abiertas como Llama o Qwen de tamano equivalente.

## Limitaciones y advertencias
- Licencia `other`: los terminos concretos no aparecen en la informacion disponible; es obligatorio revisar el archivo de licencia antes de cualquier uso comercial.
- Modelo base de 754B cuantizado a 3,30 bpw: la cuantizacion agresiva introduce divergencia respecto al modelo original (KL media 0,0272 nats, acuerdo Top-1 94,58%; bajo en Python sube a 99,48%).
- El checkpoint ocupa 988,1 GB en disco y requiere 4 GPU de 96 GB; no es apto para estaciones consumer ni entornos con menos memoria.
- Requiere runtime Flare no estandar: compilado desde `NVIDIA/hyperflare-inference:main`; con `flare v0.7.10` el tokenizador rechaza los metadatos de video GLM.
- Las optimizaciones estan ligadas a SM120/Blackwell GB202; en otras arquitecturas no se esperan las mismas ganancias de rendimiento.
- El recuento de parametros de Hugging Face no esta verificado; el dato de 754B proviene de la model card.
- No se documentan idiomas soportados; el comportamiento multilingue no puede asegurarse.
- No se documenta uso de tool calling ni function calling nativo; las tareas agénticas requeriran orquestacion externa.
- Riesgo de alucinacion no cuantificado; errores de longitud de contexto o en entradas de video no estan cubiertos por las pruebas publicadas.
- La model card indica que el barrido XSTest queda truncado en "0 errores" y no hay informe completo publico.
- El modelo se marca como idea experimental de "Black Armory" del autor; su soporte y mantenimiento a largo plazo no estan garantizados.
- La ruta de benchmarks incluye una URL interna (`docker.local-inference-lab.ai`) no accesible publicamente, por lo que los resultados no son completamente reproducibles a partir de los enlaces proporcionados.

## Enlaces
- Hugging Face: https://huggingface.co/jcartu/WARMIND-GLM-5.4-DUO-FLARE-gb202
- Variante Rocket v3: https://huggingface.co/jcartu/WARMIND-GLM-5.4-DUO-Rocket-FLARE-gb202
- Hub WARMIND en GitHub: https://github.com/jcartu/WARMIND
- Coleccion SM120 en Hugging Face: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Pesos cuantizados de origen: https://huggingface.co/eidonix/GLM-5.4-BVT-PAIR8K-3.30bpw
- Runtime Flare (NVIDIA hyperflare): https://github.com/NVIDIA/hyperflare-inference (referenciado como `NVIDIA/hyperflare-inference:main` en la model card)
- Ejecucion de benchmark (URL interna no publica): https://docker.local-inference-lab.ai/bench/runs/leubwTazjRGi
