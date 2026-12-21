# loom-draft/Qwen-Qwen3-VL-8B-Instruct-loom

## Resumen

Qwen-Qwen3-VL-8B-Instruct-loom es un paquete de despliegue en formato Loom (`.loom` más una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar Qwen/Qwen3-VL-8B-Instruct-GGUF (concretamente `Qwen3VL-8B-Instruct-Q4_K_M.gguf`). Lo publica el usuario loom-draft y lo produce la herramienta `loom-port` del ecosistema Loom, orientado a servir modelos en GPUs AMD mediante la pila ROCm/hrx-system. No es un modelo nuevo ni un fine-tuning: los pesos son los del Qwen3-VL-8B-Instruct original en cuantización Q4_K_M, recompilados como programas Loom.

El interés del paquete es de infraestructura más que de modelado: permite ejecutar el modelo con `loom-serve` o con Lemonade sobre hardware AMD Strix Halo, con una API compatible con OpenAI (`/v1/chat/completions`). El autor publica mediciones comparativas frente a llama.cpp ROCm en el mismo runner y el mismo GGUF, con resultados cercanos en decodificación y peores en prefill.

Se trata de una publicación en estado de borrador ("draft runtime"): el autor advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servir estos programas y que es necesario compilar `loom-serve` desde un commit concreto de `loom-port`. El repositorio tiene 121 descargas, 0 likes y un tamaño de 0,0 GB en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), según el modelo base; no se detalla en la información proporcionada |
| Parametros totales | 8B (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom); el GGUF base se ejecuta con `-c 65536` en la comparativa con llama.cpp |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom distribuye el preset derivado de esa cuantización |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (`Qwen3VL-8B-Instruct-Q4_K_M.gguf`), empaquetado como programas `.loom` + `model.json` |
| Modelo base | Qwen/Qwen3-VL-8B-Instruct-GGUF |
| Backend de ejecución | Loom (hrx-loom / loom-serve) sobre ROCm, dispositivo amdgpu |
| Concurrencia | 1 petición concurrente |
| Máximo de tokens de salida | 4.096 (preset `max_tokens`) |

## Arquitectura y entrenamiento

El paquete no introduce cambios en los pesos: el autor indica explícitamente que se parte del checkpoint GGUF "unmodified" Qwen3-VL-8B-Instruct en Q4_K_M y que la generación se hace con `loom-port` (el generador, sin LLM en el bucle). Por tanto, la arquitectura, los datos de entrenamiento, el proceso de alineación y cualquier innovación técnica del modelo (visión, etiquetas think, etc.) corresponden al Qwen3-VL-8B-Instruct de Qwen y no se detallan en la información proporcionada.

