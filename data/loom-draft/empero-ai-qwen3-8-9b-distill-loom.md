# loom-draft/empero-ai-Qwen3.8-9B-Distill-loom

## Resumen

`loom-draft/empero-ai-Qwen3.8-9B-Distill-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `empero-ai/Qwen3.8-9B-Distill-GGUF`, en su variante `Qwen3.8-9B-Q4_K_M.gguf`. No es un modelo nuevo ni un fine-tune adicional: es una conversión de formato producida por la herramienta `loom-port` (commit `85a695125d`), sin ningún LLM en el bucle de generación, orientada a ejecutar el modelo sobre GPUs AMD mediante el runtime `hrx-loom`/`hrx-system`.

El interés del paquete es de infraestructura más que de modelado: permite servir el modelo con una API compatible con OpenAI (`/v1/chat/completions`) sobre hardware AMD Strix Halo, con un preset de memoria fijo y una ventana de contexto de 40.960 tokens por petición. El autor publica una comparativa de rendimiento frente a llama.cpp ROCm `llamacpp-rocm/b1412` en runners AMD DevLab Dispatch con límite de 85 W, donde Loom iguala en decodificación y supera en preprocesado de prompt (prefill) entre un 8 % y un 56 % según la longitud del documento.

Se trata de un borrador de runtime: los programas se generaron contra una revisión concreta de `hrx-system` (`cffb8e5e85`) con backports propios, y ni `hrx-loom 0.3.0` publicado ni Lemonade pueden servirlos todavía sin compilar `loom-serve` desde ese mismo commit. El repositorio tiene 180 descargas, 0 likes, tamaño declarado de 0,0 GB y licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del checkpoint base `Qwen3.8-9B-Distill`; la model card de este paquete no la detalla) |
| Parametros totales | no disponible (la nomenclatura del checkpoint base indica 9B) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (unica variante empaquetada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` (runtime Loom / `hrx-loom`) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | `/v1/chat/completions` estilo OpenAI |
| Backend objetivo | AMD (amdgpu), probado en Strix Halo |
| Modelo base | `empero-ai/Qwen3.8-9B-Distill-GGUF` (`Qwen3.8-9B-Q4_K_M.gguf`) |
| Herramienta de conversion | `loom-port` commit `85a695125d` |
| Revision de runtime | `hrx-system` `cffb8e5e85` con backports de loom-port |

## Arquitectura y entrenamiento

La model card de este repositorio no describe la arquitectura ni el proceso de entrenamiento del modelo subyacente: solo documenta el empaquetado. Lo que sí se detalla es la cadena de construcción: el GGUF `Qwen3.8-9B-Q4_K_M.gguf` de `empero-ai/Qwen3.8-9B-Distill-GGUF` se pasa por `loom-port` (commit `85a695125d`), que genera programas `.loom` y una tarjeta `model.json` sin modificar los pesos ni usar un LLM en el proceso. El resultado se ejecuta sobre `hrx-system` en la revisión `cffb8e5e85`.

El paquete define un preset de ejecución con contexto de 40.960 tokens, `max_tokens` de 4.096 y una sola petición concurrente. La puesta en marcha recomendada usa `--pool_backing=fixed`, que reserva el pool de memoria del preset por adelantado en lugar de crecer de forma elástica, y `completion_spin_ns=4294967295`, que activa la espera activa de finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo); las mediciones de rendimiento publicadas se hicieron con esa configuración. No se menciona decodificación especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto, por lo que todas las filas de un solo stream se midieron sin drafting.

## Capacidades

- Generación de texto conversacional a través de una API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por petición, con hasta 4.096 tokens de salida generada.
- Procesamiento de documentos largos: el benchmark de prefill cubre prompts de 1k, 2k, 8k, 16k y 32k tokens.
- Tool calling / function calling: estado "not determined" en la tabla de características del autor.
- Razonamiento / thinking: estado "not determined"; el modo de esfuerzo de razonamiento figura como no aplicable.
- Decodificación especulativa: no aplicable (sin cabeza MTP en el GGUF y sin drafter publicado).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene según la model card.
- Entrada y salida de audio: no aplicable.
- Muestreo: estado "not determined".
- Concurrencia: 1 petición simultánea.
- Capacidades multilingües: no disponibles en la información del repositorio.

