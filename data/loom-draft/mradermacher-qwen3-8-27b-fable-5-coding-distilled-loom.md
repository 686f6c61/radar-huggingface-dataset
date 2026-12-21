# loom-draft/mradermacher-Qwen3.8-27B-Fable-5-Coding-Distilled-loom

## Resumen

`loom-draft/mradermacher-Qwen3.8-27B-Fable-5-Coding-Distilled-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado automáticamente por la herramienta `loom-port` a partir del checkpoint GGUF Q4_K_M de terceros `mradermacher/Qwen3.8-27B-Fable-5-Coding-Distilled-GGUF`. No es un modelo entrenado desde cero ni un fine-tune nuevo: es un artefacto de empaquetado que traduce un GGUF existente a un formato ejecutable por el runtime Loom sobre GPUs AMD, en concreto el acelerador integrado Strix Halo.

El modelo subyacente es un Qwen de 27.000 millones de parámetros ajustado para código (la nomenclatura del checkpoint indica destilación sobre datos de código tipo Fable 5), cuantizado en Q4_K_M. La relevancia de este repositorio no reside en el modelo, sino en la infraestructura: demuestra la ruta de despliegue de Loom frente a llama.cpp en hardware AMD, con ganancias de prefill de entre el 25 % y el 45 % en documentos de 1k a 16k tokens y una decodificación prácticamente empatada.

Es un paquete en estado de borrador: el propio autor advierte que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo y que es necesario compilar `loom-serve` desde un commit concreto de `loom-port`. El repositorio tiene 194 descargas, 0 likes, tamaño de 0,0 GB y licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de la familia Qwen); el paquete Loom no documenta detalles internos |
| Parametros totales | 27.000 millones (segun el nombre del checkpoint base) |
| Parametros activos | No aplica (no es MoE, segun la informacion disponible) |
| Longitud de contexto | 40.960 tokens por peticion (limite configurado en el preset Loom); el benchmark de llama.cpp usa `-c 65536` |
| Tipos de cuantizacion | Q4_K_M (unica variante empaquetada en este repo) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programas `.loom` y tarjeta `model.json` |
| Modelo base | mradermacher/Qwen3.8-27B-Fable-5-Coding-Distilled-GGUF |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Entrada de imagen | No soportada por Loom (el modelo original si la soporta) |
| API | Estilo OpenAI `/v1/chat/completions` |

## Arquitectura y entrenamiento

El paquete no documenta la arquitectura interna del modelo subyacente ni su proceso de entrenamiento: no hay datos sobre número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO o destilación supervisada. Lo que sí indica el nombre del checkpoint es que se trata de un Qwen de 27B ajustado para código y destilado sobre una mezcla denominada "Fable 5", y que `mradermacher` es el autor del GGUF cuantizado, no del modelo original.

La innovación técnica real de este repositorio está en la capa de ejecución. `loom-port` (commit `85a695125d`) genera kernels y programas `.loom` a partir del GGUF sin modificar los pesos, compilados contra `ROCm/hrx-system` (`cffb8e5e85`) con backports propios del runtime. El servidor expone una API compatible con OpenAI y permite dos ajustes clave: `completion_spin_ns=4294967295`, que activa espera activa (spin) en el hilo de CPU mientras la GPU procesa, y `--pool_backing=fixed`, que reserva el pool de memoria por adelantado en lugar de crecer de forma elástica. No se aplica decodificación especulativa porque el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generación de texto y código: el checkpoint base está ajustado para tareas de programación, aunque la model card del paquete Loom no publica evaluaciones de calidad.
- API compatible con OpenAI: expone `/v1/chat/completions` en `127.0.0.1:8080`, lo que permite sustituir clientes existentes sin cambiar el código.
- Ventana de contexto efectiva de 40.960 tokens por petición, suficiente para documentos largos y conversaciones multi-turno extensas.
- Tool calling / function calling: estado "no determinado" en la model card; no hay evidencia de que funcione en este runtime.
- Razonamiento / modo thinking y esfuerzo de razonamiento: estado "no determinado".
- Muestreo: estrategia no documentada ("no determined").
- Capacidades de agente y razonamiento multi-paso: no verificadas en este paquete.
- Capacidades multilingües: no documentadas.
- Entrada de imagen: no soportada por Loom, pese a que el modelo original sí la admite.
- Entrada o salida de audio: no aplica.
- Decodificación especulativa: no aplica (sin cabeza MTP ni drafter).
- Concurrencia: limitada a 1 petición simultánea en el preset publicado.

## Casos de uso

- Asistente de programación local en un equipo con GPU AMD Strix Halo: el paquete permite servir un modelo de 27B cuantizado en Q4_K_M con API compatible con OpenAI, de modo que herramientas tipo extensión de editor o CLI que hablan con `/v1/chat/completions` funcionan sin adaptaciones. El límite de 1 petición concurrente lo hace apto para uso individual, no para equipos.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill de 488-507 tokens/s en documentos de 1k a 8k tokens, el modelo puede resumir, extraer información o responder preguntas sobre contratos, informes o bases de código de tamaño medio sin salir del equipo.
- Evaluación comparativa de runtimes en AMD: el repositorio incluye metodología reproducible (runner DevLab Dispatch, límite de 85 W, tres sesiones con mediana de muestras) que sirve para medir Loom frente a llama.cpp ROCm en el mismo GGUF y las mismas entradas.
- Prototipado de pipelines de generación de código en entornos sin GPU NVIDIA: al estar empaquetado para ROCm y Strix Halo, cubre un nicho donde las alternativas habituales (vLLM, TGI) tienen soporte limitado.
- Investigación sobre empaquetado de modelos: `loom-port` genera el paquete sin LLM en el bucle, por lo que este repositorio es un ejemplo reproducible de traducción GGUF a un formato de runtime específico.
- Servicio de chat de un solo usuario con integración directa por `curl` o Lemonade: el flujo `lemonade pull` y la petición HTTP de ejemplo permiten levantar un endpoint local en pocos comandos, útil para demos y pruebas internas.
- Banco de pruebas de cuantización: al fijar Q4_K_M y comparar con llama.cpp sobre el mismo archivo, sirve para validar que la cuantización no degrada la salida (aunque las compuertas de corrección no tienen evidencia publicada, ver más abajo).

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y las mismas entradas. Valores en tokens por segundo; margen frente al mejor llama.cpp (ROCm o Vulkan) en porcentaje.

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 13,5 | +2 % |
| Decode, contexto de 2k | 13,2 | +1 % |
| Decode, contexto de 32k | 11,0 | -4 % |
| Prefill, documento de 1k | 488,3 | +44 % |
| Prefill, documento de 2k | 507,7 | +45 % |
| Prefill, documento de 8k | 505,5 | +43 % |
| Prefill, documento de 16k | 426,7 | +25 % |
| Prefill, documento de 32k | 300,2 | -5 % |
| 4 streams, decode agregado | No medido | No medido |
| Decodificacion especulativa | No aplica | No aplica |

Notas de metodología: valores medianos de 3 sesiones (cada sesión, mediana de sus muestras); Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; argumentos de llama.cpp `-ngl 99 -cram 0 -c 65536 -np 1`; medición del 2026-12-20 en runner X2-LA05-S01-D01; roofline no calculado. Un margen dentro de ±3 % se considera empate.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las compuertas de corrección del paquete (`kernel_tests`, `golden`, `compare`) aparecen como "sin evidencia" o incompletas en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 27B parámetros en Q4_K_M (aproximadamente 4,5 bits por peso) el peso ronda los 15-16 GB, más overhead de contexto KV para hasta 40.960 tokens; el preset reserva el pool de memoria de forma fija con `--pool_backing=fixed`.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), dispositivo sobre el que se han hecho las mediciones. El paquete se sirve con `--device=amdgpu://`.
- GPU recomendadas: no hay datos para A100, H100 ni RTX 4090; el runtime Loom está orientado a ROCm y el paquete se ha validado únicamente en Strix Halo.
- Cabe en GPU de consumo: sí, en el sentido de que Strix Halo es un APU de consumo con memoria unificada; no hay evidencia de funcionamiento en GPUs NVIDIA de consumo.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, aunque la model card advierte que la versión publicada no sirve estos programas y hay que compilar desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), Lemonade (`lemonade pull loom-draft/mradermacher-Qwen3.8-27B-Fable-5-Coding-Distilled-loom`) y descarga con `loom-fetch`. llama.cpp se usa solo como referencia de comparación, no como motor de este paquete.
- Latencia y throughput: decodificación de 11,0-13,5 tokens/s según contexto y prefill de 300-508 tokens/s según tamaño del documento, medidos a 85 W en Strix Halo.
- Concurrencia: 1 petición simultánea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Loom, Qwen3.8-27B-Fable-5-Coding-Distilled Q4_K_M) | 27B | 40.960 tokens (preset) | Decode 11-13,5 tok/s; prefill 300-508 tok/s en Strix Halo | MIT | Hugging Face, runtime en borrador |
| mradermacher/Qwen3.8-27B-Fable-5-Coding-Distilled-GGUF (mismo GGUF en llama.cpp) | 27B | 65.536 tokens (`-c 65536`) | Referencia de la comparativa: hasta 4 % mejor en decode a 32k, hasta 45 % peor en prefill | MIT (segun el paquete derivado) | Hugging Face, llama.cpp ROCm/Vulkan |
| Modelos Qwen de 27B de la familia original | 27B | No disponible | No disponible | No disponible | No disponible |

