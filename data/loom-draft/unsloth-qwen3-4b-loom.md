# loom-draft/unsloth-Qwen3-4B-loom

## Resumen

`loom-draft/unsloth-Qwen3-4B-loom` no es un modelo nuevo, sino un paquete de despliegue en formato Loom (programas `.loom` más una tarjeta `model.json`) para el checkpoint GGUF sin modificar `unsloth/Qwen3-4B-GGUF`, concretamente la variante `Qwen3-4B-UD-Q4_K_XL.gguf`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (sin LLM en el bucle) contra el runtime ROCm/hrx-system.

El objetivo es ejecutar Qwen3-4B cuantizado en Q4_K_XL sobre GPUs AMD, en particular Strix Halo (APU con memoria unificada), a través del servidor `loom-serve`, que expone una API compatible con OpenAI (`/v1/chat/completions`). Es relevante porque ofrece una alternativa de runtime específica para hardware AMD con mediciones públicas frente a llama.cpp ROCm, aunque se trata de un borrador de runtime con limitaciones importantes de madurez.

El paquete declara 40.960 tokens de contexto por petición, 1 petición concurrente y un máximo de 4.096 tokens de salida según el preset. El repositorio ocupa 0,0 GB y no incluye los pesos en sí: se apoya en el GGUF del modelo base de Unsloth.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B, segun modelo base; detalles no disponibles en esta ficha) |
| Parametros totales | 4B (segun el nombre del modelo base Qwen3-4B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 40.960 tokens por peticion (preset Loom) |
| Tipos de cuantizacion | GGUF Q4_K_XL (UD-Q4_K_XL) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`; los pesos residen en el GGUF del modelo base) |

## Arquitectura y entrenamiento

Esta ficha describe un artefacto de empaquetado y despliegue, no un entrenamiento nuevo. El modelo subyacente es Qwen3-4B en su versión cuantizada por Unsloth (`Qwen3-4B-UD-Q4_K_XL.gguf`), y el paquete Loom se genera con `loom-port` (commit `85a695125d`) contra ROCm/hrx-system (`cffb8e5e85`). No hay información disponible sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO, porque el autor no modifica ni reentrena el checkpoint.

La innovación técnica relevante está en el runtime: `loom-serve` sirve el GGUF mediante kernels generados y un pool de memoria con `--pool_backing=fixed` (reserva fija por adelantado) y `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU). La model card indica que la decodificación especulativa no aplica (no hay cabecera MTP en el GGUF ni drafter publicado para este modelo exacto).

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, con salida máxima de 4.096 tokens según el preset.
- Concurrencia limitada a 1 petición simultánea.
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado en la model card.
- Razonamiento con esfuerzo configurable: no aplica según la model card.
- Decodificación especulativa: no aplica.
- Entrada de imagen: no aplica.
- Entrada/salida de audio: no aplica.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Muestreo: no determinado en la model card.

## Casos de uso

