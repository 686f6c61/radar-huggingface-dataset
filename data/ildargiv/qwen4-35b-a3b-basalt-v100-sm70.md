# ildargiv/Qwen4-35B-A3B-Basalt-v100-sm70

## Resumen

Qwen4-35B-A3B Basalt pack for Tesla V100 (sm_70) es un artefacto de inferencia listo para ejecutar, empaquetado en formato `.basalt`, que contiene los pesos del modelo Qwen4-35B-A3B en cuantizacion UD-IQ4_XS junto con el proyector de vision y, opcionalmente, un drafter de decodificacion especulativa MTP. Lo publica el usuario ildargiv y su proposito no es ofrecer un modelo nuevo, sino un paquete optimizado para desplegar un modelo MoE multimodal de 35B parametros totales en una unica GPU NVIDIA Tesla V100 de 16 GB (arquitectura Volta, `sm_70`), hardware que normalmente queda fuera del soporte de los motores de inferencia modernos.

El modelo subyacente es un transformer de mezcla de expertos con 35B parametros totales y aproximadamente 3B activos por token (256 expertos, 8 enrutados mas 1 compartido), con soporte nativo de texto, imagen y video, y una ventana de contexto declarada de 1.048.576 tokens. El pack se construye a partir del GGUF `unsloth/Qwen4-35B-A3B-GGUF` mediante el conversor del fork `lapilli-v100`, que anade los parches de geometria de Qwen4 y el soporte de Volta.

Su relevancia actual es practica: demuestra que un MoE multimodal de esta escala puede servirse en una V100 de 16 GB con KV cache en int8 y cache de expertos mapeada desde RAM, manteniendo recuperacion correcta en pruebas de aguja hasta 520K tokens. Es un artefacto de auto-conversion, no una release oficial de Qwen ni de Basalt, y el propio autor advierte que es mas lento que los packs `.basalt` oficiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), 256 expertos, 8 enrutados + 1 compartido por token |
| Parametros totales | 35B (aproximado, segun nomenclatura 35B-A3B) |
| Parametros activos | Aproximadamente 3B por token (segun nomenclatura A3B) |
| Longitud de contexto | 1.048.576 tokens nativos; medido con exito hasta 520K en V100 16 GB |
| Tipos de cuantizacion | UD-IQ4_XS (unica incluida en el pack); KV cache en int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos); motor MIT |
| Formato de pesos | `.basalt` (artefacto propietario del motor Basalt/Lapilli); origen GGUF UD-IQ4_XS |
| Tamano del repo | 100.0 GB |
| Tamano de los packs | 30,94 GiB (base) / 30,69 GiB (con MTP y vision) |
| Modalidades | Texto, imagen, video (image-text-to-text) |
| Libreria | basalt |
| Hardware objetivo | NVIDIA Tesla V100 SXM2 16 GB y 32 GB (sm_70, Volta) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 256 expertos, de los cuales se enrutan 8 mas 1 compartido por token, lo que da unos 3B parametros activos sobre un total de 35B. Incorpora un proyector de vision (`mmproj-BF16.gguf`) empaquetado como seccion `vision/mmproj`, que procesa imagenes y, en el caso de video, fotogramas muestreados a 2 por segundo mediante FFmpeg leidos por el mismo encoder. El pack tambien incluye un drafter de decodificacion especulativa MTP (multi-token prediction) que acelera la generacion aceptando varios tokens por paso.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. El proceso de conversion si esta documentado: se parte del GGUF `UD-IQ4_XS` de unsloth, se aplica `tools/convert/convert.py --no-vision --compat-bf16` del arbol `lapilli-v100` con el split de hiper-conexion fusionada de Qwen4 (`hc_*_down_inject` -> down + inject), y el proyector de vision se anade a posteriori con `append_section`, sin necesidad de reconvertir. La innovacion tecnica destacable es el propio port a Volta: KV cache en int8, cache de expertos mapeada desde RAM (`--mmap-experts`) con reservas de VRAM y RAM configurables, y decodificacion especulativa MTP con ventana `--spec 5`.

