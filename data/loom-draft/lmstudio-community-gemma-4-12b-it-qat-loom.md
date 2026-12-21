# loom-draft/lmstudio-community-gemma-4-12B-it-QAT-loom

## Resumen

`loom-draft/lmstudio-community-gemma-4-12B-it-QAT-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado automáticamente a partir del checkpoint GGUF cuantizado `gemma-4-12B-it-QAT-Q4_0.gguf` de `lmstudio-community/gemma-4-12B-it-QAT-GGUF`, que a su vez deriva del modelo Gemma 4 12B instruct con cuantización consciente de la cuantización (QAT). El paquete lo publica el usuario `loom-draft` y su propósito no es entrenar un modelo nuevo, sino empaquetar un GGUF ya existente para el runtime Loom sobre GPUs AMD (en concreto, los runners Strix Halo con ROCm).

La relevancia del paquete es de infraestructura: permite servir el modelo mediante `loom-serve` o Lemonade con una API compatible con OpenAI (`/v1/chat/completions`) y ofrece mediciones comparativas frente a llama.cpp ROCm en el mismo hardware. Se trata, sin embargo, de un runtime en estado de borrador: los programas se generaron con `loom-port` en el commit `85a695125d` contra `ROCm/hrx-system` `cffb8e5e85`, y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlos sin recompilar `loom-serve`.

El modelo subyacente es un transformer de 12.000 millones de parámetros con ventana de contexto de 40.960 tokens por petición en el preset de Loom, licencia MIT y pesos en formato GGUF Q4_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura concreta de Gemma 4 no detallada en la informacion disponible) |
| Parametros totales | 12B (segun el nombre del checkpoint `gemma-4-12B-it-QAT`) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom); llama.cpp de referencia configurado con `-c 65536` |
| Tipos de cuantizacion | Q4_0 (GGUF QAT); el paquete Loom se publica como `q4_0-unquantized` |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_0) empaquetado como programas `.loom` + `model.json` |
| Tamano del repositorio | 0,1 GB |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Hardware objetivo | AMD Strix Halo (amdgpu, ROCm) |

## Arquitectura y entrenamiento

El paquete no incluye entrenamiento propio: es una conversión de formato del GGUF `gemma-4-12B-it-QAT-Q4_0.gguf` mediante la herramienta `loom-port` (commit `85a695125d`), sin LLM en el bucle de generación. El modelo base es un Gemma 4 12B instruct sometido a QAT (quantization-aware training), técnica que entrena el modelo simulando la cuantización para reducir la degradación de calidad al pasar a 4 bits; el resultado se distribuye como GGUF Q4_0.

La innovación técnica relevante de este repositorio no está en el modelo sino en el runtime: Loom genera kernels específicos para el hardware AMD y expone un servidor con API OpenAI. El paquete se construyó contra `ROCm/hrx-system` `cffb8e5e85` con backports de runtime de `loom-port`, y requiere recompilar `loom-serve` desde ese mismo commit (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) hasta que una release de `hrx-loom` incluya esa revisión. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en formato chat (rol `user`/`assistant` vía API compatible con OpenAI).
- Procesamiento de prompts largos: el preset admite hasta 40.960 tokens de contexto por petición y se han medido prefills de documentos de hasta 32k tokens.
- Salida acotada a 4.096 tokens por respuesta según el preset.
- Tool calling / function calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado"; no se especifica el uso de etiquetas think.
- Decodificación especulativa: no aplicable (el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la soporta.
- Entrada/salida de audio: no soportada por Loom, aunque el modelo upstream sí la soporta.
- Multilingüismo: no disponible (no se listan idiomas en la información del repositorio).
- Concurrencia: 1 petición simultánea.

## Casos de uso

- Servicio local de chat sobre GPU AMD Strix Halo: desplegar el modelo con `loom-serve` o Lemonade y consumirlo desde cualquier cliente compatible con la API de OpenAI (`/v1/chat/completions`), aprovechando el prefill medido de 882,9 tok/s en documentos de 1k tokens.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por petición y un prefill de 515,7 tok/s en prompts de 32k, el modelo es adecuado para resumir o responder preguntas sobre informes extensos sin salir del equipo.
- Evaluación de runtimes alternativos a llama.cpp: el paquete incluye mediciones reproducibles (decode y prefill por longitud de contexto) que permiten comparar Loom frente a llama.cpp ROCm en el mismo runner y con el mismo GGUF.
- Prototipado de asistentes conversacionales en entornos de desarrollo con hardware AMD: la instalación vía `lemonade pull` o `pipx install "hrx-loom[hf]==0.3.0"` permite levantar un endpoint de chat en pocos comandos.
- Integración en pipelines internos de generación de texto: al exponer una API estilo OpenAI, puede sustituir a otros backends en código existente sin cambiar el cliente, siempre que se respete el límite de una petición concurrente.
- Benchmarking de cuantización QAT en 4 bits: al ser un Q4_0 derivado de un modelo entrenado con QAT, sirve para medir en producción la pérdida de calidad y el rendimiento del formato de 4 bits frente a versiones de mayor precisión del mismo modelo.
- Investigación sobre empaquetado de modelos para runtimes específicos: el repositorio documenta el flujo `loom-port` → `.loom` → `loom-serve`, útil como referencia para portar otros GGUF a Loom.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S01-D04, límite de 85 W, Linux) el 2026-12-20, comparando Loom (servido con espera activa, `completion_spin_ns=4294967295`) frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts. Medianas de 3 sesiones:

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 25,7 | -10 % |
| Decode, contexto 2k | 24,5 | -4 % |
| Decode, contexto 32k | 17,1 | -27 % |
| Prefill, documento 1k | 882,9 | +21 % |
| Prefill, documento 2k | 893,8 | +14 % |
| Prefill, documento 8k | 799,3 | +4 % |
| Prefill, documento 16k | 676,5 | -2 % |
| Prefill, documento 32k | 515,7 | -9 % |
| 4 streams, decode agregado | No medido | No medido |
| Decodificación especulativa | No aplicable | No aplicable |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las comprobaciones de corrección del runtime (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la model card.

## Requisitos de hardware

- Hardware objetivo: GPU AMD Strix Halo con ROCm (`--device=amdgpu://...`); las mediciones se realizaron en runners AMD DevLab Dispatch con límite de 85 W.
- VRAM estimada: no disponible explícitamente; el GGUF es Q4_0 de un modelo de 12B y el repositorio ocupa 0,1 GB, pero no se publica el consumo de memoria del runtime.
- GPU recomendadas: Strix Halo (única plataforma validada en la información disponible); no se documentan resultados en A100, H100 ni RTX 4090.
- GPU de consumo: no disponible; el runtime Loom está orientado a `amdgpu` y no se menciona soporte para GPUs NVIDIA.
- Opciones de despliegue: `loom-serve` (requiere compilar desde el commit `85a695125d` de `loom-port` hasta que se publique una release de `hrx-loom` con esa revisión) y Lemonade (aunque la versión publicada todavía no puede servir estos programas). No se indica soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Opciones de ejecución: `--pool_backing=fixed` reserva el pool de memoria del preset de antemano; `completion_spin_ns=4294967295` activa la espera activa de completions en GPU (consume CPU mientras hay trabajo en vuelo) y es la configuración usada en las mediciones.
- Throughput estimado: 25,7 tok/s de decode en prompt corto y 882,9 tok/s de prefill en documentos de 1k tokens (ver tabla de benchmarks).
- Latencia: no disponible.

