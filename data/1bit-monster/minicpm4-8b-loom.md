# 1bit-MONSTER/minicpm4-8b-loom

## Resumen

MiniCPM4-8B (Q4_K_M) for AMD Loom es un paquete de despliegue en formato Loom (`.loom` y `model.json`) publicado por 1bit-MONSTER que empaqueta el checkpoint GGUF `MiniCPM4-8B-Q4_K_M.gguf` de OpenBMB/MiniCPM4-8B-GGUF para su ejecución con `loom-serve` sobre GPUs AMD (en concreto, generado en un AMD Ryzen AI Max+ 395 "Strix Halo" con el flujo loom-skills). No es un modelo nuevo ni un fine-tuning: es una receta de inferencia optimizada para el stack Loom de ROCm/hrx-system, con mediciones de rendimiento frente a llama.cpp ROCm.

El modelo subyacente es MiniCPM4-8B de OpenBMB, un transformer denso de 8.000 millones de parámetros bajo licencia Apache 2.0. La relevancia de esta ficha radica en que el autor documenta explícitamente una advertencia de calidad: la cuantización Q4_K_M publicada por el upstream mide un 92,6 % de coincidencia top-1 respecto a una referencia BF16 convertida por el propio autor, por debajo del umbral interno del 95 % que el autor exige a sus cuantizaciones. Es la única cuantización publicada por OpenBMB en el momento de la medición, por lo que el paquete se mantiene con esa advertencia visible.

Además, el paquete aporta datos medidos de rendimiento (decode y prefill) frente a llama.cpp ROCm en la misma máquina, lo que lo convierte en una referencia útil para quienes despliegan MiniCPM4-8B en hardware AMD con Loom.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (MiniCPM4-8B); paquete de despliegue Loom sobre GGUF |
| Parametros totales | 8.000 millones (modelo base MiniCPM4-8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base MiniCPM4-8B soporta contexto largo, pero la ficha no lo cuantifica) |
| Tipos de cuantizacion | Q4_K_M (4,97 GB, sha256 `80b99ec4…`); Q3_K_M local de referencia (4,01 GB, no publicada) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`MiniCPM4-8B-Q4_K_M.gguf`) empaquetado como Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer denso MiniCPM4-8B de OpenBMB, del que este paquete toma el checkpoint GGUF sin modificar (`MiniCPM4-8B-Q4_K_M.gguf`). El paquete Loom añade una capa de configuración de servicio: `model.json`, programas `.loom` y un preset de memoria (`--pool_backing=fixed`) pensado para el backend ROCm/hrx-system en GPUs AMD. No hay reentrenamiento, destilación ni fine-tuning por parte de 1bit-MONSTER; el autor lo declara explícitamente como "unmodified GGUF checkpoint".

El apartado técnico más relevante de la model card es la metodología de medición de calidad de la cuantización. El autor convirtió el checkpoint BF16 de OpenBMB/MiniCPM4-8B (revisión `bb2ae14c`) a GGUF BF16 con `convert_hf_to_gguf.py` de llama.cpp, ya que el upstream no publica GGUF de precisión completa, y lo usó como referencia de logits (PPL 12,4884 ± 0,58051; sha256 `8397b782…`). Sobre 16 ventanas de 512 tokens de wikitext-2-raw, en CPU (`-ngl 0 -t 4`) y con `llama-perplexity --kl-divergence` de un fork de llama.cpp (`345dbad3c`), midió para Q4_K_M un KLD medio de 0,0234 y un 92,65 ± 0,41 % de coincidencia top-1 frente a BF16. El umbral interno del autor es del 95 %, de modo que la cuantización queda marcada como "below our bar" con una excepción documentada (`gate-waived`) porque es la única publicada por el upstream.

En el plano de inferencia, el paquete incorpora ajustes específicos: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). Las mediciones se hicieron sin decodificación especulativa (no hay cabeza MTP en el GGUF ni drafter para este modelo exacto).