## Casos de uso

- Servicio local de chat sobre GPU AMD: desplegar el modelo con `loom-serve` o Lemonade en una máquina con Strix Halo y exponer `/v1/chat/completions` en `127.0.0.1:8080`, sustituyendo a llama.cpp en entornos donde ya se usa el stack ROCm/hrx.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill de 1.067,5 tok/s a 32k tokens (frente a llama.cpp, que es un 8 % más lento en esa fila), el paquete es adecuado para resumir o extraer información de documentos de decenas de miles de tokens en un equipo de escritorio con GPU integrada.
- Evaluación comparativa de runtimes: el repositorio incluye metodología reproducible (mismos prompts, mismo GGUF, mismo runner, mediana de 3 sesiones) y enlaces a la ejecución de CI, lo que lo convierte en un banco de pruebas para comparar Loom frente a llama.cpp ROCm y Vulkan en hardware AMD.
- Prototipado de asistentes conversacionales de un solo usuario: el límite de 1 petición concurrente y 4.096 tokens de salida encaja con aplicaciones de escritorio o estaciones de trabajo individuales, no con servicios multiusuario.
- Integración en pipelines de desarrollo con Lemonade: `lemonade pull loom-draft/empero-ai-Qwen3.8-9B-Distill-loom` permite incorporar el modelo a un flujo existente de Lemonade una vez que la versión publicada de `hrx-loom` incluya la revisión necesaria.
- Reproducción de resultados de rendimiento: las filas de decodificación (40,0 tok/s en prompt corto, 39,1 tok/s a 2k, 32,8 tok/s a 32k) permiten validar el comportamiento de un runner AMD DevLab Dispatch concreto antes de escalar a otras cargas.
- Base para portar otros GGUF a Loom: el flujo documentado (`loom-port` + `loom-fetch` + `loom-serve`) sirve como plantilla para empaquetar checkpoints Q4_K_M adicionales con el mismo preset.

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo con límite de potencia de 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, los mismos prompts y los mismos argumentos de servidor (`-ngl 99 -cram 0 -c 65536 -np 1`). Valores: mediana de 3 sesiones; margen frente al mejor llama.cpp (ROCm o Vulkan).

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 40,0 | +0 % |
| Decode tok/s, contexto 2k | 39,1 | +0 % |
| Decode tok/s, contexto 32k | 32,8 | +0 % |
| Prefill tok/s, documento 1k | 1669,1 | +56 % |
| Prefill tok/s, documento 2k | 1688,5 | +52 % |
| Prefill tok/s, documento 8k | 1600,4 | +43 % |
| Prefill tok/s, documento 16k | 1400,0 | +30 % |
| Prefill tok/s, documento 32k | 1067,5 | +8 % |
| 4 streams, decode agregado tok/s | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Notas de metodología publicadas por el autor: la decodificación se midió sin drafting en ambos motores (el GGUF no tiene cabeza MTP y no hay drafter publicado para este modelo exacto); el margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; un margen dentro de ±3 % se considera empate; la medición es del 2026-12-19 en el runner `X2-LA03-S03-D03` con Linux, `loom-serve` de `loom-port 85a695125d` y `hrx-system cffb8e5`; el techo roofline no se calculó.

