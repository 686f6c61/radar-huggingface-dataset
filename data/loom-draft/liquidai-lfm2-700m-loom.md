# loom-draft/LiquidAI-LFM2-700M-loom

## Resumen

LiquidAI-LFM2-700M-loom es un paquete de ejecución en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `LiquidAI/LFM2-700M-GGUF` (concretamente la cuantización Q4_K_M). Lo publica el usuario `loom-draft` y está orientado a la ejecución del modelo LFM2-700M de LiquidAI sobre GPUs AMD mediante el runtime Loom, parte del ecosistema ROCm/hrx-system. No es un modelo nuevo ni un fine-tune: es una reempaquetación del GGUF original para el runtime Loom, generada con la herramienta `loom-port` sin intervención de un LLM en el proceso.

El interés de esta publicación es de infraestructura más que de modelado: demuestra la portabilidad de un GGUF de 700M de parámetros a un stack de inferencia alternativo sobre hardware AMD Strix Halo, con mediciones de rendimiento frente a llama.cpp ROCm. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), un contexto de 40.960 tokens por petición y una concurrencia de una sola petición.

Se trata de un artefacto en estado de borrador ("draft runtime"): requiere una compilación concreta de `loom-serve` desde el commit `85a695125d` de loom-port, y ni la versión publicada de hrx-loom 0.3.0 ni Lemonade pueden servirlo todavía sin esa compilación. El modelo subyacente, LFM2-700M, es un modelo pequeño de LiquidAI; esta ficha describe el paquete Loom y, cuando procede, las características del checkpoint base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM2-700M de LiquidAI; el paquete Loom no detalla la arquitectura interna) |
| Parametros totales | 700M (según el nombre del checkpoint base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición (según la model card del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` (runtime Loom) |
| Concurrencia | 1 petición concurrente |
| Max output tokens | 4.096 (preset `max_tokens`) |
| API | Compatible con OpenAI (`/v1/chat/completions`) |

## Arquitectura y entrenamiento

El paquete no incluye información sobre la arquitectura ni el entrenamiento del modelo subyacente: la model card se limita a describir el proceso de empaquetado y el rendimiento del runtime. El checkpoint base es `LiquidAI/LFM2-700M-GGUF`, un GGUF de 700M de parámetros en cuantización Q4_K_M, y el paquete Loom se genera con `loom-port` (commit `85a695125d`) contra ROCm/hrx-system (`cffb8e5e85`) con backports de runtime propios. No se menciona ningún ajuste fino, RLHF, DPO ni modificación de pesos: el GGUF se describe explícitamente como "unmodified".

La innovación técnica relevante no está en el modelo sino en el runtime: Loom compila programas `.loom` específicos para el dispositivo (en este caso AMD Strix Halo vía `amdgpu://`) y ofrece opciones como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elástico). No hay decodificación especulativa ni cabeza MTP en el GGUF, y no se publica drafter para este modelo.

## Capacidades

- Generación de texto conversacional a través de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, con rendimiento medido hasta 32k tokens.
- Salida máxima de 4.096 tokens según el preset `max_tokens`.
- Concurrencia de una sola petición simultánea.
- Tool calling: no aplicable según la model card.
- Razonamiento / modo thinking: no aplicable según la model card.
- Decodificación especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Muestreo (sampling): no determinado.
- Capacidades multilingües: no disponible (no se declaran idiomas).

## Casos de uso

- Inferencia local en GPUs AMD Strix Halo: el paquete está diseñado para ejecutarse en `amdgpu://` con el runtime Loom, lo que permite servir un modelo de 700M en hardware AMD integrado sin depender de CUDA. Es adecuado para entornos donde el stack ROCm es la única opción disponible.
- Servicio de chat compatible con OpenAI en un equipo de desarrollo: al exponer `/v1/chat/completions`, puede conectarse a clientes y frameworks que ya hablan el protocolo de OpenAI sin cambios de código, útil para pruebas de integración y prototipos.
- Evaluación comparativa de runtimes: el paquete incluye mediciones frente a llama.cpp ROCm en el mismo GGUF y el mismo runner, por lo que sirve como banco de pruebas para comparar motores de inferencia en Strix Halo (decode y prefill a distintos tamaños de contexto).
- Procesamiento de documentos de hasta 32k tokens: con 40.960 tokens de contexto y un prefill medido de 484,9 tok/s a 32k, es viable para resúmenes o preguntas sobre documentos largos en un único equipo, aunque el prefill decrece marcadamente con la longitud.
- Generación de texto de baja latencia en local: el decode de 302,4 tok/s en prompt corto y 286,5 tok/s a 2k de contexto lo hace apto para asistentes interactivos de un solo usuario en hardware de escritorio con GPU AMD.
- Validación de portabilidad de GGUF a Loom: para desarrolladores que quieran portar otros checkpoints GGUF al ecosistema Loom, este paquete sirve como referencia de estructura (`.loom` + `model.json`) y de metodología de benchmark.
- Prototipado de pipelines de agentes simples: aunque no soporta tool calling nativo, puede usarse como generador de texto dentro de un orquestador externo que gestione las herramientas, con la limitación de una sola petición concurrente.

## Benchmarks y rendimiento

La model card publica mediciones de rendimiento del runtime Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) sobre el mismo GGUF, el mismo runner AMD DevLab Dispatch Strix Halo a 85 W y los mismos prompts. Valores medianos de 6 sesiones; margen frente al mejor llama.cpp (ROCm o Vulkan) en porcentaje.

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 302,4 | -4 % | no calculado |
| Decode tok/s, contexto 2k | 286,5 | +1 % | no calculado |
| Decode tok/s, contexto 32k | 146,7 | +15 % | no calculado |
| Prefill tok/s, documento 1k | 8977,0 | -25 % | no calculado |
| Prefill tok/s, documento 2k | 6507,7 | -47 % | no calculado |
| Prefill tok/s, documento 8k | 2239,2 | -80 % | no calculado |
| Prefill tok/s, documento 16k | 1092,2 | -87 % | no calculado |
| Prefill tok/s, documento 32k | 484,9 | -92 % | no calculado |
| 4 streams, decode agregado tok/s | no medido | no medido | no calculado |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable | no aplicable |

Notas de metodología: sin ajuste fino de parámetros en ninguno de los dos motores; sin drafting en ninguna fila (no hay cabeza MTP en el GGUF ni drafter publicado para este modelo); argumentos de llama.cpp ROCm: `-ngl 99 -cram 0 -c 65536 -np 1`; medido el 2026-12-20 en runner X2-LA03-S03-D08. Un margen dentro de ±3 % se considera empate. No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; un GGUF de 700M en Q4_K_M ocupa del orden de varios cientos de MB de pesos, pero el paquete no publica el consumo de memoria del runtime Loom ni del pool fijo (`--pool_backing=fixed`).
- GPU recomendadas: AMD Strix Halo (medido en AMD DevLab Dispatch Strix Halo a 85 W). No hay datos para GPUs NVIDIA ni para otras AMD.
- Cabida en GPU de consumo: no disponible; el paquete está orientado a GPUs AMD vía ROCm/Loom, no a CUDA.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, pero requiere compilar `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), `loom-fetch` para descargar el paquete, y Lemonade (`lemonade pull loom-draft/LiquidAI-LFM2-700M-loom`), aunque la model card advierte que la versión publicada de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo.
- Latencia y throughput: decode de 302,4 tok/s en prompt corto, 286,5 tok/s a 2k y 146,7 tok/s a 32k; prefill de 8977,0 tok/s a 1k y 484,9 tok/s a 32k, en Strix Halo a 85 W con espera activa (`completion_spin_ns=4294967295`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LiquidAI-LFM2-700M-loom (este paquete) | 700M | 40.960 tokens | Loom (ROCm/hrx-system) | MIT | Hugging Face, runtime en borrador |
| LiquidAI/LFM2-700M-GGUF (checkpoint base) | 700M | no disponible en la información | llama.cpp, y otros motores GGUF | MIT | Hugging Face |
| llama.cpp ROCm (`llamacpp-rocm/b1412`) sobre el mismo GGUF | 700M | 65.536 configurado (`-c 65536`) | llama.cpp | MIT (herramienta) | Disponible |

La comparativa relevante es de motor, no de modelo: Loom gana en decode a contextos largos (+15 % a 32k) y pierde claramente en prefill (-25 % a 1k hasta -92 % a 32k) frente a llama.cpp ROCm. No hay datos de otros modelos de 700M en la información disponible.

## Limitaciones y advertencias

- Estado de borrador: los programas se generaron con loom-port `85a695125d` contra hrx-system `cffb8e5e85`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos. Es necesario compilar `loom-serve` desde ese commit concreto.
- Correctness sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence" en la model card; no hay verificación publicada de que las salidas coincidan con la referencia de llama.cpp.
- Sin tool calling, sin modo thinking, sin decodificación especulativa, sin visión ni audio: todas estas capacidades figuran como no aplicables.
- Concurrencia limitada a una sola petición simultánea, lo que descarta despliegues multiusuario.
- Muestreo no determinado: no se especifica la estrategia de sampling soportada.
- Prefill degradado en contextos largos: a 32k tokens el prefill cae a 484,9 tok/s (-92 % frente a llama.cpp), lo que penaliza el procesamiento de documentos extensos.
- Idiomas no declarados: no hay información sobre cobertura multilingüe.
- Sesgos y alucinación: no hay información específica en la model card; al ser un modelo de 700M, cabe esperar las limitaciones típicas de esa escala, pero no se documentan.
- Licencia MIT: permite uso comercial, pero el paquete depende de un runtime en borrador y de compilaciones no publicadas, lo que condiciona su uso en producción.
- Mediciones en un único tipo de hardware (Strix Halo a 85 W) y con runners que varían entre sesiones; no hay datos para otras GPUs.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/LiquidAI-LFM2-700M-loom
- Checkpoint base: https://huggingface.co/LiquidAI/LFM2-700M-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50574318727
