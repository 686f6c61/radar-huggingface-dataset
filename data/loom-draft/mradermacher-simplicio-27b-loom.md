# loom-draft/mradermacher-Simplicio-27B-loom

## Resumen

Simplicio-27B es un modelo de lenguaje de 27.000 millones de parámetros del que este repositorio no publica los pesos originales, sino un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF cuantizado en Q4_K_M de `mradermacher/Simplicio-27B-GGUF`. El paquete lo publica el usuario `loom-draft` y está orientado específicamente a la aceleración AMD Loom sobre GPUs Strix Halo (APUs de AMD con memoria unificada), un nicho de inferencia local que hasta ahora dependía de llama.cpp con ROCm o Vulkan.

El interés de este repositorio no reside en el modelo en sí, sino en la capa de ejecución: `loom-port` traduce el GGUF sin modificar a programas Loom y expone un servidor compatible con la API de OpenAI (`/v1/chat/completions`). Los datos publicados muestran mejoras de prefill de entre el 24 % y el 45 % frente al mejor backend de llama.cpp en documentos de 1k a 16k tokens, con un decode prácticamente empatado (13,5 tok/s en prompt corto, 11,0 tok/s a 32k de contexto) sobre un runner Strix Halo limitado a 85 W.

Es relevante ahora porque demuestra que el ecosistema GGUF puede servirse en hardware AMD integrado con una ruta de compilación propia (Bazel, hrx-system) y sin reentrenar ni recuantizar el modelo, aunque el runtime es todavía un borrador y no está incluido en las versiones publicadas de hrx-loom.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del GGUF base Simplicio-27B; el paquete Loom no la documenta) |
| Parametros totales | 27B (según el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (única incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura del modelo subyacente ni su proceso de entrenamiento: no hay información sobre número de tokens, composición del dataset, uso de RLHF o DPO, ni innovaciones como decodificación especulativa o atención lineal. Lo único deducible del nombre y del checkpoint base es que se trata de un transformer de 27.000 millones de parámetros, distribuido originalmente por `mradermacher` en GGUF y aquí reempaquetado sin modificar el checkpoint.

La contribución técnica del paquete es la capa de portabilidad: `loom-port` (commit `85a695125d`) genera kernels y programas Loom a partir del GGUF, compilados contra `ROCm/hrx-system` (`cffb8e5e85`) con backports de runtime. El servidor `loom-serve` expone la API de OpenAI y aplica un preset con dos ajustes clave: `completion_spin_ns=4294967295`, que activa espera activa en las finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo), y `--pool_backing=fixed`, que reserva el pool de memoria por adelantado en lugar de crecer de forma elástica. El GGUF no incluye cabeza MTP ni hay drafter publicado para este modelo exacto, por lo que la decodificación especulativa no aplica.

## Capacidades

- Generación de texto conversacional a través de un endpoint compatible con OpenAI (`/v1/chat/completions`), con un máximo de 4.096 tokens de salida por petición (límite del preset `max_tokens`).
- Contexto de hasta 40.960 tokens por petición, validado en las pruebas de rendimiento con documentos de hasta 32k.
- Concurrencia limitada a una petición simultánea.
- Tool calling: estado no determinado en la model card.
- Razonamiento o modo de pensamiento: estado no determinado.
- Esfuerzo de razonamiento configurable: estado no determinado.
- Entrada de imagen: no soportada por Loom, aunque el modelo original sí la admite según la propia model card.
- Entrada y salida de audio: no aplica.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Servir el modelo en un equipo con APU AMD Strix Halo: el paquete está pensado para ejecutarse con `loom-serve` sobre `amdgpu://` con memoria unificada, lo que permite correr un 27B en Q4_K_M sin GPU dedicada y con un prefill de unos 500 tok/s en documentos de 1k a 8k.
- Procesamiento de documentos largos en local: los 40.960 tokens de contexto y el prefill de 422,6 tok/s a 16k lo hacen adecuado para resumir o extraer información de contratos, informes o expedientes que no deben salir de la máquina.
- Asistente conversacional de un solo usuario: con 13,5 tok/s de decode en prompt corto y 13,2 tok/s tras 2k de contexto, es viable para uso interactivo individual, no para atención al cliente con muchas sesiones simultáneas.
- Evaluación comparativa de motores de inferencia: el repositorio incluye la metodología completa (mediana de 3 sesiones, mismos prompts, mismo runner, llama.cpp ROCm `b1412` con `-ngl 99 -cram 0 -c 65536 -np 1`) y sirve como referencia reproducible para medir Loom frente a llama.cpp en Strix Halo.
- Integración en Lemonade: el paquete se puede instalar con `lemonade pull loom-draft/mradermacher-Simplicio-27B-loom`, lo que facilita desplegarlo dentro de una plataforma local ya existente, siempre que la versión de hrx-loom incluya el commit necesario.
- Pruebas de portabilidad de GGUF a nuevos backends: al generarse con `loom-port` sin LLM en el bucle, el flujo es replicable para otros checkpoints GGUF y permite validar la ruta de compilación Bazel + hrx-system en hardware AMD.
- Generación de texto por lotes en un único flujo: el prefill de 297,9 tok/s a 32k permite procesar prompts muy largos en una sola pasada, aunque el decode a esa profundidad cae a 11,0 tok/s.

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo a 85 W de límite de potencia, frente a llama.cpp ROCm `b1412` con el mismo GGUF, los mismos prompts y los mismos argumentos de servidor (`-ngl 99 -cram 0 -c 65536 -np 1`). Valores: mediana de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 13,5 | +2 % |
| Decode tok/s, contexto 2k | 13,2 | +1 % |
| Decode tok/s, contexto 32k | 11,0 | -4 % |
| Prefill tok/s, documento 1k | 484,3 | +44 % |
| Prefill tok/s, documento 2k | 504,0 | +45 % |
| Prefill tok/s, documento 8k | 500,6 | +42 % |
| Prefill tok/s, documento 16k | 422,6 | +24 % |
| Prefill tok/s, documento 32k | 297,9 | -5 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa | no aplica | no aplica |

El margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; un margen dentro de ±3 % se considera empate por el ruido del mismo runner. No se calculó el techo roofline. No hay datos de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Un 27B en Q4_K_M ocupa del orden de 16-17 GB de pesos, más overhead de contexto; el paquete está orientado a memoria unificada de Strix Halo, no a VRAM dedicada.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), medido en runners DevLab Dispatch a 85 W. No hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: no hay evidencia de funcionamiento en GPUs consumer NVIDIA; el runtime Loom apunta a `amdgpu://`.
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"` y descarga con `loom-fetch`), o Lemonade mediante `lemonade pull`. Las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: decode de 11,0 a 13,5 tok/s según contexto; prefill de 297,9 a 504,0 tok/s según longitud del documento; una sola petición concurrente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Simplicio-27B (paquete Loom Q4_K_M) | 27B | 40.960 tokens (preset Loom) | 13,5 tok/s decode corto; 484,3 tok/s prefill 1k en Strix Halo | MIT | Paquete Loom en HF; runtime en borrador |
| Simplicio-27B GGUF (mradermacher) | 27B | no disponible | Referencia de comparación en las mismas pruebas (llama.cpp ROCm) | MIT (según el paquete) | GGUF en HF, servible con llama.cpp |
| llama.cpp ROCm `b1412` sobre el mismo GGUF | 27B | 65.536 configurado (`-c 65536`) | Base de comparación: hasta un 45 % menos de prefill que Loom en documentos de 2k | MIT | Runtime estable y ampliamente usado |

