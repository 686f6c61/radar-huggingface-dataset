# loom-draft/dealignai-Qwen4-35B-A3B-UNCENSORED-loom

## Resumen

`loom-draft/dealignai-Qwen4-35B-A3B-UNCENSORED-loom` es un paquete de ejecución (formato `.loom` más una tarjeta `model.json`) para el runtime AMD Loom, generado automáticamente con la herramienta `loom-port` a partir del checkpoint GGUF sin modificar `dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF` en cuantización Q4_K_M. No es un modelo nuevo: es un artefacto de despliegue que traduce los pesos del GGUF a programas ejecutables sobre el runtime `hrx-loom` de ROCm, orientado específicamente a aceleradores AMD Strix Halo (APU con memoria unificada).

El modelo subyacente es un Qwen4 de 35B de parámetros totales con 3B activos, lo que indica una arquitectura Mixture-of-Experts (MoE) con un ratio de activación muy bajo (~8,6 %), pensada para inferencia de bajo coste computacional por token. La variante "UNCENSORED" implica un ajuste fino que elimina las capas de rechazo del modelo original, lo que tiene implicaciones relevantes de seguridad y cumplimiento.

Su relevancia es fundamentalmente de infraestructura: demuestra que el ecosistema Loom puede servir un GGUF de 35B en un SoC AMD con un rendimiento de decodificación superior a `llama.cpp` ROCm (+12 % a +18 % en decodificación), a costa de un prefill mucho más lento (-84 % a -86 %). El paquete se publica como borrador de runtime, con 106 descargas y sin evidencia de validación de correctitud publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, inferida de la nomenclatura 35B-A3B; no se detalla en la informacion disponible |
| Parametros totales | 35 000 millones (35B), segun la nomenclatura del modelo base |
| Parametros activos | 3 000 millones (3B), segun la nomenclatura del modelo base |
| Longitud de contexto | 40 960 tokens por peticion (limite del preset de Loom); el modelo base declara soporte hasta 65 536 en la configuracion de llama.cpp usada en el benchmark |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion empaquetada en este repositorio) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen4-35B-A3B-Q4_K_M.gguf), empaquetado como programas `.loom` y `model.json` |
| Modelo base | dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF |
| Runtime objetivo | AMD Loom / hrx-loom (ROCm), dispositivo amdgpu |
| Concurrencia | 1 peticion concurrente |
| Tokens maximos de salida | 4 096 (preset `max_tokens`) |
| API | Estilo OpenAI (`/v1/chat/completions`) |

## Arquitectura y entrenamiento

La arquitectura del modelo subyacente es Mixture-of-Experts con 35B de parámetros totales y 3B activos por token. La información disponible no detalla el número de expertos, el número de capas, la dimensión oculta ni el mecanismo de enrutamiento. Tampoco se documenta el proceso de entrenamiento del modelo base: no hay datos sobre número de tokens, composición del dataset, uso de RLHF o DPO, ni sobre el procedimiento de "uncensoring" aplicado por `dealignai`.

La innovación técnica destacable de este repositorio no está en el modelo sino en el runtime: `loom-port` (commit `85a695125d`) compila el GGUF a programas `.loom` ejecutables sobre `hrx-loom` (ROCm/hrx-system `cffb8e5e85`), con kernels generados específicamente para el dispositivo. El paquete usa un pool de memoria de respaldo fijo (`--pool_backing=fixed`) y espera activa de completaciones GPU (`completion_spin_ns=4294967295`), que consume CPU mientras hay trabajo en vuelo en la GPU a cambio de reducir latencia. No hay decodificación especulativa: el GGUF no incluye cabeza MTP y no existe drafter publicado para este modelo exacto. El paquete se marca explícitamente como borrador de runtime: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo sin compilar `loom-serve` desde el commit indicado.

## Capacidades

