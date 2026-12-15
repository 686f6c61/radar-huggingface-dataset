# munekazu/Qwen3.8-Flash-Next-FITQ-4.50bpw-CMP170HX-A100-80GB

## Resumen

Qwen3.8-Flash-Next-FITQ-4.50bpw-CMP170HX-A100-80GB es una cuantización de precisión mixta a 4,50 bits por peso (bpw) del modelo multimodal Qwen/Qwen3.8-Flash-Next, publicada por el usuario munekazu mediante el formato FITQ v1.0.1. El objetivo declarado es conservar la máxima fidelidad de distribución respecto a BF16 mientras se mantiene un contexto completo de 262.144 tokens con caché KV en fp8, decodificación especulativa DFlash2 y visión en una única GPU Ampere de 80 GB (probada en una NVIDIA CMP 170HX desbloqueada y, según el autor, compatible con A100 80GB por compartir arquitectura GA100).

El modelo base es un MoE con capacidades de visión y pipeline image-text-to-text, orientado a conversación, razonamiento, código y tool calling. La cuantización ocupa 124,92 GB en disco y 72,34 GiB en GPU (incluyendo el drafter DFlash2 y la torre de visión), dejando 4,9 GiB para caché KV, suficiente para un flujo de 262.144 tokens (4,40 GiB) o dos flujos de ~135K.

Es relevante porque demuestra que un MoE multimodal de gran tamaño puede servirse con contexto de 262K en hardware de gama profesional antigua (Ampere) sin degradación apreciable de perplejidad (ΔPPL entre +0,04% y +0,44% en ocho idiomas), lo que reduce barreras de despliegue frente a alternativas que exigen H100 o múltiples GPUs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text) con visión y decodificación especulativa DFlash2; arquitectura exacta del base no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE confirmado por tags, sin cifra) |
| Longitud de contexto | 262.144 tokens (1 flujo con KV fp8 en 80 GB; 2 flujos de ~135K) |
| Tipos de cuantizacion | FITQ v1.0.1, precisión mixta a 4,50 bpw; activaciones a8; caché KV fp8 |
| Idiomas soportados | no disponible oficialmente; evaluado en inglés, japonés, chino, coreano, ruso, alemán y francés |
| Licencia | qwen-community-1.0 (etiquetada como "other") |
| Formato de pesos | `model.fitq` (formato propietario FITQ), 124.916.358.528 bytes |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con torre de visión y pipeline image-text-to-text. La cuantización aplica FITQ v1.0.1 con precisión mixta a 4,50 bpw, activaciones a8 y caché KV en fp8. Se omite el bloque MTP integrado (`--mtp omit`) para ahorrar espacio en disco y presupuesto de conversión, ya que se empareja con el drafter independiente DFlash2 para decodificación especulativa.

El autor reporta que la calibración y la evaluación no se solapan, y que la fidelidad se mide contra BF16 con `fitq eval` sobre 2.048 tokens por fila puntuando todos los tokens. No se dispone de datos sobre el número de tokens de entrenamiento del base, composición del dataset ni si hubo RLHF/DPO. Una tabla n-gram de ~48 GiB permanece en SSD vía mmap (`TF_FLASHNEXT_PLE_HOLD=mapped` con el parche 0011), lo que reduce el uso de RAM del host a 16–32 GB.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento y matemáticas: GSM8K 294/300 en las pruebas del autor.
- Generación de código: HumanEval 160/164 y HumanEval+ 156/164.
- Capacidades multimodales de visión (pipeline image-text-to-text, torre de visión incluida en el footprint).
- Tool calling y function calling (prueba de humo superada, 6/6).
- Salida estructurada con JSON schema (prueba de humo superada).
- Modo de razonamiento con etiquetas think (prueba de humo superada).
- Multilingüe: evaluado en inglés, japonés, chino, coreano, ruso, alemán y francés; test de mezcla de idiomas 4/41 (menor es mejor).
- Decodificación especulativa con drafter DFlash2 independiente.

## Casos de uso

