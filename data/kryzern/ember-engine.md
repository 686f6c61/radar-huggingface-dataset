# Kryzern/ember-engine

## Resumen

Ember Engine es un motor de inferencia local para Windows con CUDA, desarrollado por Kryzern, orientado a ejecutar modelos grandes en GPUs de consumo con 16 GB de VRAM. No es un modelo de lenguaje en si mismo, sino un runtime especializado que acompaña a pesos cuantizados publicados en el mismo repositorio de Hugging Face (formato GGUF y EXL3). La ficha se centra en el artefacto publicado como `Kryzern/ember-engine`, que agrupa binarios, scripts de servicio y documentacion de dos lineas de ejecucion: Ember-4-35B-A3B (Qwen4-35B-A3B en EXL3) y Ember-2-Mini (Inkling-2-Mini en GGUF).

El repositorio tiene un tamano de 0,4 GB y declara 494.983.424 parametros en los metadatos del Hub, aunque esa cifra corresponde a los artefactos alojados y no al modelo objetivo que el motor ejecuta. La propuesta tecnica se apoya en decodificacion especulativa MTP (`M_VER=3`), cache KV cuantizada Q4 con indexado disperso QSA, vision perezosa con cache LRU de 128 imagenes y un servidor compatible con la API de OpenAI en `http://127.0.0.1:19124/v1`.

Su relevancia actual reside en que demuestra velocidades de decodificacion de 170 a 320 tokens por segundo con contextos de hasta 131.072 tokens en una RTX 5070 Ti de 16 GB, un escenario donde las soluciones genericas basadas en llama.cpp requieren offload parcial. La licencia declarada es "other" y no se especifican idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia CUDA para transformers MoE (Qwen4-35B-A3B) y GGUF (Inkling-2-Mini); no es una arquitectura de modelo propia |
| Parametros totales | 494.983.424 (metadatos del Hub para los artefactos del repo); el modelo objetivo Ember-4-35B-A3B declara 35B con 3B activos en el nombre |
| Parametros activos | 3B (Ember-4-35B-A3B, segun nomenclatura A3B); no disponible para Ember-2-Mini |
| Longitud de contexto | Hasta 131.072 tokens (128K) con cache KV Q4 y anillo de 64K en dispositivo mas archivo mapeado |
| Tipos de cuantizacion | EXL3 mixta (6,05 bpw de referencia, 13,00 GiB para Ember-4-35B-A3B); GGUF `IQ4_NL` para Ember-2-Mini; `Q8_0` para `mmproj` de vision |
| Idiomas soportados | No disponible |
| Licencia | Other (sin terminos detallados en la informacion proporcionada) |
| Formato de pesos | GGUF y EXL3; binarios `.exe` y scripts `.py`/`.bat` en el repo |

## Arquitectura y entrenamiento

Ember Engine no entrena modelos: es un runtime que ejecuta pesos de terceros cuantizados. La linea v2.0.1 trabaja sobre `Qwen4-35B-A3B` en formato EXL3 con kernels MoE de precision mixta, indexado disperso QSA para cache KV Q4 de hasta 128K y decodificacion especulativa MTP con `M_VER=3` (soporta el override `mtp6` de Qwen `1207`). La linea v1.x ejecuta `Inkling-2-Mini` en GGUF con decodificacion especulativa DFlash2 sobre `IQ4_NL`, contexto estatico de 128K en 16 GB y vision nativa con `mmproj` `Q8_0`.

Entre las innovaciones tecnicas documentadas destacan: muestreo del primer token en el worker, aplicacion de penalizaciones antes de la seleccion top-k, retencion del top 32 real cuando varios ganadores comparten bloque CUDA, replay recurrente en FP32, relleno de la entrada MTP faltante tras aceptacion completa, omision de predicciones de prompt descartadas y paralelizacion del enrutado de expertos. La verificacion selecciona bloques historicos por token para que los borradores posteriores no elijan contexto de atencion de tokens anteriores. Cuando la cache KV completa no cabe con margen reservado, se usa un anillo de 64K en dispositivo mas archivo mapeado, con la advertencia de que por encima de 64K la verificacion independiente puede ralentizar la decodificacion en esa ruta mapeada. El muestreo sin limite (`top_k <= 0`) y `top_k > 32` recurren a un fallback en CPU mas lento. No se documentan datos de entrenamiento, dataset ni tecnicas de RLHF/DPO, al no tratarse de un modelo entrenado por el autor.

