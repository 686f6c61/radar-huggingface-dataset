# aliuider/Loyal-Puli-1.5-30B-GGUF

## Resumen

Loyal Puli 1.5 30B es un modelo de lenguaje de 27.861.592.576 parametros (denominado comercialmente 30B) desarrollado por Loyal (loyal.ai) a partir de Muse Glimmer 1.5 30B de Meta. Se trata de un transformer de 52 capas con proyecciones ternarias empaquetadas a unos 1,8 bits por peso y una ventana de contexto documentada de 131.072 tokens. El modelo base es de solo texto y está pensado para inferencia conversacional con modo de razonamiento configurable.

Esta ficha corresponde a la cuantizacion GGUF publicada por el usuario aliuider, que conserva los pesos ternarios exactamente como se distribuyen en el checkpoint original en lugar de recuantizarlos. El resultado es un unico archivo de 7,5 GB (1.462 tensores) que cabe en GPUs de 8 GB de VRAM sin perdida numerica apreciable frente al runner de referencia en Python. Es relevante porque demuestra que un modelo de casi 28.000 millones de parametros puede ejecutarse en hardware de consumo mediante formato ternario empaquetado, a costa de requerir un fork especifico de llama.cpp.

La conversión no es compatible con llama.cpp estandar: introduce el tipo de tensor `GGML_TYPE_PULI_T1` (id 43) y necesita el fork del autor. La licencia es la No Anthropic License v1.0, que restringe el uso por parte de Anthropic y sus productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 52 capas con proyecciones ternarias empaquetadas (formato `glimmer-ternary-v1`) |
| Parametros totales | 27.861.592.576 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens documentados en el GGUF (el config original anuncia 1.048.576) |
| Tipos de cuantizacion | `PULI_T1` ternario empaquetado (1,8125 bpw) para proyecciones; `Q4_1` para `k_proj`, `v_proj`, cabeza y embeddings (3 bits repaquetados a `Q4_1`); KV cache `q8_0` por defecto, `q4_0` posible |
| Idiomas soportados | No disponible |
| Licencia | No Anthropic License v1.0 (NAL); modelo base bajo Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo `Loyal-Puli-1.5-30B-PULI_T1.gguf`, 7,5 GB, 1.462 tensores) |

## Arquitectura y entrenamiento

El checkpoint base es Muse Glimmer 1.5 30B de Meta (licencia Apache 2.0), sobre el que Loyal aplica un esquema ternario: las matrices de proyeccion se almacenan como trits en base 3 con escalas de ganancia empaquetadas y un log scale por uint8. Cada matriz ternaria va acompanada de tensores `<name>.ref` (escala F16 por fila) y `<name>.d` (signo F16 por canal de entrada), ademas de una matriz Hadamard compartida `puli.hadamard` de 512x512 en F16. El formato se identifica en los metadatos GGUF como `puli.format = glimmer-ternary-v1`.

La conversion a GGUF no realiza ningun paso de recuantizacion: los 312 matrices ternarias se repaquetaron de forma exacta y solo las proyecciones `k_proj`, `v_proj`, la cabeza y el embedding se almacenan en `Q4_1`. El modelo emplea plantilla de chat `chat_template.jinja` con parametro `reasoning_effort` (`low`, `medium`, `high`, `xhigh`; por defecto `xhigh` en la plantilla, `low` en el runner empaquetado). No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento.

## Capacidades

- Generacion de texto conversacional multimodelo con plantilla de chat y modo de razonamiento configurable en cuatro niveles (`reasoning_effort`).
- Razonamiento de un solo turno con cadena de pensamiento controlable; el runner empaquetado usa `low` por defecto.
- Ventana de contexto de 131.072 tokens documentada, suficiente para conversaciones multi-turno largas y documentos extensos.
- Inferencia en local sobre GPU de consumo (8 GB de VRAM) gracias al formato ternario empaquetado.
- Soporte de cache KV cuantizada (`q8_0` por defecto, `q4_0` opcional) para ampliar el contexto util en memoria reducida.
- Capacidad multilingue: no disponible (no se especifican idiomas soportados).
- Vision, audio, tool calling y uso como agente: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en portatil: con 6,94 GB de VRAM a `-c 50000`, el modelo cabe en una GPU de 8 GB y permite mantener conversaciones de contexto amplio sin depender de la nube, usando `llama-server` con `-fa on` y KV `q8_0`.
- Procesamiento de documentos largos en estacion de trabajo de gama media: la ventana de 131.072 tokens permite resumir, extraer y responder preguntas sobre contratos, informes o codigo extenso en una sola pasada.
- Razonamiento con esfuerzo ajustable: el parametro `reasoning_effort` (`low` a `xhigh`) permite adaptar el coste de generacion al caso de uso, reservando `xhigh` para tareas que requieren cadena de pensamiento extensa y `low` para respuestas directas.
- Prototipado y evaluacion de modelos ternarios: el GGUF sirve para validar el formato `PULI_T1` en el fork de llama.cpp, comparar numerica y semanticamente frente al runner Python de referencia y medir la fidelidad de la conversion.
- Generacion de texto sin conectividad ni fuga de datos: al ejecutarse completamente en local con un único archivo de 7,5 GB, resulta adecuado para entornos con requisitos de privacidad donde no se permite enviar datos a APIs externas.
- Investigacion sobre cuantizacion extrema: con 1,8125 bpw en las proyecciones, el checkpoint es util para estudiar el impacto de pesos ternarios en calidad y latencia frente a cuantizaciones de 4 y 8 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos facilitados corresponden a rendimiento de inferencia y validacion numerica:

