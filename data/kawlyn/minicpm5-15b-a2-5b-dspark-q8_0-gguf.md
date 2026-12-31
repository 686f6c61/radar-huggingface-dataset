# Kawlyn/MiniCPM5-15B-A2.5B-DSpark-Q8_0-GGUF

## Resumen

MiniCPM5-15B-A2.5B-DSpark (Q8_0 GGUF) es una cuantización en 8 bits del modelo borrador de decodificación especulativa (draft model) publicado por OpenBMB, reempaquetada por Kawlyn para su uso en llama.cpp sobre GPUs AMD y CPUs de borde. El repositorio pesa 0,5 GB y contiene un único archivo GGUF de 440 MB, frente a los 823 MB de la versión BF16 de la que deriva. Los 428.633.601 parámetros de pesos completos corresponden únicamente al borrador, no al modelo objetivo de 15B.

El propósito de este artefacto no es la generación autónoma, sino acelerar la inferencia del modelo objetivo MiniCPM5-15B-A2.5B (MoE de aproximadamente 15B parámetros totales y 2,5B activos) mediante decodificación especulativa con el método DSpark, integrado en llama.cpp con las opciones `--spec-type draft-dspark` y `--spec-draft-model`. Es relevante porque permite aplicar decodificación especulativa en hardware de consumo (una RX 9060 XT de 8 GB) y en dispositivos ARM o RISC-V, donde normalmente no caben borradores de mayor tamaño.

La cuantización se generó con `llama-quantize` de la build `b12973` de llama.cpp y se distribuye bajo licencia Apache 2.0, la misma del modelo base. El autor advierte de un sesgo fuerte hacia código estructurado: la tasa de aceptación en código es notablemente superior a la de prosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador para decodificacion especulativa (DSpark); no disponible el detalle de capas y dimensiones |
| Parametros totales | 428.633.601 (pesos del borrador, segun metadatos del Hub) |
| Parametros activos | no disponible (el modelo base es MoE de 15B totales / 2,5B activos; el borrador no declara su estructura) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (esta version); el modelo base ofrece tambien BF16, IQ3_XXS y Q4_K_M segun la model card |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa (draft model) para el método DSpark, pensado para ser ejecutado en paralelo al modelo objetivo MiniCPM5-15B-A2.5B y proponer secuencias de tokens que el objetivo verifica en un solo paso. Al tratarse de una cuantización derivada, no hay información sobre el entrenamiento del borrador: no se declara número de tokens, composición del dataset, ni si hubo ajuste con RLHF, DPO u otra técnica. Tampoco se detalla la arquitectura interna del borrador más allá de su papel como modelo de especulación.

La innovación técnica aprovechada en este paquete es la propia decodificación especulativa integrada en llama.cpp: el borrador propone hasta `n_max` tokens (`--spec-draft-n-max`) y el modelo objetivo valida el bloque. La model card reporta tasas de aceptación del 81,2 % en código con IQ3_XXS sobre ROCm y 63,4 % con Vulkan, con 66,2 % en Q4_K_M sobre una Legion Go Z1E y 74,3 % en CPU ARMv9. La cuantización Q8_0 se obtuvo con `llama-quantize` de la build `b12973`, reduciendo el peso del borrador de 823 MB (BF16) a 440 MB, lo que facilita su carga en nodos con poca memoria.

## Capacidades

- Decodificación especulativa: genera propuestas de tokens para acelerar la inferencia del modelo objetivo MiniCPM5-15B-A2.5B en llama.cpp.
- Soporte de código estructurado: la model card indica una sesgo fuerte hacia código, con tasas de aceptación muy altas en ese dominio.
- Compatibilidad multiplataforma: probado en GPU AMD (ROCm y Vulkan), CPU `x86_64`, `aarch64` (ARMv9) y `riscv64`.
- Compatibilidad con endpoints: el repositorio está marcado como `endpoints_compatible` y `conversational` en el Hub.
- No se declaran capacidades de tool calling, agentes, visión, audio ni modo de razonamiento; al ser un borrador, no se usa como modelo autónomo de generación.

## Casos de uso

- Aceleración de la inferencia en GPU de consumo (8 GB): cargando el objetivo en IQ3_XXS y este borrador en Q8_0 se alcanzan 133,5 tok/s en promedio con ROCm y 143,8 tok/s con Vulkan en una RX 9060 XT, con una tasa de aceptación del 81,2 % en código.
- Asistente de código en portátiles para desarrolladores: el sesgo hacia código del borrador mejora la aceptación en autocompletado y generación de funciones, donde la model card mide hasta un 66,2 % de aceptación con Q4_K_M en una Legion Go Z1E.
- Despliegue en CPU ARM de borde: en una Legion Tab Y700 (ARMv9) con IQ3_XXS se obtienen 9,4 tok/s en código con 74,3 % de aceptación y 6.785 MB de RAM pico, lo que permite generar código en tabletas con llama.cpp.
- Inferencia en sistemas RISC-V: la model card cita `riscv64` entre las arquitecturas soportadas, lo que abre la puerta a prototipos de asistentes de código en placas de desarrollo con llama.cpp.
- Entornos con memoria muy limitada: el archivo Q8_0 de 440 MB se carga junto al modelo objetivo IQ3_XXS en configuraciones de 8 GB, donde un borrador más grande no cabría.
- Integración en servidores llama.cpp (`llama-server`): añadiendo `--spec-type draft-dspark --spec-draft-model MiniCPM5-15B-A2.5B-DSpark-Q8_0.gguf` a un despliegue existente se mejora el throughput sin cambiar el modelo objetivo.
- Investigación sobre decodificación especulativa en hardware heterogéneo: el snapshot de la model card compara ROCm, Vulkan y CPU ARMv9, por lo que sirve como referencia experimental para estudios de aceptación y rendimiento.