## Capacidades

- Generacion de texto autoregresiva con decodificacion especulativa MTP (`M_VER=3`) y DFlash2.
- Razonamiento de multiples pasos y agentes: el servidor expone una API compatible con OpenAI, por lo que clientes como Pi, Open WebUI, Continue, Cline o `curl` pueden usarlo como backend.
- Soporte de tool calling y function calling a traves de la API compatible con OpenAI (no se detallan garantias especificas del parser).
- Capacidades multilingues: no disponibles.
- Vision: vision perezosa con cache LRU de 128 imagenes en Ember-4; vision nativa con `mmproj` `Q8_0` en Ember-2-Mini (0,31 s para 800x450, 0 MiB de VRAM permanente).
- Contexto largo: hasta 131.072 tokens con cache KV Q4 y QSA; 128K estatico sin spill de VRAM en Ember-2-Mini.
- Modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.
- Generacion de codigo y matematicas: no se documentan capacidades especificas ni benchmarks de tarea.

## Casos de uso

- Asistente local de codigo en estacion de trabajo Windows: Ember-2-Mini alcanza 197 tok/s en codigo estructurado (Python y tests) frente a 68 tok/s de llama.cpp b12681, lo que permite usar el modelo como backend de Continue o Cline con latencia interactiva.
- Atencion al cliente automatizada con contexto largo: los 128K tokens de ventana permiten mantener conversaciones multi-turno con historial extenso y documentacion de producto sin truncar, usando el servidor OpenAI-compatible en local.
- Analisis de documentos extensos en una sola pasada: prefill de 1.980 tok/s a 12K y 1.480 tok/s a 50K en Ember-2-Mini, adecuado para resumir contratos o informes de decenas de miles de tokens en una GPU de 16 GB.
- Agentes con tool calling en pipelines internos: la API compatible con OpenAI permite conectar el motor a frameworks de agentes existentes sin adaptadores propios, siempre que el trafico se quede en localhost.
- Procesamiento de imagenes con vision perezosa: en Ember-4, la cache LRU de 128 imagenes y la vision perezosa reducen el coste de VRAM en flujos de inspeccion visual por lotes; en Ember-2, la vision nativa a 0,31 s por imagen sirve para OCR asistido o descripcion de capturas.
- Generacion creativa 3D y escenas Three.js: el benchmark de creatividad 3D reporta 113 tok/s en Ember-2-Mini, util para prototipado rapido de escenas en local sin coste de API.
- Despliegue de un backend de inferencia compatible con OpenAI en entornos con GPU RTX 30/40/50 o A100: el worker se lanza con `ember_qwen4.bat` y atiende en `http://127.0.0.1:19124/v1`, integrable en herramientas de desarrollo ya existentes.

## Benchmarks y rendimiento

Resultados del worker v2.0.1 sobre Ember-4-35B-A3B (modelo 12,99 King, RTX 5070 Ti, 131.072 de contexto maximo, KV mapeada, prompts en frio, 256 tokens greedy; medianas de tres ejecuciones hasta 16K y ejecuciones unicas por encima):

| Tokens de prompt | Primer token, v2.0.0 → v2.0.1 | Decode tok/s, v2.0.0 → v2.0.1 |
|---:|---:|---:|
| 64 | 226 → 70 ms | 298,3 → 319,9 |
| 1.024 | 739 → 492 ms | 253,5 → 309,3 |
| 4.096 | 2.376 → 1.904 ms | 266,2 → 301,2 |
| 8.192 | 4.576 → 3.879 ms | 247,9 → 272,7 |
| 16.384 | 9.043 → 7.629 ms | 249,2 → 300,7 |
| 49.152 | 27.049 → 23.515 ms | 237,4 → 251,2 |
| 98.304 | 54.729 → 49.626 ms | 230,8 → 176,1 |
| 130.560 | 73.410 → 67.019 ms | 191,2 → 173,8 |