| Metrica | Valor |
|---|---|
| Generacion `tg32` (RTX 5050 Laptop 8 GB, CUDA 13.3) | ~20,9 t/s |
| Prefill `pp128` | ~301 t/s |
| VRAM a `-c 50000` con KV `q8_0` | ~6,94 GB (6.936 MiB de 8.151 MiB) |
| Similitud coseno de logits (11 tokens) | 0,999957 frente al runner Python de referencia |
| Diferencia absoluta maxima de logits | 0,25 sobre logits de hasta 16,9 (nivel de redondeo bf16) |
| Pruebas `test-backend-ops -o MUL_MAT_PULI_T1` | 27/27 formas pasan (CUDA frente a CPU) |
| Salida greedy de 48 tokens (`reasoning_effort=low`) | Texto identico al de referencia |

## Requisitos de hardware

- VRAM estimada: ~6,94 GB a `-c 50000` con KV `q8_0`; el archivo de pesos ocupa 7,5 GB en disco, de los cuales la parte ternaria empaquetada son ~6,98 GB.
- GPU recomendadas: cualquier GPU CUDA con al menos 8 GB de VRAM; los binarios precompilados cubren sm_80 (A100), sm_86 (RTX 3090/A6000), sm_89 (RTX 4090/L40S) y sm_120a. No hay binarios precompilados para ROCm, Metal o CPU.
- GPU de consumo: cabe en una RTX 5050 Laptop de 8 GB (medido por el autor) y, por extension, en GPUs de 8 GB o mas con arquitectura CUDA soportada.
- Opciones de despliegue: `llama-cli` y `llama-server` del fork Puli de llama.cpp; no carga en llama.cpp estandar. El repo incluye un binario precompilado para Windows con CUDA y las DLL de cuBLAS.
- Latencia y throughput: ~20,9 t/s de generacion y ~301 t/s de prefill en RTX 5050 Laptop, con variacion del 10-20% entre ejecuciones por limitacion termica del portatil. No hay datos para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Compatibilidad llama.cpp |
|---|---|---|---|---|---|
| Loyal Puli 1.5 30B GGUF (esta ficha) | 27,86B | 131.072 | GGUF `PULI_T1` + `Q4_1`, ~1,8 bpw, 7,5 GB | No Anthropic License v1.0 | Solo fork Puli |
| Loyal Puli 1.5 30B (checkpoint original) | 27,86B | 131.072 (config anuncia 1.048.576) | Checkpoint empaquetado ternario + runner Python de referencia | No Anthropic License v1.0 | No (formato propio) |
| Muse Glimmer 1.5 30B (modelo base) | No disponible | No disponible | No disponible | Apache 2.0 | No disponible |

No se dispone de datos de benchmarks ni de otros modelos ternarios comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- No carga en llama.cpp estandar: requiere el fork `aliuider/llama.cpp` con soporte para `GGML_TYPE_PULI_T1`; el id de tipo 43 puede colisionar con tipos futuros de upstream.
- No es determinista bit a bit: las reducciones split-K usan atomos, por lo que puede haber diferencias de 1 ULP incluso con temperatura 0, aunque ningun test cambio el argmax ni el top-5.
- La longitud de contexto escrita en el GGUF es 131.072, mientras que el config de origen anuncia 1.048.576; hay que asumir 131.072 como limite praktico documentado.
- Solo texto: no hay capacidades de vision, audio ni, segun la informacion disponible, tool calling o uso como agente.
- Idiomas soportados no disponibles; no hay garantia documentada de cobertura multilingue.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad factual ni de sesgos; al ser un modelo con modo de razonamiento, conviene revisar las salidas en produccion.
- Restricciones de licencia: la NAL v1.0 prohibe el uso por parte de Anthropic y sus productos (seccion 11) e impone requisitos de atribucion (seccion 10). El modelo base de Meta esta bajo Apache 2.0.
- El autor no implica respaldo por parte de Loyal ni de Meta; la conversion es una cuantizacion no oficial del checkpoint original.
- Aviso de rendimiento: en la GPU medida, la limitacion termica produce variaciones del 10-20% entre ejecuciones.

## Enlaces

- GGUF en Hugging Face: https://huggingface.co/aliuider/Loyal-Puli-1.5-30B-GGUF
- Modelo base: https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B
- Fork de llama.cpp: https://github.com/aliuider/llama.cpp
- Documentacion del formato Puli: https://github.com/aliuider/llama.cpp/blob/puli-ternary/docs/puli.md
- Release con binario precompilado Windows CUDA: https://github.com/aliuider/llama.cpp/releases/tag/puli-v1.5.0
- Licencia NAL v1.0: https://huggingface.co/aliuider/Loyal-Puli-1.5-30B-GGUF/blob/main/LICENSE-NAL.txt
- Loyal: https://loyal.ai
