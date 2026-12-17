# 1bit-MONSTER/Qwen3.5-4B-GGUF-loom

## Resumen

Qwen3.5-4B-GGUF-loom es un paquete de despliegue (una "Loom card") publicado por el usuario 1bit-MONSTER para ejecutar el modelo Qwen3.5-4B en cuantización GGUF sobre GPU AMD mediante el runtime HRX/Loom. No contiene pesos propios: los ficheros `.loom` y el `model.json` referencian el GGUF `Qwen3.5-4B-Q8_0.gguf` del repositorio upstream `unsloth/Qwen3.5-4B-GGUF` en una revisión fijada, y `loom-fetch` se encarga de descargarlo y verificar su sha256.

El interés del paquete está en su metodología de selección de cuantización: el autor mide la divergencia KL frente a la referencia BF16 sobre wikitext-2-raw y elige la cuantización más pequeña que supera un umbral del 95 % de coincidencia en el token top-1. Con esos criterios, Q8_0 alcanza un 98,43 % de coincidencia (KLD 0,0011), mientras que UD-Q4_K_XL se queda en un 93,21 % (KLD 0,0168) y queda descartada.

Está orientado exclusivamente a AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151) con el runtime hrx-loom 0.3.0, e incluye soporte opcional de decodificación especulativa mediante un drafter DFlash de magnitudedev. Es relevante para quienes despliegan modelos locales en hardware AMD con memoria unificada y necesitan métricas reproducibles de fidelidad y rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-4B; arquitectura no detallada en la informacion proporcionada) |
| Parametros totales | 4B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (paquete de esta card); UD-Q4_K_XL (paquete anterior, descartado); BF16 (referencia upstream); mmproj-F16 (proyector multimodal opcional); DFlash-Q8_0 (drafter) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (los pesos no se alojan en este repositorio; se descargan del upstream) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna ni el proceso de entrenamiento del modelo base Qwen3.5-4B. Lo que sí documenta la card es el pipeline de empaquetado: los programas Loom derivan de `loom-fun/unsloth-Qwen3.5-4B-loom` (commit `64bf40259`) y se regeneraron con `loom-skills port.sh` para la variante UD-Q4_K_XL. El paquete actual fija el GGUF upstream en la revisión `e87f176479d0855a907a41277aca2f8ee7a09523` y verifica su integridad mediante sha256.

La innovación técnica destacable es el método de selección de cuantización y la integración de decodificación especulativa. El autor mide KLD y coincidencia top-1 con `llama-perplexity --kl-divergence` de un fork propio de llama.cpp (commit `345dbad3c`), en CPU (`-ngl 0 -t 4`), sobre 16 ventanas de 512 tokens de wikitext-2-raw. La referencia es `Qwen3.5-4B-BF16.gguf` (8,42 GB, perplejidad 10,9758 ± 0,48056). Además, la card puede cargar el drafter `Qwen3.5-4B-DFlash-Q8_0.gguf` de `magnitudedev/Qwen3.5-4B-DFlash-GGUF` (revisión `0094e74a...`) para acelerar la decodificación con profundidad 3.

## Capacidades