## Capacidades

- Generación de texto en el modelo base MiniCPM4-8B (capacidades detalladas del modelo base no están documentadas en la información proporcionada).
- Inferencia servida mediante API compatible con OpenAI: endpoint `/v1/chat/completions` en `http://127.0.0.1:8080`.
- Soporte de peticiones multi-stream: el paquete mide 4 streams concurrentes con decodificación agregada de 168,2 tok/s en Loom.
- Procesamiento de prompts largos: se miden prefill para documentos de 1k, 2k, 8k y 16k tokens (no hay datos para 32k).
- Ejecución en GPUs AMD vía ROCm/hrx-system con el backend `amdgpu://`.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso, visión, audio ni modo thinking para este paquete.

## Casos de uso

- Servicio de chat local en hardware AMD Strix Halo: el paquete se despliega con `loom-serve` sobre `amdgpu://` y expone una API compatible con OpenAI, adecuada para asistentes locales en un Ryzen AI Max+ 395 sin depender de la nube.
- Procesamiento de documentos de hasta 16k tokens: el prefill medido en Loom alcanza 1.168,6 tok/s a 16k (frente a 543,1 tok/s en llama.cpp ROCm), lo que lo hace apto para resumir o extraer información de documentos largos en local.
- Evaluación comparativa de motores de inferencia: los datos de la model card (decode, prefill, 4 streams, roofline) sirven como referencia reproducible para comparar Loom frente a llama.cpp ROCm con el mismo GGUF y la misma máquina.
- Despliegue con múltiples usuarios concurrentes: con 4 streams el rendimiento agregado es de 168,2 tok/s (89 % del roofline), útil para pequeños equipos internos que comparten una única GPU.
- Integración en pipelines de CI/CD o herramientas internas: la API HTTP compatible con OpenAI permite sustituir llamadas a un proveedor externo por un endpoint local en `127.0.0.1:8080` en entornos con hardware AMD.
- Prototipado de aplicaciones sobre modelos Apache 2.0: la licencia permisiva del modelo base facilita el uso comercial y la modificación, siempre que se acepte la advertencia de calidad de la cuantización Q4_K_M.

## Benchmarks y rendimiento

Calidad de cuantización (16 ventanas × 512 tokens de wikitext-2-raw, CPU, `llama-perplexity --kl-divergence`, fork `345dbad3c`):

| Fichero | Tamano | KLD medio vs BF16 | Same top-1 |
|---|---|---|---|
| Referencia BF16 (convertida, no publicada) | — | 0,0000 | 99,97 % (contra sus propios logits) |
| `MiniCPM4-8B-Q4_K_M.gguf` (paquete de esta ficha) | 4,97 GB | 0,0234 | 92,65 ± 0,41 % (bajo el umbral del 95 %) |
| `local-Q3_K_M.gguf` (referencia local, no publicada) | 4,01 GB | 0,0722 | 87,92 ± 0,51 % (bajo el umbral) |

