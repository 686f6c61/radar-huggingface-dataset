# loom-draft/spellbreak-Inkling-2-Mini-uncensored-loom

## Resumen

`loom-draft/spellbreak-Inkling-2-Mini-uncensored-loom` es un paquete de despliegue para el runtime Loom (ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF `Inkling-2-Mini-uncensored-Q4_K_M.gguf` del autor spellbreak, sin modificar sus pesos. No es un modelo nuevo: es una conversión del GGUF a programas `.loom` más una tarjeta `model.json`, generada automáticamente con la herramienta `loom-port` (commit `85a695125d`) sin intervención de un LLM en el proceso.

Su relevancia es de infraestructura más que de modelado: permite servir el modelo en GPUs AMD Strix Halo mediante `loom-serve` o Lemonade, con una API compatible con OpenAI (`/v1/chat/completions`). El paquete se publica como borrador de runtime: la versión publicada de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo, y hace falta compilar `loom-serve` desde el mismo commit de loom-port.

Los datos técnicos del modelo subyacente (arquitectura, número de parámetros, datos de entrenamiento) no están documentados en la información disponible; la model card se centra exclusivamente en el rendimiento del runtime Loom frente a llama.cpp ROCm.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom) |
| Tipos de cuantización | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |
| Tokens máximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| Modelo base | spellbreak/Inkling-2-Mini-uncensored-GGUF |
| Tamaño del repositorio | 0,0 GB (según metadatos de Hugging Face) |

## Arquitectura y entrenamiento

No hay información disponible sobre la arquitectura del modelo subyacente (transformer, MoE, híbrido, etc.), el número de parámetros, el volumen de tokens de entrenamiento ni el proceso de alineación (RLHF, DPO u otros). La model card no describe el modelo en sí, sino el paquete de despliegue.

Lo que sí se documenta es la cadena de herramientas: el GGUF original se convierte a programas `.loom` mediante `loom-port` (commit `85a695125d`), construido contra ROCm/hrx-system `cffb8e5e85` con backports de runtime propios. El paquete incluye un preset de memoria con `--pool_backing=fixed` (reserva el pool por adelantado en lugar de crecimiento elástico) y la opción `completion_spin_ns=4294967295`, que activa espera activa de las finalizaciones de GPU consumiendo CPU mientras hay trabajo en vuelo. No hay cabecera MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificación especulativa no está disponible.

## Capacidades

- Generación de texto mediante API estilo OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición.
- Salida limitada a 4.096 tokens por defecto (preset `max_tokens`).
- Concurrencia de una sola petición simultánea.
- Tool calling: estado no determinado en la model card.
- Razonamiento / thinking: no aplicable según la model card (no hay modo de razonamiento expuesto).
- Esfuerzo de razonamiento: no determinado.
- Decodificación especulativa: no aplicable (sin cabecera MTP ni drafter).
- Entrada de imagen: no soportada por Loom, aunque el modelo original sí la soporta.
- Entrada/salida de audio: no aplicable.
- Muestreo: no determinado.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Servicio local de chat en GPU AMD Strix Halo: el paquete está pensado para ejecutarse con `loom-serve` sobre `amdgpu://` en equipos con memoria unificada, ofreciendo un endpoint compatible con OpenAI para integrarse en aplicaciones existentes sin cambiar el cliente.
- Integración con Lemonade: una vez que una versión de hrx-loom incluya el commit requerido, `lemonade pull loom-draft/spellbreak-Inkling-2-Mini-uncensored-loom` permite desplegar el modelo con un solo comando en el flujo de Lemonade.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por petición, el modelo puede recibir documentos de hasta 32k tokens; el rendimiento medido de prefill en Loom es de 59,9 tok/s a 32k frente a 115,3 tok/s a 16k y 318,6 tok/s a 1k.
- Evaluación comparativa de runtimes: el paquete sirve como banco de pruebas reproducible para medir Loom frente a llama.cpp ROCm con el mismo GGUF, el mismo runner y los mismos prompts.
- Experimentación con modelos sin censura: el checkpoint base es una variante "uncensored" de Inkling-2-Mini, útil para investigación sobre comportamiento de modelos sin filtros de seguridad, siempre que se asuma el riesgo asociado.
- Desarrollo de herramientas del ecosistema Loom: al ser un paquete generado por `loom-port`, sirve para validar el generador y el runtime en un modelo concreto antes de portar otros checkpoints.
- Pruebas de regresión de kernels: la model card define puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) que permiten verificar la fidelidad numérica de los kernels generados frente a llama.cpp y frente a una ejecución f32 del mismo GGUF.

