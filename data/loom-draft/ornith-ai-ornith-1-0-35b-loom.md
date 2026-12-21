# loom-draft/ornith-ai-Ornith-1.0-35B-loom

## Resumen

Ornith-1.0-35B (Q4_K_M) para AMD Loom es un paquete de despliegue en formato `.loom` (programas y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `ornith-ai/Ornith-1.0-35B-GGUF`, concretamente el fichero `ornith-1.0-35b-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y no es un modelo nuevo: es un artefacto de portabilidad que traduce el GGUF original a programas ejecutables por el runtime Loom sobre hardware AMD, en particular los aceleradores Strix Halo (APU con memoria unificada).

El paquete se genera con la herramienta `loom-port` (commit `85a695125d`), construida contra `ROCm/hrx-system` (`cffb8e5e85`) con backports del propio runtime. Su relevancia radica en que ofrece una alternativa a llama.cpp ROCm para servir el mismo GGUF en GPUs AMD, con mejoras medidas de hasta el 24 % en prefill y del 5-7 % en decodificación en los runners de AMD DevLab Dispatch a 85 W de límite de potencia.

Es importante señalar que se trata de un runtime en estado de borrador: las versiones publicadas de `hrx-loom 0.3.0` y Lemonade todavía no pueden servir estos programas, y es necesario compilar `loom-serve` desde el mismo commit de `loom-port`. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), soporta 40.960 tokens de contexto por petición y una concurrencia de una petición simultánea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base en GGUF; runtime Loom sobre AMD) |
| Parametros totales | 35B (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete `.loom` es un artefacto derivado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (modelo base) y paquete `.loom` (programas + `model.json`) |
| Tamano del repo | 0,1 GB |
| Concurrencia | 1 petición simultánea |
| Max output tokens | 4.096 (preset `max_tokens`) |
| Modelo base | `ornith-ai/Ornith-1.0-35B-GGUF` |
| Herramienta de generacion | `loom-port` (commit `85a695125d`) |
| Runtime requerido | `hrx-loom` con `loom-serve` desde `loom-port` `85a695125d` |
| Hardware objetivo | AMD Strix Halo (memoria unificada) |
| Descargas / likes | 92 / 0 |
| Fecha de creacion | 2026-12-15 |
| Ultima actualizacion | 2026-12-20 |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo Ornith-1.0-35B: la model card del paquete Loom se centra en el runtime y no incluye detalles sobre tipo de transformer, composición del dataset, número de tokens de entrenamiento ni si hubo RLHF o DPO. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal; de hecho, la propia card indica que no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificación especulativa figura como no aplicable.

Lo que sí se detalla es la arquitectura del artefacto de despliegue: `loom-port` genera programas `.loom` (kernels y grafo de ejecución) a partir del GGUF sin modificar, sin LLM en el bucle de generación. El paquete se sirve mediante `loom-serve` con opciones específicas como `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elástico). La medición de rendimiento publicada usa esa espera activa.

## Capacidades