## Benchmarks y rendimiento

La model card incluye un snapshot medido con `--min-p 0` (aceleración con el modelo objetivo indicado en cada fila):

| Nodo | Cuantizacion objetivo | Backend | `n_max` | Aceptacion en codigo | Velocidad en codigo (tok/s) | Promedio (tok/s) | RAM pico (MB) |
|---|---|---|---|---|---|---|---|
| RX 9060 XT 8GB | IQ3_XXS | ROCm `b12973` | 2 | 81,2 % | 133,5 | 106,5 | 8.223 |
| RX 9060 XT 8GB | IQ3_XXS | Vulkan | 2 | 63,4 % | 171,7 | 143,8 | 7.930 |
| Legion Go Z1E | Q4_K_M | ROCm `b12973` | 7 | 66,2 % | 62,3 | 47,2 | 10.196 |
| Legion Tab Y700 | IQ3_XXS | ARMv9 CPU | 2 | 74,3 % | 9,4 | 8,5 | 6.785 |

No se han publicado resultados de benchmarks de calidad de lenguaje (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las cifras anteriores miden la aceleración y la tasa de aceptación del borrador, no la calidad del modelo.

## Requisitos de hardware

- VRAM estimada para el borrador: 440 MB en Q8_0; la RAM pico total que reporta la model card, incluyendo el modelo objetivo, es de 6.785 MB a 8.223 MB en nodos de 8 GB.
- GPU recomendadas: RX 9060 XT de 8 GB con backend ROCm o Vulkan; el modelo objetivo en Q4_K_M se midió en una Legion Go Z1E (APU Z1 Extreme) con 10.196 MB de RAM pico.
- ¿Cabe en GPU de consumo? Sí: con el modelo objetivo en IQ3_XXS o Q4_K_M cabe en 8 GB de VRAM.
- Opciones de despliegue: llama.cpp (build `b12973` o posterior) mediante `llama-server` o `llama-cli`; soporte en CPU `x86_64`, `aarch64` y `riscv64`; backends ROCm y Vulkan verificados.
- Latencia y throughput: 133,5 tok/s en código (ROCm) y 171,7 tok/s (Vulkan) en RX 9060 XT; 62,3 tok/s en Legion Go Z1E; 9,4 tok/s en ARMv9.
- Ajuste recomendado por el autor: `--min-p 0` y limitar `--spec-draft-n-max 2` en nodos IQ3_XXS o de 8 GB; en configuraciones con más memoria usa hasta 7.
- Comando de ejemplo de la model card: `llama-server -m MiniCPM5-15B-A2.5B-Q4_K_M.gguf --spec-type draft-dspark --spec-draft-model MiniCPM5-15B-A2.5B-DSpark-Q8_0.gguf --spec-draft-n-max 7 -ngl 99 --spec-draft-ngl 99 -fa on --min-p 0`.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kawlyn/MiniCPM5-15B-A2.5B-DSpark-Q8_0-GGUF | 428,6 M (borrador) | GGUF Q8_0, 440 MB | Borrador DSpark | Apache 2.0 | Hub de Hugging Face |
| openbmb/MiniCPM5-15B-A2.5B-DSpark-GGUF | no disponible (borrador) | GGUF BF16, 823 MB y variantes | Borrador DSpark original | Apache 2.0 | Hub de Hugging Face |
| openbmb/MiniCPM5-15B-A2.5B (modelo objetivo) | 15B totales / 2,5B activos | GGUF y safetensors | Modelo generativo MoE | Apache 2.0 | Hub de Hugging Face |

No se dispone de datos sobre otros borradores comparables (por ejemplo, borradores especulativos de otros desarrolladores) en la información proporcionada, por lo que no se pueden comparar tasas de aceptación ni contexto.

## Limitaciones y advertencias

- No es un modelo autónomo: el borrador solo tiene sentido en modo decodificación especulativa con MiniCPM5-15B-A2.5B; su salida no debe presentarse al usuario.
- Sesgo fuerte hacia código: la model card indica que la aceptación en prosa es inferior, por lo que la aceleración será menor en tareas de texto general.
- Longitud de contexto no declarada: no se indica si el borrador limita la ventana efectiva del modelo objetivo.
- Idiomas no declarados: no hay datos sobre cobertura multilingüe.
- Riesgo de alucinación no evaluado: el borrador propone tokens que el objetivo verifica, pero no hay métricas de calidad publicadas.
- Restricción de uso comercial: la licencia Apache 2.0 la permite, pero debe conservarse el aviso de licencia y atribución; el borrador hereda la licencia del modelo base.
- Requisitos de versión: el archivo se generó con la build `b12973` de llama.cpp; versiones anteriores del soporte `--spec-type draft-dspark` pueden no ser compatibles.
- Ajuste de parámetros obligatorio: usar `--min-p 0` y limitar `--spec-draft-n-max` a 2 en nodos de 8 GB o con IQ3_XXS para evitar degradar el rendimiento.
- Metadatos incompletos: el Hub no informa de la pipeline ni de los idiomas, y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kawlyn/MiniCPM5-15B-A2.5B-DSpark-Q8_0-GGUF
- Borrador original de OpenBMB: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark-GGUF
- Modelo objetivo MiniCPM5-15B-A2.5B: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- llama.cpp (implementación de `--spec-type draft-dspark`): https://github.com/ggml-org/llama.cpp