Rendimiento de inferencia frente a llama.cpp ROCm (misma máquina, mismo GGUF, mismos prompts; mediana de 1 sesión):

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 41,5 | 43,8 | +6 % | 47,6 | 92 % |
| Decode tok/s, contexto 2k | 38,8 | — | — | 46,9 | — |
| Decode tok/s, contexto 32k | n/a | n/a | n/a | n/a | n/a |
| Prefill tok/s, documento 1k | 894,4 | 1644,5 | +84 % | 2838,9 | 58 % |
| Prefill tok/s, documento 2k | 846,4 | 1572,7 | +86 % | 2791,4 | 56 % |
| Prefill tok/s, documento 8k | 686,2 | 1264,7 | +84 % | 2537,1 | 50 % |
| Prefill tok/s, documento 16k | 543,1 | 1168,6 | +115 % | 2262,3 | 52 % |
| Prefill tok/s, documento 32k | n/a | n/a | n/a | n/a | n/a |
| 4 streams, decode agregado tok/s | 126,2 | 168,2 | +33 % | 189,0 | 89 % |
| Decodificación especulativa, tokens aceptados | n/a | n/a | n/a | n/a | n/a |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M pesa 4,97 GB; con overhead de contexto y pool fijo se recomienda al menos 8 GB de VRAM para contextos moderados.
- Hardware de referencia: AMD Ryzen AI Max+ 395 "Strix Halo" (GPU AMD vía ROCm/hrx-system); las mediciones se realizaron en esa plataforma con `--pool_backing=fixed` y `completion_spin_ns=4294967295`.
- GPU recomendadas: no se detallan modelos concretos en la información disponible; el backend es `amdgpu://` (ROCm). No hay datos para NVIDIA.
- Cabe en GPU de consumo: sí, por tamaño (4,97 GB en Q4_K_M), siempre que haya soporte ROCm/Loom en la GPU AMD; no se confirma compatibilidad con GPUs NVIDIA en esta ficha.
- Opciones de despliegue: `loom-serve` (requiere `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`), y llama.cpp ROCm como alternativa (es el motor de comparación con el mismo GGUF). No se documentan vLLM, Ollama ni TGI para este paquete.
- Latencia y throughput: decode de 43,8 tok/s con prompt corto; prefill de 1.644,5 tok/s con documento de 1k y 1.168,6 tok/s con 16k; 168,2 tok/s agregados con 4 streams. No hay datos de latencia extremo a extremo ni de TTFT.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad de cuantizacion (same top-1 vs BF16) | Licencia | Despliegue |
|---|---|---|---|---|---|
| MiniCPM4-8B Q4_K_M (esta ficha, Loom) | 8.000 M | No disponible | 92,65 % (KLD 0,0234) | Apache 2.0 | Loom (`loom-serve`), AMD ROCm |
| MiniCPM4-8B Q4_K_M (llama.cpp ROCm) | 8.000 M | No disponible | Mismo GGUF, 92,65 % | Apache 2.0 | llama.cpp ROCm |
| MiniCPM4-8B BF16 (convertida por el autor) | 8.000 M | No disponible | 99,97 % (referencia) | Apache 2.0 | llama.cpp (`-ngl 0`, CPU) |

No se dispone de datos de otros modelos comparables en la información proporcionada; la comparativa se limita al propio modelo base y a sus variantes de cuantización y motor.

## Limitaciones y advertencias

- Advertencia explícita del autor: la cuantización Q4_K_M publicada por el upstream mide un 92,6 % de coincidencia top-1 frente a BF16, por debajo del umbral del 95 % que el autor exige a sus cuantizaciones. Para calidad, el autor recomienda ejecutar el checkpoint completo OpenBMB/MiniCPM4-8B.
- La referencia BF16 no está publicada por OpenBMB; fue convertida por el autor con `convert_hf_to_gguf.py`, por lo que las métricas de KLD dependen de esa conversión.
- No hay datos de rendimiento para contexto de 32k (decode, prefill y decodificación especulativa marcados como n/a).
- Las mediciones de rendimiento son la mediana de 1 sola sesión y sin barrido de ajuste en ninguno de los dos motores; el margen de ruido considerado es de ±3 %.
- El paquete está orientado a AMD ROCm/hrx-system; no se documenta compatibilidad con CUDA ni con otros backends.
- No se documentan idiomas soportados ni sesgos conocidos en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero la calidad de la cuantización Q4_K_M puede ser insuficiente para aplicaciones sensibles a la precisión.
- Riesgo de alucinación: no documentado en la información disponible; aplica el comportamiento general del modelo base MiniCPM4-8B.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/minicpm4-8b-loom
- Modelo base GGUF: https://huggingface.co/OpenBMB/MiniCPM4-8B-GGUF
- Checkpoint completo: https://huggingface.co/OpenBMB/MiniCPM4-8B
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
