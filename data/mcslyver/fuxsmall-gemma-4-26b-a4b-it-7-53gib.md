# McSlyver/FuxSmall-gemma-4-26B-A4B-it-7.53GiB

## Resumen

FuxSmall es una cuantizacion extrema del modelo Gemma-4-26B-A4B-IT de Google, publicada por el usuario McSlyver en Hugging Face. Se trata de un empaquetado de 7,53 GiB (frente a los aproximadamente 52 GB de los pesos BF16 originales, una reduccion de 6,25x) que comprime un modelo MoE de 26 mil millones de parametros totales hasta un tamano que permite su ejecucion completamente offline en Apple Silicon, PC con Windows y dispositivos Android. La cuantizacion emplea tecnicas propietarias denominadas "bitplane" y "lut4" con precision de 2,5 bits, junto con un motor de inferencia propio (FuxMul) que no depende de PyTorch ni de llama.cpp.

El modelo base es Gemma-4-26B-A4B-IT, una arquitectura Mixture-of-Experts de Google con 26B parametros totales y aproximadamente 4B activos por token (de ahi el sufijo A4B). La cuantizacion preserva la ventana de contexto larga del original, con una cache KV de 128K tokens que ocupa 1,47 GiB. Incluye decodificacion especulativa acelerada por GPU (150,5 MiB) y soporte de "mtp" (multi-token prediction), lo que permite velocidades de hasta 129,3 tok/s en un Mac M1 Pro y 85,6 tok/s en una GPU Radeon 890M bajo Windows.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar modelos de clase 26B con capacidades de razonamiento, codigo y matematicas en hardware de consumo y movil, algo historicamente reservado a GPUs de datacenter. No obstante, conviene subrayar que los benchmarks declarados proceden de un informe del propio autor denominado "Trust Me Bro" y no han sido verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), modelo base Gemma-4-26B-A4B-IT |
| Parametros totales | 26B (modelo base) |
| Parametros activos | ~4B por token (sufijo A4B del modelo base) |
| Longitud de contexto | 128K tokens (cache KV de 1,47 GiB) |
| Tipos de cuantizacion | 2,5 bits (bitplane + lut4); empaquetado de 7,53 GiB; variante alternativa A-v4.1 de 6,40 GiB |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Pesos Apache-2.0; motor AGPL-3.0 (licencia compuesta "apache-2.0-weights-agpl-3.0-engine") |
| Formato de pesos | `.astca` (formato propietario del motor FuxMul) |
| Tamano del repo | 16,8 GB |
| Descargas | 55 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo base Gemma-4-26B-A4B-IT es un transformer con arquitectura Mixture-of-Experts en el que, de los 26B parametros totales, aproximadamente 4B se activan por token. Esta ficha no documenta el proceso de entrenamiento original de Gemma-4 (numero de tokens, composicion del dataset, RLHF/DPO), por lo que esos datos deben consultarse en la model card oficial de Google. La cuantizacion de McSlyver no reentrena el modelo: compila directamente los pesos BF16 oficiales de Google a un formato propietario `.astca` de 2,5 bits mediante tecnicas de "bitplane" y tablas de busqueda LUT4.

