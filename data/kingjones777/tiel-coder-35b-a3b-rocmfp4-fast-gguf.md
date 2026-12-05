# kingjones777/Tiel-Coder-35B-A3B-ROCmFP4-FAST-GGUF

## Resumen

Tiel-Coder-35B-A3B-ROCmFP4-FAST-GGUF es una cuantización de un modelo de lenguaje de tipo mezcla de expertos (MoE) orientada específicamente a hardware AMD integrado, en concreto el Ryzen AI Max+ 395 "Strix Halo" con GPU Radeon 8060S (arquitectura gfx1151). El modelo subyacente es Ornith-1.5-35B-A3B, afinado para codificación agéntica por el autor peculiar-ragdoll, y esta versión es una recuantización realizada por kingjones777 a partir del GGUF `UD-Q8_K_XL` publicado por el afinador original.

La relevancia de esta ficha es doble. Por un lado, documenta un caso poco habitual de cuantización de 4 bits sobre pesos ya cuantizados a 8 bits, con el objetivo de reducir el peso de 35,81 GiB a 17,37 GiB. Por otro, introduce los tipos de tensor ROCmFP4 (4,251 bits por peso) definidos en el fork ROCmFPX de llama.cpp, que no existen en el repositorio upstream y que requieren compilación específica para gfx1151.

