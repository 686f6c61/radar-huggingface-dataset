# moconnor/qwen3.8-27b-qb2-regen

## Resumen

`moconnor/qwen3.8-27b-qb2-regen` es un paquete de despliegue (`tt-model-manager` v6) para ejecutar Qwen3.8-27B multimodal en hardware Tenstorrent Blackhole QuietBox 2 (2× p300c, 4 chips). No es un fine-tuning de pesos: los pesos provienen del modelo base Qwen/Qwen3.8-27B, y este repositorio aporta un motor de inferencia bare-metal en C++20 denominado `qwen-tt`, con firmware Blackhole embebido (BRISC/TRISC/ERISC1), decodificacion especulativa DFlash2 (base incoai/Qwen3.8-27B-DFlash2) y servidor HTTP compatible con la API de OpenAI.

El objetivo es eliminar toda la pila intermedia (Python, PyTorch, TT-Metal, Docker, compilacion JIT) y ofrecer un bundle nativo de ~11 MB que, junto a pesos pre-cuantizados de 20,6 GiB, expone un endpoint en `127.0.0.1:20000` en aproximadamente 28 segundos de arranque. La configuracion por defecto activa 262.144 tokens de contexto y hasta 16 usuarios concurrentes con batching dinamico.

Su relevancia actual radica en que demuestra inferencia produccion a gran escala sobre aceleradores que no son GPU, con 163 t/s por usuario a 8k de contexto, mas de 467 t/s en lote B=8 y una ventana de 262K tokens, todo verificable mediante el arbol de codigo fuente inspeccionable incluido en el propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; el modelo base se ejecuta con kernels personalizados para Tenstorrent Blackhole (incluye atencion linear/Gated DeltaNet segun la documentacion del bundle) |
| Parametros totales | 27B (segun el identificador Qwen3.8-27B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (configuracion por defecto: `--context 262144 --max-tokens 262144`) |
| Tipos de cuantizacion | BFP4_B (4,5 bits/peso) y BFP8_B (8,5 bits/peso), block floating point nativo de hardware; KV cache en BFP4; estado recurrente GDN en FP32 sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos pre-cuantizados del repositorio moconnor/Qwen3.8-27B-QB2-ttq (20,6 GiB); safetensors BF16 del modelo base como origen; bundle nativo de ~11 MB para el runtime |
| Pipeline | image-text-to-text (multimodal) |
| Hardware objetivo | Tenstorrent Blackhole QuietBox 2 (2× p300c, 4 chips), KMD >= 2.11.0 |
| Concurrencia | Hasta 16 usuarios (`--users 16`) con batching dinamico por paso |
| Pool KV | ~2,52M tokens con paginacion unificada, CoW de prefijos y preemption LIFO |
| Cache de prefijos | 64 slots GDDR6 de prefijo GDN+Conv en dispositivo (~0,22 s de TTFT en caliente a 179K) |
| Decodificacion especulativa | DFlash2 (base incoai/Qwen3.8-27B-DFlash2) |
| Throughput declarado | 163 t/s por usuario a 8k; 467,6 t/s en B=8 (507,2 en estado estable) |

## Arquitectura y entrenamiento

El repositorio no documenta el proceso de entrenamiento del modelo base Qwen3.8-27B; se limita a indicar que los pesos derivan de Qwen/Qwen3.8-27B y de incoai/Qwen3.8-27B-DFlash2 como modelo de decodificacion especulativa. No se mencionan numero de tokens de entrenamiento, composicion del dataset ni etapas de RLHF o DPO.

Lo que si se detalla es la arquitectura de ejecucion: un motor bare-metal en C++20 (`qwen-tt`) con firmware RISC-V BRISC/TRISC/ERISC1 embebido, microkernels SFPU, gestor unificado de KV paginado y cache de prefijos GDN+Conv, decodificador especulativo DFlash2, un "Vision Overlay" de 480 nucleos (hasta 128 fotogramas o 25 Mpx) y un PDA de JSON Schema para tool calling. El bundle v8 introduce DVFS de prefill a 1.200 MHz en tarjetas P300 (1.350 MHz en decode), sustituyendo el patron anterior de 900 MHz con NOPs, lo que aporta un +13,2% en B=8 y reduce el TTFT a 128K en 5,39 s (-19,3%), hasta 22,51 s. La cuantizacion es block floating point nativo (BFP4/BFP8) obtenido por redondeo directo desde los safetensors BF16 oficiales, sin QAT, calibracion ni AWQ/GPTQ/imatrix.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno con ventana de 262.144 tokens.
- Comprension multimodal image-text-to-text: soporte de imagenes y hasta 128 fotogramas o 25 Mpx por peticion segun el Vision Overlay de 480 nucleos.
- Tool calling / function calling nativo en dispositivo mediante JSON Schema/XML, verificable con `tt-model check --tools`.
- Servidor HTTP compatible con la API de OpenAI, por lo que encaja en clientes y frameworks que hablan ese protocolo.
- Gestion de multi-step reasoning y agentes: pool KV paginado de ~2,52M tokens, preemption LIFO con reanudacion y checkpoints en el limite del ultimo turno.
- Batching dinamico por paso con hasta 16 usuarios concurrentes; una peticion aislada ejecuta el kernel B=1 a velocidad completa.
- Reutilizacion de prefijos: 64 slots en dispositivo (~0,22 s de TTFT en caliente a 179K) y zero-copy CoW para prefijos compartidos.
- Gestion de energia en reposo: 800 MHz tras 5 s, apagado de Tensix tras 30 s y auto-parking de la PHY GDDR6 en firmware >= 19.17.10.
- Modo thinking: no se menciona en la informacion disponible.

## Casos de uso

- Servicio de chat multimodal de largo contexto: desplegar el servidor en `127.0.0.1:20000` y servir conversaciones con documentos extensos o imagenes. Los 262.144 tokens de ventana y el pool KV de ~2,52M tokens permiten mantener varios hilos abiertos sin reiniciar el contexto.
- Atencion al cliente automatizada: el batching dinamico y el limite de 16 usuarios concurrentes con preemption LIFO permiten atender picos con cargas de duracion desigual; una unica conversacion activa mantiene el kernel B=1 sin penalizacion.
- Analisis de imagenes y vision por lotes: el Vision Overlay de 480 nucleos admite hasta 128 fotogramas o 25 Mpx, adecuado para revision de capturas, extraccion de informacion de formularios o inspeccion de documentos escaneados.
- Agentes con herramientas: el JSON Schema PDA embebido permite integrar el modelo en pipelines de automatizacion donde se necesitan llamadas a funciones estructuradas, sin depender de un parser en Python.
- Procesamiento de audio/video largos traducido a texto: escenas de hasta 128 fotogramas combinadas con ventanas de hasta 262K tokens para generacion de descripciones o transcripcion de contenido visual extenso.
- Evaluacion de modelos en aceleradores Tenstorrent: el bundle incluye las pruebas C++ de host (`serve.cpp`, `router.cpp`, `vision.cpp`, `json_schema.cpp`, `host_dispatch.cpp`) y scripts de self-test, por lo que sirve como banco de pruebas reproducible.
- Despliegue en entornos sin Python ni Docker: con `tt-model pull` y `tt-model serve` se evita la pila PyTorch/TT-Metal, relevante en entornos con restricciones de seguridad o de sistema operativo base.
- Inferencia de baja latencia con reutilizacion de prefijos: los 64 slots de prefijo GDN+Conv en GDDR6 y el CoW permiten reutilizar system prompts largos con ~0,22 s de TTFT en caliente a 179K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos que si se aportan son de rendimiento del runtime:

| Metrica | Valor |
|---|---|
| Throughput por usuario (8k de contexto) | 163 t/s |
| Throughput en lote B=8 (v8) | 467,6 t/s (507,2 t/s en estado estable) |
| Mejora B=8 frente a v7 | +13,2% |
| TTFT a 128K (v8) | 22,51 s (-19,3% frente a v7) |
| TTFT en caliente con prefijo a 179K | ~0,22 s |
| Tiempo de arranque del servidor | ~28 s |
| Frecuencias de reloj | 1.200 MHz en prefill, 1.350 MHz en decode (p300c) |
| Contexto maximo | 262.144 tokens |
| Usuarios concurrentes | 16 |
| Pool KV | ~2,52M tokens |
| Tamano del bundle sin pesos | ~11 MB |
| Tamano de pesos pre-cuantizados | 20,6 GiB |

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent Blackhole QuietBox 2 con 2× p300c (4 chips) y driver KMD >= 2.11.0. No se contempla ejecucion en GPU en esta informacion.
- Memoria: pesos pre-cuantizados de 20,6 GiB en BFP4/BFP8; pool KV de ~2,52M tokens y 64 slots de prefijo en GDDR6 de los chips.
- CPU/host: binario Linux x86_64 con loader `glibc`/`libstdc++` incluido; no se requieren Python, PyTorch, TT-Metal, SFPI ni Docker en el host.
- GPU recomendadas: ninguna; el modelo esta empaquetado para Blackhole y no se indica soporte en A100, H100, RTX 4090 ni otras GPU.
- Si cabe en GPU de consumo: no, segun la informacion disponible; el despliegue descrito exige QuietBox 2.
- Opciones de despliegue: `tt-model-manager` v6 (`tt-model pull`, `tt-model serve`, `tt-model check`, `tt-model stop`) con servidor compatible OpenAI; binding por defecto a `127.0.0.1:<puerto>`, y opcion `-- --host 0.0.0.0` mediante `socat` para exponer en LAN.
- Latencia y throughput: 163 t/s por usuario a 8k, 467,6-507,2 t/s en B=8, TTFT de 22,51 s a 128K y ~0,22 s en caliente con prefijo; arranque ~28 s.
- Consumo y gestion de energia: transicion a 800 MHz tras 5 s de inactividad, apagado de Tensix tras 30 s y auto-parking de GDDR6 con firmware >= 19.17.10.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. La model card unicamente sugiere comparar frente a otras pilas de cuantizacion (W4A16/AWQ/GPTQ/MXFP4/FP8 o GGUF), pero no aporta cifras de esos sistemas.

| Modelo | Parametros | Contexto | Licencia | Plataforma | Rendimiento |
|---|---|---|---|---|---|
| qwen3.8-27b-qb2-regen | 27B | 262.144 tokens | Apache 2.0 | Tenstorrent Blackhole QuietBox 2 | 163 t/s/usuario a 8k; 467,6 t/s en B=8 |
| Alternativas en GPU (W4A16/AWQ/GPTQ/MXFP4/FP8) | no disponible | no disponible | no disponible | GPU | no disponible; la model card solo propone la comparacion |

## Limitaciones y advertencias

- Dependencia total de hardware: el despliegue requiere tenstorrent Blackhole QuietBox 2 (4 chips) y KMD >= 2.11.0; no sirve en GPU, CPU ni otros aceleradores segun la informacion disponible.
- Cuantizacion agresiva: BFP4_B con 4,5 bits por peso y KV cache en BFP4; no se reportan evaluaciones de calidad frente a BF16, por lo que la degradacion no esta cuantificada.
- Riesgo de alucinacion: no se documenta el comportamiento del modelo base en este repositorio; debe evaluarse en el caso de uso concreto antes de produccion.
- Idiomas no explicitados: el repositorio no enumera los idiomas soportados por el modelo base.
- Sesgos: no se aporta informacion sobre sesgos conocidos.
- Fuente de pesos externa: los pesos pre-cuantizados se descargan de moconnor/Qwen3.8-27B-QB2-ttq con la revision fijada `f9486a60`; conviene verificar `SHA256SUMS` y `PROVENANCE.json` del binario y confirmar el origen de esos pesos.
- Exposicion de red: el servidor escucha por defecto en `127.0.0.1`; al abrir a `0.0.0.0` mediante `socat` no se documenta autenticacion ni TLS.
- Paridad con la API de OpenAI: se declara compatibilidad, pero no se detalla la lista completa de campos o funciones implementadas.
- Ausencia de benchmarks publicados de calidad; las cifras disponibles son de rendimiento y latencia, no de exactitud en tareas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los modelos base heredados (Qwen/Qwen3.8-27B y incoai/Qwen3.8-27B-DFlash2) por si imponen condiciones adicionales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/moconnor/qwen3.8-27b-qb2-regen
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo de decodificacion especulativa: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Pesos pre-cuantizados: https://huggingface.co/moconnor/Qwen3.8-27B-QB2-ttq
- Herramienta de gestion: https://github.com/tenstorrent/tt-model-manager
- Codigo fuente del motor (ruta dentro del repo): extra_code/qwen38_regen/
