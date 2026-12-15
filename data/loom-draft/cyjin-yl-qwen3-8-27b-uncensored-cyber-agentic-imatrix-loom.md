# loom-draft/cyjin-yl-Qwen3.8-27B-Uncensored-Cyber-agentic-imatrix-loom

## Resumen

`loom-draft/cyjin-yl-Qwen3.8-27B-Uncensored-Cyber-agentic-imatrix-loom` es un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF sin modificar `cyjin-yl/Qwen3.8-27B-Uncensored-Cyber-agentic-imatrix-GGUF`, en su variante `IQ4_XS-imatrix-fromq8`. Lo publica el usuario `loom-draft` y no es un modelo entrenado desde cero, sino una conversión de un GGUF de terceros a un formato ejecutable por el runtime Loom de AMD (ROCm/hrx-system), orientado a GPU integradas Strix Halo (gfx1151).

El interés del paquete es de infraestructura más que de modelado: permite servir un modelo de 27B cuantizado en IQ4_XS sobre hardware AMD con una API compatible con OpenAI (`/v1/chat/completions`), sin depender de llama.cpp. El modelo subyacente es un fine-tune "uncensored" de la familia Qwen3.8 orientado a tareas de ciberseguridad y flujos agénticos, según el nombre del checkpoint.

La ficha se publica como borrador: el repositorio tiene 0 descargas, 0 likes, tamaño de 0,0 GB y las mediciones de rendimiento y las puertas de corrección aparecen como "not yet re-measured". La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del checkpoint base; familia Qwen3.8, transformer) |
| Parametros totales | 27B (según el nombre del checkpoint; no verificado en la información) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom) |
| Tipos de cuantizacion | IQ4_XS con imatrix, derivada de Q8 (`IQ4_XS-imatrix-fromq8`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` y `weights.loom` |
| Tokens máximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| Runtime | Loom (hrx-loom 0.3.0 con backports de loom-port `40c6eb6cf9`) |
| Plataforma objetivo | AMD Strix Halo (gfx1151), ROCm/hrx-system `4804a0259e` |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo subyacente más allá de su nombre: `Qwen3.8-27B-Uncensored-Cyber-agentic-imatrix`. Se trata de un fine-tune de la familia Qwen3.8 con 27.000 millones de parámetros, afinado para eliminar filtros de contenido ("uncensored") y orientado a tareas de ciberseguridad y uso agéntico. No se han publicado en esta información datos sobre número de tokens de entrenamiento, composición del dataset, ni si se empleó RLHF, DPO u otra técnica de alineamiento.

La contribución técnica del paquete es la conversión a Loom: `loom-port` (commit `40c6eb6cf9`) genera programas `.loom` y un `model.json` a partir del GGUF original, sin intervención de un LLM en el bucle. El runtime resultante expone una API compatible con OpenAI y aplica dos ajustes relevantes de rendimiento: `completion_spin_ns=4294967295` (espera activa de completados de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). El paquete es un borrador y requiere compilar `loom-serve` desde el commit indicado, ya que hrx-loom 0.3.0 publicado y Lemonade todavía no pueden servirlo.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida máxima de 4.096 tokens por respuesta (límite del preset).
- Tool calling: estado "not determined" en la model card; no hay evidencia registrada.
- Razonamiento / modo thinking: estado "not determined"; no hay evidencia registrada.
- Esfuerzo de razonamiento configurable: "not determined".
- Entrada de imagen: no soportada por Loom, aunque el modelo original sí la soporta.
- Entrada/salida de audio: no aplicable.
- Decodificación especulativa: no aplicable en este paquete.
- Muestreo (temperature, top_k, seed, penalizaciones): "not determined".
- Multilingüismo: no disponible; la model card no declara idiomas.

## Casos de uso

- Servicio local de chat sobre GPU AMD Strix Halo: desplegar un modelo de 27B cuantizado en IQ4_XS en un Ryzen AI Max+ 395 usando `loom-serve` y consumirlo desde una aplicación cliente mediante la API compatible con OpenAI, sin depender de CUDA ni de llama.cpp.
- Evaluación comparativa de runtimes: medir el rendimiento y la fidelidad numérica de Loom frente a llama.cpp sobre el mismo GGUF, usando las puertas de corrección (`golden`, `compare`, `kl`, `sampling`) que el propio paquete define.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por petición, analizar contratos, informes o código fuente extenso en una sola pasada, siempre que la salida quepa en los 4.096 tokens del preset.
- Asistencia en tareas de seguridad ofensiva y defensiva: el checkpoint está afinado explícitamente para ciberseguridad y sin filtros de contenido, lo que lo hace apto para revisión de vulnerabilidades, análisis de tráfico o generación de scripts de prueba en entornos controlados.
- Prototipado de flujos agénticos: el nombre del checkpoint indica orientación agéntica, aunque el soporte de tool calling en Loom está sin determinar; sirve para experimentar con bucles multi-turno mientras se valida la puerta `agent`.
- Integración en pipelines de desarrollo: sustituir llamadas a APIs en la nube por un endpoint local `http://127.0.0.1:8080/v1/chat/completions` en entornos con requisitos de privacidad o sin conectividad.
- Investigación sobre cuantización IQ4_XS con imatrix: el paquete permite reproducir la conversión desde el GGUF original y comparar la calidad de la cuantización frente a Q8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las mediciones para Strix Halo "are not yet re-measured" y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen sin ejecución registrada. No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la información. Un modelo de 27B en IQ4_XS ocupa del orden de 14-16 GB de pesos, pero el paquete no publica la cifra exacta.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete está generado para el runtime Loom sobre ROCm y no se menciona soporte CUDA.
- Opciones de despliegue: `loom-serve` (compilado desde loom-port `40c6eb6cf9` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) o Lemonade mediante `lemonade pull`, aunque la model card advierte de que la versión publicada de hrx-loom 0.3.0 y Lemonade todavía no pueden servir este paquete.
- Ajustes de rendimiento recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles; las mediciones están pendientes de repetir.
- Concurrencia: 1 petición simultánea.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| loom-draft/cyjin-yl-Qwen3.8-27B-Uncensored-Cyber-agentic-imatrix-loom | 27B (según nombre) | 40.960 tokens | Loom (`.loom`) | MIT | Borrador, sin mediciones |
| cyjin-yl/Qwen3.8-27B-Uncensored-Cyber-agentic-imatrix-GGUF | 27B (según nombre) | no disponible | GGUF | MIT (heredada) | Checkpoint base, ejecutable con llama.cpp |
| Qwen3.8-27B (modelo original de la familia) | 27B | no disponible | safetensors / GGUF | no disponible | Sin el ajuste "uncensored" ni el enfoque en ciberseguridad |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa. La diferencia principal frente al checkpoint base es el formato de ejecución (Loom frente a GGUF/llama.cpp) y el hardware objetivo (AMD Strix Halo).

## Limitaciones y advertencias

- Paquete en estado de borrador: 0 descargas, 0 likes y tamaño de repositorio de 0,0 GB, lo que sugiere que los artefactos pueden no estar completos o publicados.
- Requiere compilar `loom-serve` desde un commit concreto de loom-port; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo.
- Todas las puertas de corrección y las mediciones de rendimiento están sin ejecutar; no hay evidencia de que la salida coincida con la de llama.cpp.
- El modelo subyacente es un fine-tune "uncensored": puede generar contenido sensible o inapropiado y no se han documentado sus salvaguardas. El uso en producción exige filtros y supervisión propios.
- Enfoque declarado en ciberseguridad: riesgo de uso dual; conviene restringir su despliegue a entornos autorizados.
- Tool calling, modo thinking, esfuerzo de razonamiento y muestreo están sin determinar en Loom.
- La entrada de imagen del modelo original no está soportada por el runtime Loom.
- Contexto limitado a 40.960 tokens por petición y salida a 4.096 tokens; una sola petición concurrente.
- No se declaran idiomas soportados; el comportamiento multilingüe no está verificado.
- La licencia MIT se declara en el paquete, pero no se detallan las condiciones del checkpoint base ni del modelo original de Qwen.
- No hay información sobre sesgos, datos de entrenamiento ni evaluación de alucinación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/cyjin-yl-Qwen3.8-27B-Uncensored-Cyber-agentic-imatrix-loom
- Checkpoint base: https://huggingface.co/cyjin-yl/Qwen3.8-27B-Uncensored-Cyber-agentic-imatrix-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
