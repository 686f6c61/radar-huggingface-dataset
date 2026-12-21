# loom-draft/bartowski-huihui-ai_Qwen3-14B-abliterated-loom

## Resumen

`bartowski-huihui-ai_Qwen3-14B-abliterated-loom` es un paquete de inferencia en formato Loom (`.loom` y `model.json`) que empaqueta el checkpoint GGUF cuantizado en Q4_K_M `huihui-ai_Qwen3-14B-abliterated`, una variante "abliterated" del Qwen3-14B de Alibaba. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port`, sin intervención de un LLM en el proceso. El objetivo no es un nuevo modelo, sino ofrecer el mismo GGUF como programa ejecutable nativo para GPUs AMD (en concreto Strix Halo) mediante el runtime ROCm/hrx-system.

La relevancia es de infraestructura más que de modelado: permite servir Qwen3-14B cuantizado en hardware AMD integrado con una API compatible con OpenAI (`/v1/chat/completions`) y con un rendimiento medido frente a llama.cpp ROCm. Los datos de rendimiento publicados muestran una ventaja clara en decodificación con contexto largo (hasta +92 % a 32k tokens) y una desventaja notable en prefill de documentos largos (hasta -96 % a 32k).

El paquete se marca explícitamente como "draft runtime": requiere una revisión concreta de `loom-port` y no funciona con las versiones publicadas de `hrx-loom 0.3.0` ni con Lemonade sin recompilar `loom-serve`. El repositorio tiene un tamaño declarado de 0.0 GB y 112 descargas, lo que sugiere un artefacto aún en fase temprana de publicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-14B; no se detalla en la ficha) |
| Parametros totales | 14B (según el nombre del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por petición (según la ficha del paquete) |
| Tipos de cuantizacion | Q4_K_M (GGUF empaquetado en formato Loom) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programa Loom (`.loom` + `model.json`) |
| Modelo base | `bartowski/huihui-ai_Qwen3-14B-abliterated-GGUF` |
| Concurrencia | 1 petición concurrente |
| Max output tokens | 4.096 (preset `max_tokens`) |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-14B, un transformer denso de 14.000 millones de parámetros de la familia Qwen3 de Alibaba, en una versión "abliterated" producida por `huihui-ai` y cuantizada a Q4_K_M por `bartowski`. "Abliterated" hace referencia a una técnica de modificación de pesos que elimina la dirección de rechazo en el espacio de activaciones, de modo que el modelo deja de negarse a responder a determinadas peticiones. No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento original, el número de tokens, ni si hubo RLHF o DPO.

El aporte específico de este repositorio no es el entrenamiento sino la compilación: `loom-port` (commit `85a695125d`) genera kernels y programas ejecutables para el runtime `hrx-system` (commit `cffb8e5e85`) a partir del GGUF sin modificar. El paquete no incluye cabecera MTP ni drafter, por lo que la decodificación especulativa no está disponible. La ficha declara que las pruebas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) no tienen evidencia registrada.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, con 1 petición concurrente.
- Límite de salida de 4.096 tokens por defecto (preset `max_tokens`).
- Tool calling: no determinado en la ficha.
- Razonamiento / modo thinking: no determinado en la ficha.
- Esfuerzo de razonamiento configurable: no determinado en la ficha.
- Decodificación especulativa: no aplicable (sin cabecera MTP ni drafter publicado).
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Muestreo: no determinado en la ficha.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Servicio de chat local en GPU AMD Strix Halo: el paquete está optimizado para `loom-serve` con `--device=amdgpu://`, lo que permite exponer un endpoint compatible con OpenAI en un equipo con memoria unificada sin depender de CUDA.
- Asistente conversacional de contexto largo: con 40.960 tokens por petición puede mantener conversaciones multi-turno extensas o procesar documentos largos en una sola ventana, aunque el prefill de documentos de más de 8k tokens es lento (89,4 tok/s a 8k, 15,7 tok/s a 32k).
- Generación de texto en pipelines internos sin restricciones de contenido: la variante "abliterated" está pensada para escenarios donde los filtros de rechazo del modelo base resultan un obstáculo (por ejemplo, investigación sobre seguridad o generación de contenido creativo sin censura), siempre bajo responsabilidad del operador.
- Prototipado de aplicaciones de IA en entornos ROCm: sirve para validar integraciones con la API de OpenAI antes de migrar a un despliegue con vLLM o llama.cpp en hardware NVIDIA.
- Evaluación comparativa de runtimes: el paquete incluye mediciones frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) en el mismo runner, útil para decidir qué motor usar en Strix Halo según el perfil de carga (decodificación larga frente a prefill de documentos).
- Despliegue en Lemonade: la ficha indica `lemonade pull loom-draft/bartowski-huihui-ai_Qwen3-14B-abliterated-loom`, orientado a usuarios que ya gestionan modelos con ese gestor, aunque con la advertencia de que las versiones publicadas de `hrx-loom 0.3.0` y Lemonade aún no pueden servir estos programas.
- Inferencia de un solo flujo con baja concurrencia: adecuado para uso personal o estaciones de trabajo individuales, no para servidores con múltiples usuarios simultáneos (concurrencia limitada a 1).

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo a 85 W, comparado con llama.cpp ROCm `llamacpp-rocm/b1412` sobre el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 24,2 | -2 % |
| Decode tok/s, contexto 2k | 23,1 | +3 % |
| Decode tok/s, contexto 32k | 14,4 | +92 % |
| Prefill tok/s, documento 1k | 442,9 | -36 % |
| Prefill tok/s, documento 2k | 291,8 | -58 % |
| Prefill tok/s, documento 8k | 89,4 | -85 % |
| Prefill tok/s, documento 16k | 35,5 | -93 % |
| Prefill tok/s, documento 32k | 15,7 | -96 % |
| 4 streams, decode agregado | No medido | No medido |
| Decodificación especulativa, tokens aceptados | No aplica | No aplica |