Calidad: la tabla de correctitud del autor marca como "no evidence" las cuatro puertas (`kernel_tests`, `golden`, `compare`, `kl`), es decir, no hay evidencia publicada de que las salidas coincidan con la referencia de llama.cpp ni de que las probabilidades se ajusten al cálculo exacto del modelo. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información del repositorio; el paquete usa un preset con `--pool_backing=fixed` que reserva el pool de memoria por adelantado, pero no se publica su tamaño.
- GPU objetivo: AMD con soporte `amdgpu`; todas las mediciones se hicieron en AMD Strix Halo (runner DevLab Dispatch `X2-LA03-S03-D03`) a 85 W.
- GPU NVIDIA: no disponible; el runtime documentado es `hrx-loom` sobre ROCm/hrx-system.
- Cabe en GPU de consumo: no disponible (no se especifica el modelo de GPU ni el consumo de memoria).
- Opciones de despliegue: `loom-serve` desde `hrx-loom` (pipx `hrx-loom[hf]==0.3.0` para el cliente de descarga), Lemonade (`lemonade pull`), o compilación manual de `loom-serve` desde `loom-port` commit `85a695125d` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Throughput medido: 40,0 tok/s de decodificación en prompt corto, 39,1 tok/s a 2k de contexto y 32,8 tok/s a 32k; prefill entre 1.067,5 y 1.688,5 tok/s según la longitud del documento.
- Latencia: no disponible de forma explícita; puede inferirse del throughput de prefill y decode para prompts concretos.
- Concurrencia: 1 petición simultánea; la fila de 4 streams no se midió.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/empero-ai-Qwen3.8-9B-Distill-loom` | 9B (según nomenclatura del base) | 40.960 tokens (preset Loom) | Igual que llama.cpp en decode; +8 % a +56 % en prefill según longitud | MIT | Paquete Loom; requiere `loom-serve` de un commit concreto |
| `empero-ai/Qwen3.8-9B-Distill-GGUF` (modelo base) | 9B (según nomenclatura) | no disponible | Referencia de comparación en el benchmark | no disponible en esta ficha | GGUF estándar; ejecutable con llama.cpp, Ollama, etc. |
| llama.cpp ROCm `llamacpp-rocm/b1412` sirviendo el mismo GGUF | 9B | 65.536 configurado en el benchmark (`-c 65536`) | Base de comparación: 0 % en decode, hasta −56 % en prefill a 1k | no aplica (runtime) | Ampliamente disponible |

No se dispone de datos de benchmarks de calidad que permitan comparar este paquete con otras alternativas de la misma categoría; la única comparación publicada es de rendimiento frente a llama.cpp sobre el mismo checkpoint.

## Limitaciones y advertencias

- Estado de borrador: los programas se generaron contra `hrx-system cffb8e5e85` con backports de `loom-port`; ni `hrx-loom 0.3.0` publicado ni Lemonade pueden servirlos hasta que una release incluya esa revisión. Hay que compilar `loom-serve` desde el commit `85a695125d` para usarlos.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence"; no está demostrado que las salidas coincidan token a token con la referencia de llama.cpp ni que las probabilidades reproduzcan el cálculo exacto del modelo.
- Concurrencia limitada a 1 petición simultánea, lo que descarta cargas de servidor multiusuario sin cambios en el runtime.
- Límite de 4.096 tokens de salida por petición impuesto por el preset.
- Sin soporte de entrada de imagen en Loom, pese a que el modelo upstream sí la tiene; sin audio.
- Tool calling, razonamiento y muestreo figuran como "not determined": no hay confirmación de que funcionen en este runtime.
- Sin decodificación especulativa: no hay cabeza MTP en el GGUF ni drafter publicado, de modo que no se puede aprovechar esa aceleración.
- Hardware restringido a AMD con `amdgpu`; no hay datos de funcionamiento en NVIDIA ni en CPU.
- Idiomas soportados no documentados en este repositorio; la cobertura multilingüe depende del checkpoint base.
- Sesgos y riesgo de alucinación: no documentados en la model card; deben evaluarse contra el modelo base.
- El paquete no modifica los pesos, por lo que hereda íntegramente las limitaciones del checkpoint `empero-ai/Qwen3.8-9B-Distill-GGUF`, que no se detallan aquí.
- Repositorio con 180 descargas y 0 likes; tamaño declarado de 0,0 GB, lo que sugiere que los artefactos pesados pueden no estar en el propio repo o no estar contabilizados.
- La licencia MIT del paquete no necesariamente cubre las condiciones del modelo base; conviene verificar la licencia del checkpoint original antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/empero-ai-Qwen3.8-9B-Distill-loom
- Modelo base (GGUF): https://huggingface.co/empero-ai/Qwen3.8-9B-Distill-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de CI con las mediciones: https://github.com/loom-fun/loom-port/actions/runs/50554620808