El modelo cuenta con 34.660.610.688 parámetros totales y una ventana de contexto declarada de hasta 262.144 tokens, aunque las pruebas publicadas se han realizado con 32.768 y 131.072 tokens. La licencia es Apache 2.0. No se han publicado resultados de benchmarks de calidad en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), soporte de runtime `qwen35moe` en ROCmFPX; tower de visión disponible en el repo de origen (`mmproj`) |
| Parametros totales | 34.660.610.688 |
| Parametros activos | no disponible (no se indica el número de expertos activos ni el reparto por token) |
| Longitud de contexto | hasta 262.144 tokens (según model card); probado a 32.768 y 131.072 |
| Tipos de cuantizacion | ROCmFP4 (`TYPE_101`, 4,251 bpw) en atención, expertos MoE y `token_embd.weight`; `output.weight` en Q6_K; normas y sesgos en F32; `general.file_type` = 103 (`Q4_0_ROCMFP4_FAST`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (17,37 GiB; repo de 18,6 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos identificado en el runtime como `qwen35moe`, lo que sugiere una familia derivada de Qwen con capa MoE. El modelo incorpora además un tower de visión (`mmproj`) disponible en el repositorio de origen, lo que habilita entrada multimodal en la estirpe base, aunque esta cuantización concreta solo publica pesos de lenguaje.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo base Ornith-1.5-35B-A3B ni del afinado Tiel-Coder. La model card se centra exclusivamente en el proceso de cuantización: se partió del GGUF `UD-Q8_K_XL` (35,81 GiB) y se aplicó `--allow-requantize`, es decir, cuantización sobre cuantización, un camino con mayor pérdida que cuantizar desde BF16/F32. El autor declara explícitamente esta procedencia para que el usuario pueda ponderarla frente a un Q4 construido desde precisión completa.

La innovación técnica destacable no está en el modelo sino en el formato: los tipos de tensor ROCmFP4 están definidos en el fork ROCmFPX de llama.cpp (commit `d3ca537`), que añade tanto los tipos de cuantización como el soporte de `qwen35moe`. El binario upstream de llama.cpp no puede cargar estos ficheros. Adicionalmente, el lm head se mantiene en Q6_K en lugar de 4 bits porque cada token muestreado pasa por él y su error incide directamente en el argmax; el autor verifica el tipo por nombre exacto de tensor, ya que `output.weight` es subcadena de `attn_output.weight`.

## Capacidades

- Generación de texto conversacional y finalización de código, con orientación declarada a codificación agéntica.
- Modo de razonamiento conmutables mediante `chat_template_kwargs.enable_thinking` (etiquetas think), desactivado por defecto en los comandos de ejemplo.
- Soporte de tool calling / function calling: las pruebas del motor Super Roc reportan 7/8 en modo requerido y 7/8 en modo automático.
- Soporte de plantillas de chat Jinja (`--jinja`), necesarias para el formateo correcto de turnos y herramientas.
- Capacidad multimodal potencial vía tower de visión (`mmproj`) presente en el repositorio de origen, no incluida en esta cuantización.
- Contexto largo: hasta 262.144 tokens según la model card, con caché de prompt funcional (6.962 de 6.986 tokens reutilizados en el segundo turno en la prueba publicada).
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistencia de código en local sobre estación de trabajo AMD: el modelo cabe en 18,0 GiB de memoria GTT en un Ryzen AI Max+ 395 con 128 GB, lo que permite ejecutar un MoE de 34,7 mil millones de parámetros sin GPU discreta y con generación de 60-75 tok/s.
- Agente de codificación multi-paso: la combinación de tool calling (7/8 en las pruebas), contexto de 131.072 tokens y plantilla Jinja permite encadenar lecturas de ficheros, ediciones y ejecución de comandos en un bucle agéntico local.
- Revisión de repositorios completos: con 131.072 tokens de contexto cargados y caché de prompt eficiente, es viable pasar varios ficheros fuente en una sola sesión y mantener el estado entre turnos sin reprocesar el prefijo.
- Servidor de inferencia personal o de equipo pequeño: `llama-server` con `--n-gpu-layers 999` y `--flash-attn on` expone una API compatible con endpoints, lo que permite integrarlo en editores, plugins o scripts internos sin depender de la nube.
- Automatización de tareas de refactorización por lotes: el throughput de preprocesado de prompt (1.174 tok/s en llama.cpp, hasta 1.841 tok/s a 8k en Super Roc) hace rentable procesar prompts largos de contexto repetidamente.
- Despliegue en entornos con restricciones de privacidad: al ser Apache 2.0 y ejecutarse íntegramente en local, es apto para código propietario que no puede salir de la red corporativa.
- Integración vía Lemonade: los comandos publicados permiten instalar y conversar con el modelo desde el gestor Lemonade apuntando al binario ROCm de Super Roc, útil para equipos que ya usan ese stack.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor indica explícitamente que la calidad no fue evaluada. Los únicos datos publicados son de rendimiento de inferencia en AMD Ryzen AI Max+ 395, gfx1151, ROCm 7.2.4, con offload completo:

| Metrica | Este build (ROCmFP4 FAST) | `UD-Q8_K_XL` origen |
|---|---|---|
| Tamano | 17,37 GiB | 35,81 GiB |
| Memoria GTT residente | 18,0 GiB | 36,9 GiB |
| Procesado de prompt (tok/s) | 1.174 | 794 |
| Generacion (tok/s) | 60,28 | 46,5 |

Medición con llama.cpp: prompt fijo de 4.000 tokens de un corpus real, `cache_prompt: false`, primera ejecución descartada como calentamiento, mediana de 4 muestras. Mediciones con Super Roc 0.20.0 sobre la misma máquina (128 GB), una petición a la vez, 23-11-2026:

| Metrica | Valor |
|---|---|
| Tiempo de carga (s) | 20 |
| Prompt tok/s (p1k) | 1.740,2 |
| Prompt tok/s (p8k) | 1.841,5 |
| Generacion tok/s (p1k) | 74,82 |
| Generacion tok/s (p8k) | 68,04 |
| Generacion de codigo tok/s | 74,9 (media de 2 prompts) |
| Tool calls (requerido / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cacheado / tokens de prompt) | 6.962 / 6.986 |
| Contexto cargado | 131.072 tokens |
| Drafter | off |

## Requisitos de hardware

- VRAM/GTT estimada: 18,0 GiB residentes en GTT para el fichero de 17,37 GiB con offload completo; se recomienda reservar memoria del sistema adicional para el contexto (32.768 tokens en el ejemplo de llama.cpp, 131.072 en la prueba de Super Roc).
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" con Radeon 8060S, arquitectura gfx1151. La memoria es unificada y se direcciona a través de la apertura GTT compartida con la CPU; el ancho de banda medido es de aproximadamente 215 GB/s, que es el factor limitante frente a una GPU discreta.
- GPU discretas: no se han publicado mediciones, pero el formato ROCmFP4 requiere el fork ROCmFPX compilado con `-DGGML_HIP=ON` y `-DGPU_TARGETS` correspondiente; no hay soporte en llama.cpp upstream.
- Consumer GPU: no aplica en el sentido habitual; el modelo no está pensado para GPUs de consumo con VRAM discreta, sino para APUs AMD con memoria unificada grande.
- Despliegue: llama.cpp del fork ROCmFPX (commit `d3ca537`), compilando `llama-server` y `llama-quantize`; motor Super Roc 0.20.0 o superior; integración con Lemonade mediante `llamacpp.rocm_bin`.
- Comando de referencia: `llama-server --model ... --n-gpu-layers 999 --flash-attn on --fit off --ctx-size 32768 --threads 16 --jinja`.
- Latencia y throughput: 60,28 tok/s de generación y 1.174 tok/s de prompt con llama.cpp; 74,82 tok/s de generación y 1.740,2 tok/s de prompt a 1k con Super Roc. Carga inicial de 20 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Tiel-Coder-35B-A3B ROCmFP4 FAST (esta ficha) | 34,66 B (MoE) | 262.144 | GGUF ROCmFP4, 17,37 GiB | Apache 2.0 | Requiere fork ROCmFPX; 60,28 tok/s gen en Strix Halo |
| peculiar-ragdoll/Tiel-Coder-35B-A3B-GGUF (`UD-Q8_K_XL`) | 34,66 B (MoE) | 262.144 | GGUF Q8, 35,81 GiB | Apache 2.0 | Misma máquina: 46,5 tok/s gen, 794 tok/s prompt; mayor fidelidad |
| ornith-ai/Ornith-1.5-35B-A3B | 34,66 B (MoE) | no disponible | safetensors (base) | no disponible | Modelo base sin cuantizar; sin mediciones publicadas en esta información |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento cognitivo frente a alternativas de la misma categoría. La comparación disponible es exclusivamente de huella de memoria y velocidad en el mismo hardware.

## Limitaciones y advertencias

- La cuantización se aplicó sobre un GGUF Q8 ya cuantizado (`--allow-requantize`), no sobre pesos BF16/F32; la pérdida de calidad es mayor que la de un Q4 construido desde precisión completa y no ha sido medida.
- No hay benchmarks de calidad publicados: no es posible cuantificar la degradación frente al Q8 de origen ni frente al modelo base.
- El lm head en Q6_K mitiga el error en el argmax, pero no elimina el error acumulado de atención y expertos en 4 bits.
- El formato ROCmFP4 no es estándar: stock llama.cpp no carga estos ficheros. Depende de un fork de terceros (ROCmFPX) y de un commit concreto, lo que introduce riesgo de mantenimiento y de deriva respecto a upstream.
- Las mediciones están tomadas en una única plataforma (Ryzen AI Max+ 395, gfx1151, ROCm 7.2.4, 128 GB). No son extrapolables a GPUs discretas ni a otras APUs.
- El ancho de banda de memoria unificada (~215 GB/s) limita el throughput; el rendimiento decae con el tamaño de prompt (74,82 tok/s a 1k frente a 68,04 tok/s a 8k en generación).
- El modo de razonamiento (etiquetas think) está desactivado por defecto en los comandos publicados; debe activarse por petición con `chat_template_kwargs.enable_thinking`.
- La capacidad multimodal depende del tower `mmproj` del repositorio de origen y no está incluida en esta cuantización.
- Idiomas soportados no documentados; no se debe asumir un rendimiento multilingüe homogéneo.
- Licencia Apache 2.0 permite uso comercial, pero las licencias del modelo base y del afinado deben verificarse por separado antes de un despliegue en producción.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Tiel-Coder-35B-A3B-ROCmFP4-FAST-GGUF
- GGUF de origen (afinado y conversión): https://huggingface.co/peculiar-ragdoll/Tiel-Coder-35B-A3B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Fork ROCmFPX de llama.cpp: https://github.com/charlie12345/ROCmFPX
- llama.cpp upstream: https://github.com/ggml-org/llama.cpp
- Motor Super Roc: https://github.com/kingjones30/superroc
