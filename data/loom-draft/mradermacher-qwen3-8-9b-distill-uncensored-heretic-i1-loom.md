# loom-draft/mradermacher-Qwen3.8-9B-Distill-uncensored-heretic-i1-loom

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino un paquete de despliegue con formato propio de Loom (programas `.loom` y una tarjeta `model.json`) que envuelve el checkpoint GGUF `Qwen3.8-9B-Distill-uncensored-heretic.i1-Q4_K_M.gguf`, publicado por `mradermacher` y derivado de la familia Qwen3.8-9B en su variante "distill uncensored heretic". El paquete lo genera `loom-port` (`85a695125d`) contra ROCm/hrx-system (`cffb8e5e85`) y está orientado a la GPU integrada AMD Strix Halo (APU con memoria unificada).

Su relevancia es de infraestructura, no de modelado: demuestra cómo ejecutar un GGUF de 9B con cuantización Q4_K_M sobre una APU AMD mediante el runtime Loom, con una API compatible con OpenAI (`/v1/chat/completions`) y unas cifras publicadas de throughput frente a llama.cpp ROCm. El autor reporta una ventana de contexto de 40.960 tokens por petición, una concurrencia de una sola petición y un límite de salida de 4.096 tokens fijado por el preset.

El estado del artefacto es de borrador: el propio autor advierte que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servir estos programas, y que es necesario compilar `loom-serve` desde el mismo commit de `loom-port`. Además, las puertas de verificación de correctitud (`kernel_tests`, `golden`, `compare`) figuran sin evidencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint base Qwen3.8-9B; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | 9B (segun el nombre del modelo; no se publica desglose) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF i1) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo subyacente: no se detallan tipo de transformer, número de capas, dimensión de atención, mecanismo de atención ni composición del dataset. El nombre del checkpoint indica que es un derivado de Qwen3.8-9B sometido a un proceso de destilación ("Distill") y a un ajuste orientado a eliminar rechazos ("uncensored heretic"), pero no se publican tokens de entrenamiento, uso de RLHF/DPO ni detalles del procedimiento de destilación.

Lo específico de este repositorio es la capa de ejecución: `loom-port` traduce el GGUF sin modificar a programas `.loom` y a una tarjeta `model.json`, con kernels generados para el backend ROCm/hrx-system y un preset de memoria con `--pool_backing=fixed` (reserva comprometida por adelantado en lugar de crecimiento elástico). El autor indica que la generación se hizo solo con el generador, sin LLM en el bucle. No hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificación especulativa no está disponible.

## Capacidades

- Generación de texto conversacional a través de una API compatible con OpenAI (`/v1/chat/completions`, campo `messages`).
- Contexto largo: hasta 40.960 tokens por petición según el preset.
- Límite de salida de 4.096 tokens (`max_tokens` del preset).
- Concurrencia limitada a 1 petición simultánea.
- Tool calling / function calling: no determinado ("not determined" en la tabla de características).
- Razonamiento / modo thinking: no determinado; no se confirma el uso de etiquetas think.
- Entrada de imagen: no soportada en Loom, aunque el modelo original sí la admite según la model card.
- Entrada/salida de audio: no aplicable.
- Estrategia de muestreo: no determinada.
- Multilingüismo: no disponible.

## Casos de uso

- Inferencia local en APU Strix Halo: ejecutar un modelo de 9B en Q4_K_M sobre memoria unificada con el runtime Loom, usando el preset incluido y `loom-serve` con `--device=amdgpu://`, sin necesidad de GPU discreta.
- Servicio de chat con API OpenAI: exponer `http://127.0.0.1:8080/v1/chat/completions` y consumirlo desde clientes que ya hablan el protocolo de OpenAI, sustituyendo el endpoint sin cambiar el código cliente.
- Procesamiento de documentos largos: el prefill medido alcanza 1.650 tok/s con 1k de contexto y 1.035,9 tok/s con 32k, lo que permite alimentar documentos extensos (hasta 40.960 tokens) en una sola petición.
- Evaluación comparativa de runtimes: usar el paquete como banco de pruebas reproducible frente a llama.cpp ROCm (`b1412`) con el mismo GGUF, los mismos prompts y el mismo runner, tal como describe la metodología del autor.
- Prototipado de asistentes de un solo usuario: la concurrencia de 1 petición y el límite de 4.096 tokens de salida encajan en escenarios de escritorio donde no se requiere paralelismo.
- Investigación sobre modelos sin censura: el checkpoint es una variante "uncensored heretic", útil para estudiar el comportamiento de modelos con rechazos reducidos, siempre que se asuma la responsabilidad de uso y se apliquen controles propios.
- Integración en Lemonade: el paquete se puede descargar con `lemonade pull`, aunque el autor advierte que las versiones publicadas todavía no pueden servirlo y hay que compilar `loom-serve` desde el commit indicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican mediciones de throughput del runtime Loom frente a llama.cpp ROCm, realizadas en runners AMD DevLab Dispatch Strix Halo con límite de potencia de 85 W (mediana de 3 sesiones):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 39,1 | -1 % |
| Decode tok/s, contexto 2k | 38,4 | -1 % |
| Decode tok/s, contexto 32k | 31,8 | -2 % |
| Prefill tok/s, documento 1k | 1.650,0 | +56 % |
| Prefill tok/s, documento 2k | 1.664,8 | +51 % |
| Prefill tok/s, documento 8k | 1.573,2 | +42 % |
| Prefill tok/s, documento 16k | 1.387,6 | +30 % |
| Prefill tok/s, documento 32k | 1.035,9 | +6 % |
| 4 streams, decode agregado tok/s | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Condiciones declaradas: comparación contra `llamacpp-rocm/b1412` con los mismos argumentos de servidor (`-ngl 99 -cram 0 -c 65536 -np 1`), sin barrido de ajuste en ninguno de los dos motores, sin drafting en ambos casos, y margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. Un margen dentro de ±3 % se considera empate. Medición del 2026-12-20 en runner X2-LA03-S04-D04 con hrx-loom `loom-serve` del commit `85a695125d`. El techo roofline no se calculó.