- Análisis de documentos largos con visión: el modelo puede procesar hasta 262.144 tokens en un único flujo, incluyendo imágenes, lo que permite resumir contratos, informes o expedientes completos con sus figuras en una sola pasada.
- Generación de código en producción: con HumanEval 160/164 y soporte de tool calling y JSON schema, puede integrarse en pipelines de CI/CD para autocompletar, revisar parches o generar tests con salida estructurada.
- Agentes multi-paso: el soporte de function calling y contexto largo permite mantener estado de conversación y llamadas a herramientas durante tareas extensas sin truncar el historial.
- Atención al cliente multilingüe: el buen rendimiento de mezcla de idiomas (4/41) y la fidelidad en siete idiomas lo hacen adecuado para conversaciones multi-turno con usuarios de distintos idiomas.
- Asistente de razonamiento matemático: GSM8K 294/300 indica capacidad sólida para problemas aritméticos de varios pasos, útil en tutoría o validación de cálculos.
- Despliegue en hardware Ampere existente: al caber en una sola GPU de 80 GB con 262K de contexto, permite servir el modelo en infraestructura A100/CMP 170HX ya instalada sin migrar a H100.
- Procesamiento de código y documentación técnica: la fidelidad en Python (KL 0,01187, Top-1 98,61%) lo hace apto para tareas de análisis estático asistido y generación de documentación.

## Benchmarks y rendimiento

Datos publicados por el autor (1× CMP 170HX / A100 80GB):

| Metrica | EXL3 ~3.50 bpw (64 GB) | FITQ 3.90 bpw | FITQ 4.20 bpw | FITQ 4.50 bpw (este repo) |
|---|---:|---:|---:|---:|
| VRAM objetivo / flujos KV 8-bit a 262K | 64 GB / 1 | 80 GB / 2 | 80 GB / 2 | 80 GB / 1 |
| Prefill 16K (tok/s) | 2.813 | 5.459 | 5.004 | 4.673 |
| Decode — código (tok/s) | 120 | 274 | 262,8 | 258,7 |
| Decode — prosa (tok/s) | 96 | 194 | 176,6 | 178,4 |
| HumanEval / HumanEval+ (/164) | 155 / 150 | 158 / 155 | 160 / 154 | 160 / 156 |
| GSM8K (/300) | 293 | 293 | 294 | 294 |
| Mezcla multilingüe (/41, menor mejor) | 6 / 41 | 5 / 41 | 4 / 41 | 4 / 41 |

Fidelidad de distribución frente a BF16 (`fitq eval`, 2.048 tok/fila, activaciones a8):

| Dataset (filas) | 3.90 bpw KL | 4.20 bpw KL | 4.50 bpw KL | 4.50 Top-1 | BF16 → 4.50 PPL (Δ%) |
|---|---:|---:|---:|---:|---|
| English WikiText (100) | 0,03873 | 0,03557 | 0,02992 | 93,57% | 4,534 → 4,546 (+0,25%) |
| Japanese Wiki (145) | 0,03936 | 0,03400 | 0,02879 | 92,75% | 7,804 → 7,811 (+0,09%) |
| Python Code (99) | 0,01415 | 0,01398 | 0,01187 | 98,61% | 1,251 → 1,252 (+0,08%) |
| Chinese Wiki (100) | 0,05046 | 0,04574 | 0,03940 | 91,10% | 9,867 → 9,910 (+0,44%) |
| Korean Wiki (100) | 0,03692 | 0,03479 | 0,02931 | 93,11% | 5,684 → 5,686 (+0,04%) |
| Russian Wiki (100) | 0,02426 | 0,02347 | 0,01908 | 94,68% | 4,443 → 4,446 (+0,07%) |
| German Wiki (100) | 0,03400 | 0,03473 | 0,02869 | 94,46% | 3,155 → 3,158 (+0,10%) |
| French Wiki (100) | 0,02743 | 0,02751 | 0,02221 | 93,96% | 5,002 → 5,011 (+0,18%) |

Mejoras frente a 3.90 bpw en KL: inglés −22,8%, japonés −26,9%, Python −16,1%, chino −21,9%, coreano −20,6%, ruso −21,3%, alemán −15,6%, francés −19,0%.

## Requisitos de hardware

