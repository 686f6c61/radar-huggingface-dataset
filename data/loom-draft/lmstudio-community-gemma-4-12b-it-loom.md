# loom-draft/lmstudio-community-gemma-4-12B-it-loom

## Resumen

`loom-draft/lmstudio-community-gemma-4-12B-it-loom` es un paquete de despliegue para el runtime Loom de AMD (parte del ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF `gemma-4-12B-it-Q4_K_M.gguf` del repositorio `lmstudio-community/gemma-4-12B-it-GGUF`. No es un modelo nuevo ni un fine-tuning: los pesos son los del GGUF original, sin modificar, y lo que aporta el repositorio son los programas `.loom` y la tarjeta `model.json` generados con la herramienta `loom-port` (commit `85a695125d`, sin LLM en el bucle).

El interés del paquete es de infraestructura: permite servir Gemma 4 12B instruct en GPUs AMD Strix Halo con el motor Loom, exponiendo una API compatible con OpenAI (`/v1/chat/completions`) y midiendo rendimiento frente a llama.cpp ROCm. El autor reporta ganancias de hasta +50 % en prefill de documentos de 1k tokens y +9 % en decodificación con 2k de contexto, aunque con una pérdida del 19 % en decodificación a 32k de contexto.

Se trata de un paquete en estado de borrador ("draft runtime"): requiere compilar `loom-serve` desde el commit indicado, ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo. El repositorio ocupa 0,1 GB y tiene 107 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del GGUF base Gemma 4 12B instruct) |
| Parametros totales | 12B (según el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (límite configurado en el preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (única incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

La ficha corresponde a un artefacto de despliegue, no a un entrenamiento. Los pesos subyacentes son los del checkpoint `gemma-4-12B-it` en cuantización Q4_K_M publicado por `lmstudio-community`, del que este repositorio es un derivado directo (`base_model: lmstudio-community/gemma-4-12B-it-GGUF`). No se ha realizado ningún ajuste adicional: el paquete contiene los programas `.loom` generados por `loom-port` a partir del GGUF sin modificar.

La innovación técnica relevante está en el runtime, no en el modelo: Loom compila kernels específicos para AMD Strix Halo y sirve el GGUF con un pool de memoria de respaldo fijo (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`). El paquete se construyó contra ROCm/hrx-system `cffb8e5e85` con backports del runtime de `loom-port`. No hay datos sobre tokens de entrenamiento, composición del dataset ni fases de RLHF/DPO, porque no se entrenó ningún modelo aquí.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, suficiente para documentos largos y conversaciones multi-turno extensas.
- Límite de salida de 4.096 tokens por respuesta (ajuste `max_tokens` del preset).
- Concurrencia de 1 petición simultánea en la configuración publicada.
- Tool calling / function calling: no determinado ("not determined" en la model card).
- Razonamiento / modo thinking: no determinado.
- Decodificación especulativa: no aplicable (no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto).
- Entrada de imagen: no soportada por Loom, aunque el modelo original sí la tiene.
- Entrada y salida de audio: no soportadas por Loom, aunque el modelo original sí las tiene.
- Capacidades multilingües: no disponibles en la información del paquete.

## Casos de uso

- Servicio de chat local en GPUs AMD Strix Halo: el paquete permite levantar un endpoint compatible con OpenAI sin salir del ecosistema ROCm, útil para prototipos en hardware de consumo AMD donde CUDA no está disponible.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill de 568 tok/s a 32k, es viable resumir o extraer información de informes extensos en una sola pasada.
- Evaluación comparativa de motores de inferencia: el paquete incluye metodología y resultados frente a llama.cpp ROCm (`b1412`), lo que lo convierte en un banco de pruebas reproducible para medir el impacto de Loom en decodificación y prefill.
- Asistente conversacional de un solo usuario: con concurrencia de 1 y 4.096 tokens de salida, encaja en escenarios de escritorio o estación de trabajo individual, no en servicios multi-tenant.
- Integración en pipelines de desarrollo con Lemonade: el comando `lemonade pull loom-draft/lmstudio-community-gemma-4-12B-it-loom` permite incorporar el modelo a un entorno de desarrollo local gestionado por Lemonade, una vez que el runtime compatible esté disponible.
- Investigación sobre backends alternativos a llama.cpp en ROCm: útil para equipos que quieran validar la madurez de Loom antes de adoptarlo en producción, dado que el paquete incluye benchmarks y puertas de corrección documentadas.

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo a 85 W, comparado con llama.cpp ROCm `b1412` sobre el mismo GGUF, mismo runner y mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 27,7 | +4 % |
| Decode tok/s, contexto 2k | 26,4 | +9 % |
| Decode tok/s, contexto 32k | 18,0 | -19 % |
| Prefill tok/s, documento 1k | 1004,6 | +50 % |
| Prefill tok/s, documento 2k | 1029,7 | +43 % |
| Prefill tok/s, documento 8k | 913,6 | +29 % |
| Prefill tok/s, documento 16k | 758,4 | +17 % |
| Prefill tok/s, documento 32k | 568,1 | +5 % |
| 4 streams, decode agregado tok/s | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable |

Metodología: mediana de 3 sesiones, comparación sin ajuste fino en ninguno de los dos motores, llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Medido el 2026-12-20 en runner X2-LA05-S01-D04 con hrx-loom desde `loom-port 85a695125d`. No hay resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la información disponible; las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la model card.

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo (APU con memoria unificada); el paquete está diseñado específicamente para esta plataforma.
- VRAM estimada: no disponible de forma explícita; un GGUF Q4_K_M de 12B ocupa aproximadamente 7-8 GB de pesos, más el pool de memoria fijado por el preset de Loom.
- GPU recomendadas: AMD Strix Halo; no hay soporte documentado para NVIDIA, A100, H100 ni RTX 4090 en este paquete.
- Cabe en GPU de consumo: sí, en APUs AMD Strix Halo; no hay datos para GPUs de consumo NVIDIA.
- Opciones de despliegue: `loom-serve` (compilado desde `loom-port 85a695125d` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) o Lemonade (pendiente de que el runtime publicado incorpore la revisión).
- Latencia y throughput: ver tabla de benchmarks; 27,7 tok/s en decode con prompt corto y hasta 1029,7 tok/s en prefill de 2k.
- Limitaciones de concurrencia: 1 petición simultánea en el preset publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-12B-it-loom (este paquete) | 12B | 40.960 tokens | 27,7 tok/s decode, 1004,6 tok/s prefill (Strix Halo) | MIT | Hugging Face, requiere runtime draft |
| lmstudio-community/gemma-4-12B-it-GGUF | 12B | no disponible | no disponible | MIT | Hugging Face, GGUF estándar |
| llama.cpp ROCm `b1412` sobre el mismo GGUF | 12B | 65.536 configurados en el benchmark | 26,4 tok/s decode a 2k (referencia del benchmark) | MIT | Disponible |
| Gemma 4 12B instruct original (Google) | 12B | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es frente a llama.cpp ROCm, ya que es el motor de referencia usado por el autor. Frente al GGUF original de lmstudio-community, la diferencia es únicamente el runtime y el empaquetado, no los pesos.

## Limitaciones y advertencias

- Estado de borrador: el paquete requiere compilar `loom-serve` desde un commit concreto de `loom-port`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavía.
- Puertas de corrección sin evidencia: `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", por lo que no hay garantía documentada de que la salida coincida con la referencia de llama.cpp.
- Rendimiento inferior a llama.cpp en decodificación con contexto largo: -19 % a 32k tokens.
- Capacidades multimodales desactivadas: el modelo original soporta imagen y audio, pero Loom no.
- Tool calling y modo thinking sin determinar: no hay confirmación de que funcionen en este runtime.
- Concurrencia limitada a 1 petición: no apto para servicios multiusuario sin cambios en la configuración.
- Sin datos de sesgos, alucinación ni idiomas soportados en la información disponible.
- Licencia MIT declarada en el paquete, pero los pesos subyacentes provienen de Gemma 4, cuyos términos de uso pueden imponer condiciones adicionales no reflejadas en la etiqueta MIT del repositorio.
- El repositorio tiene 107 descargas y 0 likes: adopción muy baja, sin validación comunitaria.
- Los benchmarks se midieron en runners concretos de AMD DevLab y el propio autor advierte que los runners varían entre sesiones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-gemma-4-12B-it-loom
- Modelo base GGUF: https://huggingface.co/lmstudio-community/gemma-4-12B-it-GGUF
- Herramienta loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark en DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50579520787
- Archivo de métricas: `info.json` dentro del repositorio