## Requisitos de hardware

- VRAM/memoria: el peso es un GGUF de 9B en Q4_K_M; no se publica el tamaño exacto en bytes del archivo ni el consumo de memoria del preset. El repositorio indica un tamaño de 0,0 GB, dato que no refleja el peso real.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), dispositivo `amdgpu://`; las mediciones se hicieron en runners AMD DevLab Dispatch con límite de 85 W.
- GPU consumer: no se documenta compatibilidad con NVIDIA ni con GPUs AMD discretas; el paquete está generado específicamente contra ROCm/hrx-system para Strix Halo.
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), descarga con `loom-fetch` o mediante Lemonade (`lemonade pull`). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Ajustes recomendados por el autor: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU) y `--pool_backing=fixed`.
- Latencia y throughput: decode de 31,8 a 39,1 tok/s y prefill de 1.035,9 a 1.664,8 tok/s según longitud de contexto, en el hardware y configuración descritos.
- Advertencia de build: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve` desde el commit `85a695125d`.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa de calidad con modelos de la misma categoría. La única comparación publicada es de motor de inferencia, no de modelo:

| Aspecto | Loom (este paquete) | llama.cpp ROCm b1412 |
|---|---|---|
| Modelo ejecutado | Mismo GGUF Q4_K_M | Mismo GGUF Q4_K_M |
| Hardware | Strix Halo, 85 W | Strix Halo, 85 W |
| Decode (prompt corto) | 39,1 tok/s | ~1 % superior |
| Prefill (1k) | 1.650,0 tok/s | ~56 % inferior |
| Contexto servido | 40.960 tokens por petición | 65.536 (`-c 65536`) |
| Concurrencia | 1 petición | 1 slot (`-np 1`) |
| Estado | Borrador, requiere build propio | Versión publicada |

## Limitaciones y advertencias

- Estado de borrador: el runtime necesario no está en las versiones publicadas de hrx-loom 0.3.0 ni en Lemonade; sin compilar `loom-serve` desde el commit indicado, el paquete no se puede servir.
- Correctitud sin verificar: las puertas `kernel_tests` (tests unitarios de kernels frente a referencias), `golden` (tokens greedy y top-5 log-probs de referencia de llama.cpp) y `compare` (salida greedy frente a la referencia) figuran sin evidencia. No hay garantía publicada de equivalencia numérica con llama.cpp.
- Concurrencia de 1 petición y salida máxima de 4.096 tokens: insuficiente para cargas multiusuario o respuestas muy largas sin ajustar el preset.
- Sin decodificación especulativa: no hay cabeza MTP en el GGUF ni drafter para este modelo, por lo que no se puede acelerar el decode por esa vía.
- Visión no soportada en Loom aunque el modelo original la tenga: la entrada de imagen está marcada como no soportada.
- Tool calling y modo de razonamiento sin determinar: no se puede asumir su funcionamiento en producción.
- Modelo "uncensored heretic": el ajuste busca reducir rechazos, lo que implica mayor riesgo de generar contenido inapropiado o no alineado con políticas de uso; requiere filtros y moderación propios.
- Riesgo de alucinación: no se publican evaluaciones de fiabilidad ni de benchmarks de conocimiento; no hay datos para acotar la tasa de alucinación.
- Idiomas: no se especifican los idiomas soportados por el checkpoint.
- Licencia MIT: permisiva para uso comercial, pero la licencia del modelo base y de los pesos derivados no se detalla en la información disponible; conviene verificar la cadena de licencias antes de un despliegue comercial.
- Sesgos: no se documenta ningún análisis de sesgos del checkpoint ni del proceso de destilación.
- Hardware restringido: el paquete está generado para Strix Halo con ROCm/hrx-system; no hay evidencia de funcionamiento en otras GPUs.
- Métricas incompletas: el throughput de 4 streams no se midió y el techo roofline no se calculó; los runners varían entre sesiones, según el propio autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen3.8-9B-Distill-uncensored-heretic-i1-loom
- Modelo base (GGUF): https://huggingface.co/mradermacher/Qwen3.8-9B-Distill-uncensored-heretic-i1-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalación): https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch run 50608585848): https://github.com/loom-fun/loom-port/actions/runs/50608585848
