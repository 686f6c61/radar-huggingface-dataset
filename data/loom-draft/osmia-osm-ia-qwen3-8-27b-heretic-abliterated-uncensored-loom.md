# loom-draft/OSMIA-OSM-IA-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom

## Resumen

Loom-draft/OSMIA-OSM-IA-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom es un paquete Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF `RVN-Q4_K_M.gguf` del modelo OSMIA/OSM-IA-Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF para su ejecución en GPUs AMD, en particular Strix Halo, mediante el runtime Loom de ROCm/hrx-system. Lo publica el usuario loom-draft y el paquete se ha generado con la herramienta loom-port (solo el generador, sin LLM en el bucle).

El modelo subyacente pertenece a la familia Qwen3.8 de 27B y está cuantizado en Q4_K_M. Este repositorio no distribuye pesos nuevos, sino un artefacto de despliegue para el runtime Loom con API compatible con OpenAI (`/v1/chat/completions`), contexto de 40.960 tokens por petición, 1 petición concurrente y 4.096 tokens máximos de salida según el preset.

Su relevancia es de nicho pero concreta: los benchmarks del autor, medidos el 21 de diciembre de 2026 en runners AMD Strix Halo con límite de potencia de 85 W, muestran ventajas de Loom frente a llama.cpp ROCm b1413 en prefill (+45 % en documentos de 1k tokens, +46 % en 2k, +43 % en 8k, +25 % en 16k) y prácticamente empate en decodificación (13,5 tok/s en prompt corto, +2 %; 13,2 tok/s en contexto 2k, +1 %; 11,0 tok/s en 32k, −4 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8, cuantizado en Q4_K_M; empaquetado para Loom) |
| Parametros totales | 27B (según nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (RVN-Q4_K_M.gguf) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado en programa `.loom` + `model.json`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO. La tarjeta del paquete no detalla el entrenamiento del modelo base; el nombre indica que deriva de Qwen3.8 de 27B y que ha sido objeto de modificaciones de tipo "abliterated" y de eliminación de restricciones ("uncensored"), habituales en finetunes que eliminan capas o direcciones de representación asociadas a rechazos de contenido.

En cuanto al componente que sí documenta la tarjeta, Loom es un runtime que genera kernels y programas para GPUs AMD (ROCm/hrx-system) a partir del GGUF sin modificarlo. El paquete se ha generado con loom-port en el commit `85a695125d5336f3c8181ad08d9732ee4263f94f`, compilado contra ROCm/hrx-system `cffb8e5e85` con backports del runtime. El preset de servicio usa `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones en GPU, que consume CPU mientras hay trabajo en la GPU) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado). No se conoce soporte de decodificación especulativa: el GGUF no tiene cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generación de texto conversacional mediante API OpenAI-style `/v1/chat/completions`.
- Contexto largo: 40.960 tokens por petición en el preset servido.
- Límite de salida de 4.096 tokens configurado en el preset (`max_tokens`).
- Tool calling: estado "not determined" en la tarjeta; no verificado.
- Razonamiento / modo thinking: estado "not determined"; no verificado.
- Esfuerzo de razonamiento (reasoning effort): "not determined"; no verificado.
- Decodificación especulativa: no aplicable (sin cabeza MTP ni drafter).
- Entrada de imagen: no soportada en Loom (el modelo upstream sí la tiene).
- Entrada o salida de audio: no aplicable.
- Concurrencia: 1 petición simultánea en el preset.
- Muestreo: "not determined"; no verificado.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue local en hardware AMD Strix Halo: el paquete permite servir el modelo sobre APU Ryzen AI Max con memoria unificada a 85 W usando `loom-serve`, con un throughput de decodificación de 13,5 tok/s en prompt corto. Es adecuado cuando el objetivo es ejecutar inferencia en hardware AMD doméstico o de borde sin GPU NVIDIA y con un límite de potencia estricto.
- Procesamiento intensivo de documentos de entrada (prefill): con 494,5 a 514,4 tok/s en documentos de 1k–2k tokens y 429,7 tok/s en 16k, resulta adecuado para resumir, extraer información o clasificar ficheros largos en lotes, donde el coste dominante es el prompt y no la generación.
- Asistentes conversacionales de una única sesión concurrente: el preset admite 1 petición simultánea con 40.960 tokens de contexto, útil para aplicaciones de demo, pruebas internas o uso personal con `curl` o el SDK de OpenAI apuntando a `http://127.0.0.1:8080`.
- Integración en pipelines que ya usan la API de OpenAI: al exponer `/v1/chat/completions`, se puede sustituir el endpoint sin cambiar el código cliente, útil para entornos de evaluación internos donde se compara un runtime alternativo con llama.cpp.
- Benchmarking y validación de runtimes: el paquete incluye mediciones reproducibles frente a `llamacpp-rocm/b1413` con los mismos GGUF, prompts y runner, por lo que sirve como base para comparar motores de inferencia ROCm en Strix Halo.
- Portabilidad de checkpoints GGUF a AMD: el flujo `loom-port` → `loom-fetch` → `loom-serve` sirve para llevar a Loom otros GGUF Q4_K_M sin reentrenar ni reconvertir pesos, aunque en este repositorio el ejemplo concreto es este modelo de 27B.

## Benchmarks y rendimiento

Mediciones de la tarjeta del paquete: Loom frente a llama.cpp ROCm `llamacpp-rocm/b1413`, mismo GGUF, mismo runner Strix Halo a 85 W, mediana de 3 sesiones. Argumentos de llama.cpp: `-ngl 99 -cram 0 -c 65536 -np 1`. Medido el 21 de diciembre de 2026 en runner X2-LA03-S04-D04.

| Metrica | Loom | Margen frente al mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 13,5 | +2 % |
| Decode tok/s, contexto 2k | 13,2 | +1 % |
| Decode tok/s, contexto 32k | 11,0 | −4 % |
| Prefill tok/s, documento de 1k | 494,5 | +45 % |
| Prefill tok/s, documento de 2k | 514,4 | +46 % |
| Prefill tok/s, documento de 8k | 508,7 | +43 % |
| Prefill tok/s, documento de 16k | 429,7 | +25 % |
| Prefill tok/s, documento de 32k | 301,9 | −5 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las puertas de corrección de la tarjeta (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence" en el fragmento disponible.

## Requisitos de hardware

- Hardware objetivo declarado: AMD Strix Halo (memoria unificada), medido en runners AMD DevLab Dispatch con límite de 85 W.
- VRAM estimada: no disponible de forma explícita; el GGUF está en Q4_K_M y el preset fija 40.960 tokens de contexto y pool de memoria fijo (`--pool_backing=fixed`), que reserva la memoria por adelantado.
- GPU recomendadas: AMD Strix Halo con ROCm/hrx-system (no se mencionan A100, H100 ni RTX 4090; Loom está orientado a hardware AMD).
- Cabe en GPU de consumo: el diseño va dirigido a APUs Strix Halo; no hay datos para RTX 4090 ni otras GPU de consumo.
- Opciones de despliegue: `loom-serve` de hrx-loom 0.3.0 (con la salvedad de la versión de draft), Lemonade con `lemonade pull`, y `loom-fetch` para descargar el paquete. La comparativa se hace contra llama.cpp ROCm b1413.
- Advertencia de versión: los programas se generaron contra hrx-system `cffb8e5e85` con backports de loom-port; hrx-loom 0.3.0 publicado y Lemonade todavía no pueden servirlos. Hasta que exista una release con esa revisión, hay que compilar `loom-serve` desde el commit de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: 13,5 tok/s de decode en prompt corto y 494,5 tok/s de prefill en 1k tokens, con 1 petición concurrente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| OSMIA-OSM-IA-Qwen3.8-27B-Heretic-Abliterated-Uncensored (GGUF base) | 27B | no disponible | no disponible en la información | Hugging Face (OSMIA) | no disponible |
| Este paquete Loom (Q4_K_M) | 27B | 40.960 tokens (preset) | MIT | Hugging Face (loom-draft), 69 descargas | Decode 13,5 tok/s; prefill 494,5 tok/s en 1k (Strix Halo, 85 W) |
| llama.cpp ROCm b1413 sobre el mismo GGUF | 27B | 65.536 configurados en la comparativa | MIT (según paquete) | público (ROCm) | Referencia: Loom +45 % en prefill 1k, −4 % en decode 32k |
| Otras alternativas de 27B | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos en la información proporcionada para comparar con modelos de la misma categoría distintos del propio GGUF base y llama.cpp.

## Limitaciones y advertencias

- Estado de borrador del runtime: los programas son de loom-port `85a695125d`; hrx-loom 0.3.0 y Lemonade no pueden servirlos todavía y hay que compilar `loom-serve` desde ese commit.
- Modelo "uncensored"/"abliterated": los finetunes de este tipo eliminan restricciones de rechazo, por lo que el riesgo de generar contenido sensible, sesgado o inapropiado es mayor y no hay evaluación de seguridad publicada.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o de benchmarks de calidad; las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran sin evidencia, por lo que la corrección frente a llama.cpp no está acreditada.
- Capacidades no verificadas: tool calling, modo de razonamiento, esfuerzo de razonamiento y muestreo aparecen como "not determined".
- Sin entrada de imagen: aunque el modelo upstream la soporta, Loom no la admite.
- Concurrencia limitada a 1 petición simultánea en el preset; no es adecuado para servir a varios usuarios sin cambiar de configuración.
- El preset limita la salida a 4.096 tokens y el contexto a 40.960 tokens.
- Idiomas y sesgos no documentados: la tarjeta no declara idiomas soportados ni análisis de sesgos.
- Licencia MIT en el paquete; la licencia del modelo base OSMIA no se especifica en la información disponible, por lo que conviene verificarla antes de uso comercial.
- Medidas de rendimiento tomadas en runners concretos y con los valores por defecto de ambos motores, sin barrido de ajuste; la variación entre runners puede ser apreciable.
- El repositorio ocupa 0,0 GB según Hugging Face, lo que sugiere que los artefactos pueden no estar completamente indexados o que el tamaño es mínimo.

## Enlaces

- [Repositorio Hugging Face](https://huggingface.co/loom-draft/OSMIA-OSM-IA-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom)
- [Modelo base GGUF en Hugging Face](https://huggingface.co/OSMIA/OSM-IA-Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF)
- [ROCm/hrx-system](https://github.com/ROCm/hrx-system)
- [loom-port](https://github.com/loom-fun/loom-port)
- [Commit de loom-port 85a695125d](https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f)
- [Web del ecosistema Loom](https://loom-fun.github.io/loom-dev/)
- [Lemonade](https://lemonade-server.ai/docs/guide/install/)
- [Run de DevLab Dispatch 50742235570](https://github.com/loom-fun/loom-port/actions/runs/50742235570)
- [info.json del paquete](https://huggingface.co/loom-draft/OSMIA-OSM-IA-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom/blob/main/info.json)