Benchmarks historicos v2.0.0 de Ember-4-35B-A3B:

| Contexto | Prefill | Decode (MTP) | Decode simple | Aceptados medios (`M_VER=3`) |
|---|---:|---:|---:|---:|
| Corto (~1K) | — | 321,7 tok/s | 117,7 tok/s | 2,60 |
| 16K | 1.867 tok/s | 281,4 tok/s | 117,7 tok/s | 2,67 |
| 48K (0 PCIe) | 1.898 tok/s | 269,1 tok/s | 117,7 tok/s | 2,59 |
| 96K | 1.884 tok/s | 209,6 tok/s | 117,7 tok/s | 2,27 |

Calidad de cuantizacion frente a un teacher de 6,05 bpw en 24.675 tokens retenidos de 6 dominios:

| Variante | Tamano | KL | Top-1 | PPL |
|---|---:|---:|---:|---:|
| Ember-4-35B-A3B | 13,00 GiB | 0,02332 | 96,24% | 1,9894 |
| ProCreations 3.05bpw | 13,91 GiB | 0,02345 | no disponible | no disponible |
| turboderp 3.17bpw | 13,28 GiB | 0,03133 | no disponible | no disponible |
| Mia-AiLab 16GB | 11,79 GiB | 0,05578 | no disponible | no disponible |

Fidelidad de muestreo v2.0.1: la distancia de variacion total media frente al teacher de 6,05 bpw bajo de 0,05660 a 0,03872 (logits por lotes, temperatura 1, top-k 20, top-p 0,95). La ejecucion serial `SCORE` midio KL 0,0234417, 96,14% de acuerdo top-1 y PPL 1,9883. Estas secuencias cortas no evaluan atencion dispersa.

Ember-2-Mini (`Inkling-2-Mini` GGUF, 14,0 GB, RTX 5070 Ti 16 GB, flujo unico):

| Metrica | Ember (`IQ4_NL` DFlash2) | llama.cpp (b12681) |
|---|---:|---:|
| Decode (codigo estructurado) | 197 tok/s (2,9x) | 68 tok/s |
| Decode (creativo 3D, Three.js) | 113 tok/s | 68 tok/s |
| Prefill en frio (3K / 12K / 50K) | 2.100 / 1.980 / 1.480 tok/s | no disponible |
| Contexto en 16 GB Windows | 128K estatico (0 spill de VRAM) | offload parcial |
| Vision nativa (`Q8_0` `mmproj`, 800x450) | 0,31 s, 0 MiB de VRAM permanente | 3,57 s (BF16 CPU) |

No se han publicado resultados de benchmarks de tarea estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas de KL, PPL y acuerdo top-1 miden fidelidad de la cuantizacion frente al teacher, no precision en tareas.

## Requisitos de hardware

- VRAM estimada: 16 GB o mas para Ember-4-35B-A3B (pesos de 13,00 GiB mas cache KV Q4 y margen reservado) y para Ember-2-Mini (GGUF de 14,0 GB); 32 GB o mas de RAM de sistema para la tabla de n-gramas de 6 bits de 14,60 GiB.
- GPU recomendadas: NVIDIA RTX 30/40/50 series o A100; cubins nativos para `sm_80`, `sm_86`, `sm_89` y `sm_120a`. Ajustado y probado en RTX 5070 Ti; 30/40/A100 no verificados en hardware segun el autor.
- GPU de consumo: si, cabe en 16 GB (RTX 5070 Ti probada); el requisito minimo de VRAM es 16 GB.
- Controlador y sistema: CUDA 13, Windows 10/11, Python 3.10+ (solo biblioteca estandar; `pillow` opcional para vision).
- Opciones de despliegue: worker `qwen4_worker.exe` con `ember_qwen4_serve.py` y `ember_qwen4.bat` para Ember-4; `ember-serve.exe` con `ember.bat` para Ember-2-Mini. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Compilacion desde fuente: Visual Studio 2022+ (MSVC) y CUDA 13 (`nvcc` en `PATH`), con `src\qwen4\build_worker.cmd` y `apps\ember-serve\build_serve_multi.cmd`.
- Latencia y throughput: primer token de 70 ms (64 tokens de prompt) a 67.019 ms (130.560 tokens); decode de 173,8 a 319,9 tok/s en Ember-4-35B-A3B; 197 tok/s en codigo y 113 tok/s en creativo 3D en Ember-2-Mini. Por encima de 64K con KV mapeada la verificacion independiente puede ralentizar la decodificacion.

