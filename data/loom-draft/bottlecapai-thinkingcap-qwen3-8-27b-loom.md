# loom-draft/bottlecapai-ThinkingCap-Qwen3.8-27B-loom

## Resumen

ThinkingCap-Qwen3.8-27B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `bottlecapai/ThinkingCap-Qwen3.8-27B-GGUF`, en su variante cuantizada Q4_K_M. El paquete lo publica el usuario `loom-draft` y se ha producido automáticamente con la herramienta `loom-port` (commit `40c6eb6cf9`), sin ningún LLM en el bucle de generación, contra la revisión `4804a0259e` de `ROCm/hrx-system`.

El modelo subyacente es un Qwen3.8 de 27.000 millones de parámetros afinado por `bottlecapai` y orientado a razonamiento (etiquetas think). El paquete Loom está dirigido específicamente a aceleradores AMD Strix Halo (APU con memoria unificada) y expone una API compatible con OpenAI en `/v1/chat/completions`, con una ventana de 40.960 tokens por petición y un máximo de 4.096 tokens de salida.

Su relevancia es de nicho pero concreta: permite ejecutar un modelo de 27B en cuantización Q4_K_M sobre hardware AMD Strix Halo mediante el runtime `hrx-loom`, con mediciones públicas comparadas frente a llama.cpp ROCm. Es un paquete en estado de borrador ("draft runtime"): requiere compilar `loom-serve` desde el commit indicado, ya que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen3.8; el paquete no detalla la arquitectura interna) |
| Parametros totales | 27B (según el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (contexto servido por el preset Loom); el GGUF se ejecuta en llama.cpp con `-c 65536` en el benchmark |
| Tipos de cuantizacion | Q4_K_M (única incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programa `.loom` + `model.json` |
| Pipeline declarado | image-text-to-text (heredado del modelo base; Loom no soporta entrada de imagen) |
| Concurrencia | 1 petición concurrente |
| Max output tokens | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |
| Decodificación especulativa | no aplicable (sin cabeza MTP en el GGUF ni drafter publicado para este modelo) |
| Tamaño del repo | 0,0 GB (según metadatos de Hugging Face) |

## Arquitectura y entrenamiento

El paquete no documenta la arquitectura del modelo subyacente; se limita a referenciar el GGUF `ThinkingCap-Qwen3.8-27B-Q4_K_M.gguf` de `bottlecapai/ThinkingCap-Qwen3.8-27B-GGUF`. Por el nombre y la familia, se trata de un transformer de la línea Qwen3.8 con 27.000 millones de parámetros, afinado por `bottlecapai` con un enfoque de razonamiento ("ThinkingCap", etiquetas think). No hay información disponible sobre número de tokens de entrenamiento, composición del dataset, ni si se aplicó RLHF, DPO u otra etapa de alineamiento.

La innovación técnica relevante de este repositorio no está en el modelo sino en el runtime: `loom-port` traduce el GGUF a programas `.loom` ejecutables sobre `hrx-system`, un runtime de ROCm para GPUs AMD. El paquete incluye ajustes de ejecución concretos: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elástico). El benchmark se realizó en runners AMD DevLab Dispatch Strix Halo con límite de potencia de 85 W.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento y modo "thinking": el modelo base está orientado a razonamiento con etiquetas think, pero el paquete marca el soporte como "not determined" (no verificado en este runtime).
- Tool calling / function calling: estado "not determined"; no hay evidencia de que el preset Loom lo exponga.
- Razonamiento multi-paso y agentes: no determinado.
- Capacidades multilingües: no disponible (el campo de idiomas del repo está vacío).
- Entrada de imagen: no soportada por Loom, aunque el modelo base sí la tiene (el pipeline declarado es image-text-to-text).
- Entrada/salida de audio: no determinado.
- Contexto largo: 40.960 tokens por petición, con 1 petición concurrente.
- Decodificación especulativa: no aplicable en este modelo.

## Casos de uso

- Asistente conversacional local sobre Strix Halo: el paquete expone `/v1/chat/completions` con 40.960 tokens de contexto, suficiente para sesiones multi-turno largas en una APU AMD con memoria unificada, sin depender de servicios en la nube.
- Procesado de documentos extensos en local: con 40.960 tokens de ventana por petición se pueden ingerir informes, contratos o expedientes de decenas de miles de palabras y hacer preguntas sobre ellos en un equipo de escritorio con GPU AMD.
- Razonamiento asistido en entornos con requisitos de privacidad: al ejecutarse íntegramente en hardware local con licencia MIT, encaja en flujos donde los datos no pueden salir de la organización (análisis jurídico interno, borradores técnicos, revisión de código propietario).
- Evaluación de runtimes alternativos a llama.cpp: el paquete incluye métricas reproducibles (decode y prefill a 1k, 2k, 8k, 16k y 32k) frente a llama.cpp ROCm `b1408`, lo que lo convierte en un banco de pruebas para comparar motores de inferencia en Strix Halo.
- Integración en Lemonade o clientes OpenAI-compatibles: al seguir el esquema OpenAI, puede conectarse a cualquier cliente que apunte a `http://127.0.0.1:8080/v1`, siempre que se use la versión de `loom-serve` compilada desde el commit indicado.
- Prototipado de agentes con razonamiento: el modelo base incorpora modo thinking; una vez verificado el soporte en Loom (actualmente "not determined"), serviría para tareas de planificación y resolución de problemas en local.
- Benchmarking de cuantización Q4_K_M en 27B: útil para medir la pérdida de calidad y el rendimiento de Q4_K_M en un modelo de razonamiento de 27B sobre memoria unificada.

## Benchmarks y rendimiento

Rendimiento del paquete Loom frente a llama.cpp ROCm `b1408` con el mismo GGUF, mismo runner AMD DevLab Dispatch Strix Halo (85 W), mediana de 3 sesiones:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 10,0 | -21 % |
| Decode tok/s, contexto 2k | 9,9 | -21 % |
| Decode tok/s, contexto 32k | 8,6 | -23 % |
| Prefill tok/s, documento 1k | 288,9 | -14 % |
| Prefill tok/s, documento 2k | 292,1 | -16 % |
| Prefill tok/s, documento 8k | 282,2 | -19 % |
| Prefill tok/s, documento 16k | 266,7 | -21 % |
| Prefill tok/s, documento 32k | 238,5 | -24 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence" en la model card.

## Requisitos de hardware

- VRAM/memoria: no se indica cifra explícita. Un GGUF Q4_K_M de 27B ocupa del orden de 15-17 GB de pesos; en Strix Halo se ejecuta sobre memoria unificada, no sobre VRAM dedicada.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), según los runners AMD DevLab Dispatch usados en el benchmark.
- GPU recomendadas: no disponible para otras plataformas; el paquete está generado contra `ROCm/hrx-system` y `--device=amdgpu://`, por lo que el soporte fuera de AMD no está documentado.
- Cabe en GPU de consumo: sí, en el sentido de que Strix Halo es hardware de consumo/prosumer con memoria unificada; no hay datos para RTX 4090, A100 o H100.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o compilado desde el commit `40c6eb6cf9` de `loom-port`, obligatorio para este paquete), `loom-fetch` para descarga, Lemonade vía `lemonade pull` (todavía no puede servirlo según la model card), y llama.cpp ROCm como referencia comparativa.
- Latencia y throughput: decode de 8,6-10,0 tok/s según longitud de contexto; prefill de 238,5-292,1 tok/s según tamaño del documento; 1 petición concurrente.
- Nota de ejecución: con `completion_spin_ns=4294967295` se consume CPU en espera activa; `--pool_backing=fixed` reserva el pool de memoria de antemano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime | Rendimiento observado |
|---|---|---|---|---|---|
| ThinkingCap-Qwen3.8-27B-loom (este) | 27B | 40.960 tokens por petición | MIT | hrx-loom / loom-serve (AMD) | 10,0 tok/s decode corto; 288,9 tok/s prefill 1k |
| ThinkingCap-Qwen3.8-27B-GGUF (base) | 27B | 65.536 en llama.cpp (`-c 65536`) | MIT | llama.cpp ROCm `b1408` | ~21-24 % más rápido que Loom en todas las filas medidas |
| llama.cpp ROCm (mismo GGUF) | 27B | 65.536 | MIT | llama.cpp | Referencia del benchmark |
| Otros modelos de 27B de la familia Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa disponible es únicamente contra llama.cpp ROCm con el mismo checkpoint; no hay datos de otros modelos de 27B en la información proporcionada.

