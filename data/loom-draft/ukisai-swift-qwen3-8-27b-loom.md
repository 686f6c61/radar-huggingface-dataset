# loom-draft/ukisai-Swift-Qwen3.8-27B-loom

## Resumen

`loom-draft/ukisai-Swift-Qwen3.8-27B-loom` no es un modelo de lenguaje entrenado, sino un paquete de ejecución (formato `.loom` con programas compilados y una tarjeta `model.json`) que porta el checkpoint GGUF `ukisai/Swift-Qwen3.8-27B-GGUF` (cuantización Q4_K_M) al runtime Loom de AMD, orientado a GPU Strix Halo. Lo publica el usuario `loom-draft` el 15 de diciembre de 2026, con licencia MIT, y el paquete se ha generado con la herramienta `loom-port` (commit `85a695125d`), sin intervención de ningún LLM en el proceso.

El objetivo es ofrecer una vía de inferencia alternativa a llama.cpp sobre hardware AMD, con un servidor compatible con la API de OpenAI (`/v1/chat/completions`) y métricas de rendimiento medidas en runners Strix Halo de AMD DevLab a 85 W. El paquete es un "draft runtime": requiere compilar `loom-serve` desde el commit de `loom-port` indicado, porque las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo.

La relevancia es doble: por un lado, documenta el estado del ecosistema Loom para modelos de 27B en cuantización Q4_K_M sobre APUs Strix Halo; por otro, los resultados de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence", por lo que el paquete no debe considerarse validado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del GGUF base; el paquete Loom no la documenta) |
| Parametros totales | 27B (según el nombre del checkpoint base `Swift-Qwen3.8-27B`) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (preset Loom); `-c 65536` en la comparativa con llama.cpp |
| Tipos de cuantizacion | Q4_K_M (GGUF), empaquetado en formato `.loom` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programa `.loom` + `model.json`; servido por `loom-serve` / Lemonade |
| Concurrencia | 1 petición concurrente |
| Tokens máximos de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |
| Tamaño del repo | 0,0 GB (según Hugging Face; el contenido real no está reflejado en la métrica) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base `ukisai/Swift-Qwen3.8-27B-GGUF`: no se detallan tipo de transformer, número de capas, cabezas de atención, datos de entrenamiento, número de tokens vistos, ni si hubo RLHF, DPO o destilación. El nombre sugiere una variante de la familia Qwen3.8 de 27B, pero no hay confirmación documental en la información proporcionada.

Lo que sí se documenta es la capa de ejecución: el paquete Loom se generó con `loom-port` (commit `85a695125d`), construido contra `ROCm/hrx-system` (commit `cffb8e5e85`) con backports del runtime. El GGUF se sirve sin modificar. El paquete incluye un preset de memoria con `--pool_backing=fixed` (compromete el pool de memoria por adelantado en lugar de crecimiento elástico) y un ajuste `completion_spin_ns=4294967295` que activa espera activa para las finalizaciones de GPU, consumiendo CPU mientras hay trabajo en vuelo. No hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificación especulativa no aplica.

## Capacidades

- Generación de texto conversacional a través de la API `/v1/chat/completions` con formato estilo OpenAI.
- Contexto de 40.960 tokens por petición en el preset Loom.
- Salida limitada a 4.096 tokens por defecto (`max_tokens` del preset).
- Tool calling: estado "not determined" en la tabla de features del autor.
- Razonamiento / modo thinking: estado "not determined" (no se confirma el uso de etiquetas think).
- Reasoning effort: estado "not determined".
- Sampling: estado "not determined".
- Decodificación especulativa: no aplicable (sin cabeza MTP ni drafter publicado).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tendría según la model card.
- Entrada/salida de audio: no aplicable.
- Concurrencia: 1 petición simultánea.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en APUs AMD Strix Halo: el paquete está optimizado para este hardware y se sirve con `loom-serve` o Lemonade; permite ejecutar un modelo de 27B en Q4_K_M en una APU de 85 W sin GPU discreta, con un prefill de 430-447 tok/s en documentos de 1k-2k tokens.
- Evaluación comparativa de runtimes: sirve como banco de pruebas para medir Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1413`) con el mismo GGUF, los mismos prompts y el mismo runner, como documenta el autor con sus tablas de decode y prefill.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por petición y un prefill de 277,1 tok/s a 32k, es viable resumir o consultar documentos extensos en un equipo sin conexión a la nube.
- Sustitución de endpoint OpenAI en prototipos: al exponer `/v1/chat/completions`, un cliente que ya hable con la API de OpenAI puede apuntar a `http://127.0.0.1:8080` sin reescribir el código, útil para pruebas de integración locales.
- Chat interactivo de un solo usuario: con 12,7 tok/s en decode en prompt corto y 1 petición concurrente, el perfil encaja con asistencia personal o desarrollo individual, no con servicio multiusuario.
- Integración en flujos de Lemonade: `lemonade pull loom-draft/ukisai-Swift-Qwen3.8-27B-loom` permite desplegar el paquete desde el gestor de Lemonade (sujeto a la limitación de versión del runtime descrita en la model card).
- Validación de portabilidad de GGUF: el paquete demuestra el flujo `loom-port` → `loom-fetch` → `loom-serve` sobre un GGUF sin modificar, replicable para otros checkpoints Qwen de 27B.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento (no de calidad) en runners AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom con llama.cpp ROCm `llamacpp-rocm/b1413` sobre el mismo GGUF y los mismos prompts. Valores medianos de 3 sesiones (mediana de muestras por sesión: 4 para `decode_2k`, 1 para el resto).

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 12,7 | +1 % |
| Decode tok/s, contexto 2k | 12,5 | +0 % |
| Decode tok/s, contexto 32k | 10,5 | -5 % |
| Prefill tok/s, documento 1k | 430,3 | +34 % |
| Prefill tok/s, documento 2k | 447,2 | +36 % |
| Prefill tok/s, documento 8k | 445,5 | +33 % |
| Prefill tok/s, documento 16k | 382,7 | +19 % |
| Prefill tok/s, documento 32k | 277,1 | -7 % |
| 4 streams, decode agregado | no medido | — |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable |

