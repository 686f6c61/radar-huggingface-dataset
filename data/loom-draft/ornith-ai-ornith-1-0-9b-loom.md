# loom-draft/ornith-ai-Ornith-1.0-9B-loom

## Resumen

Ornith-1.0-9B-loom es un paquete de ejecución en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `ornith-ai/Ornith-1.0-9B-GGUF`, en su variante Q4_K_M. Lo publica el usuario `loom-draft` y lo produce la herramienta `loom-port` (commit `85a695125d`), que genera los programas sin intervención de un LLM en el bucle. No es, por tanto, un modelo entrenado desde cero, sino un port de inferencia del modelo base Ornith-1.0-9B de ornith-ai para el runtime Loom de AMD (ROCm/hrx-system), orientado específicamente a aceleradores Strix Halo.

El interés del paquete es de infraestructura más que de modelado: permite servir el GGUF original con `loom-serve` o con Lemonade y expone una API compatible con OpenAI (`/v1/chat/completions`). El autor publica mediciones comparativas frente a llama.cpp ROCm en runners AMD DevLab Dispatch Strix Halo a 85 W, con mejoras de prefill de entre el 12 % y el 59 % según la longitud del documento, y un decode prácticamente empatado.

Se trata de un paquete en estado de borrador (draft runtime): requiere compilar `loom-serve` desde el mismo commit de loom-port, ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo. La licencia declarada es MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Ornith-1.0-9B; el paquete es un port de inferencia Loom, no una arquitectura nueva) |
| Parámetros totales | 9B (según el nombre del modelo base; no se detalla en la información disponible) |
| Parámetros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (límite configurado en el preset de Loom) |
| Tipos de cuantización | Q4_K_M (única variante empaquetada, `ornith-1.0-9b-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` |
| Concurrencia | 1 petición concurrente |
| Máximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | Compatible con OpenAI: `/v1/chat/completions` |
| Plataforma objetivo | AMD Strix Halo (ROCm/hrx-system, `amdgpu://`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base Ornith-1.0-9B (tipo de transformer, número de capas, cabezas de atención, datos de entrenamiento, tokens vistos ni si hubo RLHF o DPO). Lo que sí se documenta es la capa de ejecución: `loom-port` traduce el GGUF Q4_K_M a un conjunto de programas `.loom` y una tarjeta `model.json` que `loom-serve` interpreta sobre el runtime ROCm/hrx-system.

El paquete no incluye cabeza MTP (multi-token prediction) en el GGUF ni un drafter publicado para este modelo exacto, por lo que la decodificación especulativa figura como no aplicable en las mediciones. Tampoco se ha determinado el soporte de tool calling, modo de razonamiento ni estrategia de muestreo: la model card los marca explícitamente como "not determined". La entrada de imagen no está soportada en Loom, aunque el modelo upstream sí la tiene.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, con procesamiento de documentos largos (se miden prefill de prompts de 1k a 32k tokens).
- Concurrencia limitada a una petición simultánea en el preset publicado.
- Límite de salida de 4.096 tokens por respuesta.
- Tool calling / function calling: no determinado en la información disponible.
- Modo de razonamiento o thinking: no determinado; "reasoning effort" no aplica.
- Decodificación especulativa: no aplica (sin cabeza MTP ni drafter).
- Entrada de imagen: no soportada por Loom (el modelo upstream sí la soporta).
- Entrada/salida de audio: no aplica.
- Capacidades multilingües: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Servicio de chat local en hardware AMD Strix Halo: el paquete se despliega con `loom-serve` o Lemonade y expone un endpoint compatible con OpenAI, lo que permite conectar clientes existentes sin adaptar el código de integración.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill de 1.061,7 tok/s en documentos de 32k, es adecuado para resumir o extraer información de contratos, informes o expedientes que no deben salir de la máquina.
- Asistente de desarrollo en estación de trabajo con GPU integrada: el modelo de 9B en Q4_K_M cabe en la memoria unificada de Strix Halo y permite autocompletado y explicación de código sin depender de la nube.
- Evaluación de runtimes de inferencia: el paquete sirve como banco de pruebas reproducible para comparar Loom frente a llama.cpp ROCm con el mismo GGUF, los mismos prompts y el mismo runner.
- Prototipado de pipelines RAG: la ventana de 40k tokens permite inyectar varios fragmentos recuperados en una sola petición, aunque la concurrencia de 1 petición obliga a serializar el tráfico.
- Investigación sobre portabilidad de GGUF a nuevos runtimes: los programas `.loom` generados automáticamente permiten estudiar la traducción de kernels y el rendimiento de prefill en aceleradores AMD.
- Integración en aplicaciones de escritorio con Lemonade: el comando `lemonade pull loom-draft/ornith-ai-Ornith-1.0-9B-loom` simplifica la instalación, aunque con la salvedad de que la versión publicada de Lemonade aún no sirve estos programas.

## Benchmarks y rendimiento

Mediciones del autor en runners AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, el mismo runner y los mismos prompts. Mediana de 3 sesiones; margen dentro de ±3 % considerado empate.

| Métrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 39,7 | +1 % |
| Decode, contexto 2k | 38,9 | +0 % |
| Decode, contexto 32k | 32,5 | +0 % |
| Prefill, documento 1k | 1618,1 | +59 % |
| Prefill, documento 2k | 1630,8 | +53 % |
| Prefill, documento 8k | 1536,3 | +43 % |
| Prefill, documento 16k | 1366,2 | +31 % |
| Prefill, documento 32k | 1061,7 | +12 % |
| 4 streams, decode agregado | no medido | — |
| Decodificación especulativa | no aplica | no aplica |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia en la model card.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma explícita; un GGUF Q4_K_M de 9B ocupa aproximadamente 5-6 GB de pesos, a lo que se suma la caché KV para hasta 40.960 tokens de contexto.
- GPU objetivo declarada: AMD Strix Halo (APU con memoria unificada), servida mediante `amdgpu://` en ROCm/hrx-system.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que depende del runtime Loom sobre ROCm.
- Cabe en GPU de consumo: el paquete está pensado para APUs Strix Halo; no se documenta compatibilidad con GPUs de consumo NVIDIA o AMD discretas.
- Opciones de despliegue: `loom-serve` (hrx-loom) y Lemonade; requiere compilar `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Ajustes recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: 39,7 tok/s de decode en prompt corto y 1.618,1 tok/s de prefill en documentos de 1k sobre Strix Halo a 85 W; el decode cae a 32,5 tok/s con 32k de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.0-9B-loom (este paquete) | 9B | 40.960 tokens | 39,7 tok/s decode; 1.618 tok/s prefill (Strix Halo, 85 W) | MIT | Hugging Face, runtime Loom en borrador |
| ornith-ai/Ornith-1.0-9B-GGUF | 9B | no disponible | Referencia de comparación en llama.cpp ROCm | no disponible | Hugging Face |
| llama.cpp ROCm `b1412` sirviendo el mismo GGUF | 9B | 65.536 tokens configurados (`-c 65536`) | Inferior en prefill entre un 12 % y un 59 %; decode empatado | MIT (llama.cpp) | Ampliamente disponible |

No se dispone de datos de benchmarks de calidad que permitan comparar Ornith-1.0-9B con otros modelos de 9B de la misma categoría.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit indicado.
- Concurrencia de una sola petición: no es adecuado para cargas con múltiples usuarios simultáneos sin escalado horizontal.
- Límite de salida de 4.096 tokens por respuesta, fijado en el preset.
- Sin soporte de entrada de imagen en Loom, pese a que el modelo upstream sí la ofrece.
- Tool calling, modo de razonamiento y estrategia de muestreo sin determinar: no deben asumirse en producción.
- Sin decodificación especulativa: no hay cabeza MTP en el GGUF ni drafter publicado.
- Ausencia de evidencia en las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`): no hay verificación publicada de que las salidas coincidan token a token con la referencia de llama.cpp.
- Dependencia de hardware: solo se ha medido en AMD Strix Halo; no hay datos para otras GPU.
- Sesgos, riesgo de alucinación y cobertura de idiomas: no disponible en la información proporcionada.
- Licencia MIT declarada en el paquete; las condiciones del modelo base no se detallan en la información disponible, por lo que conviene verificarlas antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/ornith-ai-Ornith-1.0-9B-loom
- Modelo base GGUF: https://huggingface.co/ornith-ai/Ornith-1.0-9B-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de medición (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50621468678
