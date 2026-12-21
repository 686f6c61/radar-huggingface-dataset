# loom-draft/JonathanColetti-Qwen3.8-27B-Uncensored-loom

## Resumen

`loom-draft/JonathanColetti-Qwen3.8-27B-Uncensored-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `Qwen3.8-27B-Uncensored-Q4_K_M.gguf`, publicado originalmente por JonathanColetti. No es un modelo entrenado por loom-draft, sino una conversión de formato generada con la herramienta `loom-port` (sin LLM en el bucle) para ejecutar el modelo sobre GPUs AMD mediante el runtime ROCm `hrx-system`.

El interés del repositorio es de infraestructura más que de modelado: ofrece una ruta de inferencia alternativa a llama.cpp sobre hardware AMD Strix Halo (APUs con memoria unificada), con un servidor compatible con la API de OpenAI (`/v1/chat/completions`) y mediciones de rendimiento publicadas frente a llama.cpp ROCm. El modelo subyacente es un Qwen3.8 de 27B en cuantización Q4_K_M, con una ventana de contexto configurada de 40.960 tokens por petición.

Es relevante ahora porque documenta una implementación temprana de un runtime de inferencia para GPUs AMD que compite en velocidad de prefill con llama.cpp y porque el paquete se publica como borrador (draft runtime), con advertencias explícitas sobre compatibilidad y ausencia de evidencias de corrección numérica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8 de 27B; detalles de arquitectura no incluidos en la información proporcionada) |
| Parametros totales | 27B (según el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom); el GGUF base se ejecuta con `-c 65536` en las pruebas con llama.cpp |
| Tipos de cuantizacion | Q4_K_M (única cuantización empaquetada en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) y paquete Loom (`.loom` + `model.json`) |
| Tamano del repositorio | 0.0 GB (según metadatos de Hugging Face) |
| Modelo base | JonathanColetti/Qwen3.8-27B-Uncensored-GGUF |
| Runtime objetivo | hrx-loom 0.3.0 / loom-serve (ROCm, AMD Strix Halo) |
| Tokens máximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, el proceso de entrenamiento, la composición del dataset ni el uso de RLHF o DPO del modelo base Qwen3.8-27B-Uncensored. La información proporcionada solo identifica que se trata de un checkpoint de 27B en formato GGUF cuantizado a Q4_K_M y que el nombre indica una variante "uncensored" del modelo Qwen3.8, presumiblemente con ajuste fino para reducir rechazos, aunque no se documenta el método.

La contribución técnica del repositorio es el paquete Loom: un conjunto de programas `.loom` generados automáticamente por `loom-port` (commit `85a695125d`) contra el runtime `hrx-system` (commit `cffb8e5e85`), con backports de runtime propios. El servidor `loom-serve` expone una API compatible con OpenAI y permite dos ajustes relevantes de ejecución: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva por adelantado el pool de memoria del preset en lugar de crecimiento elástico). No se documenta decodificación especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto, por lo que la fila correspondiente figura como "no aplicable".

## Capacidades

- Generación de texto conversacional mediante API estilo OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por petición, suficiente para documentos largos y conversaciones multi-turno extensas.
- Límite de 4.096 tokens de salida por respuesta según el preset.
- Tool calling: estado "no determinado" en la documentación del paquete.
- Razonamiento / modo thinking: estado "no determinado"; no se confirma el manejo de etiquetas think.
- Esfuerzo de razonamiento (reasoning effort): estado "no determinado".
- Muestreo (sampling): estado "no determinado" en la tabla de características.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la soporta según la model card.
- Entrada/salida de audio: no aplicable.
- Decodificación especulativa: no aplicable (sin drafter ni cabeza MTP).
- Concurrencia: 1 petición simultánea.

## Casos de uso

- Evaluación de runtimes de inferencia en AMD: el paquete sirve para comparar Loom frente a llama.cpp ROCm sobre el mismo GGUF y el mismo hardware (Strix Halo a 85 W), con métricas de decode y prefill ya publicadas como referencia.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill de 487,7 tok/s en documentos de 1k y 508,0 tok/s en 2k, el modelo es adecuado para resumir o extraer información de documentos de decenas de miles de tokens en una APU AMD sin GPU discreta.
- Asistente conversacional privado en hardware de escritorio: el despliegue con `loom-serve` o Lemonade permite servir un chat compatible con OpenAI en una máquina con Strix Halo, sin depender de servicios en la nube.
- Integración en pipelines que ya hablan la API de OpenAI: al exponer `/v1/chat/completions`, se puede sustituir el endpoint por `http://127.0.0.1:8080` en clientes existentes sin reescribir el código de integración.
- Experimentación con modelos "uncensored": para investigadores que estudian el comportamiento de variantes sin filtros de rechazo, el paquete ofrece una vía de ejecución reproducible sobre ROCm.
- Benchmarking de kernels generados: el repositorio incluye puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) pensadas para validar los kernels generados por loom-port frente a implementaciones de referencia, lo que lo convierte en un banco de pruebas para desarrolladores de compiladores y runtimes.
- Prototipado de servidores de inferencia de un solo stream: con concurrencia de 1 petición y 4.096 tokens de salida, encaja en escenarios de uso interactivo individual más que en servicios multiusuario.

## Benchmarks y rendimiento