Notas de metodología: margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; un margen dentro de ±3 % se considera empate (ruido del mismo runner). Argumentos de llama.cpp ROCm: `-ngl 99 -cram 0 -c 65536 -np 1`. Medición del 2026-12-20 en runner `X2-LA03-S04-D07`, Linux, `loom-serve` de `loom-port 85a695125d` con `hrx-system cffb8e5`. Roofline no calculado. Fuente: run 50655093313 de DevLab Dispatch.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El checkpoint es un 27B en Q4_K_M, lo que en la práctica ronda los 15-17 GB de pesos; el preset Loom usa `--pool_backing=fixed`, que reserva el pool completo por adelantado.
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada), único hardware con mediciones publicadas (runners AMD DevLab Dispatch a 85 W).
- Cabe en GPU de consumo: no hay datos para RTX 4090, RTX 3090 ni similares; el paquete está orientado a `amdgpu://` y no se documenta soporte para otras plataformas.
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, aunque se requiere compilar desde el commit de `loom-port` indicado) y Lemonade (`lemonade pull loom-draft/ukisai-Swift-Qwen3.8-27B-loom`). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: decode de 10,5-12,7 tok/s según contexto; prefill de 277,1-447,2 tok/s según tamaño de documento; 1 petición concurrente; sin decodificación especulativa.
- Ajustes relevantes: `completion_spin_ns=4294967295` (espera activa, consume CPU) y `--pool_backing=fixed`.

## Comparativa con modelos similares

| Modelo / paquete | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/ukisai-Swift-Qwen3.8-27B-loom` | 27B (Q4_K_M) | 40.960 tokens (preset) | 12,7 tok/s decode; 430-447 tok/s prefill (1k-2k) en Strix Halo | MIT | HF, 169 descargas, 0 likes; runtime draft |
| `ukisai/Swift-Qwen3.8-27B-GGUF` (modelo base) | 27B (Q4_K_M) | no disponible | no disponible | no disponible | HF (checkpoint GGUF de referencia) |
| llama.cpp ROCm `llamacpp-rocm/b1413` sobre el mismo GGUF | 27B (Q4_K_M) | 65.536 (`-c 65536`) | Referencia de la comparativa: hasta -36 % en prefill 2k frente a Loom; +5 % en decode 32k | MIT (llama.cpp) | Ampliamente disponible |

No se dispone de datos para comparar con otros modelos de 27B (por ejemplo, variantes de la familia Qwen) porque la información proporcionada no incluye sus especificaciones ni resultados.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron con `loom-port 85a695125d` y requieren compilar `loom-serve` desde ese commit; `hrx-loom` 0.3.0 publicado y Lemonade no pueden servirlos todavía.
- Correctitud no verificada: las cuatro puertas (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence". No hay comparación token a token frente a la referencia de llama.cpp ni medición de divergencia KL.
- Capacidades sin determinar: tool calling, razonamiento/thinking, reasoning effort y sampling aparecen como "not determined"; no deben asumirse en producción.
- Sin multimodalidad: la entrada de imagen no está soportada por Loom, aunque el modelo upstream sí la tendría.
- Concurrencia limitada a 1 petición; no apto para servicio multiusuario sin escalado externo.
- Salida limitada a 4.096 tokens por defecto.
- Rendimiento en decode plano o ligeramente inferior a llama.cpp en contexto largo (-5 % a 32k) y en prefill a 32k (-7 %); la ventaja de Loom se concentra en prefill de 1k-16k (+19 % a +36 %).
- El ajuste `completion_spin_ns=4294967295` mantiene la CPU ocupada durante la espera activa de finalizaciones de GPU.
- No hay datos de sesgos, alucinación, idiomas soportados ni composición del dataset de entrenamiento del modelo base.
- Licencia MIT declarada en el paquete; la licencia y condiciones del checkpoint base `ukisai/Swift-Qwen3.8-27B-GGUF` no se detallan en la información proporcionada, por lo que conviene verificarlas antes de uso comercial.
- Métricas medidas en un único tipo de hardware (Strix Halo a 85 W) y con runners distintos entre sesiones; no son extrapolables a otras GPU.
- El tamaño del repo figura como 0,0 GB, lo que no refleja el contenido real del paquete.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/ukisai-Swift-Qwen3.8-27B-loom
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen3.8-27B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark en DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50655093313
- `info.json` con throughput bruto y fuentes de medición: incluido en el repositorio del paquete