- Generación de texto conversacional a través de una API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento y modo de pensamiento: no determinado en la información disponible. La model card menciona las etiquetas think como característica no evaluada.
- Tool calling / function calling: no determinado.
- Razonamiento multi-paso y uso como agente: no determinado.
- Capacidades multilingües: no disponibles; no se declaran idiomas soportados.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la soporta.
- Entrada y salida de audio: no aplicable.
- Decodificación especulativa: no aplicable (sin cabeza MTP ni drafter).
- Muestreo: no determinado; el preset fija `max_tokens` a 4 096.
- Concurrencia: 1 petición simultánea.
- Contexto: 40 960 tokens por petición en el preset de Loom.

## Casos de uso

- Inferencia local en APU AMD Strix Halo: el paquete está optimizado para equipos con memoria unificada AMD, donde un MoE de 35B en Q4_K_M puede residir en memoria del sistema y servirse con ~51 tokens/s de decodificación, suficiente para asistentes interactivos de un solo usuario.
- Asistente personal de contexto largo: con 40 960 tokens por petición, el modelo puede mantener conversaciones extensas o analizar documentos de decenas de miles de tokens en una sola pasada, aunque el prefill a ~155-158 tokens/s implica varios minutos para prompts de 32k.
- Procesamiento por lotes de documentos en local: la ventana de 32k tokens y la decodificación estable (50,4 tokens/s a 32k de contexto, solo un 2,7 % menos que en contexto corto) permiten resumir o extraer información de documentos largos en máquinas sin GPU dedicada de gran VRAM.
- Evaluación de runtimes alternativos a llama.cpp: el paquete sirve como banco de pruebas reproducible para comparar Loom frente a llama.cpp ROCm y Vulkan sobre el mismo GGUF y las mismas entradas, con metodología documentada y resultados en `info.json`.
- Desarrollo de pipelines con API OpenAI-compatible: al exponer `/v1/chat/completions`, puede integrarse en clientes y frameworks existentes que esperan ese contrato, sustituyendo el endpoint por `http://127.0.0.1:8080`.
- Investigación sobre ajustes finos sin censura: la variante UNCENSORED permite estudiar el comportamiento de modelos con capas de rechazo eliminadas, siempre que se asuman las implicaciones legales y de seguridad correspondientes.
- Generación de texto creativo sin restricciones de contenido: el ajuste "uncensored" reduce los rechazos del modelo original, lo que puede interesar en escritura de ficción o guiones, con las advertencias de seguridad indicadas más abajo.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados son del runtime Loom frente a `llama.cpp` ROCm (`llamacpp-rocm/b1412`) sobre el mismo GGUF, en runners AMD DevLab Dispatch Strix Halo con límite de potencia de 85 W, medidos el 2026-12-19. No hay benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 51,8 | +12 % |
| Decode tok/s, contexto 2k | 50,9 | +12 % |
| Decode tok/s, contexto 32k | 50,4 | +18 % |
| Prefill tok/s, documento 1k | 158,0 | -84 % |
| Prefill tok/s, documento 2k | 157,2 | -85 % |
| Prefill tok/s, documento 8k | 155,8 | -86 % |
| Prefill tok/s, documento 16k | 154,8 | -86 % |
| Prefill tok/s, documento 32k | 154,0 | -85 % |
| 4 streams, decode agregado tok/s | No medido | No medido |
| Decodificacion especulativa, tokens aceptados | No aplicable | No aplicable |

Metodología: mediana de 3 sesiones (cada sesión, mediana de sus muestras; 4 muestras para `decode_2k` y una para el resto), sin barrido de ajuste en ninguno de los dos motores, con argumentos de llama.cpp `-ngl 99 -cram 0 -c 65536 -np 1`. Un margen dentro de ±3 % se considera empate. El techo roofline no se calculó.