La comparación relevante es entre motores sobre el mismo archivo de pesos: Loom gana claramente en prefill (procesado del prompt) hasta 16k tokens y empata en decodificación, con una ligera pérdida a 32k en ambas fases. No hay datos de calidad de salida que permitan comparar el modelo con alternativas de la misma categoría.

## Limitaciones y advertencias

- Estado de borrador: los programas se generaron con `loom-port` `85a695125d` contra `ROCm/hrx-system` `cffb8e5e85`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavía y es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de corrección: las compuertas `kernel_tests`, `golden` y `compare` no tienen evidencia publicada, por lo que no está verificado que la salida coincida token a token con la referencia de llama.cpp.
- Funcionalidades sin determinar: tool calling, modo thinking, esfuerzo de razonamiento y estrategia de muestreo figuran como "no determinado"; no deben asumirse en producción.
- Sin soporte de imagen: aunque el modelo original admite entrada de imagen, Loom no la soporta en este paquete.
- Concurrencia de 1 petición: no apto para servir a varios usuarios simultáneos sin cambiar el preset o el motor.
- Límite de salida de 4.096 tokens por petición en el preset publicado.
- Contexto efectivo de 40.960 tokens en Loom, inferior a los 65.536 configurados en la comparativa con llama.cpp.
- Riesgo de alucinación: no evaluado; no hay benchmarks de calidad ni de fidelidad publicados.
- Sesgos: no documentados.
- Idiomas: no documentados; no se puede garantizar un rendimiento multilingüe concreto.
- Licencia MIT en el paquete, pero la licencia y condiciones del modelo base y del checkpoint GGUF de origen no se detallan en la información disponible; conviene verificarlas antes de uso comercial.
- Dependencia de hardware: validado solo en AMD Strix Halo con ROCm; no hay evidencia de funcionamiento en NVIDIA ni en otras arquitecturas AMD.
- Los runners de medición varían entre sesiones, según advierte la propia metodología, lo que introduce ruido en las cifras de rendimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen3.8-27B-Fable-5-Coding-Distilled-loom
- Checkpoint GGUF base: https://huggingface.co/mradermacher/Qwen3.8-27B-Fable-5-Coding-Distilled-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark en DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50608583967
