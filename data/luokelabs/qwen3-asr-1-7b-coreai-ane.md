# luokelabs/Qwen3-ASR-1.7B-CoreAI-ANE

## Resumen

Qwen3-ASR-1.7B-CoreAI-ANE es una cuantizacion experimental de Qwen/Qwen3-ASR-1.7B publicada por Luoke Labs que consigue ejecutar el pipeline completo de reconocimiento automatico del habla (codificador de audio y decodificador de texto) sobre la Apple Neural Engine (ANE) de dispositivos Apple con macOS 27 e iOS 27. El modelo resuelve el problema de inferencia ASR en local sin depender de la GPU ni de la nube, reduciendo el consumo energetico y permitiendo que la inferencia continue en segundo plano.

Se trata de una release de investigacion, no integrada en productos en produccion y sin garantias de soporte. La base es un transformer de audio a texto de 1.700 millones de parametros con ventana de audio de 8 segundos, cuantizado de forma mixta (4, 6 y 8 bits en el codificador; 4 bits con escalado INT8 en partes del decodificador) y con decodificacion especulativa. Su relevancia radica en que demuestra una ejecucion end-to-end real en ANE con latencias de decodificacion de decenas de milisegundos y un consumo energetico muy inferior al de la GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer audio a texto; codificador de 24 capas con ventana de 8 s (104 tokens, enmascarado) y decodificador de 28 capas (4 x 7) con KV cache en host |
| Parametros totales | 1.700 millones (modelo base Qwen/Qwen3-ASR-1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Capacidad fija de KV de 512 tokens; ventana de audio de 8 s por fragmento |
| Tipos de cuantizacion | Codificador: LUT mixto 4/6/8 bits; decodificador: GPTQ LUT 4 bits por 8 filas, `k_proj` y `down_proj` en INT8 por canal, escalado estatico /128 y *128; embeddings en FP16 |
| Idiomas soportados | Chino (zh), ingles (en) y mezcla chino-ingles; la comparativa de v2 reporta ademas resultados en coreano y japones |
| Licencia | Apache-2.0 |
| Formato de pesos | Paquetes Core AI (`.aimodel`), `embed.f16`, `build.json` y ficheros de tokenizer/configuracion de Qwen3-ASR |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen3-ASR-1.7B original, no un entrenamiento nuevo. La adaptacion reestructura el pipeline para la ANE: el codificador de audio (24 capas, ventana de 8 segundos, 104 tokens con enmascarado) se distribuye en pesos LUT de 4, 6 y 8 bits, y la GELU se sustituye por una aproximacion con sigmoide para evitar el error de GELU en la ANE. El decodificador se divide en cuatro chunks de 7 capas con una unica entrada `p64`, una KV cache de 512 tokens gestionada en el host y una LM head en cuatro partes (`v1` y `v64`). Las capas `k_proj` y `down_proj` usan INT8 por canal, y se aplica escalado estatico `/128` y `*128` para contener las activaciones de gran magnitud propias de Qwen3.

La cuantizacion del decodificador es GPTQ en LUT de 4 bits por grupo de 8 filas, calibrada en v2 con voz en chino, ingles y mezcla (v1 solo usaba chino). Las normas emplean `amax + 1e-3` para que `coreai-build` pueda compilar los paquetes para la ANE por adelantado. La decodificacion especulativa se usa como accesorio opcional de verificacion de borradores, con reutilizacion entre borradores. No se dispone de datos de composicion de entrenamiento, volumen de tokens ni uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla (ASR) en chino, ingles y mezcla de ambos, con resultados reportados en coreano y japones.
- Dictado en streaming con validacion de borradores y reutilizacion entre borradores.
- Deteccion automatica de idioma y lista de palabras clave (hot-word list).
- Ejecucion en segundo plano y con la pantalla bloqueada en iOS (21/21 clips exactos en la prueba reportada).
- Ejecucion end-to-end sobre la Apple Neural Engine, con GPU practicamente inactiva.
- Compatibilidad con macOS 27 (Apple Silicon) e iOS 27 (A17 Pro o superior).
- No se documentan capacidades de razonamiento, generacion de codigo, matemeticas, vision, tool calling ni uso de agentes para esta variante.

## Casos de uso

- Dictado local en macOS: transcripcion en streaming con latencias finales p50 de 79 ms y p90 de 107 ms en las pruebas sobre Mac mini M6, sin enviar audio a la nube.
- Transcripcion en segundo plano en iPhone: la inferencia continua con la pantalla bloqueada y audio silencioso, algo que la variante GPU de MLX Swift no consigue (iOS termina el proceso tras unos 15 s).
- Aplicaciones de notas y reuniones offline: con ventana de 8 s por fragmento y KV de 512 tokens, se procesan locuciones en fragmentos cortos con consumo de aproximadamente 3,0 J por grabacion en un iPhone 17 Pro Max.
- Asistentes de voz con consumo de recursos minimo: la ANE ocupa 0,05 cores de CPU y deja la GPU libre para la interfaz, con un coste energetico neto de 6,7 W en todo el telefono.
- Investigacion en despliegue en hardware Apple: permite comparar ANE con GPU (MLX/MPSGraph) en las mismas cargas, con datos de latencia, memoria y energia reproducibles.
- Prototipado de ASR en ONNX/Core AI para dispositivos de bajo consumo: la estrategia de cuantizacion mixta (LUT 4/6/8 bits + INT8 en proyecciones) sirve como referencia para proyectos de speech-to-text on-device.
- Transcripcion en entornos sin conectividad o con requisitos de privacidad: el audio permanece en el dispositivo, lo que facilita cumplimiento con normativas de datos personales.

## Benchmarks y rendimiento

Los resultados de latencia, energia y comparacion con GPU corresponden a v1 y no se han vuelto a medir para v2; en v2 sobre un M6 se obtiene un 95,40 % en los mismos 300 elementos.

Mac mini M6 (32 GB, macOS 27.0.1), 300 elementos de voz real:

| Configuracion | Memoria residente | Precision en 300 items | AISHELL / CV / ASCEND | p50 / p90 final |
|---|---:|---:|---|---:|
| GPU MLX 8-bit (+ draft) | 3,0-3,5 GB | 95,57 % | 98,86 / 92,64 / 92,20 % | 146 / 193 ms |
| ANE Core AI INT8 (+ draft + reutilizacion) | ~2,7 GB | 95,46 % | 98,77 / 92,45 / 92,20 % | 79 / 107 ms |
| ANE Core AI 4-bit + down_proj INT8 (v1) | ~2,1 GB | 95,35 % | 98,82 / 92,38 / 91,56 % | 70 / 131 ms |

En un Mac mini M6 con decodificador INT8, verificacion de borradores y reutilizacion entre borradores, la ANE es aproximadamente 1,8 veces mas rapida que MLX GPU con borrador en dictado en streaming AISHELL (79 frente a 146 ms de p50 final), con un 63 % menos de energia en locuciones de 5 s (10,8 frente a 29,2 J) y un 56 % menos en locuciones de 24 s (93 frente a 210 J).

iPhone 17 Pro Max (A19 Pro, 12 GB, iOS 27.2.1), 21 clips de voz real, sin borrador:

| Metrica (mediana, mismos anchos de bit) | ANE (Core AI, v1) | GPU (MLX Swift) | GPU (Core AI / MPSGraph) |
|---|---:|---:|---:|
| Codificador (8 s) / Prefill | 20 ms / 54 ms | 30 ms / 134 ms | 57 ms / 435 ms |
| Tiempo hasta el primer token (TTFT) | 75 ms | ~165 ms | 490 ms |
| Velocidad de decodificacion | 32 tok/s | 36 tok/s | 3,7 tok/s |
| Total por grabacion (sin borrador) | 378 ms | ~530 ms | 3,2 s |
| Limitacion termica en carga sostenida | 33 a 36 ms (+9-10 %, 3 min) | 27 a 35 ms (+28 %, 1,5 min) | Carga termica severa en 1,5 min |
| Memoria de app / CPU | 1,8 GB / 0,05 cores | 1,6 GB / 0,40 cores | 2,8 GB / 0,45 cores |
| Energia neta por grabacion | ~3,0 J (6,7 W en todo el telefono) | ~5,1 J (9,0 W) | ~26 J (5,8 W) |
| Recarga en caliente del decodificador | 0,36 s (26 s primera compilacion) | 0,96 s | 15 s |
| Pantalla bloqueada / segundo plano (audio silencioso) | Sigue funcionando (21/21 exactos) | Terminado por iOS (~15 s) | Terminado (inferido) |

## Requisitos de hardware

- Hardware obligatorio: Apple Silicon con macOS 27 o iOS 27; en iOS, A17 Pro o superior (requiere el framework Core AI de Apple).
- La primera carga compila los seis ficheros en el dispositivo (aproximadamente un minuto en iPhone 17 Pro Max); las cargas posteriores tardan menos de un segundo (0,36 s en caliente en v1).
- Memoria de app medida en iPhone 17 Pro Max: 1.384 MB en v2 (1.816 MB en v1) con reconocimiento de voz; la configuracion de menor huella en Mac mini es de aproximadamente 2,1 GB (4-bit + down_proj INT8, v1).
- Tamano del repositorio: 3,9 GB. El codificador pesa 219 MB en v2 (606 MB en v1 con Core ML), el decodificador `cai_q4m` 1.020 MB y `embed.f16` 594 MB.
- No cabe en GPU consumer de NVIDIA ni en otros aceleradores: los pesos estan empaquetados como paquetes Core AI (`.aimodel`) y no como safetensors o GGUF.
- Opciones de despliegue: Core AI para ANE con runtime propio; el runtime Swift de referencia compartido para macOS e iOS esta en github.com/luokelabs/roundtable-demo. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: en Mac mini M6, p50 de 79 ms y p90 de 107 ms en dictado en streaming AISHELL; en iPhone 17 Pro Max, TTFT de 75 ms, decodificacion de 32 tok/s y 378 ms totales por grabacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento tipo | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Qwen3-ASR-1.7B-CoreAI-ANE (v2) | 1.700 M | KV 512 tokens; audio 8 s | 95,40 % en 300 items (M6); TTFT 75 ms (iPhone) | Apache-2.0 | Repo HF luokelabs; requiere macOS 27 / iOS 27 con Core AI |
| Qwen/Qwen3-ASR-1.7B (base) | 1.700 M | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Repo HF Qwen; pesos de referencia |
| Variante GPU MLX 8-bit (+ draft) de la comparativa del autor | 1.700 M | No disponible | 95,57 % en 300 items (M6); p50 146 ms | Apache-2.0 (licencia del derivado) | Requiere herramienta MLX propia |
| Variante GPU Core AI / MPSGraph de la comparativa del autor | 1.700 M | No disponible | TTFT 490 ms, 3,7 tok/s en iPhone | Apache-2.0 (licencia del derivado) | Requiere Core AI con backend GPU |

No se dispone de datos de otros modelos ASR comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Release de investigacion de Luoke Labs: no integrada en productos en produccion, sin garantia de soporte ni de actualizaciones.
- Capacidad de KV fija de 512 tokens en `cai_q4m`, suficiente para locuciones cortas, pero que limita la transcripcion de fragmentos largos sin segmentacion.
- Solo se declaran chino e ingles en el campo de idiomas; las cifras en coreano y japones provienen de v2, con 75 clips para el japones, muestra demasiado pequena para confirmar la diferencia.
- Las metricas de latencia, energia y comparacion con GPU estan medidas con v1 y no se han vuelto a medir para v2, salvo precision.
- Incompatibilidad con codigo de v1: el codificador paso de Core ML (`e17m.mlmodelc`) a un paquete Core AI con otro nombre; quien cargue el formato antiguo debe usar `--revision v1`.
- Riesgo de alucinacion y errores ASA inherente a un modelo ASR cuantizado con LUT de 4 bits y GPTQ; la calibracion de v2 se amplio a chino, ingles y mezcla para reducir ese impacto.
- Restriccion de plataforma fuerte: exige macOS 27 en Apple Silicon o iOS 27 en A17 Pro o superior; no funciona en hardware anterior ni en otras arquitecturas.
- Primera carga lenta por compilacion en dispositivo (aproximadamente un minuto en iPhone 17 Pro Max, 26 s de compilacion del decodificador).
- Licencia Apache-2.0 del derivado, heredada del modelo base Qwen/Qwen3-ASR-1.7B; el uso comercial esta permitido por la licencia, pero la variante es experimental y sin mantenimiento garantizado.
- No se han publicado datos de sesgos, robaleria ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luokelabs/Qwen3-ASR-1.7B-CoreAI-ANE
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Informe tecnico y benchmarks completos (LN-0008): https://github.com/luokelabs/luoke-research
- Runtime Swift de referencia para macOS e iOS: https://github.com/luokelabs/roundtable-demo
