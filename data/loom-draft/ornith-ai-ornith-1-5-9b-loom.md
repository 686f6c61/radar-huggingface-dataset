# loom-draft/ornith-ai-Ornith-1.5-9B-loom

## Resumen

Ornith-1.5-9B-loom es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el usuario loom-draft a partir del checkpoint GGUF cuantizado `Ornith-1.5-9B-Q4_K_M.gguf` del modelo base ornith-ai/Ornith-1.5-9B-GGUF. No se trata de un nuevo modelo entrenado, sino de una conversión del GGUF original a un formato de despliegue propietario para la plataforma Loom, orientada a GPUs AMD (ROCm) y, en concreto, al hardware Strix Halo. La conversión se realizó con la herramienta loom-port, sin bucle de LLM, y los pesos del modelo subyacente no se modifican.

El interés de esta ficha radica en que documenta un runtime experimental (etiquetado como draft) para el ecosistema AMD/ROCm, con mediciones de rendimiento frente a llama.cpp ROCm en el mismo hardware. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`) con una ventana de contexto de 40.960 tokens por petición, concurrencia limitada a 1 petición y un máximo de 4.096 tokens de salida configurado en el preset. El modelo base tiene 9.000 millones de parámetros y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer; el paquete Loom solo empaqueta el GGUF) |
| Parametros totales | 9B (según el nombre del modelo base, Ornith-1.5-9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (único checkpoint empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programas `.loom` + `model.json` |
| Modelo base | ornith-ai/Ornith-1.5-9B-GGUF |
| Generador | loom-port (commit 85a695125d) |
| Runtime | hrx-loom 0.3.0 (draft; requiere build desde loom-port) |
| Hardware objetivo | AMD Strix Halo (ROCm) |
| Concurrencia | 1 petición concurrente |
| Max output tokens | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base Ornith-1.5-9B ni su proceso de entrenamiento (número de tokens, composición del dataset, RLHF/DPO). Lo único documentado es el empaquetado: un GGUF cuantizado en Q4_K_M convertido mediante loom-port a programas `.loom` y una tarjeta `model.json` para el runtime Loom. El modelo base se distribuye en GGUF y el paquete Loom no altera los pesos.

La model card menciona que el modelo upstream tiene capacidad de entrada de imagen, pero Loom no la soporta. No se documentan innovaciones técnicas del modelo base (decodificación especulativa, atención lineal, etc.); de hecho, la tabla de features indica que la decodificación especulativa no es aplicable porque el GGUF no incluye cabecera MTP ni hay drafter publicado para este modelo exacto.

## Capacidades

- Generación de texto conversacional vía API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por petición, con soporte de documentos largos en prefill (medido hasta 32k tokens).
- Salida limitada a 4.096 tokens por petición según el preset.
- Tool calling / function calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado en la model card.
- Entrada de imagen: no soportada por Loom (aunque el modelo upstream sí la tiene).
- Entrada/salida de audio: no aplicable.
- Capacidades multilingües: no disponibles.
- Concurrencia: 1 petición simultánea.

## Casos de uso

- Asistente conversacional local en hardware AMD Strix Halo: el paquete expone una API compatible con OpenAI, de modo que aplicaciones existentes pueden apuntar a `http://127.0.0.1:8080/v1/chat/completions` sin cambios de código, con contexto de 40.960 tokens.
- Procesamiento de documentos largos en local: el prefill medido alcanza 1.638 tok/s en documentos de 1k tokens y 1.062 tok/s en 32k, lo que permite resumir o analizar documentos extensos en un equipo de escritorio con GPU integrada AMD.
- Evaluación comparativa de runtimes AMD/ROCm: el paquete incluye mediciones frente a llama.cpp ROCm en el mismo runner, útil para equipos que deciden entre Loom y llama.cpp para despliegue en Strix Halo.
- Prototipado de pipelines de chat con API OpenAI-compatible: al seguir el esquema `/v1/chat/completions`, se puede integrar con clientes y frameworks existentes para pruebas de concepto.
- Despliegue en entornos con requisitos de licencia permisiva: el modelo se distribuye bajo MIT, lo que facilita su uso comercial y su redistribución en productos internos.
- Benchmarking de cuantización Q4_K_M en GPUs AMD: el paquete sirve como referencia reproducible para medir el impacto de Q4_K_M en calidad y velocidad en hardware Strix Halo.
- Investigación sobre formatos de empaquetado de modelos (`.loom`): útil para estudiar el ecosistema Loom y su comparación con GGUF/llama.cpp.