No se dispone de datos de otros modelos de 27B comparables en la información proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con loom-port `85a695125d` contra hrx-system `cffb8e5e85`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos hasta que se incluya esa revisión. Es necesario compilar `loom-serve` manualmente.
- Sin evidencia de corrección: las cuatro puertas de la model card (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence". No hay validación publicada de que la salida coincida con la referencia de llama.cpp ni de que las probabilidades se aproximen al cálculo exacto del modelo.
- Concurrencia de una sola petición: no es adecuado para servir a varios usuarios simultáneos.
- Límite de 4.096 tokens de salida por petición impuesto por el preset.
- Sin soporte de imagen en Loom, pese a que el modelo original sí la admite.
- Tool calling, razonamiento y muestreo figuran como "not determined": no se debe asumir su funcionamiento en producción.
- Decodificación especulativa no disponible: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto.
- El margen negativo a 32k (-4 % en decode, -5 % en prefill) indica que la ventaja de Loom se diluye en contextos muy largos.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU; en equipos con CPU limitada puede ser contraproducente.
- Sesgos, riesgo de alucinación y cobertura idiomática: no disponibles; la model card no documenta evaluación de calidad.
- Licencia MIT declarada en el paquete, pero la información no detalla las condiciones del checkpoint base más allá de la etiqueta heredada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Simplicio-27B-loom
- Checkpoint base GGUF: https://huggingface.co/mradermacher/Simplicio-27B-GGUF
- loom-port (generador): https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50614286825
