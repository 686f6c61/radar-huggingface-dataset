# AtomicChat/MAGI-2-W3A8

## Resumen

MAGI-2-W3A8 es una cuantizacion independiente en 3 bits de los pesos (W3A8: pesos de 3 bits, activaciones de 8 bits) del modelo Sand AI MAGI-2, realizada por AtomicChat. MAGI-2 es un modelo generativo de video con audio estereo sincronizado, con arquitectura de mezcla de expertos (MoE) y aproximadamente 211.830 millones de parametros totales segun los metadatos del Hub. La cuantizacion permite ejecutar el modelo en GPUs de consumo, incluida una RTX 5070 de 12 GB, mediante streaming de pesos desde memoria de sistema y NVMe.

El original procede de sand-ai/MAGI-2 y esta pensado para generacion de video a partir de texto (pipeline text-to-video), con pista de audio generada de forma nativa. La version de AtomicChat anade flujos de trabajo y un nodo de ComfyUI (ComfyUI-MAGI2-Atomic) con un kernel CUDA nativo que gestiona la carga de experies, la cache persistente en GPU y la memoria fijada en el host.

Su relevancia actual radica en que demuestra que un modelo de video-audio de mas de 200.000 millones de parametros puede ejecutarse localmente en hardware consumer con calidad comparable al flujo upstream, a costa de tiempos de inferencia de varios minutos por clip y de un uso intensivo de memoria de sistema y disco. La licencia comunitaria de MAGI restringe el uso comercial: cualquier entidad con animo de lucro, incluso en evaluacion interna, necesita autorizacion escrita previa de Sand AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de difusion para generacion de video con audio; el modelo base es de tipo transformer con expertos dispersos |
| Parametros totales | 211.830.789.520 (aprox. 211,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W3A8 (pesos de 3 bits, activaciones de 8 bits en INT8); el repo incluye 41 shards W3A8 |
| Idiomas soportados | no disponible (la prompt se procesa con Qwen3.5-27B como text encoder) |
| Licencia | magi-model-community-license-agreement-v1.0 |
| Formato de pesos | safetensors (index + config + 41 shards); tamano del repo 214,7 GB |

## Arquitectura y entrenamiento

MAGI-2 emplea una arquitectura de difusion con mezcla de expertos para generar video y audio estereo en una sola pasada de inferencia. El nodo de cuantizacion W3A8 convierte los pesos del transformer a 3 bits y las activaciones a 8 bits INT8; los expertos se cargan dinamicamente desde memoria de sistema y almacenamiento NVMe. El transformer cuantizado ocupa 214,73 GB y se ejecuta con un build CUDA nativo especifico para esta cuantizacion.

El pipeline completo que documenta el autor incluye componentes auxiliares: el text encoder Qwen3.5-27B en W4A8, un tokenizer, el VAE de video TurboVAED, el VAE de audio EAR VAE y un archivo de estadisticas de normalizacion de latentes de audio (audio_latent_stats.safetensors). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La cuantizacion W3A8 se ha validado en Linux x86-64 con Python 3.12, PyTorch 2.11.0+cu128 y ComfyUI 0.50.0.

## Capacidades

- Generacion de video a partir de texto (text-to-video), con clips de 65 frames a 640 x 352 y 12,5 fps en los benchmarks publicados.
- Generacion de audio estereo sincronizado con el video, integrado en el mismo modelo.
- Inferencia local sin servicios en la nube, con streaming de pesos desde RAM y NVMe.
- Integracion con ComfyUI mediante nodo dedicado (ComfyUI-MAGI2-Atomic) y flujos JSON listos para usar.
- Ejecucion en principio en cualquier GPU con CUDA compatible con 12 GB o mas de VRAM si se dispone de RAM y NVMe suficientes.
- Soporte de decodificacion de video y audio con VAE especificos (TurboVAED y EAR VAE) y text encoder Qwen3.5-27B.
- Multi-prompt batching: en RTX 5090 se ejecutaron cuatro prompts de 16 pasos cada uno en una sola tanda.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, codigo, matematicas ni vision.

## Casos de uso

- Prototipado de clips publicitarios cortos: generacion de video de 65 frames (aprox. 5 segundos a 12,5 fps) con musica o voz estereo en una estacion local, util para iterar ideas sin costes de API y sin subir material a la nube.
- Investigacion sobre modelos difusion de video-audio: uso como referencia cuantizada para comparar la calidad W3A8 frente al modelo base de 211,8 mil millones de parametros en ablaciones y estudios de fidelidad.
- Postproduccion y pruebas de concepto en estudios pequenos: generar B-roll con pista de audio para evaluar un guion antes de una produccion a mayor escala.
- Evaluacion de hardware y benchmarking de inferencia local: las cifras publicadas (3,11 TB leidos en 16 pasos en RTX 5070, pico de 7,80 GiB en GPU) sirven de caso de prueba realista para medir memoria fijada, ancho de banda y latencias de streaming.
- Desarrollo de nodos y flujos ComfyUI: el repo incluye grafos JSON de 12 GB (RTX 5070) y 32 GB (RTX 5090) que sirven de plantilla para creadores de plugins o pipelines propios.
- Generacion de material educativo o demostraciones: clips breves con sonido para ilustrar conceptos en clase o presentaciones, con la limitacion de uso no comercial de la licencia.
- Pruebas de accesibilidad de modelos grandes en entornos de un solo operador: ejecucion en un PC con RTX 5090, 178,8 GiB de RAM y NVMe rapido para cuatro clips en 6 minutos y 44 segundos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Si se recogen cifras operativas de inferencia en el modelo card:

| Escenario | Hardware | Resultado |
|---|---|---|
| Un video con audio estereo | RTX 5070, 12 GB | 11 min 23 s; pico GPU 7,80 GiB; RAM hasta 27,12 GB en el grafo y 46,63 GB en la fase de setup |
| Cuatro prompts, 4 MP4, 16 pasos cada uno | RTX 5090, 32 GB, 178,8 GiB RAM, NVMe | 6 min 44 s; pico GPU 26,72 GiB; 14 GiB de expertos en cache GPU y 144 GiB en RAM |
| Streaming de pesos (RTX 5070) | 12 GiB de memoria fijada RAM, sin cache persistente en GPU | 3,11 TB leidos durante los 16 pasos; host con hasta 91,67 GB de RAM |

Los clips medidos tienen 65 frames, 640 x 352 y 12,5 fps con pista estereo propia. El comparison.mp4 de 20,8 s compara MAGI-2-ComfyUI (izquierda) frente a Atomic (derecha).

## Requisitos de hardware

- VRAM: minimo 12 GB (RTX 5070 con el flujo de 12 GB y pico de 7,80 GiB); se recomienda 32 GB (RTX 5090 con pico de 26,72 GiB).
- GPU recomendadas: RTX 5070 (12 GB) y RTX 5090 (32 GB) son las dos configuraciones validadas. No se documentan pruebas en A100, H100 ni otras GPUs de datacenter, aunque la arquitectura MoE con streaming de pesos no depende de un unico tipo de tarjeta.
- Si cabe en GPU consumer: si. Con RTX 5070 se ejecuta un clip en 11 min 23 s; con RTX 5090 se generan cuatro clips en 6 min 44 s.
- Memoria de sistema: el flujo RTX 5070 llego a usar hasta 27,12 GB durante el grafo y 46,63 GB en setup con cache de archivos; el entorno permitia hasta 91,67 GB. En RTX 5090 se cargan 144 GiB de expertos en RAM, por lo que un equipo de 192 GB es lo coherente.
- Almacenamiento: NVMe rapido es imprescindible; se leyeron 3,11 TB en 16 pasos en el caso de RTX 5070. El repo ocupa 214,7 GB.
- Opciones de despliegue: ComfyUI 0.50.0 con el nodo ComfyUI-MAGI2-Atomic y build CUDA nativo (release v0.1.0), o el fallback de 3 bits de MAGI-2-ComfyUI upstream. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no encajan con un diffusion model de video-audio.
- Software validado: Linux x86-64, Python 3.12, PyTorch 2.11.0+cu128.
- Latencia y throughput: un clip en 11 min 23 s (RTX 5070); cuatro clips en 6 min 44 s (RTX 5090, aprox. 1 min 41 s por clip con batching de 16 pasos).
- Componentes adicionales obligatorios: text encoder Qwen3.5-27B W4A8, tokenizer, TurboVAED, EAR VAE y audio_latent_stats.safetensors, que tambien consumen VRAM o RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Licencia | Disponibilidad |
|---|---|---|---|---|
| MAGI-2-W3A8 (AtomicChat) | 211,8 mil millones (totales); cuantizacion W3A8 | 65 frames, 640 x 352, 12,5 fps en los benchmarks; 214,7 GB de pesos | Magi Model Community License v1.0 (restriccion comercial) | Hugging Face, ComfyUI con nodo Atomic |
| MAGI-2 (sand-ai) | Mismo modelo base; pesos en mayor precision | Identico esquema de generacion; peso completo mayor | Magi Model Community License v1.0 | Hugging Face sand-ai/MAGI-2 |
| MAGI-2-ComfyUI (fallback 3 bits upstream) | Mismo modelo base, cuantizacion upstream | Mismos 65 frames y 640 x 352 en las pruebas | Misma licencia | Repositorio alisson-anjos/MAGI-2-ComfyUI |
| Otros modelos de video-audio open source | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible |

La unica comparativa documentada por el autor es frente al flujo MAGI-2-ComfyUI con su fallback de 3 bits upstream, del que se publica un video de comparacion; no se aportan metricas objetivas de calidad y no hay datos de MMLU, VBench ni similares.

## Limitaciones y advertencias

- Licencia restrictiva: la Magi Model Community License v1.0 solo permite uso no comercial. Cualquier entidad con animo de lucro, incluida la evaluacion interna, requiere autorizacion escrita previa de Sand AI. Aplican las secciones III a V y el anexo 1, con restricciones de redistribucion, de entrenamiento de otros modelos y de uso aceptable.
- Cuantizacion agresiva: los pesos a 3 bits y las activaciones a 8 bits pueden degradar la fidelidad respecto al modelo base; el autor no publica metricas cuantitativas de la perdida.
- Riesgo de alucinacion y artefactos: los modelos de difusion de video pueden generar incoherencias temporales, texto ilegible y desincronizacion de audio; no se documentan tasas de fallo.
- Requisitos de sistema severos: 214,7 GB de disco, decenas de GB de RAM y lectura de varios TB por generacion. Con 12 GB de VRAM el proceso es viable pero lento.
- Dependencia de software concreto: validado solo en Linux x86-64, Python 3.12, PyTorch 2.11.0+cu128 y ComfyUI 0.50.0. No hay garantia en Windows, macOS ni otras versiones.
- Idiomas: no se especifican los idiomas soportados; el text encoder Qwen3.5-27B sugiere capacidad multilingue en la prompt, pero no hay evaluacion publicada.
- Contexto y duracion: los clips documentados son cortos (65 frames a 12,5 fps, aprox. 5,2 s). No se indica soporte de secuencias mas largas.
- Sin soporte documentado de tool calling, agentes ni salida estructurada: es un modelo generativo de video y audio, no de texto.
- Riesgo legal adicional: los videos generados pueden reproducir sesgos del dataset de entrenamiento o infringir derechos de imagen y voz; el autor no detalla filtros de seguridad.
- Repositorio joven: 0 descargas y 1 me gusta en el momento de la consulta, creado el 29 de diciembre de 2026. Conviene fijar la revision del checkpoint (2476fcfcbb61c291b21a4711d5c9f92535259917 en las instrucciones del autor) para evitar cambios inesperados.

## Enlaces

- Hugging Face: https://huggingface.co/AtomicChat/MAGI-2-W3A8
- Modelo base: https://huggingface.co/sand-ai/MAGI-2/tree/b2622a9d6c127c66ca73d28a73fdd7050f9e171c
- Licencia: https://huggingface.co/AtomicChat/MAGI-2-W3A8/blob/main/LICENSE
- Aviso legal: https://huggingface.co/AtomicChat/MAGI-2-W3A8/blob/main/NOTICE
- Nodo ComfyUI Atomic: https://github.com/AtomicBot-ai/ComfyUI-MAGI2-Atomic
- Release CUDA v0.1.0: https://github.com/AtomicBot-ai/ComfyUI-MAGI2-Atomic/releases/tag/v0.1.0
- Workflow 12 GB (RTX 5070): https://github.com/AtomicBot-ai/ComfyUI-MAGI2-Atomic/blob/main/benchmarks/rtx-5070-q3/workflow.json
- Benchmarks RTX 5070: https://github.com/AtomicBot-ai/ComfyUI-MAGI2-Atomic/tree/main/benchmarks/rtx-5070-q3
- Workflow 32 GB API (RTX 5090): https://huggingface.co/AtomicChat/MAGI-2-W3A8/resolve/main/atomic_q3_5090_api.json?download=true
- Video de comparacion: https://huggingface.co/AtomicChat/MAGI-2-W3A8/resolve/main/assets/comparison.mp4
- MAGI-2-ComfyUI upstream: https://github.com/alisson-anjos/MAGI-2-ComfyUI/tree/7ffebb578eb8de1669a228dcb903f0e00fa1f81a
- MAGI-2-ComfyUI (modelo auxiliar): https://huggingface.co/Alissonerdx/MAGI-2-ComfyUI
- TurboVAED: https://huggingface.co/sand-ai/MAGI-2-TurboVAED
- EAR VAE: https://huggingface.co/earlab/EAR_VAE
- Qwen3.5-27B tokenizer: https://huggingface.co/Qwen/Qwen3.5-27B
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Discord de AtomicChat: https://discord.gg/8wGSsvmg4V
- X de AtomicChat: https://x.com/atomic_chat_hq
