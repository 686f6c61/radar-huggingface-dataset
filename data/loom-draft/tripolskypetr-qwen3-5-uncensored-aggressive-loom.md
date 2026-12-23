# loom-draft/tripolskypetr-Qwen3.5-Uncensored-Aggressive-loom

## Resumen

`loom-draft/tripolskypetr-Qwen3.5-Uncensored-Aggressive-loom` es un paquete de despliegue para el runtime Loom (ROCm/hrx-system) que empaqueta el checkpoint GGUF `Qwen3.5-2B-Uncensored-HauhauCS-Aggressive-Q4_K_M.gguf`, publicado por el usuario `tripolskypetr`. No es un modelo entrenado desde cero ni un fine-tune nuevo: es una conversión de formato generada automáticamente con la herramienta `loom-port` (commit `85a695125d`), sin intervención de un LLM en el proceso, que produce programas `.loom` y una tarjeta `model.json` para servir el GGUF en GPUs AMD.

El interés del paquete es de infraestructura más que de modelado: permite ejecutar un modelo de la familia Qwen3.5 de 2.000 millones de parámetros en cuantización Q4_K_M sobre AMD Strix Halo mediante una API compatible con OpenAI (`/v1/chat/completions`), con cifras de rendimiento medidas frente a llama.cpp ROCm. Según la model card, el paquete se publica como runtime en borrador (draft), por lo que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo sin compilar `loom-serve` desde el mismo commit de loom-port.

La licencia declarada es MIT y el paquete acumula 81 descargas y 0 likes en el momento de la consulta. La información disponible sobre el modelo subyacente (idiomas, arquitectura exacta, datos de entrenamiento) es muy limitada: la model card se centra en el empaquetado y en las mediciones de rendimiento, no en las características del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de la familia Qwen3.5; la model card no detalla la arquitectura) |
| Parametros totales | 2B (según el nombre del archivo GGUF: `Qwen3.5-2B-Uncensored-HauhauCS-Aggressive-Q4_K_M.gguf`) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete Loom sirve el preset incluido |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` para el runtime Loom |

Otros parámetros operativos declarados en la model card:

| Parametro | Valor |
|---|---|
| Concurrencia | 1 petición concurrente |
| Tokens máximos de salida | 4.096 (preset `max_tokens`) |
| API | `/v1/chat/completions` estilo OpenAI |
| Decodificación especulativa | No aplicable (sin cabezal MTP en el GGUF ni drafter publicado) |
| Entrada de imagen | No soportada por Loom (el modelo upstream sí la tiene) |
| Tool calling | No determinado |
| Razonamiento / thinking | No determinado |
| Sampling | No determinado |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del checkpoint subyacente ni su proceso de entrenamiento. Lo único que se puede afirmar con la información disponible es que el modelo base pertenece a la familia Qwen3.5, con 2.000 millones de parámetros según el nombre del archivo, y que ha pasado por un proceso de "uncensoring" y ajuste agresivo realizado por el autor `tripolskypetr` (indicado en el nombre `Uncensored-HauhauCS-Aggressive`), del que no se documentan datos, metodología ni volumen de entrenamiento.

La innovación técnica destacable de este repositorio no está en el modelo sino en el runtime: `loom-port` genera kernels y programas `.loom` a partir del GGUF sin un LLM en el bucle, y el paquete se sirve con `loom-serve` sobre ROCm. La model card menciona que el GGUF no incluye cabezal MTP y que no existe un drafter publicado para este modelo exacto, por lo que la decodificación especulativa queda marcada como no aplicable. Tampoco se documenta RLHF, DPO ni composición del dataset.

## Capacidades

- Generación de texto conversacional a través de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, lo que permite documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por respuesta según el preset.
- Concurrencia de una sola petición simultánea.
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado; el campo "reasoning effort" figura como no aplicable.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Entrada y salida de audio: no determinado.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Decodificación especulativa: no aplicable.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo con GPU AMD Strix Halo: el paquete expone un endpoint `/v1/chat/completions` con 40.960 tokens de contexto, adecuado para integrarse en clientes que ya hablan el protocolo OpenAI sin adaptadores adicionales.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill medido de 6.642,5 tok/s para documentos de 8k y 4.405,2 tok/s para 32k, el modelo puede resumir o responder preguntas sobre informes extensos en una sola pasada.
- Evaluación de rendimiento de runtimes alternativos: el paquete incluye mediciones frente a llama.cpp ROCm en el mismo hardware, por lo que sirve como banco de pruebas reproducible para comparar motores de inferencia en GPUs AMD.
- Prototipado de aplicaciones de chat en entornos sin GPU NVIDIA: al ejecutarse sobre ROCm y Strix Halo, permite desarrollar y probar integraciones de API antes de migrar a infraestructura de producción.
- Generación de texto creativo sin filtros de contenido: el checkpoint base está etiquetado como "Uncensored", orientado a casos donde se requiere menor rechazo de peticiones; debe usarse con políticas de moderación propias en producción.
- Despliegue mediante Lemonade: la model card documenta `lemonade pull loom-draft/tripolskypetr-Qwen3.5-Uncensored-Aggressive-loom`, lo que facilita la instalación en flujos de trabajo que ya utilizan Lemonade como gestor de modelos locales.
- Inferencia de baja latencia en un solo stream: con 142,0 tok/s de decodificación en prompt corto y 108,4 tok/s a 32k de contexto, es apto para aplicaciones interactivas de un único usuario.

## Benchmarks y rendimiento

La model card publica mediciones de rendimiento del runtime Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1413`) sobre AMD DevLab Dispatch Strix Halo a 85 W, con el mismo GGUF y los mismos prompts. No se publican benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros).

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 142,0 | +10 % |
| Decode tok/s, contexto 2k | 136,8 | +6 % |
| Decode tok/s, contexto 32k | 108,4 | +3 % |
| Prefill tok/s, documento 1k | 6.925,4 | +56 % |
| Prefill tok/s, documento 2k | 7.101,6 | +59 % |
| Prefill tok/s, documento 8k | 6.642,5 | +57 % |
| Prefill tok/s, documento 16k | 5.510,2 | +41 % |
| Prefill tok/s, documento 32k | 4.405,2 | +25 % |
| 4 streams, decode agregado tok/s | No medido | — |
| Decodificación especulativa, tokens aceptados | No aplicable | No aplicable |