## Comparativa con modelos similares

| Motor / solucion | Modelo objetivo | Contexto | Decode (codigo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ember Engine (Ember-4-35B-A3B) | Qwen4-35B-A3B EXL3 | 131.072 | 173,8–319,9 tok/s | other | Hugging Face + GitHub |
| Ember Engine (Ember-2-Mini) | Inkling-2-Mini GGUF | 128K estatico | 197 tok/s | other | Hugging Face + GitHub |
| llama.cpp (b12681) | Inkling-2-Mini GGUF | offload parcial en 16 GB | 68 tok/s | MIT (proyecto) | GitHub |
| Cuantizaciones EXL3 de terceros (ProCreations 3.05bpw, turboderp 3.17bpw, Mia-AiLab 16GB) | Qwen4-35B-A3B | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a las alternativas citadas en la propia documentacion del autor. No hay datos de benchmarks de tarea que permitan comparar calidad frente a motores genericos como vLLM u Ollama, ni frente a modelos de la misma categoria fuera del ecosistema Qwen4/Inkling.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no documenta evaluaciones de sesgo ni de seguridad.
- Riesgo de alucinacion: no se reportan tasas de alucinacion; las metricas publicadas miden fidelidad de cuantizacion (KL, PPL, acuerdo top-1), no correccion factual.
- Limitaciones de contexto: por encima de 64K con la ruta de KV mapeada, la verificacion independiente puede ralentizar la decodificacion; el fallback de muestreo en CPU se activa con `top_k <= 0` o `top_k > 32`, con impacto en latencia.
- Plataforma: exclusivo de Windows 10/11 con CUDA 13; no hay soporte documentado para Linux, macOS ni CPU.
- Hardware: requiere 16 GB o mas de VRAM y 32 GB o mas de RAM de sistema; solo la RTX 5070 Ti esta probada en hardware, el resto de arquitecturas (`sm_80`, `sm_86`, `sm_89`) no esta verificado.
- Licencia: declarada como "other" sin terminos detallados; antes de uso comercial es necesario revisar los terminos reales del repositorio, ya que no se especifican restricciones ni permisos.
- Idiomas: no disponibles; no se puede asumir soporte multilingue.
- Dependencia de terceros: los pesos objetivo (Qwen4-35B-A3B, Inkling-2-Mini) se publican en repositorios separados y sus licencias pueden diferir de la del motor.
- Reproducibilidad: las pruebas de mas de 16K son ejecuciones unicas y el propio autor advierte que secuencias de salida distintas pueden afectar a la aceptacion especulativa y a la velocidad.
- Seguridad: el servidor escucha en localhost; no se documentan mecanismos de autenticacion ni limites de concurrencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kryzern/ember-engine
- Modelo Ember-4-35B-A3B: https://huggingface.co/Kryzern/Ember-4-35B-A3B
- Modelo Ember-2-Mini GGUF: https://huggingface.co/Kryzern/Ember-2-Mini-GGUF
- Repositorio GitHub del motor: https://github.com/Kryzern/ember-engine
- Instrucciones de validacion: https://github.com/Kryzern/ember-engine/blob/main/src/qwen4/VALIDATION.md
- Release v2.0.0: https://github.com/Kryzern/ember-engine/releases/tag/v2.0.0
- Ultima release: https://github.com/Kryzern/ember-engine/releases/latest