- Generación de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida máxima de 4.096 tokens por respuesta (límite del preset).
- Concurrencia de una única petición simultánea (no apto para cargas con paralelismo alto).
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado"; no se indica si el modelo usa etiquetas think.
- Esfuerzo de razonamiento: no aplicable.
- Decodificación especulativa: no aplicable (sin cabeza MTP ni drafter publicado).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tendría según la card.
- Entrada/salida de audio: no aplicable.
- Muestreo: estado "no determinado".
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Servicio local de chat en hardware AMD Strix Halo: el paquete permite levantar un endpoint compatible con OpenAI en una APU con memoria unificada, útil para prototipos y estaciones de trabajo sin GPU dedicada de NVIDIA. El límite de 40.960 tokens de contexto cubre conversaciones largas y análisis de documentos medianos.
- Procesamiento de documentos largos en local: con 40.960 tokens de ventana y un prefill medido de 1.218-1.708 tok/s según el tamaño del documento, es adecuado para resumir, extraer información o responder preguntas sobre informes de decenas de miles de tokens en una máquina única.
- Evaluación comparativa de runtimes AMD: el paquete incluye datos de rendimiento frente a llama.cpp ROCm `llamacpp-rocm/b1412` en el mismo GGUF y runner, lo que lo convierte en una referencia práctica para medir el estado de Loom frente a llama.cpp en Strix Halo.
- Integración en pipelines con cliente OpenAI: al exponer `/v1/chat/completions`, cualquier cliente compatible con la API de OpenAI puede apuntar a `http://127.0.0.1:8080` sin cambios de código, facilitando pruebas de integración y demos.
- Experimentación con el ecosistema Loom: desarrolladores interesados en `hrx-loom`, `loom-port` y `loom-serve` pueden usar este paquete como caso real para validar kernels generados, comparar con referencias de llama.cpp y contribuir al desarrollo del runtime.
- Generación de texto de un solo flujo con baja latencia percibida: con 77 tok/s de decodificación en prompt corto y 74 tok/s tras 2k de contexto, es viable para asistentes interactivos de un solo usuario donde la concurrencia no es requisito.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S04-D05) a 85 W de límite de potencia, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, runner, job y prompts. Loom servido con espera activa; valores mediana de 3 sesiones (4 streams: no registrado). llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`.

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 77,0 | +7 % | no calculado |
| Decode tok/s, contexto 2k | 74,0 | +5 % | no calculado |
| Decode tok/s, contexto 32k | no medido | no medido | no calculado |
| Prefill tok/s, documento 1k | 1475,5 | +14 % | no calculado |
| Prefill tok/s, documento 2k | 1707,7 | +24 % | no calculado |
| Prefill tok/s, documento 8k | 1707,1 | +20 % | no calculado |
| Prefill tok/s, documento 16k | 1484,5 | +13 % | no calculado |
| Prefill tok/s, documento 32k | 1218,1 | +6 % | no calculado |
| 4 streams, decode agregado tok/s | no registrado | no registrado | no calculado |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable | no calculado |

Notas de metodología: sin drafting en ninguno de los dos motores (no hay cabeza MTP en el GGUF ni drafter publicado); un margen dentro de ±3 % se considera empate (ruido del mismo runner); el margen se calcula como (Loom / max(ROCm, Vulkan) - 1) × 100 %. Medición del 2026-12-20, Linux, `hrx-loom` con `loom-serve` de `loom-port 85a695125d` (hrx-system `cffb8e5`). Fuente: DevLab Dispatch run 50621466975.

Puertas de corrección declaradas: `kernel_tests` (tests unitarios de kernels generados frente a referencias) sin evidencia; `golden` (referencia de llama.cpp sobre el mismo GGUF: tokens greedy y top-5 log-probs) sin evidencia; `compare` (comparación token a token frente a llama.cpp) sin evidencia; `kl` (proximidad de probabilidades de siguiente palabra frente a una ejecución f32 del mismo GGUF) sin evidencia publicada en el fragmento disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El modelo base es de 35B en Q4_K_M; el paquete `.loom` ocupa 0,1 GB en el repo, pero los pesos completos del GGUF deben descargarse aparte mediante `loom-fetch`.
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada), hardware objetivo de las mediciones. No se documentan requisitos para GPUs NVIDIA ni para GPUs AMD discretas.
- Cabe en GPU de consumo: no disponible; el único hardware validado en la información es Strix Halo.
- Opciones de despliegue: `loom-serve` (requiere compilar desde `loom-port` `85a695125d` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), `loom-fetch` para descargar el paquete, y Lemonade (aunque la versión publicada de Lemonade todavía no puede servir estos programas). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este paquete `.loom`.
- Latencia y throughput: 77 tok/s de decode en prompt corto, 74 tok/s tras 2k de contexto, 1.218-1.708 tok/s de prefill según el tamaño del documento, a 85 W en Strix Halo. El modo de espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU en curso.

## Comparativa con modelos similares

| Aspecto | Loom (este paquete) | llama.cpp ROCm b1412 | Lemonade / hrx-loom 0.3.0 |
|---|---|---|---|
| Modelo servido | Ornith-1.0-35B Q4_K_M | Mismo GGUF | No puede servir este paquete |
| Decode, prompt corto | 77,0 tok/s | ~72 tok/s (inferido del +7 %) | no disponible |
| Decode, contexto 2k | 74,0 tok/s | ~70,5 tok/s (inferido del +5 %) | no disponible |
| Prefill, documento 2k | 1707,7 tok/s | ~1377 tok/s (inferido del +24 %) | no disponible |
| Prefill, documento 32k | 1218,1 tok/s | ~1149 tok/s (inferido del +6 %) | no disponible |
| Estado | Borrador (requiere compilar `loom-serve`) | Estable | No soportado |
| Licencia | MIT | MIT (llama.cpp) | MIT (hrx-loom) |
| Hardware validado | AMD Strix Halo | AMD Strix Halo | no disponible |

Los valores de llama.cpp marcados como inferidos se derivan de aplicar el margen porcentual publicado sobre los tok/s de Loom; la card no publica los tok/s absolutos de llama.cpp. No hay comparación con otros modelos de 35B ni con runtimes de NVIDIA en la información disponible.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de `hrx-loom 0.3.0` y Lemonade no pueden servir estos programas; es obligatorio compilar `loom-serve` desde el commit `85a695125d` de `loom-port`. Esto implica riesgo de incompatibilidades futuras y ausencia de soporte estable.
- Concurrencia limitada a una petición simultánea: no es adecuado para servicios con múltiples usuarios concurrentes sin escalado horizontal.
- Salida limitada a 4.096 tokens por respuesta (preset `max_tokens`), aunque el contexto de entrada sea de 40.960 tokens.
- Entrada de imagen no soportada por Loom, pese a que el modelo upstream la tendría según la card.
- Tool calling, razonamiento/thinking y muestreo figuran como "no determinados": no hay garantía documentada de que funcionen correctamente.
- Sin decodificación especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo, por lo que no se puede acelerar la decodificación por esa vía.
- Ausencia de evidencia de corrección: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran sin evidencia, lo que impide afirmar equivalencia numérica con llama.cpp o con la ejecución f32 de referencia.
- Hardware validado muy restringido (Strix Halo a 85 W); el rendimiento en otras GPUs AMD o NVIDIA no está documentado.
- Sesgos, riesgo de alucinación e idiomas soportados: no disponibles en la información proporcionada; al ser un artefacto de despliegue, hereda las características del modelo base `ornith-ai/Ornith-1.0-35B-GGUF`, que no se detallan aquí.
- Licencia MIT: permisiva para uso comercial, pero el paquete depende de componentes del ecosistema Loom (`hrx-loom`, `loom-port`) cuyas condiciones deben verificarse por separado.
- El paquete tiene 92 descargas y 0 likes, lo que sugiere una validación comunitaria muy limitada.

## Enlaces

- Repositorio Hugging Face del paquete: https://huggingface.co/loom-draft/ornith-ai-Ornith-1.0-35B-loom
- Modelo base GGUF: https://huggingface.co/ornith-ai/Ornith-1.0-35B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor): https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50621466975
- Fichero info.json con throughput y fuentes de medición: https://huggingface.co/loom-draft/ornith-ai-Ornith-1.0-35B-loom/blob/main/info.json