Las mediciones publicadas comparan Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) con el mismo GGUF, el mismo runner AMD DevLab Dispatch Strix Halo y los mismos prompts, a 85 W de límite de potencia. Los valores son la mediana de 3 sesiones; un margen dentro de ±3 % se considera empate.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 13,5 | +2 % |
| Decode tok/s, contexto 2k | 13,2 | +1 % |
| Decode tok/s, contexto 32k | 11,0 | -4 % |
| Prefill tok/s, documento 1k | 487,7 | +43 % |
| Prefill tok/s, documento 2k | 508,0 | +45 % |
| Prefill tok/s, documento 8k | 504,8 | +43 % |
| Prefill tok/s, documento 16k | 426,2 | +25 % |
| Prefill tok/s, documento 32k | 301,1 | -4 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable |

Notas de metodología: llama.cpp se ejecutó con `-ngl 99 -cram 0 -c 65536 -np 1` y valores por defecto del build; Loom se sirvió con el preset del paquete y espera activa. Las mediciones se realizaron el 2026-12-20 en un runner AMD Strix Halo (X2-LA03-S02-D01) bajo Linux, con `loom-serve` de loom-port `85a695125d` y hrx-system `cffb8e5`. El techo roofline no se calculó. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 27B parámetros en Q4_K_M se espera un peso en torno a 16-17 GB, pero la cifra no aparece en la documentación proporcionada.
- GPU objetivo documentada: AMD Strix Halo (APU con memoria unificada), en runners AMD DevLab Dispatch a 85 W.
- GPU recomendadas: no se listan modelos concretos (A100, H100, RTX 4090, etc.) en la información disponible; el runtime es específico de ROCm/AMD (`--device=amdgpu://`).
- Compatibilidad con GPU de consumo: no confirmada; el paquete está orientado a Strix Halo y no se documenta soporte para GPUs NVIDIA ni para GPUs AMD discretas.
- Opciones de despliegue: Lemonade (`lemonade pull loom-draft/JonathanColetti-Qwen3.8-27B-Uncensored-loom`) y `loom-serve` instalado con `pipx install "hrx-loom[hf]==0.3.0"`. La model card advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit de loom-port indicado.
- Latencia y throughput: decode de 13,5 tok/s en prompt corto y 11,0 tok/s a 32k de contexto; prefill de hasta 508 tok/s en documentos de 2k, cayendo a 301,1 tok/s a 32k.
- Concurrencia: 1 petición simultánea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JonathanColetti-Qwen3.8-27B-Uncensored-loom (este) | 27B | 40.960 tokens (preset Loom) | Decode 13,5 tok/s, prefill 508 tok/s en Strix Halo (Q4_K_M) | MIT | Hugging Face, requiere build específico de loom-serve |
| JonathanColetti/Qwen3.8-27B-Uncensored-GGUF | 27B | 65.536 tokens con `-c 65536` en las pruebas | Referencia de comparación: hasta 45 % más lento en prefill, ligeramente más rápido en decode a 32k | no disponible en la información proporcionada | Hugging Face, GGUF estándar |
| llama.cpp ROCm b1412 (runtime, no modelo) | no aplica | 65.536 tokens configurados | Base de comparación en todas las filas de la tabla de rendimiento | no disponible | Disponible como build ROCm |

No se dispone de datos de otros modelos de 27B comparables (por ejemplo, variantes de Qwen de tamaño similar) en la información proporcionada, por lo que la comparativa se limita al checkpoint base y al runtime de referencia.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas provienen de loom-port `85a695125d` y no pueden servirse con hrx-loom 0.3.0 publicado ni con Lemonade; es obligatorio compilar `loom-serve` desde ese commit con Bazel.
- Sin evidencias de corrección numérica: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia", de modo que no está verificado que los kernels generados reproduzcan los log-probs ni los tokens greedy de la referencia de llama.cpp.
- Capacidades sin determinar: tool calling, razonamiento, esfuerzo de razonamiento y muestreo aparecen como "no determinado"; no deben asumirse en producción.
- Sin soporte de imagen: aunque el modelo upstream tiene capacidad de visión, Loom no la soporta.
- Concurrencia limitada a 1 petición y salida máxima de 4.096 tokens, lo que restringe el uso en servicios multiusuario.
- El modelo base es una variante "uncensored": cabe esperar una menor tasa de rechazo ante peticiones sensibles y, por tanto, mayor riesgo de generar contenido inapropiado; no se documentan evaluaciones de seguridad.
- Sesgos y alucinaciones: no se han publicado análisis de sesgo ni tasas de alucinación en la información disponible.
- Idiomas soportados no documentados; no se puede garantizar el rendimiento multilingüe.
- El repositorio ocupa 0.0 GB según Hugging Face, lo que sugiere que los pesos no están alojados aquí y se descargan del checkpoint base; conviene verificar la integridad de la descarga.
- Licencia MIT declarada en el paquete, pero la licencia del checkpoint base no se detalla en la información proporcionada; conviene comprobarla antes de uso comercial.
- El rendimiento medido corresponde a un runner concreto (Strix Halo a 85 W) y los propios autores indican que los runners varían entre sesiones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/JonathanColetti-Qwen3.8-27B-Uncensored-loom
- Checkpoint base: https://huggingface.co/JonathanColetti/Qwen3.8-27B-Uncensored-GGUF
- Runtime hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de referencia de DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50571344418