En cuanto a correctitud, las cuatro puertas de validación (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia", lo que significa que no hay verificación publicada de que la salida de Loom coincida con la de llama.cpp o con la matemática exacta del modelo.

## Requisitos de hardware

- VRAM/memoria estimada: el GGUF Q4_K_M de un MoE de 35B ocupa aproximadamente 20-22 GB de pesos (estimación basada en ~4,5 bits por parámetro más metadatos; no publicada en la información disponible). En Strix Halo la memoria es unificada y se comparte con la CPU.
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada), único dispositivo con mediciones publicadas (runner DevLab Dispatch X2-LA03-S04-D03, Linux).
- GPU de consumo: no hay datos publicados para RTX 4090, A100, H100 ni otras GPU NVIDIA; el runtime Loom está orientado a `amdgpu` vía ROCm.
- Opciones de despliegue: `loom-fetch` + `loom-serve` (hrx-loom 0.3.0 o `loom-serve` compilado desde el commit `85a695125d` de `loom-port` con Bazel), o Lemonade (`lemonade pull loom-draft/dealignai-Qwen4-35B-A3B-UNCENSORED-loom`), aunque las versiones publicadas de Lemonade y hrx-loom 0.3.0 no pueden servir este paquete todavía.
- Latencia y throughput: 51,8 tokens/s de decodificación en prompt corto y 50,4 tokens/s a 32k de contexto; prefill de 154-158 tokens/s, es decir, aproximadamente 3,4 minutos para procesar un prompt de 32 000 tokens.
- Concurrencia: 1 petición simultánea en el preset publicado.
- Memoria: el preset usa `--pool_backing=fixed`, que reserva el pool de memoria por adelantado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dealignai-Qwen4-35B-A3B-UNCENSORED-loom | 35B totales, 3B activos (MoE) | 40 960 tokens (preset Loom) | 51,8 tok/s decode, 158 tok/s prefill en Strix Halo | MIT | Paquete `.loom`, runtime en borrador |
| dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF | 35B totales, 3B activos (MoE) | Hasta 65 536 en la configuracion de llama.cpp del benchmark | No disponible | No disponible en la informacion proporcionada | GGUF, servible con llama.cpp |
| Qwen4-35B-A3B (variante original, sin ajuste UNCENSORED) | 35B totales, 3B activos (MoE) | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

La comparativa se limita al mismo modelo en distinto formato y a su variante sin ajuste, porque no se han proporcionado datos de modelos alternativos de la misma categoría. No hay información sobre el rendimiento de llama.cpp en valores absolutos (solo los márgenes relativos frente a Loom), ni sobre la calidad del modelo en benchmarks estándar.

## Limitaciones y advertencias

- Paquete en estado de borrador: requiere compilar `loom-serve` desde el commit `85a695125d` de `loom-port`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` no tienen resultados publicados, por lo que no está verificado que la salida coincida con la de llama.cpp ni con la matemática exacta del modelo.
- Prefill muy lento: entre un 84 % y un 86 % por debajo de llama.cpp, lo que penaliza cargas con prompts largos (un prompt de 32k tarda unos 3,4 minutos en procesarse).
- Concurrencia limitada a 1 petición simultánea en el preset; no hay mediciones de 4 streams.
- Sin decodificación especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo.
- Entrada de imagen no soportada por Loom, aunque el modelo upstream sí la soporta.
- Tool calling, razonamiento y muestreo figuran como "no determinado": no se ha verificado su funcionamiento en este runtime.
- Ajuste "UNCENSORED": el modelo base ha sido modificado para eliminar capas de rechazo, lo que incrementa el riesgo de generar contenido dañino, ilegal o inexacto. Requiere filtros y supervisión adicionales en cualquier despliegue.
- Riesgo de alucinación: no hay evaluación publicada de fidelidad ni de tasas de alucinación; es una advertencia general para modelos de este tipo, no un dato medido.
- Sesgos: no disponibles; no se ha publicado ninguna evaluación de sesgos.
- Idiomas: no se declaran idiomas soportados, por lo que no hay garantía de calidad multilingüe.
- Licencia MIT: permite uso comercial, pero la licencia del modelo base (Qwen4) y las condiciones del ajuste UNCENSORED no se detallan en la información disponible; conviene verificar la cadena completa de licencias antes de producción.
- Hardware restringido: solo hay mediciones en AMD Strix Halo; no hay datos de rendimiento en otras GPU AMD ni en NVIDIA.
- El margen de ±3 % se considera empate según la metodología del autor, y los runners DevLab varían entre sesiones, lo que introduce ruido en las comparaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/dealignai-Qwen4-35B-A3B-UNCENSORED-loom
- Modelo base (GGUF): https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50515344431