## Benchmarks y rendimiento

Rendimiento del runtime Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1414`), medido el 2026-12-22 en runners AMD DevLab Dispatch Strix Halo (X2-LA03-S03-D01) con límite de 85 W, mismo GGUF, mismos prompts y sin ajuste fino en ninguno de los dos motores:

| Métrica | Loom (tok/s) | Margen frente al mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 31,1 | -26 % |
| Decode, contexto de 2k | 28,3 | -21 % |
| Decode, contexto de 32k | 19,3 | -12 % |
| Prefill, documento de 1k | 318,6 | -54 % |
| Prefill, documento de 2k | 269,9 | -63 % |
| Prefill, documento de 8k | 189,5 | -74 % |
| Prefill, documento de 16k | 115,3 | -83 % |
| Prefill, documento de 32k | 59,9 | -90 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa | no aplicable | no aplicable |

Notas de metodología: los valores son la mediana de 3 sesiones (mediana de 4 muestras para `decode_2k`; una muestra para el resto). Loom se cronometra desde el cliente y llama.cpp desde su servidor. llama.cpp se ejecuta con `-ngl 99 -cram 0 -c 65536 -np 1`. El margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. No se calculó el techo roofline. Las cifras de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la model card.

No se han publicado resultados de benchmarks del modelo subyacente (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (el tamaño del GGUF no consta en los metadatos; el repositorio figura con 0,0 GB).
- GPU objetivo: AMD Strix Halo (memoria unificada), con runners AMD DevLab Dispatch a 85 W en las mediciones publicadas.
- GPU consumer: no hay datos sobre compatibilidad con RTX 4090 u otras GPU NVIDIA; el runtime Loom está orientado a ROCm/AMD.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o compilado desde loom-port `85a695125d`), Lemonade (pendiente de soporte en la versión publicada) y llama.cpp ROCm como alternativa funcional.
- Throughput medido en Strix Halo: decode de 31,1 tok/s con prompt corto y 19,3 tok/s a 32k de contexto; prefill de 318,6 tok/s con 1k y 59,9 tok/s con 32k.
- Latencia: no publicada de forma explícita; se deriva de las cifras de throughput anteriores.
- Memoria: el preset usa `--pool_backing=fixed`, que reserva el pool completo al arrancar.

## Comparativa con modelos similares

| Aspecto | Este paquete (Loom) | Mismo GGUF en llama.cpp ROCm | Modelo base spellbreak/Inkling-2-Mini-uncensored-GGUF |
|---|---|---|---|
| Formato | Programas `.loom` + `model.json` | GGUF directo | GGUF |
| Licencia | MIT | MIT (heredada) | MIT (heredada) |
| Contexto | 40.960 tokens por petición | Configurable (medido con 65.536) | no disponible |
| Decode, prompt corto | 31,1 tok/s | Superior en un 26 % | no disponible |
| Prefill 32k | 59,9 tok/s | Superior en un 90 % | no disponible |
| Concurrencia | 1 petición | Configurable con `-np` | no disponible |
| Entrada de imagen | No soportada | No soportada | Soportada según la model card |
| Estado | Borrador de runtime | Estable | Publicado |

No hay datos de benchmarks de calidad del modelo que permitan compararlo con alternativas de su misma categoría.

## Limitaciones y advertencias

- Es un borrador de runtime: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port.
- Rendimiento inferior a llama.cpp ROCm en todas las métricas medidas, con márgenes de entre -12 % y -90 %.
- Las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia", por lo que no hay garantía publicada de fidelidad numérica frente a la referencia.
- Concurrencia limitada a una sola petición simultánea; no sirve para cargas con múltiples usuarios concurrentes sin escalado horizontal.
- La variante "uncensored" del modelo base implica mayor probabilidad de generar contenido inapropiado o no filtrado; requiere controles propios en producción.
- Sin modo de razonamiento ni decodificación especulativa.
- La entrada de imagen del modelo original no está disponible en Loom.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación del modelo subyacente.
- El repositorio figura con 0,0 GB y 0 descargas, lo que sugiere un paquete recién publicado y sin validación comunitaria.
- La licencia MIT permite uso comercial, pero el modelo base es una variante sin censura: la responsabilidad sobre el contenido generado recae en el despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/spellbreak-Inkling-2-Mini-uncensored-loom
- Modelo base: https://huggingface.co/spellbreak/Inkling-2-Mini-uncensored-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch run 50988798239): https://github.com/loom-fun/loom-port/actions/runs/50988798239