## Comparativa con modelos similares

| Aspecto | Este paquete (Loom, Gemma 4 12B QAT Q4_0) | llama.cpp ROCm b1412 con el mismo GGUF | Modelo base `lmstudio-community/gemma-4-12B-it-QAT-GGUF` |
|---|---|---|---|
| Parametros | 12B | 12B | 12B |
| Contexto | 40.960 tokens por petición | Configurado con `-c 65536` | No disponible en la información |
| Decode (prompt corto) | 25,7 tok/s | Hasta ~10 % más rápido | No disponible |
| Prefill (1k) | 882,9 tok/s | Hasta 21 % más lento | No disponible |
| Licencia | MIT | MIT (mismo checkpoint) | MIT |
| Formato | `.loom` + `model.json` | GGUF | GGUF |
| Estado | Runtime en borrador, requiere compilación manual | Release estable | Checkpoint publicado |
| Soporte multimodal | No (Loom no soporta imagen/audio) | No especificado | El modelo upstream sí soporta imagen y audio |

No se dispone de datos de otros modelos comparables de 12B en la información proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con `loom-port` `85a695125d` y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de corrección: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia", por lo que no hay verificación publicada de que las salidas coincidan con la referencia de llama.cpp.
- Capacidades multimodales deshabilitadas: aunque el modelo upstream acepta imagen y audio, Loom no los soporta en este paquete.
- Tool calling y razonamiento: no determinados; no se debe asumir su funcionamiento en producción sin validación previa.
- Concurrencia limitada a 1 petición simultánea y salida máxima de 4.096 tokens por respuesta según el preset.
- Rendimiento inferior a llama.cpp en decode con contexto largo (-27 % a 32k tokens) y en prefill de 32k (-9 %), según las mediciones del autor.
- Licencia MIT del paquete; no se detallan restricciones adicionales del modelo base Gemma 4 en la información disponible, por lo que conviene revisar los términos del modelo upstream antes de uso comercial.
- Sesgos conocidos y riesgo de alucinación: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe.
- El paquete tiene 150 descargas y 0 likes, y el autor es un borrador (`loom-draft`); no hay evidencia de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-gemma-4-12B-it-QAT-loom
- Modelo base GGUF: https://huggingface.co/lmstudio-community/gemma-4-12B-it-QAT-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch run 50580374599): https://github.com/loom-fun/loom-port/actions/runs/50580374599
- `info.json` con throughput y fuentes de medición: https://huggingface.co/loom-draft/lmstudio-community-gemma-4-12B-it-QAT-loom/blob/main/info.json