## Capacidades

- Generacion de texto con un MoE de 35B parametros totales y aproximadamente 3B activos por token.
- Comprension de imagenes mediante el proyector de vision empaquetado, servido con `--vision dynamic`.
- Comprension de video con muestreo de fotogramas a 2 por segundo a traves de FFmpeg.
- Contexto largo: recuperacion correcta en pruebas de aguja a 65K, 128K, 260K, 320K y 520K tokens sobre una V100 de 16 GB.
- Decodificacion especulativa MTP con aceptacion medida del 67% en conversacion, 99% en JSON estructurado y 60% en prosa.
- Generacion de JSON estructurado con alta tasa de aceptacion especulativa (99%).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un LLM multimodal local en hardware legacy: equipos con Tesla V100 de 16 GB que no pueden ejecutar motores modernos pueden servir texto, imagen y video con este pack y el fork `lapilli-v100`, aprovechando la cache de expertos en RAM para compensar la VRAM limitada.
- Procesamiento de documentos largos con recuperacion: la ventana nativa de 1M tokens y la recuperacion verificada hasta 520K permiten analizar informes, expedientes o bases de codigo extensas en una sola pasada, aunque con decodificacion mas lenta a partir de 32K por la presion sobre la cache de expertos.
- Generacion de JSON y salidas estructuradas: la tasa de aceptacion especulativa del 99% en modo estructurado (179 tok/s con MTP frente a 81 sin el) lo hace adecuado para pipelines que extraen datos y rellenan esquemas en produccion.
- Analisis de video por muestreo de fotogramas: con 2 fotogramas por segundo procesados por el encoder de vision, sirve para resumir o etiquetar grabaciones, vigilancia o material docente sin infraestructura de GPU de gama alta.
- Asistente conversacional de contexto largo: con 112 tok/s de decodificacion en conversacion (MTP, spec 5) y KV en int8, es viable para chat multi-turno con historial extenso en una unica V100.
- Laboratorio de investigacion sobre inferencia en Volta: el pack y los flight logs asociados permiten reproducir mediciones de prefill y decode, probar ventanas especulativas y comparar configuraciones de cache en sm_70.
- Prototipado de pipelines multimodal en entornos con presupuesto de VRAM ajustado: al caber en 16 GB con `--vram-reserve-mib 700` y `--ram-reserve-mib 4096`, permite validar flujos de imagen-texto antes de escalar a hardware mayor.

## Benchmarks y rendimiento

Mediciones del motor (`basalt-bench` / lineas de log de serve) en Tesla V100-SXM2-16GB, Ryzen 5 5600G, 74 GB RAM, Ubuntu 22.04, CUDA 12.9. Configuracion: `--kv int8 --mmap-experts --vram-reserve-mib 700 --ram-reserve-mib 4096`.

| Test | spec 0 | MTP (spec 5) |
|---|---:|---:|
| Decode conversacion (tok/s) | 78 | 112 (aceptacion 67%) |
| Decode estructurado JSON (tok/s) | 81 | 179 (aceptacion 99%) |
| Decode prosa (tok/s) | 82 | 102 (aceptacion 60%) |
| Prefill 4096 (tok/s) | 2652 | 2745 |
| Prefill 8192 (tok/s) | 2996 | no disponible |
| Prefill 16384 (tok/s) | 3212 (con `--prefill 4096`) | no disponible |

Contexto largo (recuperacion de aguja, una ejecucion por tamano, n=1):

