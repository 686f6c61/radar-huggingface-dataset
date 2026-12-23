# Fardilha/unsloth-Ministral-3-8B-Instruct-2512-UD-Q4_K_XL-loom

## Resumen
Este repositorio aloja un empaquetado Loom (archivos `.loom` y una tarjeta `model.json`) del checkpoint GGUF sin modificar `Ministral-3-8B-Instruct-2512-UD-Q4_K_XL.gguf`, procedente de `unsloth/Ministral-3-8B-Instruct-2512-GGUF`. El autor, Fardilha, lo genera mediante el flujo de trabajo `loom-skills` sobre hardware AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151) y lo publica bajo licencia MIT. No se trata de un modelo nuevo, sino de una distribución de inferencia optimizada para el runtime Loom de ROCm.

Su relevancia reside en el soporte de primera clase para aceleración por iGPU AMD en Strix Halo: incluye un preset de memoria y kernel generados y mediciones comparativas frente a llama.cpp ROCm en setups de 85 W. El modelo subyacente, Ministral-3-8B-Instruct-2512, es un transformer denso de 8B parámetros con ventana de 131.072 tokens, orientado a instrucciones, tool calling y despliegue en entornos con memoria unificada.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (checkpoint Ministral-3-8B-Instruct-2512) |
| Parametros totales | 8B (según nombre del checkpoint) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens por petición |
| Tipos de cuantizacion | UD-Q4_K_XL (Unsloth Dynamic Q4_K_XL) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como paquete Loom (`.loom` + `model.json`) |
| Motor de inferencia | Loom (`loom-serve`, `hrx-loom[hf]==0.3.0`), también vía Lemonade |
| Salida máxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 4 peticiones concurrentes |

## Arquitectura y entrenamiento
La arquitectura de este artefacto es la del checkpoint subyacente Ministral-3-8B-Instruct-2512 (transformer denso de 8B), empaquetada para inferencia sobre GPU AMD mediante el runtime Loom. El README no documenta arquitectura interna ni proceso de entrenamiento específico del original; tampoco se especifican datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF/DPO) aplicadas.

Sí se documenta la capa de despliegue: kernel generados para Strix Halo (gfx1151), un pool de memoria fijo (`--pool_backing=fixed`) para evitar crecimiento elástico en memoria unificada, y un modo de espera activa (`completion_spin_ns=4294967295`) que consume CPU mientras el trabajo está en vuelo en la GPU para reducir latencia percibida. La cuantización UD-Q4_K_XL la aporta el empaquetado Unsloth de origen.

## Capacidades
- Generación de texto y seguimiento de instrucciones en formato de chat (API estilo OpenAI: `/v1/chat/completions`).
- Tool calling estilo OpenAI (`tools` y `tool_calls`).
- Ventana de contexto de 131.072 tokens por petición, útil para documentos largos y conversaciones multiturno extensas.
- Muestreo configurable: `temperature`, `top_p`, `top_k`, `seed`, `min_p`, `presence_penalty`, `frequency_penalty`, `repeat_penalty`.
- Concurrencia de hasta 4 peticiones simultáneas en el preset.
- Salida limitada a 4.096 tokens por respuesta en el preset por defecto.
- No usable a través de Loom para entrada de imagen (el modelo original sí soporta visión, pero Loom no la expone).
- Razonamiento explícito ("thinking"), reasoning effort y decodificación especulativa: no aplicable en este empaquetado (no hay cabecera MTP en el GGUF ni drafter publicado para este modelo).
- Audio: no aplicable.

## Casos de uso
- Asistente de chat local en PCs con APU Ryzen AI Max+ 395: ejecución sin GPU discreta ni VRAM dedicada, aprovechando memoria unificada y el runtime Loom para inferencia ONNX/GGUF optimizada.
- Asistentes con tool calling en flujos RAG: el soporte de `tools` estilo OpenAI permite delegar búsqueda o ejecución de funciones, y el contexto de 131.072 tokens admite documentos extensos como contexto base.
- Procesamiento de documentos largos (hasta 32k tokens medidos): con `prefill` de 612–1.373 tok/s según tamaño, es viable resumir informes, contratos o expedientes en una máquina individual.
- Análisis iterativo sobre repositorios de código: el modelo puede recibir módulos grandes en contexto y realizar preguntas/respuestas multiturno con generación de código, siempre que el cliente respete el límite de 4.096 tokens de salida.
- Servicio de API local para varios usuarios o agentes: la concurrencia de 4 peticiones permite atender un pequeño equipo de desarrollo o un enjambre de agentes internos en red local.
- Evaluación comparativa de motores de inferencia: el paquete incluye benchmarks reproducibles frente a llama.cpp ROCm en 85 W, útil como baseline para optimizaciones de kernels en ROCm/Strix Halo.
- Despliegue rápido con Lemonade: un único comando `lemonade pull Fardilha/unsloth-Ministral-3-8B-Instruct-2512-UD-Q4_K_XL-loom` deja el modelo servido para prototipos de aplicaciones de chat.
- Integración en pipelines de pruebas de agentes: tool calling y contexto largo permiten simular flujos multi-paso en local antes de llevarlos a producción en la nube.

