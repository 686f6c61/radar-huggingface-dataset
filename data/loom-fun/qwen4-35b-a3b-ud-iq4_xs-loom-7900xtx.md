# loom-fun/Qwen4-35B-A3B-UD-IQ4_XS-Loom-7900XTX

## Resumen

Qwen4-35B-A3B-UD-IQ4_XS-Loom-7900XTX es un paquete de despliegue para el runtime Loom (no un modelo entrenado desde cero) que empaqueta el checkpoint GGUF cuantizado `UD-IQ4_XS` de Qwen4-35B-A3B, publicado por el usuario `loom-fun`. El modelo subyacente es un transformer de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos, según la nomenclatura `35B-A3B` del identificador; el paquete incluye programas `.loom` y una tarjeta `model.json` optimizada para la GPU AMD Radeon RX 7900 XTX (gfx1100, 24 GB).

El paquete se ha portado con el flujo de trabajo `loom-skills` y se ha optimizado con Hyperloom (AMD-AGI), e incorpora decodificacion especulativa mediante MTP (multi-token prediction) con un modelo borrador `mtp-Qwen4-35B-A3B-Q4_K.gguf`. Su relevancia radica en que ofrece un servidor compatible con la API de OpenAI (`/v1/chat/completions`) con tool calling y modo de razonamiento, y publica mediciones comparativas frente a llama.cpp ROCm en la misma maquina, con mejoras de entre el 88 % y el 148 % en tokens por segundo según la fila.

La licencia declarada es MIT y el paquete esta orientado a un unico acelerador concreto (RX 7900 XTX), con un presupuesto de memoria de servicio de 25 GB y un maximo de 10 sesiones concurrentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), inferida de la nomenclatura `35B-A3B`; detalles internos no disponibles |
| Parametros totales | 35.000 millones (según nomenclatura `35B`) |
| Parametros activos | 3.000 millones (según nomenclatura `A3B`) |
| Longitud de contexto | No disponible en la informacion proporcionada (se miden prefill hasta 16k y decode hasta 2k; la fila de 32k figura como no medida) |
| Tipos de cuantizacion | GGUF `UD-IQ4_XS` (unsloth dynamic quant); borrador MTP en `Q4_K` |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint de dos fragmentos: `Qwen4-35B-A3B-UD-IQ4_XS-00001-of-00002.gguf` y `00002-of-00002`); paquete Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token, según la convencion de nombres `Qwen4-35B-A3B`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