Metodología: mediana de 3 sesiones, con 4 muestras para `decode_2k` y una muestra para el resto; Loom cronometrado por el cliente y llama.cpp por su servidor; sin ajuste fino en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Medición del 2026-12-20 en runner X2-LA03-S01-D07. Roofline no calculado.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; un Q4_K_M de 14B suele ocupar del orden de 8-9 GB de pesos, pero la ficha no lo confirma.
- GPU objetivo: AMD Strix Halo (memoria unificada), con el runtime `hrx-system` sobre ROCm; las mediciones se hicieron en runners AMD DevLab Dispatch a 85 W.
- GPU NVIDIA: no se documenta soporte; el paquete está orientado a `amdgpu://`.
- GPU de consumo: no se indica compatibilidad con RTX 4090 ni similares.
- Despliegue: `loom-serve` (requiere compilar desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) o Lemonade (`lemonade pull ...`), con la advertencia de que las versiones publicadas aún no sirven estos programas.
- Flags recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa, consume CPU mientras hay trabajo en GPU) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: decode de 24,2 tok/s con prompt corto y 14,4 tok/s a 32k de contexto; prefill de 442,9 tok/s con 1k y 15,7 tok/s con 32k. Concurrencia máxima de 1 petición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/bartowski-huihui-ai_Qwen3-14B-abliterated-loom` | 14B | 40.960 tokens | Decode 24,2 tok/s (corto), 14,4 tok/s (32k); prefill 442,9 tok/s (1k) en Strix Halo | MIT | Paquete Loom (draft runtime) |
| `bartowski/huihui-ai_Qwen3-14B-abliterated-GGUF` | 14B | No disponible en la ficha | No disponible | MIT (heredada) | GGUF estándar, servible con llama.cpp |
| `huihui-ai/Qwen3-14B-abliterated` | 14B | No disponible en la ficha | No disponible | MIT (heredada) | Pesos originales en Hugging Face |
| Qwen3-14B (original de Alibaba) | 14B | No disponible en la ficha | No disponible | No disponible en la ficha | Pesos originales en Hugging Face |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de benchmarks de calidad para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron contra una revisión concreta de `loom-port` y `hrx-system`; `hrx-loom 0.3.0` y Lemonade publicados no pueden servirlos todavía, por lo que es necesario compilar `loom-serve` desde el commit indicado.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", de modo que no hay verificación publicada de que la salida coincida con la referencia de llama.cpp.
- Modelo "abliterated": la eliminación de la dirección de rechazo reduce los filtros de seguridad del modelo base; el operador asume la responsabilidad sobre el contenido generado y debe aplicar sus propias salvaguardas.
- Riesgo de alucinación: no se han publicado evaluaciones de calidad (MMLU, HumanEval, GSM8K) en la información disponible.
- Contexto y concurrencia: 40.960 tokens por petición y 1 petición concurrente; no apto para cargas con múltiples usuarios simultáneos.
- Prefill lento en documentos largos: hasta un 96 % por debajo de llama.cpp a 32k tokens, lo que desaconseja su uso en tareas de resumen o análisis de documentos extensos.
- Idiomas soportados no documentados en la ficha del paquete.
- Licencia MIT declarada en el paquete; conviene verificar la licencia del modelo base y de la variante abliterated antes de uso comercial.
- Tamaño del repositorio declarado como 0.0 GB, lo que sugiere que el artefacto puede estar incompleto o en proceso de publicación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-huihui-ai_Qwen3-14B-abliterated-loom
- Modelo base GGUF: https://huggingface.co/bartowski/huihui-ai_Qwen3-14B-abliterated-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50530774366