## Benchmarks y rendimiento
El autor publica mediciones de rendimiento frente a llama.cpp ROCm (build `llamacpp-rocm/b1416`) en runners AMD DevLab Dispatch Strix Halo a 85 W, con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp | % techo (roofline) |
|---|---|---|---|
| Decode tok/s, prompt corto | 39.5 | -10 % | 86 % |
| Decode tok/s, contexto 2k | 28.5 | — | 66 % |
| Decode tok/s, contexto 32k | 15.4 | — | 64 % |
| Prefill tok/s, documento 1k | no medido | — | — |
| Prefill tok/s, documento 2k | 1373.4 | +22 % | 48 % |
| Prefill tok/s, documento 8k | 744.4 | -30 % | 29 % |
| Prefill tok/s, documento 16k | 651.0 | -11 % | 29 % |
| Prefill tok/s, documento 32k | 612.3 | +13 % | 33 % |
| 4 streams, decode agregado | no registrado | — | — |
| Decodificación especulativa aceptados | n/a | n/a | n/a |

Roofline de referencia: 228 GB/s de ancho de banda y 44 TFLOP/s sostenidos a 85 W en Strix Halo (gfx1151). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se reportan tests de corrección: `golden` (comparación con referencia llama.cpp) y `compare` (divergencias por empate) pasan; `kernel_tests` falla 93/95 (fallan `gm_q4_k_st_128` y `gm_q4_k_st_512`), y el test `kl` se describe sin resultado completo en la información disponible.

## Requisitos de hardware
- VRAM/memoria: al tratarse de Strix Halo con memoria unificada, el paquete está optimizado para iGPU AMD Radeon 8060S compartiendo memoria del sistema con la CPU. La cuantización Q4_K_XL reduce el peso a un rango compatible con equipos de 64–128 GB de RAM unificada, aunque el tamaño exacto del archivo no se indica en la información disponible.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151, Radeon 8060S) con ROCm; el paquete está pensado para esa ruta (amdgpu).
- GPU discretas (A100, H100, RTX 4090, etc.): no disponible en este paquete; usar directamente el GGUF upstream en llama.cpp/vLLM/Ollama o el checkpoint original de Ministral.
- Despliegue: `loom-serve` (hrx-loom 0.3.0) o Lemonade (`lemonade pull`); llama.cpp ROCm o Vulkan como alternativa con el GGUF upstream.
- Latencia/throughput medidos: 39.5 tok/s decode en prompt corto, 15.4 tok/s a 32k; prefill de 612–1.373 tok/s según tamaño de documento; 4 peticiones concurrentes soportadas.
- Consumo de referencia: 85 W en el runner de pruebas.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Formato/entrega |
|---|---|---|---|---|
| Ministral-3-8B-Instruct-2512 (upstream) | 8B denso | 131.072 | MIT (según este paquete; consultar model card original) | pesos originales en HF |
| Ministral-3-8B-Instruct-2512-UD-Q4_K_XL (unsloth) | 8B denso | 131.072 | MIT | GGUF |
| Este paquete Loom (Fardilha) | 8B denso | 131.072 | MIT | `.loom` + `model.json` para Loom |
| Llama 3.1 8B Instruct | 8B denso | 131.072 | Llama 3.1 Community | pesos, GGUF (llama.cpp/vLLM) |

El paquete es funcionalmente equivalente al modelo upstream en calidad, ya que no se modifica el peso; las diferencias están en el motor (Loom vs llama.cpp) y en la disponibilidad de features (Loom expone tool calling y chat API, pero no visión, ni reasoning, ni decodificación especulativa). Comparativas cuantitativas de calidad con Llama 3.1 8B u otros 8B no están disponibles en la información proporcionada.

## Limitaciones y advertencias
- No es un modelo nuevo: es un formato de despliegue del checkpoint de Ministral-3-8B-Instruct-2512. Cualquier caveat del original aplica (sesgos, riesgo de alucinación, incapacidad de cubrir todas las lenguas).
- Idiomas soportados no documentados en este paquete; comprobar la model card de Ministral antes de usar en producción multilingüe.
- `kernel_tests` falla 2 de 95 pruebas (`gm_q4_k_st_128`, `gm_q4_k_st_512`), lo que indica discrepancias en kernels Q4_K concretos.
- Sin capacidad de visión en este paquete (Loom no la implementa), aunque el modelo base la tenga.
- Sin decodificación especulativa ni cabecera MTP en el GGUF: no se puede reducir latencia mediante drafting.
- Número de peticiones concurrentes limitado a 4; la salida, a 4.096 tokens por petición.
- Licencia MIT declarada por el empaquetado; conviene verificar la del modelo base antes de uso comercial.
- El paquete está orientado a una plataforma muy concreta (Strix Halo, gfx1151) con el runtime Loom; fuera de esa plataforma no hay garantía de que funcione y conviene usar el GGUF upstream.
- Rendimiento prefill en documentos de 8k–16k por debajo del mejor llama.cpp (-30 % y -11 %), lo que afecta a aplicaciones de análisis documental intensivo.
- El modo `completion_spin_ns` consume CPU mientras la GPU trabaja; ajustar según tolerancia a latencia y presupuesto de CPU del sistema.

## Enlaces
- Repositorio del paquete: https://huggingface.co/Fardilha/unsloth-Ministral-3-8B-Instruct-2512-UD-Q4_K_XL-loom
- GGUF upstream: https://huggingface.co/unsloth/Ministral-3-8B-Instruct-2512-GGUF
- Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