Metodología declarada: mediana de 6 sesiones (cada sesión, mediana de sus muestras: 3 muestras para `decode_32k` y `prefill_8k`, 4 para `decode_2k`, una para el resto); Loom cronometrado por el cliente y llama.cpp por su servidor; sin ajuste fino de parámetros en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; medición del 2026-12-20 en el runner X2-LA05-S01-D05. Un margen dentro de ±3 % se considera empate. La roofline no se calculó.

La sección de corrección de la model card indica que las puertas `kernel_tests` y `golden` no tienen evidencia registrada, y que la comparación token a token frente a la referencia de llama.cpp (`compare`) presenta divergencias (el texto disponible se corta en ese punto).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint es Q4_K_M de un modelo de 2B, pero la model card no publica cifras de memoria.
- GPU objetivo documentada: AMD Strix Halo (mediciones en AMD DevLab Dispatch Strix Halo, runner X2-LA05-S01-D05, límite de 85 W).
- Compatibilidad con GPU de consumo: no disponible; el paquete está orientado a ROCm y no se documenta soporte para GPUs NVIDIA ni Apple Silicon.
- Opciones de despliegue: `loom-serve` (instalable con `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull`), y compilación manual de `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Ajustes recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, usa CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: 142,0 tok/s de decodificación en prompt corto, 136,8 tok/s a 2k y 108,4 tok/s a 32k; prefill entre 7.101,6 tok/s (documento de 2k) y 4.405,2 tok/s (documento de 32k).
- Advertencia de despliegue: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavía; es necesario compilar `loom-serve` desde el commit indicado.

## Comparativa con modelos similares

No se dispone de datos de calidad del modelo (benchmarks de razonamiento, código o matemáticas) que permitan una comparativa rigurosa frente a alternativas. La comparativa disponible en la documentación es exclusivamente de motor de inferencia:

| Aspecto | Loom (este paquete) | llama.cpp ROCm (`b1413`) |
|---|---|---|
| Modelo servido | Mismo GGUF Q4_K_M | Mismo GGUF Q4_K_M |
| Hardware | AMD Strix Halo, 85 W | AMD Strix Halo, 85 W |
| Decode prompt corto | 142,0 tok/s | Inferior en un 10 % |
| Prefill documento 2k | 7.101,6 tok/s | Inferior en un 59 % |
| Prefill documento 32k | 4.405,2 tok/s | Inferior en un 25 % |
| Estado de publicación | Runtime en borrador | Versión estable publicada |
| API | `/v1/chat/completions` estilo OpenAI | Servidor propio de llama.cpp |

Comparativa con otros modelos de 2B (Qwen, Llama, Gemma): no disponible en la información proporcionada.

## Limitaciones y advertencias

- El paquete se publica como runtime en borrador: hrx-loom 0.3.0 y Lemonade publicados no pueden servirlo; requiere compilar `loom-serve` desde el commit `85a695125d` de loom-port.
- Las puertas de corrección `kernel_tests` y `golden` no tienen evidencia registrada, y la comparación token a token frente a la referencia de llama.cpp (`compare`) muestra divergencias según el texto disponible de la model card.
- Concurrencia limitada a una petición simultánea, lo que restringe su uso en servicios multiusuario.
- Salida máxima de 4.096 tokens por respuesta según el preset, insuficiente para tareas de generación muy extensa en una sola llamada.
- Tool calling, razonamiento/thinking, sampling y audio figuran como "no determinado": no deben asumirse en producción sin verificación previa.
- La entrada de imagen no está soportada por Loom aunque el modelo upstream sí la tenga.
- El checkpoint base está etiquetado como "Uncensored" y "Aggressive": es esperable un menor rechazo de peticiones sensibles, por lo que se recomienda moderación propia y revisión de políticas antes de exponerlo a usuarios finales.
- No se declaran idiomas soportados ni datos de entrenamiento, por lo que no se puede garantizar el rendimiento multilingüe.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al tratarse de un modelo de 2B cuantizado a Q4_K_M, es razonable esperar una fiabilidad inferior a la de modelos de mayor tamaño, aunque no hay mediciones que lo cuantifiquen.
- Licencia MIT declarada en el repositorio del paquete; no se detalla la licencia del checkpoint base `tripolskypetr/Qwen3.5-Uncensored-Aggressive-GGUF` ni la del modelo Qwen3.5 original, que conviene verificar antes de uso comercial.
- Las mediciones de rendimiento se realizaron en runners de AMD DevLab que varían entre sesiones, con 6 sesiones por métrica y muestras reducidas en algunas filas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/tripolskypetr-Qwen3.5-Uncensored-Aggressive-loom
- Modelo base (GGUF): https://huggingface.co/tripolskypetr/Qwen3.5-Uncensored-Aggressive-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50648825318