La innovacion tecnica principal reside en el motor de inferencia FuxMul, que implementa kernels nativos para Apple Metal, Windows (AMD/AVX-512/AVX2) y Android (Adreno/Mali via OpenCL), sin dependencia de PyTorch ni llama.cpp. Incorpora decodificacion especulativa acelerada por GPU (150,5 MiB) y soporte de multi-token prediction (MTP), lo que explica las velocidades declaradas. El empaquetado incluye una interfaz web de chat de escritorio y una aplicacion Android de 253 KiB (FuxMulChat.apk). La model card indica que la actualizacion del motor es 100% compatible con los pesos `.astca` existentes.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de conversaciones multi-turno.
- Razonamiento matematico: 91,51% de exact match en GSM8K (0-shot, greedy, sin modo thinking).
- Razonamiento de sentido comun y conocimiento general: 92,24% en ARC-Challenge y 73,51% en MMLU (5-shot).
- Generacion de codigo: 83,54% pass@1 en HumanEval (0-shot, greedy, max_tokens=512).
- Contexto largo: ventana de 128K tokens con cache KV de 1,47 GiB.
- Decodificacion especulativa y multi-token prediction para acelerar la inferencia.
- Ejecucion 100% offline en Apple Silicon (Metal), Windows (AMD, AVX-512, AVX2) y Android (Adreno, Mali, OpenCL).
- Soporte de modo "no-think" (sin etiquetas think) en las evaluaciones declaradas; la model card menciona etiquetas think como parte del modelo base.
- No se documenta soporte explicito de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente conversacional offline en movil: la aplicacion Android FuxMulChat (253 KiB) permite desplegar el modelo en un telefono o tablet sin conexion, con velocidades de 20,5-23,3 tok/s, adecuado para consultas puntuales sin enviar datos a la nube.
- Razonamiento matematico en entornos sin red: con 91,51% en GSM8K, puede resolver problemas aritmeticos de varios pasos en escenarios de campo (educacion, auditoria) donde no hay acceso a APIs externas.
- Generacion de codigo en portatiles de consumo: 83,54% pass@1 en HumanEval permite usarlo como asistente de programacion local en un Mac M1 Pro o PC con GPU integrada, sin cuotas de API.
- Procesamiento de documentos largos: la ventana de 128K tokens con cache KV de 1,47 GiB permite resumir o extraer informacion de contratos, articulos o codebases extensos en una sola pasada.
- Prototipado e investigacion en hardware modesto: investigadores pueden evaluar el comportamiento de un MoE de 26B en equipos de 8-16 GB de VRAM/RAM unificada, algo inviable con los pesos BF16.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse 100% offline con un motor nativo, es apto para escenarios donde los datos no pueden salir del dispositivo (sanidad, legal, industria).
- Educacion y demostraciones: la interfaz web de escritorio y la app movil facilitan demostrar capacidades de un modelo grande sin infraestructura de servidor.

## Benchmarks y rendimiento

Datos declarados por el autor en el informe "FuxMul A-v3 Trust Me Bro Benchmark Report"; no verificados de forma independiente.

| Benchmark | Metrica | Resultado | Configuracion | Muestras |
|---|---|---|---|---|
| GSM8K (main) | Exact Match (%) | 91,51 | 0-shot, greedy, no-think | 1207/1319 (Mac M1 Pro Metal) |
| ARC-Challenge | Accuracy (%) | 92,24 | 0-shot, greedy, no-think | 1081/1172 (Mac M1 Pro Metal) |
| HumanEval | pass@1 (%) | 83,54 | 0-shot, greedy, no-think, max_tokens=512 | 137/164 (Mac M1 Pro Metal) |
| MMLU (57 asignaturas, 20/asignatura) | Accuracy (%) | 73,51 | 5-shot, greedy, no-think | 838/1140 (Radeon 890M OpenCL ABI v3) |
| HellaSwag (primeros 1000) | Accuracy (%) | 80,0 | 0-shot, greedy, no-think | 800/1000 (Radeon 890M OpenCL ABI v3) |

Rendimiento de inferencia declarado: 129,3 tok/s pico en Mac M1 Pro (Metal), 85,6 tok/s pico en Windows con GPU Radeon 890M, y 20,5-23,3 tok/s en Android v5.1.

## Requisitos de hardware