La innovacion tecnica destacable de este paquete no esta en el modelo sino en el runtime: Loom sirve el GGUF sin modificar con decodificacion especulativa basada en MTP (multi-token prediction), con una profundidad de borrador de 3 y una tasa de aceptacion del 69 % de los tokens propuestos en las peticiones de la puerta `spec`. El paquete fija `max_sessions` a 10 y el ejemplo de arranque usa `--memory_bytes=25000000000` (25 GB) y `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU.

## Capacidades

- Generacion de texto y razonamiento: el modo de pensamiento (`enable_thinking`) esta activado por defecto y puede desactivarse con `chat_template_kwargs: {"enable_thinking": false}`.
- Ajuste de esfuerzo de razonamiento: la tarjeta menciona soporte de `reasoning_effort` (el detalle aparece truncado en la informacion disponible).
- Tool calling / function calling con formato OpenAI (`tools` y `tool_calls`).
- API compatible con OpenAI mediante `/v1/chat/completions`.
- Decodificacion especulativa con borrador MTP integrada en el runtime.
- Servicio multi-sesion: hasta 10 sesiones concurrentes según `max_sessions`; se publican mediciones agregadas con 4 flujos en paralelo.
- Capacidades multilingues: no disponibles.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Servicio local de chat sobre GPU AMD: el paquete arranca con `loom-serve` y expone un endpoint compatible con OpenAI, por lo que puede sustituir a un servidor en la nube en estaciones de trabajo con RX 7900 XTX y 25 GB de presupuesto de memoria.
- Asistentes con tool calling: el soporte de `tools` y `tool_calls` en formato OpenAI permite integrar el modelo en agentes que invocan funciones externas (busqueda, calculo, acceso a bases de datos) sin adaptadores propios.
- Procesamiento de documentos largos: con 5.235 tok/s de prefill en documentos de 1k y 6.228 tok/s en documentos de 8k, es adecuado para resumir o extraer informacion de documentos de varios miles de tokens en una sola pasada.
- Razonamiento con modo de pensamiento: para tareas que requieren cadena de razonamiento (analisis, planificacion, resolucion de problemas), se activa `enable_thinking`; para respuestas rapidas se desactiva y se reduce la latencia.
- Atencion multi-cliente de baja concurrencia: con 4 flujos en paralelo y 453,7 tok/s agregados de decode, sirve para equipos pequenos o entornos de desarrollo con varios usuarios simultaneos.
- Evaluacion comparativa de runtimes: las mediciones incluidas (Loom frente a llama.cpp ROCm b1397 con el mismo GGUF y la misma maquina) permiten reproducir la comparativa y validar el rendimiento en un hardware concreto.
- Prototipado de agentes multi-paso: la combinacion de tool calling, modo de razonamiento y decodificacion especulativa (69 % de aceptacion) reduce la latencia en bucles de varios pasos.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen 9 7950X, 64 GB DDR5, AMD Radeon RX 7900 XTX (gfx1100, 24 GB), Ubuntu 24.04.4, kernel 6.17.0-40, con hrx-loom 0.3.0. Comparativa de Loom frente a llama.cpp ROCm b1397 con el mismo GGUF y las mismas peticiones (mediana de 6 sesiones; 4 flujos: mediana de 3):

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode, prompt corto | 237,2 | +110 % | 51 % |
| Decode, contexto de 2k | 266,0 | +88 % | 45 % |
| Decode, contexto de 32k | no medido | no medido | no medido |
| Prefill, documento de 1k | 5.235,4 | +148 % | 25 % |
| Prefill, documento de 2k | 5.884,1 | +122 % | 28 % |
| Prefill, documento de 8k | 6.228,4 | +103 % | 33 % |
| Prefill, documento de 16k | 5.768,8 | +93 % | 33 % |
| Prefill, documento de 32k | no medido | no medido | no medido |
| 4 flujos, decode agregado | 453,7 | +88 % | 38 % |
| Decodificacion especulativa, tokens aceptados | 69 % | n/a | n/a |

Notas de metodologia: el roofline se calcula para este GGUF en RX 7900 XTX a 960 GB/s y 123 TFLOP/s. En las filas de 1 flujo se usa MTP como borrador en ambos motores (profundidad 3 en Loom; valor por defecto en llama.cpp). En los 4 flujos Loom no aplico borrador y llama.cpp ROCm no soporta borrador con 4 slots. No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: el paquete se sirve con `--memory_bytes=25000000000` (25 GB), coherente con un GGUF `UD-IQ4_XS` de un modelo de 35B.
- GPU objetivo: AMD Radeon RX 7900 XTX (gfx1100, 24 GB). El paquete esta optimizado especificamente para esta tarjeta.
- GPU de otros fabricantes (NVIDIA, otras AMD): no disponibles; el paquete declara `radeon-rx7900xtx` como tag de hardware.
- Despliegue: runtime Loom (`pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch`, `loom-serve`). El GGUF base tambien es compatible con llama.cpp ROCm (usado como referencia en las mediciones), aunque las cifras publicadas corresponden a Loom.
- Latencia y throughput: 237,2 tok/s de decode en prompt corto, 266,0 tok/s a 2k de contexto, 5.235-6.228 tok/s de prefill entre 1k y 8k, y 453,7 tok/s agregados con 4 flujos.
- Concurrencia: `max_sessions` fijado a 10 en el paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UD-IQ4_XS-Loom-7900XTX | 35B totales / 3B activos (MoE) | no disponible | 237,2 tok/s decode (prompt corto) en RX 7900 XTX | MIT | Hugging Face, paquete Loom |
| unsloth/Qwen4-35B-A3B-GGUF (modelo base) | 35B totales / 3B activos (MoE) | no disponible | no disponible | no disponible | Hugging Face |
| llama.cpp ROCm b1397 con el mismo GGUF | 35B totales / 3B activos (MoE) | configurado a 34.000 tokens en la comparativa | 237,2 / 2,1 = ~113 tok/s decode (prompt corto), segun el margen +110 % | no aplica (runtime) | GitHub |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete esta optimizado para una unica GPU (Radeon RX 7900 XTX, gfx1100) y un runtime concreto (Loom 0.3.0); el rendimiento en otro hardware no esta caracterizado.
- Las filas de decode y prefill a 32k de contexto no se midieron; el comportamiento con contextos muy largos no esta documentado.
- La cuantizacion `UD-IQ4_XS` es de 4 bits, lo que implica perdida de precision frente a pesos en 16 bits; no se publican evaluaciones de calidad que cuantifiquen esa perdida.
- No hay datos de sesgos, idiomas soportados ni tasas de alucinacion en la informacion disponible.
- El modelo base y el paquete se publican bajo licencia MIT según la tarjeta, pero no se detallan restricciones adicionales del modelo original Qwen4.
- La decodificacion especulativa con MTP no se aplica en el modo de 4 flujos (la puerta de borrador de Loom decide no usarla); el rendimiento agregado con concurrencia es inferior al de 1 flujo.
- El paquete tiene 2 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.
- El modo de razonamiento esta activado por defecto, lo que incrementa la latencia si no se desactiva explicitamente.
- El autor del paquete (`loom-fun`) no es el desarrollador del modelo base; conviene verificar la integridad del GGUF frente al repositorio original de unsloth.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-fun/Qwen4-35B-A3B-UD-IQ4_XS-Loom-7900XTX
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Hyperloom (AMD-AGI): https://github.com/AMD-AGI/Hyperloom
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Fichero de metricas del paquete: `info.json` (referenciado en la model card, sin URL directa en la informacion disponible)