| Contexto | Tokens de prompt | Aguja | Prefill (tok/s) | Decode spec 0 (tok/s) | Decode MTP spec 3 (tok/s) |
|---|---:|---|---:|---:|---:|
| 65K | 64.278 | encontrada | 2408 | 53,6 | 72,1 (aceptacion 20/23) |
| 128K | 128.504 | encontrada | 2157 | 50,0 | 59,4 (aceptacion 16/20) |
| 260K | 256.954 | encontrada | 1719 | 42,7 | no disponible |
| 320K | 321.179 | encontrada | 1346 | 40,7 | no disponible |
| 520K | 513.856 | encontrada | 995 | 35,2 | no disponible |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: cabe en una Tesla V100 de 16 GB con KV cache en int8, `--mmap-experts` y reserva de VRAM de 700 MiB; el pack ocupa 30,94 GiB en disco pero los expertos se mapean desde RAM (reserva de 4096 MiB).
- RAM del host: 74 GB en el equipo de pruebas; la cache de expertos mapeada consume RAM del sistema.
- GPU recomendadas: NVIDIA Tesla V100 SXM2 16 GB (probada) y V100 32 GB (mismo comando, cache de expertos mayor; ejecucion pendiente de validar segun el autor). No hay datos de otros modelos de GPU.
- GPU de consumo: no disponible; el pack esta construido especificamente para sm_70 (Volta) y no se documenta compatibilidad con RTX u otras arquitecturas.
- Opciones de despliegue: motor Basalt / fork `ildargiv/lapilli-v100` compilado para sm_70 con CUDA 12.9; comando `bin/basalt serve` con flags `--gpu`, `--kv int8`, `--max-context`, `--mmap-experts`, `--vram-reserve-mib`, `--ram-reserve-mib`, `--spec` y `--vision dynamic`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: decodificacion de 78 a 82 tok/s sin especulacion y de 102 a 179 tok/s con MTP segun el tipo de salida; prefill de 2652 a 3212 tok/s en el rango 4K-16K, degradando hasta 995 tok/s a 520K tokens.
- Consumo, relojes y temperatura: no medidos (NVML no disponible en el host de pruebas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Basalt v100-sm70 (este) | 35B totales, ~3B activos (MoE) | 1.048.576 nativos; 520K medidos | Apache-2.0 (pesos), MIT (motor) | `.basalt`, auto-convertido | Optimizado para V100 sm_70; multimodal texto/imagen/video |
| unsloth/Qwen4-35B-A3B-GGUF (modelo base) | 35B totales, ~3B activos (MoE) | no disponible en la informacion | Apache-2.0 | GGUF | Fuente del pack; cuantizacion UD-IQ4_XS |
| Packs `.basalt` oficiales de Qwen4-35B-A3B | 35B totales, ~3B activos (MoE) | no disponible en la informacion | no disponible | `.basalt` oficial | El autor indica que este pack auto-convertido es mas lento que las releases oficiales |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto auto-convertido, no una release oficial de Qwen ni de Basalt; el autor advierte que es mas lento que los packs `.basalt` oficiales.
- La ejecucion en V100 de 32 GB esta pendiente de validacion (el host estaba offline durante las pruebas).
- Mas alla del contexto entrenado la calidad no esta garantizada, aunque el motor haya procesado 520K tokens.
- Las pruebas de contexto largo son de una sola ejecucion por tamano (n=1), por lo que la evidencia estadistica es limitada.
- A partir de 32K tokens la cache KV resta espacio a la cache de expertos y la decodificacion se ralentiza de forma apreciable.
- No se midieron consumo, relojes ni temperatura (NVML no disponible en el host).
- Idiomas soportados no documentados; no se puede garantizar calidad multilingue.
- No hay informacion sobre tool calling, razonamiento multi-paso ni modo thinking.
- Riesgo de alucinacion y sesgos: no documentado en la informacion proporcionada.
- Licencia Apache-2.0 para los pesos y MIT para el motor, lo que en principio permite uso comercial, pero al ser un pack derivado conviene verificar los terminos del modelo base y del motor.
- El despliegue esta atado al fork `lapilli-v100` y a la arquitectura sm_70; no se documenta portabilidad a otros motores ni a GPUs mas modernas.

## Enlaces

- Hugging Face: https://huggingface.co/ildargiv/Qwen4-35B-A3B-Basalt-v100-sm70
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Fork del motor (GitHub): https://github.com/ildargiv/lapilli-v100
- Flight log V100 16 GB (GitHub): https://github.com/ildargiv/ai-flight-log-v100-16gb
- Flight log V100 32 GB (GitHub): https://github.com/ildargiv/ai-flight-log-v100