- VRAM/RAM: el empaquetado ocupa 7,53 GiB; la cache KV para 128K tokens ocupa 1,47 GiB; la decodificacion especulativa anade 150,5 MiB. En total, se recomienda al menos 10-12 GB de memoria unificada o VRAM para contexto completo.
- Apple Silicon: funciona en Mac con Metal; el autor reporta 129,3 tok/s pico en un M1 Pro (memoria unificada).
- Windows: soporta GPUs AMD (Radeon 890M reportada con 85,6 tok/s pico) y CPUs con AVX-512/AVX2.
- Android: soporta GPUs Adreno y Mali via OpenCL; 20,5-23,3 tok/s en la version v5.1.
- GPU de datacenter (A100, H100): no se documenta soporte en la informacion disponible; el motor esta orientado a hardware de consumo y movil.
- Consumer GPU: si cabe en equipos con 8-16 GB de memoria; existe una variante A-v4.1 de 6,40 GiB pensada para GPUs discretas de 8 GB y Mac de 16 GB ajustados.
- Opciones de despliegue: motor propietario FuxMul (no usa vLLM, llama.cpp, Ollama ni TGI); incluye interfaz web de escritorio y app Android FuxMulChat.apk.
- Latencia y throughput: ver seccion de benchmarks (129,3 tok/s M1 Pro; 85,6 tok/s Radeon 890M; 20,5-23,3 tok/s Android).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FuxSmall Gemma-4-26B-A4B-IT (esta ficha) | 26B totales / ~4B activos | 128K | 2,5 bits (7,53 GiB) | Pesos Apache-2.0, motor AGPL-3.0 | Hugging Face, motor propio |
| Gemma-4-26B-A4B-IT (original) | 26B totales / ~4B activos | 128K | BF16 (~52 GB) | Apache-2.0 (pesos) | Hugging Face |
| FuxSmall Gemma-4-26B-A4B-IT A-v4.1 | 26B totales / ~4B activos | 128K | 2,5 bits (6,40 GiB) | Pesos Apache-2.0, motor AGPL-3.0 | Hugging Face |

No se dispone en la informacion proporcionada de datos de benchmarks del modelo base original ni de otras cuantizaciones comparables (GGUF, AWQ, GPTQ) para establecer una comparacion de rendimiento fiable. Los resultados del modelo base Gemma-4-26B-A4B-IT deben consultarse en su model card oficial.

## Limitaciones y advertencias

- Los benchmarks proceden de un informe del propio autor denominado "Trust Me Bro" y no han sido verificados de forma independiente; deben interpretarse con cautela.
- El modelo solo declara soporte de ingles; no se documenta capacidad multilingue.
- La cuantizacion a 2,5 bits puede degradar la calidad respecto al modelo BF16 original en tareas no cubiertas por los benchmarks declarados.
- Riesgo de alucinacion inherente a los modelos de lenguaje, potencialmente amplificado por la compresion agresiva de pesos.
- El formato de pesos `.astca` es propietario y solo es compatible con el motor FuxMul; no se puede cargar en vLLM, llama.cpp, Ollama, TGI ni en el ecosistema Transformers estandar.
- La licencia es compuesta: los pesos son Apache-2.0 pero el motor es AGPL-3.0, lo que impone obligaciones de copyleft sobre el codigo del motor en despliegues en red; revisar LICENSING.md antes de uso comercial.
- El modelo tiene muy poca traccion (55 descargas, 0 likes) y fue publicado recientemente; no hay evidencia de comunidad ni de mantenimiento a largo plazo.
- No se documenta soporte de tool calling, function calling, vision ni audio; verificar antes de disenar pipelines de agentes.
- El soporte en GPUs de datacenter (A100, H100) no esta documentado; el motor esta optimizado para consumo y movil.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/McSlyver/FuxSmall-gemma-4-26B-A4B-it-7.53GiB
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Variante A-v4.1 (6,40 GiB): https://huggingface.co/McSlyver/FuxSmall-gemma-4-26B-A4B-it-6.40GiB
- Licencia: https://huggingface.co/McSlyver/FuxSmall-gemma-4-26B-A4B-it-7.53GiB/blob/main/LICENSING.md
- Informe GSM8K: https://huggingface.co/McSlyver/FuxSmall-gemma-4-26B-A4B-it-7.53GiB/blob/main/benchmarks/public_gsm8k_a_v3_report.json
- Informe ARC-Challenge: https://huggingface.co/McSlyver/FuxSmall-gemma-4-26B-A4B-it-7.53GiB/blob/main/benchmarks/public_arc_challenge_1172_a_v3_report.json
- Informe HumanEval: https://huggingface.co/McSlyver/FuxSmall-gemma-4-26B-A4B-it-7.53GiB/blob/main/benchmarks/public_humaneval_164_a_v3_report.json
- Informe MMLU/HellaSwag: https://huggingface.co/McSlyver/FuxSmall-gemma-4-26B-A4B-it-7.53GiB/blob/main/benchmarks/gemma4_26b_astca_mmlu_hellaswag_report.json
- App Android FuxMulChat: https://huggingface.co/McSlyver/FuxSmall-gemma-4-26B-A4B-it-7.53GiB/resolve/main/engine/android_app/FuxMulChat.apk