Lo específico de este paquete es la capa de ejecución: los programas `.loom` se compilaron con loom-port `85a695125d` contra ROCm/hrx-system `cffb8e5e85`, con backports del runtime de loom-port. El preset recomienda `completion_spin_ns=4294967295` (espera activa de las finalizaciones de GPU, con consumo de CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elástico). Las mediciones del autor se hicieron con esa configuración.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición en el preset Loom.
- Concurrencia limitada a 1 petición simultánea.
- Límite de salida de 4.096 tokens por defecto.
- Tool calling: estado "no determinado" según la tabla de características del autor.
- Razonamiento / thinking: marcado como "no aplicable" en el paquete Loom (no se expone modo de razonamiento).
- Razonamiento con esfuerzo configurable: no aplicable.
- Decodificación especulativa: no aplicable (no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream Qwen3-VL sí la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo: no determinado en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Servicio local de chat en GPU AMD: desplegar el modelo con `loom-serve` o Lemonade sobre Strix Halo y exponer un endpoint `/v1/chat/completions` para aplicaciones internas, aprovechando la compatibilidad con el formato OpenAI para no reescribir clientes.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por petición, el modelo puede resumir o responder preguntas sobre documentos extensos en un entorno sin GPU NVIDIA; hay que tener en cuenta que el prefill cae a 108,3 tok/s en documentos de 32k, por lo que la latencia inicial será alta.
- Evaluación de la pila Loom frente a llama.cpp ROCm: el paquete incluye metodología y cifras comparativas en el mismo runner, por lo que sirve como banco de pruebas reproducible para medir decodificación y prefill en hardware AMD.
- Prototipado de asistentes conversacionales de un solo usuario: con 1 petición concurrente y 43,7 tok/s de decodificación en prompt corto, es adecuado para uso interactivo individual, no para atención al cliente con múltiples sesiones simultáneas.
- Integración en pipelines de generación de texto por lotes: para tareas de resumen o clasificación de documentos de hasta 2k tokens, el prefill de 938,5 tok/s y la decodificación de 40,9 tok/s permiten procesar colas secuenciales en local.
- Investigación de formatos de despliegue alternativos: útil para quienes estudian el formato `.loom`, la generación de kernels con loom-port o la portabilidad de GGUF a runtimes ROCm, dado que el autor documenta el commit exacto y el comando de compilación.

## Benchmarks y rendimiento

El autor publica una comparativa de rendimiento frente a llama.cpp ROCm `llamacpp-rocm/b1412` en runners AMD DevLab Dispatch Strix Halo a 85 W, con el mismo GGUF, el mismo runner y los mismos prompts. Valores: mediana de 3 sesiones. llama.cpp se ejecutó con `-ngl 99 -cram 0 -c 65536 -np 1`.

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 43,7 | +4 % | no calculado |
| Decode tok/s, contexto 2k | 40,9 | +2 % | no calculado |
| Decode tok/s, contexto 32k | 21,4 | -5 % | no calculado |
| Prefill tok/s, documento 1k | 1148,9 | -4 % | no calculado |
| Prefill tok/s, documento 2k | 938,5 | -23 % | no calculado |
| Prefill tok/s, documento 8k | 405,8 | -62 % | no calculado |
| Prefill tok/s, documento 16k | 221,6 | -76 % | no calculado |
| Prefill tok/s, documento 32k | 108,3 | -85 % | no calculado |
| 4 streams, decode agregado | no medido | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable | no aplicable |

Un margen dentro de ±3 % se considera empate según la metodología del autor. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con cuantización Q4_K_M y 8B de parámetros, el peso ronda los 5 GB, pero la información proporcionada no da una cifra de VRAM total del preset.
- GPU objetivo: AMD Strix Halo (dispositivo `amdgpu://`), medido en runners AMD DevLab Dispatch a 85 W de límite de potencia.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que se sirve sobre ROCm/hrx-system.
- Cabe en GPU de consumo: no disponible; el único hardware documentado es Strix Halo (APU con memoria unificada).
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o compilado desde loom-port `85a695125d`) y Lemonade (`lemonade pull loom-draft/Qwen-Qwen3-VL-8B-Instruct-loom`). El autor advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aún no pueden servir estos programas.
- Latencia y throughput: decodificación de 43,7 tok/s con prompt corto, 40,9 tok/s a 2k de contexto y 21,4 tok/s a 32k; prefill de 1148,9 tok/s (1k), 938,5 tok/s (2k), 405,8 tok/s (8k), 221,6 tok/s (16k) y 108,3 tok/s (32k).
- Concurrencia: 1 petición simultánea en el preset.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/Qwen-Qwen3-VL-8B-Instruct-loom | 8B (Q4_K_M) | 40.960 tokens (preset) | 43,7 tok/s decode corto; 108,3 tok/s prefill 32k (Strix Halo, 85 W) | MIT | Hugging Face, runtime Loom en borrador |
| Qwen/Qwen3-VL-8B-Instruct-GGUF (base) | 8B (GGUF) | hasta 65.536 en llama.cpp según la comparativa | Referencia de la comparativa: Loom queda entre +4 % y -85 % según la métrica | MIT (según el paquete) | Hugging Face |
| llama.cpp ROCm `b1412` sobre el mismo GGUF | 8B (Q4_K_M) | 65.536 (`-c 65536`) | Mejor prefill que Loom en documentos de 2k a 32k; decodificación similar (±5 %) | MIT (del modelo) | Disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con loom-port `85a695125d` contra hrx-system `cffb8e5e85`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavía y hay que compilar `loom-serve` desde ese commit.
- Sin soporte de imagen en Loom: aunque el modelo upstream Qwen3-VL es multimodal, el paquete Loom no admite entrada de imagen.
- Concurrencia de 1 petición: no apto para cargas con múltiples usuarios simultáneos sin escalado externo.
- Prefill degradado en contextos largos: el margen frente a llama.cpp empeora hasta -85 % en documentos de 32k, lo que penaliza tareas de lectura de documentos extensos.
- Sin decodificación especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto.
- Tool calling y muestreo sin determinar: la tabla de características del autor los marca como "no determinado".
- Correctitud sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", por lo que no hay validación publicada de que los kernels generados coincidan con la implementación de referencia.
- Hardware restringido: solo documentado en AMD Strix Halo con ROCm; no hay datos para otras GPU.
- Sesgos y riesgo de alucinación: no disponibles en la información proporcionada; son los heredados del modelo base Qwen3-VL-8B-Instruct.
- Licencia MIT según la etiqueta del repositorio; conviene verificar las condiciones del modelo base antes de uso comercial en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen3-VL-8B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50635987114
