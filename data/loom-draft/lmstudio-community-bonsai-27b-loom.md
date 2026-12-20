# loom-draft/lmstudio-community-Bonsai-27B-loom

## Resumen

Bonsai-27B Loom es un paquete de inferencia en formato `.loom` (programas y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `lmstudio-community/Bonsai-27B-GGUF` (concretamente el archivo `Bonsai-27B-Q1_0.gguf`). Lo publica el usuario `loom-draft` y lo genera la herramienta `loom-port` (commit `85a695125d`), sin ningún LLM en el bucle de generación. No es un modelo nuevo: es un artefacto de despliegue que traduce un GGUF existente al runtime Loom de AMD (ROCm/hrx-system) para GPUs Strix Halo.

El interés del paquete es de infraestructura, no de capacidades: permite servir un modelo de 27.000 millones de parámetros cuantizado a Q1_0 en un APU AMD Strix Halo con una API compatible con OpenAI (`/v1/chat/completions`), con un contexto de 40.960 tokens por petición y una concurrencia de una sola petición. La model card incluye una comparativa medida frente a llama.cpp ROCm en runners AMD DevLab a 85 W, lo que lo convierte en una referencia útil para evaluar el estado del stack Loom.

Es un artefacto en estado de borrador: la versión publicada de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo, y las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia. El repositorio ocupa 0,0 GB y tiene 123 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Bonsai-27B; arquitectura no detallada en la información proporcionada) |
| Parametros totales | 27B (según el nombre del modelo; cifra exacta no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (preajuste del paquete) |
| Tipos de cuantizacion | Q1_0 (archivo `Bonsai-27B-Q1_0.gguf`); no se listan otras |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` y `model.json` |
| Modelo base | `lmstudio-community/Bonsai-27B-GGUF` |
| Concurrencia | 1 petición concurrente |
| Maximo de tokens de salida | 4.096 (preajuste `max_tokens`) |
| API | Compatible con OpenAI `/v1/chat/completions` |
| Hardware objetivo | AMD Strix Halo (amdgpu vía ROCm/hrx-system) |
| Tamaño del repositorio | 0,0 GB |
| Fecha de creación / actualización | 2026-12-17 / 2026-12-20 |

## Arquitectura y entrenamiento

La información proporcionada no describe la arquitectura interna del modelo base Bonsai-27B (tipo de transformer, número de capas, cabezas de atención, uso de MoE o de atención lineal). Lo único que se detalla es el proceso de empaquetado: `loom-port` (commit `85a695125d`, construido contra ROCm/hrx-system `cffb8e5e85` con backports de runtime) genera los programas `.loom` y la tarjeta `model.json` a partir del GGUF original sin modificarlo, y sin intervención de un LLM en el proceso de generación.

Tampoco hay datos sobre tokens de entrenamiento, composición del dataset ni fases de alineación (RLHF, DPO). En el plano técnico del artefacto, sí se documentan dos opciones de ejecución relevantes: `completion_spin_ns=4294967295`, que activa la espera activa de las finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo y es la configuración usada en las mediciones de rendimiento), y `--pool_backing=fixed`, que reserva el pool de memoria del preajuste por adelantado en lugar de crecer de forma elástica. No hay cabeza MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificación especulativa no está disponible.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición, suficiente para documentos largos en una única llamada.
- Salida limitada a 4.096 tokens por respuesta según el preajuste.
- Concurrencia de una sola petición: no hay procesamiento por lotes de varias secuencias.
- Tool calling / function calling: no determinado en la información proporcionada.
- Razonamiento / modo thinking: no determinado.
- Esfuerzo de razonamiento (reasoning effort): no aplicable.
- Decodificación especulativa: no aplicable (sin cabeza MTP en el GGUF ni drafter publicado).
- Entrada de imagen: no soportada por Loom, aunque el modelo original sí la tiene.
- Entrada o salida de audio: no aplicable.
- Muestreo: no determinado.
- Capacidades multilingües: no disponible (idiomas del modelo no listados).

## Casos de uso

- Servicio local de chat en un APU AMD Strix Halo: el paquete está pensado para ejecutarse en `amdgpu` con `loom-serve` y exponer un endpoint compatible con OpenAI, de modo que cualquier cliente que hable el protocolo de OpenAI (SDKs, interfaces de chat, orquestadores) puede consumirlo sin adaptadores.
- Evaluación del stack Loom frente a llama.cpp: la model card incluye una metodología reproducible (mismo GGUF, mismo runner DevLab, mismos prompts, mediana de 3 sesiones) que sirve para comparar motores de inferencia en ROCm antes de adoptar uno en producción.
- Procesamiento de documentos largos de hasta 40k tokens: el contexto de 40.960 tokens por petición permite resumir, extraer información o responder preguntas sobre contratos, informes o expedientes en una sola pasada, aunque con la penalización de decodificación medida a 32k (17,1 tok/s frente a 24,6 tok/s en prompt corto).
- Prototipado de asistentes conversacionales en hardware de consumo: con un modelo de 27B cuantizado a Q1_0 y un límite de 85 W en el runner de referencia, es viable montar un asistente local sin GPU dedicada de datacenter.
- Integración en Lemonade: el paquete se distribuye para `lemonade pull loom-draft/lmstudio-community-Bonsai-27B-loom`, lo que facilita incorporarlo a un entorno de escritorio gestionado por Lemonade una vez que la versión publicada de hrx-loom incluya la revisión necesaria.
- Banco de pruebas para desarrollo de kernels: las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) describen un protocolo de validación numérica frente a llama.cpp y frente a una ejecución f32 del mismo GGUF, útil como plantilla para validar otros empaquetados de Loom.

## Benchmarks y rendimiento

Mediciones de la model card en runners AMD DevLab Dispatch Strix Halo a 85 W de límite de potencia, comparando Loom con llama.cpp ROCm `llamacpp-rocm/b1412` sobre el mismo GGUF, mismo runner y mismos prompts. Loom servido con espera activa. Valores: mediana de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 24,6 | -37 % |
| Decode tok/s, contexto 2k | 23,8 | -37 % |
| Decode tok/s, contexto 32k | 17,1 | -38 % |
| Prefill tok/s, documento 1k | 367,2 | +3 % |
| Prefill tok/s, documento 2k | 365,9 | +0 % |
| Prefill tok/s, documento 8k | 342,3 | -6 % |
| Prefill tok/s, documento 16k | 305,0 | -13 % |
| Prefill tok/s, documento 32k | 232,4 | -28 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | n/a | n/a |

Notas de metodología: el margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; un margen dentro de ±3 % se considera empate. llama.cpp se ejecutó con `-ngl 99 -cram 0 -c 65536 -np 1` y sus valores por defecto de compilación, sin barrido de ajuste en ninguno de los dos motores. Sin drafting en ninguna de las filas de un solo stream. Medición del 2026-12-20 en el runner X2-LA03-S03-D08, Linux, hrx-loom `loom-serve` de loom-port `85a695125d` (hrx-system `cffb8e5`). Roofline no calculado.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El modelo tiene 27B parámetros en cuantización Q1_0 (aproximadamente 1 bit por peso), lo que sitúa el peso de los pesos en el orden de unos pocos GB, pero la información proporcionada no da una cifra de memoria total ni de overhead del pool.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), servido vía `amdgpu` sobre ROCm/hrx-system. Las mediciones se hicieron en runners AMD DevLab Dispatch a 85 W.
- GPU consumer: no hay datos para NVIDIA ni para GPUs dedicadas de consumo; el paquete está construido específicamente para el backend Loom sobre ROCm.
- Opciones de despliegue: `loom-serve` (instalación con `pipx install "hrx-loom[hf]==0.3.0"`), descarga con `loom-fetch huggingface:loom-draft/lmstudio-community-Bonsai-27B-loom:chat --output=Bonsai-27B-unpacked`, y Lemonade (`lemonade pull`). Con la versión publicada de hrx-loom 0.3.0 y Lemonade el paquete todavía no se puede servir: hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: decode de 24,6 tok/s con prompt corto, 23,8 tok/s a 2k de contexto y 17,1 tok/s a 32k; prefill de 367,2 tok/s con 1k, 342,3 tok/s con 8k y 232,4 tok/s con 32k. Un solo stream concurrente.
- Ajustes de memoria: `--pool_backing=fixed` reserva el pool por adelantado; `completion_spin_ns=4294967295` activa la espera activa y consume CPU mientras hay trabajo en GPU.

## Comparativa con modelos similares

| Aspecto | Bonsai-27B Loom | Bonsai-27B GGUF (lmstudio-community) | llama.cpp ROCm b1412 (mismo GGUF) |
|---|---|---|---|
| Naturaleza | Paquete `.loom` + `model.json` para runtime Loom | Checkpoint GGUF de origen | Motor de inferencia, no un modelo |
| Parametros | 27B (según nombre) | 27B (según nombre) | n/a |
| Cuantizacion | Q1_0 | Q1_0 (entre otras del repo base) | Q1_0 |
| Contexto | 40.960 tokens por petición | no disponible | 65.536 configurado (`-c 65536`) |
| Decode, prompt corto | 24,6 tok/s | no disponible | ~39 tok/s (implícito en el margen de -37 %) |
| Prefill, 1k | 367,2 tok/s | no disponible | ~356 tok/s (implícito en el margen de +3 %) |
| Concurrencia | 1 petición | no disponible | 1 slot (`-np 1`) |
| Licencia | MIT | MIT (heredada) | según build |
| Disponibilidad | Borrador; requiere hrx-loom desde loom-port `85a695125d` | Público en Hugging Face | Público |

No se dispone de datos de otros modelos de 27B comparables en la información proporcionada.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de loom-port `85a695125d` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavía; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de corrección: las cuatro puertas (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence". No hay validación publicada de que las salidas coincidan token a token con la referencia de llama.cpp ni de que las probabilidades se aproximen al cálculo exacto del modelo.
- Rendimiento inferior en decodificación: entre un 37 % y un 38 % por debajo del mejor llama.cpp en todas las filas de decode medidas, con un prefill que solo empata o supera ligeramente en documentos de 1k-2k y cae hasta un 28 % en 32k.
- Concurrencia limitada a una petición: no apto para servir varios usuarios simultáneos sin escalado horizontal.
- Salida limitada a 4.096 tokens por respuesta según el preajuste.
- Sin decodificación especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto.
- Entrada de imagen no soportada por Loom, aunque el modelo original sí la tiene; esto degrada las capacidades del modelo base al empaquetarlo.
- Tool calling, razonamiento y muestreo sin determinar: no se puede asumir su funcionamiento en producción.
- Idiomas soportados no disponibles: no hay garantía documentada de cobertura multilingüe.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar las condiciones del modelo base y del runtime ROCm/hrx-system por separado.
- Cuantización Q1_0: es una cuantización de muy baja precisión; no hay datos publicados sobre la degradación de calidad frente al modelo en f32 o en cuantizaciones mayores.
- Hardware restringido: el paquete está construido para AMD Strix Halo con ROCm; no hay soporte documentado para otras GPUs.
- Riesgo de alucinación y sesgos: no disponible; no se han publicado evaluaciones de seguridad, sesgo o fidelidad factual.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-Bonsai-27B-loom
- Modelo base GGUF: https://huggingface.co/lmstudio-community/Bonsai-27B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalación): https://lemonade-server.ai/docs/guide/install/
- Ejecución de referencia de las mediciones (DevLab Dispatch run 50579516034): https://github.com/loom-fun/loom-port/actions/runs/50579516034
