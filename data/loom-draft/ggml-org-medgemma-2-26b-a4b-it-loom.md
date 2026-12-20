# loom-draft/ggml-org-medgemma-2-26B-A4B-it-loom

## Resumen

`loom-draft/ggml-org-medgemma-2-26B-A4B-it-loom` es un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF `ggml-org/medgemma-2-26B-A4B-it-GGUF` en cuantizacion Q4_K_M. El modelo subyacente es MedGemma 2 26B-A4B-it, un modelo de la familia Gemma orientado al dominio medico, con arquitectura Mixture-of-Experts de 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token (de ahi el sufijo A4B). El paquete no modifica los pesos: traduce el GGUF original a programas Loom ejecutables sobre GPUs AMD mediante el generador `loom-port`.

El interes de esta publicacion no reside en el modelo en si, sino en el runtime: Loom es una pila de ejecucion para ROCm/hrx-system que compite con llama.cpp en GPUs AMD, en este caso sobre un AMD Strix Halo con limite de potencia de 85 W. El autor publica mediciones comparativas frente a llama.cpp ROCm (build b1412) usando el mismo GGUF, el mismo runner y los mismos prompts, con mejoras de entre el 2 % y el 11 % en decodificacion y prefill en contextos cortos y medios, y perdidas de hasta el 11 % en prefill de documentos de 32k tokens.

Se trata de un draft de runtime: los programas se generaron con el commit `85a695125d` de loom-port y requieren compilar `loom-serve` desde ese mismo commit, ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlos. La licencia declarada es MIT y el repo ocupa 0.0 GB en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre transformer, segun la nomenclatura A4B del modelo base |
| Parametros totales | 26B (segun el identificador del modelo base) |
| Parametros activos | ~4B (sufijo A4B del modelo base) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en este paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` y `model.json` |

## Arquitectura y entrenamiento

El modelo base es MedGemma 2 26B-A4B-it, un modelo de la familia Gemma con arquitectura Mixture-of-Experts: 26.000 millones de parametros totales con aproximadamente 4.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. El sufijo `-it` indica ajuste por instrucciones. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

El paquete Loom no altera los pesos: `loom-port` (commit `85a695125d`) genera programas `.loom` a partir del GGUF `medgemma-2-26B-A4B-it-Q4_K_M.gguf` sin intervencion de un LLM en el bucle. El runtime objetivo es ROCm/hrx-system (commit `cffb8e5e85`), con backports de loom-port. La configuracion recomendada usa `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). No se ha publicado informacion sobre decodificacion especulativa: el GGUF no incluye cabeza MTP y no existe drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto con API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con un maximo de 4.096 tokens de salida definido en el preset (`max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado en la model card.
- Entrada de imagen: no soportada por Loom (el modelo upstream si la tiene).
- Entrada/salida de audio: no determinado.
- Muestreo: no determinado.
- Decodificacion especulativa: no aplicable (sin cabeza MTP ni drafter).
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local de dominio medico en hardware AMD: el paquete permite servir el modelo en GPUs Strix Halo con ROCm sin depender de llama.cpp, usando `loom-serve` con el preset incluido y la espera activa de finalizaciones para maximizar el rendimiento de decodificacion.
- Evaluacion comparativa de runtimes: el paquete incluye mediciones reproducibles frente a llama.cpp ROCm b1412 sobre el mismo GGUF y runner, lo que lo hace util como banco de pruebas para comparar motores de inferencia en GPUs AMD.
- Procesamiento de documentos largos en el borde: con 40.960 tokens de contexto y un prefill de 1.138 tok/s a 16k tokens, el modelo puede procesar informes o historiales extensos en una sola peticion sobre un equipo de escritorio con Strix Halo.
- Integracion en pipelines con API OpenAI: el endpoint `/v1/chat/completions` permite conectar el modelo a clientes y orquestadores existentes sin cambios en el codigo de cliente, sustituyendo unicamente la URL base.
- Experimentacion con cuantizacion Q4_K_M: el paquete sirve el checkpoint cuantizado sin modificar, lo que permite medir el impacto de la cuantizacion en calidad y velocidad con el preset fijo de Loom.
- Desarrollo de tooling sobre el ecosistema Loom: al ser un draft de runtime, sirve para validar el generador `loom-port` y el servidor `loom-serve` en un modelo MoE de 26B antes de que las versiones estables de hrx-loom y Lemonade lo soporten.
- Despliegue con Lemonade: una vez publicada una version de hrx-loom que incluya la revision `cffb8e5`, el paquete se puede instalar con `lemonade pull loom-draft/ggml-org-medgemma-2-26B-A4B-it-loom`.

## Benchmarks y rendimiento

Mediciones del autor en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S03-D01), limite de potencia de 85 W, Linux, frente a llama.cpp ROCm `llamacpp-rocm/b1412` con los mismos prompts y el mismo GGUF. Valores medianos de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 51,1 | +2 % |
| Decode tok/s, contexto 2k | 47,9 | +10 % |
| Decode tok/s, contexto 32k | 37,9 | +0 % |
| Prefill tok/s, documento 1k | 1488,2 | +6 % |
| Prefill tok/s, documento 2k | 1527,8 | +11 % |
| Prefill tok/s, documento 8k | 1387,8 | -2 % |
| Prefill tok/s, documento 16k | 1138,3 | -6 % |
| Prefill tok/s, documento 32k | 856,8 | -11 % |
| 4 streams, decode agregado tok/s | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

El margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) x 100 %`. Un margen dentro de +-3 % se considera empate. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; depende del checkpoint Q4_K_M de 26B totales y del contexto reservado (hasta 40.960 tokens).
- GPU objetivo de las mediciones: AMD Strix Halo (DevLab Dispatch runner X2-LA03-S03-D01) con limite de 85 W.
- Compatibilidad: el paquete esta generado contra ROCm/hrx-system, por lo que el backend es AMD (amdgpu). No se menciona soporte para GPUs NVIDIA ni Apple Silicon.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `85a695125d` de loom-port) o Lemonade una vez publicada una version de hrx-loom que incluya la revision `cffb8e5`. Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia.
- Latencia y throughput: decodificacion de 37,9 a 51,1 tok/s segun contexto; prefill de 856,8 a 1.527,8 tok/s segun longitud del documento, medidos en Strix Halo a 85 W.
- Concurrencia: 1 peticion simultanea en el preset incluido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedGemma 2 26B-A4B-it (GGUF Q4_K_M, llama.cpp) | 26B totales, ~4B activos | no disponible | MIT (segun este paquete) | GGUF publico en ggml-org |
| Este paquete (Loom) | 26B totales, ~4B activos | 40.960 tokens | MIT | `.loom` + `model.json`, draft de runtime |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