- VRAM estimada: 72,34 GiB en GPU (TensorFold, incluye drafter DFlash2 y visión) más 4,40 GiB de caché KV fp8 para un flujo de 262.144 tokens; 4,9 GiB disponibles tras 1,0 GiB de reserva.
- GPU recomendadas: NVIDIA Ampere de 80 GB (`sm_80`); probado en CMP 170HX desbloqueada (80 GB, 122 SMs, 180 W). A100 80GB PCIe/SXM no probada, pero usa la misma arquitectura GA100.
- GPU de consumo: no cabe en tarjetas consumer (24 GB o menos); requiere 80 GB.
- Almacenamiento: ~117 GiB en SSD NVMe recomendado, más ~0,6 GiB para el drafter DFlash2; la tabla n-gram de ~48 GiB permanece en disco vía mmap.
- RAM del host: 16–32 GB suficiente con el parche 0011 (`TF_FLASHNEXT_PLE_HOLD=mapped`); el proceso asigna ~1 GiB más `--prompt-cache-gib 4`.
- Opciones de despliegue: el autor no detalla el stack completo; se mencionan `fitq eval`, decodificación especulativa DFlash2 y ExLlamaV3 `model_diff` como referencia. vLLM, llama.cpp, Ollama y TGI no están confirmados.
- Latencia y throughput: prefill 16K a 4.673 tok/s; decode 258,7 tok/s en código y 178,4 tok/s en prosa con el drafter DFlash2.

## Comparativa con modelos similares

| Modelo | bpw / VRAM | Flujos 262K | Prefill 16K (tok/s) | HumanEval (/164) | GSM8K (/300) | Licencia |
|---|---|---:|---:|---:|---:|---|
| EXL3 ~3.50 bpw (64 GB) | 3,50 / 64 GB | 1 | 2.813 | 155 | 293 | qwen-community-1.0 |
| FITQ 3.90 bpw | 3,90 / 80 GB | 2 | 5.459 | 158 | 293 | qwen-community-1.0 |
| FITQ 4.20 bpw | 4,20 / 80 GB | 2 | 5.004 | 160 | 294 | qwen-community-1.0 |
| FITQ 4.50 bpw (este) | 4,50 / 80 GB | 1 | 4.673 | 160 | 294 | qwen-community-1.0 |

## Limitaciones y advertencias

- Licencia qwen-community-1.0 (etiquetada como "other"): hay que revisar el enlace `LICENSE` para confirmar restricciones de uso comercial y obligaciones de atribución.
- El modelo base no es de código abierto pleno; las condiciones las fija el titular de Qwen, no el cuantizador.
- La cuantización a 4,50 bpw introduce una degradación pequeña pero medible: ΔPPL de hasta +0,44% en chino y KL de 0,03940 en chino, el peor de los ocho idiomas evaluados.
- El autor indica que el A100 80GB no está probado directamente, solo la CMP 170HX desbloqueada; el rendimiento en A100 puede variar.
- El modelo está diseñado para un único flujo de 262K en 80 GB; para dos flujos concurrentes hay que usar la variante de 4,20 bpw.
- El bloque MTP se omite; sin el drafter DFlash2 el rendimiento de decode caerá notablemente.
- La tabla n-gram de ~48 GiB requiere el parche 0011 y mmap; sin él, el consumo de RAM del host aumenta.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks son de tareas cerradas (HumanEval, GSM8K) y no miden fidelidad factual.
- Sesgos conocidos: no disponibles.
- Idiomas oficialmente soportados: no disponibles; la evaluación cubre siete idiomas pero no garantiza cobertura completa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/munekazu/Qwen3.8-Flash-Next-FITQ-4.50bpw-CMP170HX-A100-80GB
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- FITQ (GitHub): https://github.com/Morrowmake/fitq
- Drafter DFlash2: https://huggingface.co/Morrowmake/Qwen3.8-Flash-Next-DFlash2-FITQ-6.00bpw-Morrowmake
- Variante 4.20 bpw: https://huggingface.co/munekazu/Qwen3.8-Flash-Next-FITQ-4.20bpw-CMP170HX-A100-80GB
- Referencia FITQ 3.90 bpw: https://huggingface.co/Morrowmake/Qwen3.8-Flash-Next-FITQ-3.90bpw-Morrowmake
- Referencia EXL3 ~3.50 bpw: https://huggingface.co/munekazu/Qwen3.8-Flash-Next-exl3-CMP170HX-64GB