- Generación de texto en formato chat mediante `loom-serve --preset=chat`.
- Modo de razonamiento ("thinking") con salida separada en `reasoning_content`; la card menciona etiquetas think y las compara en sus evaluaciones (`--with-reasoning`).
- Capacidad multimodal potencial: el repositorio upstream permite cargar `mmproj-F16.gguf`, aunque la card indica que no forma parte del paquete.
- Decodificación especulativa con drafter DFlash (profundidad 3), con ganancias medidas de decodificación de 46,37 a 75,50 tok/s.
- Ejecución en GPU AMD Strix Halo (gfx1151) a través de hrx-loom 0.3.0 con `--device=amdgpu://` y `--pool_backing=fixed`.
- Soporte de tool calling, agentes o capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en equipos con Ryzen AI Max+ 395: el paquete permite servir Qwen3.5-4B en Q8_0 aprovechando la memoria unificada del SoC, con un flujo reproducible (`loom-fetch` + `loom-serve`) y verificación de sha256 de los pesos.
- Evaluación de fidelidad de cuantizaciones: el método KLD/top-1 documentado sirve como plantilla para decidir qué cuantización usar en otros modelos, fijando un umbral objetivo (95 % en este caso) en lugar de elegir por tamaño.
- Servicio de chat de baja latencia en local: con prefill de ~2.800-3.100 tok/s y decodificación de 45-75 tok/s en gfx1151, es adecuado para asistentes interactivos de un solo usuario o pocos usuarios concurrentes.
- Aceleración con decodificación especulativa: cargando el drafter DFlash se obtiene un aumento de ~63 % en decodificación (46,37 → 75,50 tok/s) con una caída moderada de prefill, útil cuando la generación domina el tiempo de respuesta.
- Validación de despliegues en producción: la card incluye una puerta de calidad (engine#3158) que compara las respuestas de Loom frente a un árbitro en CPU, útil como test de regresión al actualizar runtime o pesos.
- Reproducción de benchmarks en hardware AMD: las tablas de rendimiento y las revisiones fijadas permiten reproducir las mediciones con `loom-benchmark perf.py` en el mismo SoC.

## Benchmarks y rendimiento

Fidelidad de cuantización (medida con `llama-perplexity --kl-divergence`, CPU, 16 ventanas × 512 tokens de wikitext-2-raw, referencia BF16 con PPL 10,9758 ± 0,48056):

| Fichero | Tamano | KLD medio vs BF16 | Coincidencia top-1 |
|---|---|---|---|
| Qwen3.5-4B-BF16.gguf (referencia) | 8,42 GB | 0,0000 | 100,00 % |
| Qwen3.5-4B-Q8_0.gguf (paquete de esta card) | 4,48 GB | 0,0011 | 98,43 ± 0,20 % |
| Qwen3.5-4B-UD-Q4_K_XL.gguf (paquete anterior) | 2,91 GB | 0,0168 | 93,21 ± 0,39 % |

Rendimiento en AMD Ryzen AI Max+ 395 (gfx1151), paquete Q8_0, `loom-benchmark perf.py`, hrx-loom 0.3.0, `--preset=chat`:

| Modo | Decode tok/s (300 tokens) | Decode tok/s tras prompt ~2k (256) | Prefill tok/s (~1k) | Prefill tok/s (~2k) |
|---|---|---|---|---|
| Con drafter DFlash (profundidad 3) | 75,50 | 69,48 | 2828,9 | 3009,0 |
| Sin drafter (`draft_depth` 0) | 46,37 | 45,31 | 3063,1 | 3128,9 |

Puerta de precisión engine#3158 (greedy, thinking activado, 512 tokens × 8 prompts, comparando también el razonamiento, frente a un árbitro en CPU): 0,0 % de coincidencia literal registrada por la herramienta; ignorando un salto de línea final en `reasoning_content` (engine#3433), 37,5 % para esta card frente al 25,0 % de la ruta de referencia (llama.cpp con UD-Q4_K_XL); los otros cinco splits quedan en diferencias de 0,065-0,397 nats. Velocidad a través de 1bit serve (4 rondas intercaladas, decodificación en streaming): prefill 262 → 1.249 tok/s (prompt corto) y 2.156 → 3.295 tok/s (2K); decode 61,5 → 103,0 tok/s y 59,0 → 107,9 tok/s con el drafter DFlash.

## Requisitos de hardware

- GPU: exclusivamente AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151); la card indica que está "gated" a ese SoC.
- VRAM/memoria: el GGUF Q8_0 ocupa 4,48 GB en disco; el BF16 de referencia ocupa 8,42 GB. No se publica una cifra de VRAM pico de inferencia.
- No cabe en GPU de consumo NVIDIA/AMD convencionales según la información disponible: el runtime hrx-loom solo soporta el objetivo amdgpu indicado.
- Despliegue: hrx-loom 0.3.0 (`pipx install "hrx-loom[hf]==0.3.0"`), con `loom-fetch` para materializar los pesos y `loom-serve --preset=chat --device=amdgpu:// --pool_backing=fixed`. Se menciona una ruta alternativa de fallback GGUF (llama.cpp) para comparación.
- Rendimiento medido: prefill de ~2.800-3.100 tok/s a ~2k de prompt y decodificación de 45-75 tok/s (con y sin drafter) según la tabla anterior.
- El drafter DFlash-Q8_0 es opcional y añade su propio consumo de memoria, no cuantificado en la card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-GGUF-loom (esta card) | 4B | no disponible | Q8_0: KLD 0,0011, top-1 98,43 %; 45-75 tok/s en gfx1151 | apache-2.0 | HF (paquete Loom, sin pesos) |
| unsloth/Qwen3.5-4B-GGUF (upstream) | 4B | no disponible | Referencia BF16 PPL 10,9758; cuantizaciones Q8_0 y UD-Q4_K_XL | apache-2.0 | HF (pesos GGUF) |
| magnitudedev/Qwen3.5-4B-DFlash-GGUF (drafter) | no disponible | no disponible | Drafter para decodificación especulativa | apache-2.0 | HF |

No se dispone de datos de benchmarks de tarea (MMLU, HumanEval, GSM8K) para comparar con otros modelos de 4B.

## Limitaciones y advertencias

- Restricción de hardware severa: solo funciona en AMD Ryzen AI Max+ 395 (gfx1151) con hrx-loom 0.3.0; no es portable a otras GPU sin adaptar el paquete.
- Los pesos no están en este repositorio: dependen de la disponibilidad y de la revisión fijada del upstream `unsloth/Qwen3.5-4B-GGUF`; si el upstream cambia o desaparece, el paquete deja de ser reproducible.
- Loom no devuelve logprobs, por lo que la KLD no se puede medir en la ruta Loom; la evaluación de precisión se limita a comparaciones textuales frente a un árbitro.
- La puerta de precisión registra un 0,0 % de coincidencia literal por diferencias de espacio en blanco en el razonamiento; los porcentajes reales (37,5 % vs 25,0 %) son bajos y con tamaños de muestra pequeños (8 prompts).
- Las filas de rendimiento de 4 bits no se midieron con el instrumento actual en esta card; las cifras de la puerta de velocidad (engine#3158) proceden del paquete UD-Q4_K_XL anterior y no se han re-medido en Q8_0.
- Riesgo de alucinación, sesgos y comportamiento multilingüe: no evaluados en la información disponible.
- Licencia apache-2.0 en la card y en el upstream; conviene verificar las condiciones del runtime hrx-loom y de los programas Loom (LICENSE-programs.md) antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3.5-4B-GGUF-loom
- Modelo base upstream: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Drafter DFlash: https://huggingface.co/magnitudedev/Qwen3.5-4B-DFlash-GGUF
- Runtime HRX/Loom: https://github.com/ROCm/hrx-system
- Cards y skills de referencia: https://huggingface.co/loom-fun
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
- Issue de la puerta de precisión: https://github.com/1bit-MONSTER/engine/issues/3158#issuecomment-7115828650