La unica comparativa con datos medidos es frente a llama.cpp ROCm sobre el mismo GGUF y hardware: Loom gana entre el 2 % y el 11 % en decodificacion y prefill de contextos cortos y medios, empata a 32k de decodificacion y pierde entre el 2 % y el 11 % en prefill de documentos de 8k a 32k tokens. No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Draft de runtime: los programas se generaron con loom-port `85a695125d` y requieren compilar `loom-serve` desde ese commit; hrx-loom 0.3.0 y Lemonade publicados no los sirven.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card, por lo que no hay validacion publicada frente a la implementacion de referencia de llama.cpp.
- Entrada de imagen no soportada por Loom, aunque el modelo upstream si la tiene.
- Concurrencia limitada a 1 peticion simultanea en el preset; no apto para cargas con multiples usuarios sin ajustar el despliegue.
- Maximo de 4.096 tokens de salida por peticion en el preset, inferior al contexto total de 40.960 tokens.
- Rendimiento inferior a llama.cpp en prefill de documentos largos (hasta -11 % a 32k tokens).
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en vuelo en la GPU.
- Tool calling, razonamiento, audio y muestreo figuran como "no determinado" o "no disponible"; no asumir su funcionamiento en produccion sin validacion.
- Riesgo de alucinacion y sesgos: no hay informacion publicada en la model card sobre evaluaciones de sesgo o tasas de alucinacion del modelo base.
- Modelo de dominio medico: cualquier uso en contexto clinico requiere validacion profesional independiente; la licencia MIT no exime de las obligaciones regulatorias aplicables.
- Repo con 0.0 GB y 182 descargas en el momento de la consulta; el paquete puede no estar completo o puede haber sido actualizado.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/ggml-org-medgemma-2-26B-A4B-it-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/medgemma-2-26B-A4B-it-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmarks (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50556091624