- Asistente conversacional local en Strix Halo: el paquete está pensado para ejecutarse en APUs AMD Strix Halo con `loom-serve`, ofreciendo un endpoint compatible con OpenAI para integrar un chatbot en aplicaciones de escritorio o prototipos sin depender de la nube.
- Procesamiento de documentos de hasta ~40k tokens: el preset admite 40.960 tokens de contexto, adecuado para resumir o extraer información de documentos largos en una sola petición, aunque el throughput de prefill cae notablemente a partir de 8k tokens (443,3 tok/s a 8k frente a 1.493,3 tok/s a 1k).
- Evaluación comparativa de runtimes en AMD: el paquete incluye mediciones frente a llama.cpp ROCm y una metodología reproducible (DevLab Dispatch), útil para equipos que comparan motores de inferencia en hardware AMD.
- Prototipado de agentes de un solo hilo: al soportar solo 1 petición concurrente, encaja en flujos secuenciales de un único agente o pipeline, no en servicios multiusuario.
- Generación de texto en entornos con requisitos de licencia permisiva: la licencia MIT del paquete (y del modelo base según la model card) facilita su uso en proyectos internos y comerciales, siempre que se verifiquen las condiciones del modelo base.
- Integración vía Lemonade: el flujo `lemonade pull loom-draft/unsloth-Qwen3-4B-loom` permite desplegar el paquete desde el gestor de Lemonade, útil para pruebas rápidas en máquinas AMD.
- Benchmark de kernels generados: los tests `kernel_tests`, `golden`, `compare` y `kl` descritos en la model card sirven como base para validar la corrección numérica de kernels generados frente a llama.cpp.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en AMD DevLab Dispatch Strix Halo (límite de 85 W), comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1413` con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 74,1 | +1 % |
| Decode tok/s, contexto 2k | 66,3 | +2 % |
| Decode tok/s, contexto 32k | 27,2 | -7 % |
| Prefill tok/s, documento 1k | 1.493,3 | -33 % |
| Prefill tok/s, documento 2k | 1.142,7 | -47 % |
| Prefill tok/s, documento 8k | 443,3 | -76 % |
| Prefill tok/s, documento 16k | 231,8 | -84 % |
| Prefill tok/s, documento 32k | 111,5 | -89 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa (tokens aceptados) | no aplica | no aplica |

Metodología declarada: mediana de 3 sesiones, sin ajuste fino en ninguno de los dos motores, llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`, Loom con espera activa. Los márgenes dentro de ±3 % se consideran empate. El roofline no se calculó. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el paquete está orientado a AMD Strix Halo, APU con memoria unificada, y el GGUF es Q4_K_XL de un modelo de 4B (el peso en Q4 ronda los 2-3 GB, aunque el autor no publica cifra exacta).
- GPU recomendadas: AMD Strix Halo (DevLab Dispatch runners X2-LA05-S01-D07); no hay datos para NVIDIA ni otras GPU.
- Compatibilidad con GPU de consumo: no confirmada; el runtime es específico de AMD ROCm/hrx-system.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit de loom-port) y Lemonade; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: ver tabla de benchmarks (74,1 tok/s de decode en prompt corto y 1.493,3 tok/s de prefill a 1k en Strix Halo a 85 W).
- Nota de despliegue: la model card advierte que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `85a695125d` de loom-port.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/unsloth-Qwen3-4B-loom | 4B (Q4_K_XL) | 40.960 tokens (preset) | Loom (.loom + GGUF base), loom-serve | MIT | Hugging Face, 92 descargas |
| unsloth/Qwen3-4B-GGUF | 4B | no disponible en esta ficha | GGUF | MIT (segun model card del paquete) | Hugging Face |
| Qwen3-4B (original) | 4B | no disponible en esta ficha | safetensors / GGUF | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento de calidad (benchmarks) para comparar frente a alternativas; la única comparación publicada es de throughput frente a llama.cpp ROCm sobre el mismo GGUF.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde un commit concreto de loom-port.
- Concurrencia de 1 petición: no apto para servicios multiusuario sin escalado externo.
- Prefill significativamente más lento que llama.cpp en documentos largos (hasta -89 % a 32k tokens), lo que penaliza casos de uso con prompts muy extensos.
- Tool calling, razonamiento/thinking y muestreo figuran como "no determinado" en la model card.
- Corrección numérica sin evidencia: los tests `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence" en la model card, por lo que no hay garantía publicada de equivalencia con la implementación de referencia.
- Idiomas soportados no declarados; no se puede asumir cobertura multilingüe sin verificar el modelo base.
- Sesgos y riesgo de alucinación: no hay información específica en la documentación disponible; son riesgos heredados del modelo base Qwen3-4B.
- Restricciones de licencia: el paquete declara MIT, pero conviene verificar la licencia del modelo base Qwen3-4B antes de uso comercial.
- Dependencia de hardware AMD: el paquete está construido contra ROCm/hrx-system y no hay evidencia de funcionamiento en NVIDIA u otras plataformas.
- El repositorio ocupa 0,0 GB, por lo que los pesos no están incluidos y el despliegue depende de descargar el GGUF del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3-4B-loom
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50670640444