## Benchmarks y rendimiento

La model card incluye mediciones de rendimiento del runtime Loom frente a llama.cpp ROCm (build `llamacpp-rocm/b1412`) en AMD DevLab Dispatch Strix Halo a 85 W, con el mismo GGUF y los mismos prompts. No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 39,9 | +1 % |
| Decode tok/s, contexto 2k | 39,0 | +0 % |
| Decode tok/s, contexto 32k | 32,5 | +1 % |
| Prefill tok/s, documento 1k | 1.638,0 | +57 % |
| Prefill tok/s, documento 2k | 1.652,8 | +52 % |
| Prefill tok/s, documento 8k | 1.560,8 | +43 % |
| Prefill tok/s, documento 16k | 1.379,8 | +31 % |
| Prefill tok/s, documento 32k | 1.062,3 | +10 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa | no aplicable | no aplicable |

Metodología: mediana de 3 sesiones, Loom con espera activa (`completion_spin_ns=4294967295`) y pool fijo; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Un margen dentro de ±3 % se considera empate. Medido el 2026-12-20 en el runner X2-LA05-S01-D08.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; un modelo de 9B en Q4_K_M ocupa aproximadamente 5-6 GB de pesos, pero la model card no publica la cifra exacta.
- GPU recomendadas: AMD Strix Halo (ROCm), único hardware con mediciones publicadas.
- Compatibilidad con GPU de consumo: no se documenta soporte para NVIDIA ni para GPUs AMD discretas; el runtime Loom está orientado a ROCm y al hardware Strix Halo.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0, o build desde el commit 85a695125d de loom-port) y Lemonade (`lemonade pull loom-draft/ornith-ai-Ornith-1.5-9B-loom`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: decode de 39,9 tok/s en prompt corto y 32,5 tok/s a 32k de contexto; prefill de 1.638 tok/s en 1k y 1.062 tok/s en 32k, medidos en Strix Halo a 85 W.
- Nota de runtime: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavía; hay que compilar `loom-serve` desde el commit indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-loom (este paquete) | 9B | 40.960 tokens | Decode ~39 tok/s y prefill ~1.638 tok/s en Strix Halo (Q4_K_M) | MIT | Hugging Face, runtime Loom draft |
| Ornith-1.5-9B-GGUF (modelo base) | 9B | no disponible | Referencia de llama.cpp ROCm en las mismas pruebas | MIT | Hugging Face |
| Alternativas de 9B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos de 9B comparables en la documentación proporcionada; la única comparación publicada es frente a llama.cpp ROCm ejecutando el mismo GGUF.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron con loom-port `85a695125d` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", por lo que no hay verificación publicada de que la salida coincida con la referencia de llama.cpp.
- Concurrencia limitada a 1 petición simultánea, lo que restringe su uso en servicios con múltiples usuarios.
- Límite de 4.096 tokens de salida por petición según el preset.
- Sin soporte de entrada de imagen en Loom, aunque el modelo upstream sí la tiene.
- Tool calling, razonamiento y muestreo figuran como "not determined"; no hay garantía de que funcionen correctamente.
- Idiomas soportados no disponibles; no se puede asumir multilingüismo.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero el paquete depende de un runtime experimental sin garantías.
- Solo hay mediciones en AMD Strix Halo; el rendimiento en otras GPUs no está documentado.
- El modelo base es un finetune de ornith-ai/Ornith-1.5-9B-GGUF; no se documenta el proceso de entrenamiento ni la calidad del modelo subyacente.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/ornith-ai-Ornith-1.5-9B-loom
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50623502716
