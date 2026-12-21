# loom-draft/DeepBeepMeep-Wan2.1-loom

## Resumen

DeepBeepMeep-Wan2.1-loom es un paquete de ejecución en formato Loom (programas `.loom` y una tarjeta `model.json`) generado automáticamente por la herramienta loom-port a partir de un checkpoint GGUF sin modificar. El modelo subyacente declarado en la model card es un Qwen3.8-27B-Uncensored en cuantización Q4_K_M, empaquetado bajo el identificador `DeepBeepMeep/Wan2.1` y orientado a su ejecución en GPUs AMD mediante el runtime ROCm/hrx-system.

El paquete no contiene pesos en sentido estricto (el repositorio ocupa 0.0 GB): es una capa de portabilidad que traduce el GGUF a kernels y programas ejecutables por `loom-serve`, con el objetivo de ofrecer una alternativa a llama.cpp ROCm en hardware AMD Strix Halo. Su relevancia es fundamentalmente de infraestructura: demuestra el estado del ecosistema Loom para servir modelos GGUF en GPUs AMD con una API compatible con OpenAI.

La ficha debe leerse con cautela: el modelo base declarado (Wan2.1) no coincide con el checkpoint descrito en la model card (Qwen3.8-27B-Uncensored), el paquete es un borrador de runtime y no se han publicado resultados de correctitud ni de benchmarks de calidad del modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (model card menciona Qwen3.8-27B-Uncensored; no se detalla arquitectura) |
| Parámetros totales | 27B (según nombre del checkpoint Qwen3.8-27B-Uncensored-Q4_K_M.gguf) |
| Parámetros activos | No disponible |
| Longitud de contexto | 40.960 tokens por petición (según sección Features de la model card) |
| Tipos de cuantización | GGUF Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` y `model.json`) |

## Arquitectura y entrenamiento

La información proporcionada no describe la arquitectura interna del modelo ni su proceso de entrenamiento. La model card identifica el checkpoint como `Qwen3_8_27B_Uncensored/Qwen3.8-27B-Uncensored-Q4_K_M.gguf`, lo que sugiere una familia Qwen de 27.000 millones de parámetros en cuantización Q4_K_M, pero no se detallan número de capas, tipo de atención, datos de entrenamiento, número de tokens, ni si hubo RLHF o DPO.

El componente técnico destacable de este repositorio no es el modelo sino el empaquetado: loom-port genera kernels y programas `.loom` a partir del GGUF sin modificar, orientados al runtime ROCm/hrx-system. Según la model card, el paquete está construido contra el commit `cffb8e5e85` de ROCm/hrx-system con backports de runtime de loom-port `85a695125d`, y no es servible por hrx-loom 0.3.0 ni por Lemonade en su estado publicado, lo que obliga a compilar `loom-serve` desde ese commit concreta.

## Capacidades

- Generación de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición.
- Concurrencia de 1 petición simultánea.
- Límite de 4.096 tokens de salida (preset `max_tokens`).
- Tool calling: no determinado según la model card.
- Razonamiento / thinking: no determinado.
- Esfuerzo de razonamiento: no determinado.
- Muestreo: no determinado.
- Decodificación especulativa: no aplicable (sin cabeza MTP en el GGUF ni drafter publicado para este modelo).
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Capacidades multilingües: no disponible.

## Casos de uso

- Servicio de chat autoalojado en GPU AMD Strix Halo: el paquete permite levantar un endpoint `/v1/chat/completions` con `loom-serve` y consumirlo desde clientes compatibles con OpenAI, aprovechando el rendimiento de prefill medido (hasta 495,4 tok/s en documentos de 2k tokens) para cargas de preguntas y respuestas sobre documentos.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por petición, resulta adecuado para resumir o extraer información de documentos extensos en una sola llamada, aunque el throughput de prefill cae a 292,9 tok/s a 32k tokens.
- Evaluación de la pila Loom frente a llama.cpp ROCm: el repositorio incluye mediciones comparativas (decode y prefill a distintos tamaños de contexto) que lo convierten en un banco de pruebas reproducible para ingenieros que evalúan runtimes de inferencia en AMD.
- Integración en pipelines de desarrollo con Lemonade: la instrucción `lemonade pull loom-draft/DeepBeepMeep-Wan2.1-loom` permite incorporar el modelo a un entorno Lemonade, útil para prototipos internos donde se quiera comparar el rendimiento de Loom con el de llama.cpp sin cambiar la aplicación cliente.
- Inferencia de baja concurrencia en entornos de laboratorio: con 1 petición concurrente y 13,4 tok/s de decode en prompt corto, encaja en escenarios de pruebas unitarias de prompts, validación de plantillas de chat o generación asistida de código en un único flujo.
- Portabilidad de checkpoints GGUF a hardware AMD: el flujo `loom-fetch` + `loom-serve` sirve como plantilla para empaquetar otros GGUF con loom-port y medir su comportamiento en Strix Halo, dado que el generador es independiente del modelo.
- Benchmarking de runtimes: las métricas publicadas (decode y prefill a 2k, 8k, 16k y 32k) permiten usar el paquete como referencia para comparar futuras versiones de hrx-loom o de llama.cpp ROCm en el mismo runner.

## Benchmarks y rendimiento

La model card publica mediciones de throughput del runtime Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) sobre el mismo GGUF y el mismo runner AMD DevLab Dispatch Strix Halo (límite de 85 W), con `-ngl 99 -cram 0 -c 65536 -np 1` en llama.cpp y espera activa en Loom. Son métricas de inferencia, no de calidad del modelo.

| Métrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 13,4 | +2 % |
| Decode tok/s, contexto 2k | 13,2 | +2 % |
| Decode tok/s, contexto 32k | 10,9 | -5 % |
| Prefill tok/s, documento 1k | 475,9 | +44 % |
| Prefill tok/s, documento 2k | 495,4 | +45 % |
| Prefill tok/s, documento 8k | 492,0 | +43 % |
| Prefill tok/s, documento 16k | 416,3 | +25 % |
| Prefill tok/s, documento 32k | 292,9 | -5 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable |

Metodología: valores medianos de 3 sesiones; cada sesión es la mediana de sus muestras (4 muestras para decode_2k, 1 muestra para el resto). El margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. Medido el 2026-12-19 en un runner X2-LA03-S01-D07 con Linux, hrx-loom `loom-serve` del commit `85a695125d` de loom-port y hrx-system `cffb8e5`. El techo roofline no se calculó.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; para un modelo de 27B en Q4_K_M se requiere aproximadamente 15-17 GB de pesos, más overhead de contexto y pool de memoria. La model card indica `--pool_backing=fixed` para reservar el pool por adelantado.
- GPU recomendadas: el paquete está construido y medido para AMD Strix Halo (DevLab Dispatch runners, límite de 85 W). No se documentan requisitos para NVIDIA.
- Cabe en GPU de consumo: no disponible; Strix Halo es un APU con memoria unificada, no una GPU de consumo discreta al uso.
- Opciones de despliegue: `loom-serve` (hrx-loom) y Lemonade (`lemonade pull`). La model card advierte que hrx-loom 0.3.0 y Lemonade no pueden servir el paquete todavía y que hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: decode de 13,4 tok/s en prompt corto y 10,9 tok/s a 32k; prefill de 475,9 tok/s a 1k, 495,4 tok/s a 2k, 492,0 tok/s a 8k, 416,3 tok/s a 16k y 292,9 tok/s a 32k. Concurrencia máxima de 1 petición.

## Comparativa con modelos similares

No se dispone de datos de calidad del modelo ni de ficha técnica completa, por lo que la comparativa se limita a los aspectos documentados en la model card.

| Aspecto | DeepBeepMeep-Wan2.1-loom | llama.cpp ROCm (mismo GGUF) | Alternativa de modelo |
|---|---|---|---|
| Formato | Programas `.loom` + `model.json` | GGUF directo | No disponible |
| Contexto por petición | 40.960 tokens | 65.536 tokens configurados (`-c 65536`) | No disponible |
| Concurrencia | 1 petición | 1 slot (`-np 1`) | No disponible |
| Prefill 2k | 495,4 tok/s | ~342 tok/s (inferido del margen +45 %) | No disponible |
| Decode corto | 13,4 tok/s | ~13,1 tok/s (inferido del margen +2 %) | No disponible |
| Licencia | MIT | No aplica | No disponible |

No se han identificado modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Estado de borrador: la model card indica explícitamente que es un "draft runtime" y que hrx-loom 0.3.0 y Lemonade no pueden servir el paquete sin recompilar `loom-serve` desde un commit concreto de loom-port.
- Sin evidencias de correctitud: las cuatro puertas de la sección Correctness (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence". No hay garantía publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Inconsistencia de identidad: el repositorio se declara como base model `DeepBeepMeep/Wan2.1` y los tags mencionan Wan2.1, pero la model card describe el checkpoint como `Qwen3_8_27B_Uncensored/Qwen3.8-27B-Uncensored-Q4_K_M.gguf`. Esta discrepancia debe resolverse antes de usar el paquete en producción.
- Repositorio vacío en apariencia: el tamaño es 0.0 GB, lo que sugiere que los artefactos no están incluidos o se descargan por separado; conviene verificar la integridad de los ficheros antes de desplegar.
- Capacidades no determinadas: tool calling, razonamiento, esfuerzo de razonamiento y muestreo figuran como "not determined".
- Concurrencia limitada a 1 petición: no es adecuado para cargas con múltiples usuarios simultáneos sin escalado horizontal.
- Sin decodificación especulativa: no hay cabeza MTP en el GGUF ni drafter publicado, por lo que la latencia de decode no puede reducirse con esa técnica.
- Sin datos de sesgos, alucinación ni multilingüismo: no disponibles.
- Licencia MIT: permisiva para uso comercial, pero el modelo base declarado (Qwen3.8-27B-Uncensored) y su origen deben verificarse por separado, ya que la model card no detalla las condiciones del checkpoint subyacente.
- Dependencia de hardware AMD: el paquete está orientado a Strix Halo y ROCm; no se documenta soporte para NVIDIA ni para GPUs de consumo discreta.
- Rendimiento inferior a llama.cpp en contextos largos: el margen es de -5 % en decode a 32k y en prefill a 32k, por lo que el paquete no es la mejor opción para cargas de contexto muy extenso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/DeepBeepMeep-Wan2.1-loom
- Modelo base declarado: https://huggingface.co/DeepBeepMeep/Wan2.1
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark: https://github.com/loom-fun/loom-port/actions/runs/50516773596