## Limitaciones y advertencias

- Estado de borrador: los programas se generaron con `loom-port` `40c6eb6cf9` contra `ROCm/hrx-system` `4804a0259e`; `hrx-loom` 0.3.0 publicado y Lemonade no pueden servirlos todavía. Es necesario compilar `loom-serve` desde ese commit.
- Rendimiento inferior a llama.cpp: entre un 14 % y un 24 % por debajo en todas las métricas medidas (decode y prefill), según el propio benchmark del autor.
- Sin evidencia de corrección: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence"; no hay verificación publicada de que la salida coincida con la referencia de llama.cpp.
- Capacidades sin determinar: tool calling, razonamiento/thinking, esfuerzo de razonamiento, audio y muestreo están marcados como "not determined".
- Sin entrada de imagen: el modelo base la soporta, pero Loom no.
- Concurrencia limitada a 1 petición simultánea; máximo de 4.096 tokens de salida por petición.
- Contexto servido de 40.960 tokens, inferior a los 65.536 usados en llama.cpp en el benchmark.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe sin verificación.
- Riesgo de alucinación y sesgos: no hay información específica publicada en el repositorio; son los del modelo base `bottlecapai/ThinkingCap-Qwen3.8-27B-GGUF`, no evaluados aquí.
- Licencia MIT: permite uso comercial, pero el paquete depende de componentes (`hrx-loom`, `loom-port`, ROCm) cuyas condiciones deben revisarse por separado.
- Hardware restringido: orientado a AMD Strix Halo con ROCm; no hay soporte documentado para NVIDIA ni para otras GPUs AMD.
- Repositorio con 7 descargas y 0 likes: ecosistema muy incipiente, sin validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bottlecapai-ThinkingCap-Qwen3.8-27B-loom
- Modelo base GGUF: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-27B-GGUF
- Runtime hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalación): https://lemonade-server.ai/docs/guide/install/
- Ejecución del benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/49463819813
