# loom-draft/master-is-six-Qwen4-35B-A3B-Uncensored-loom

## Resumen

`loom-draft/master-is-six-Qwen4-35B-A3B-Uncensored-loom` es un paquete de ejecución en formato Loom (`.loom` y un `model.json`) para el checkpoint GGUF `Qwen4-35B-A3B-Uncensored-Q4_K_M.gguf`, publicado por el usuario `loom-draft`. No es un modelo entrenado desde cero: es un empaquetado generado con la herramienta `loom-port` (sin bucle de LLM) a partir del GGUF sin modificar de `master-is-six/Qwen4-35B-A3B-Uncensored-GGUF`.

El objetivo es servir el modelo en hardware AMD mediante el runtime `hrx-loom`/`loom-serve`, con una API compatible con OpenAI. Por el nombre del modelo base se deduce una arquitectura MoE de 35.000 millones de parámetros totales y unos 3.000 millones activos, pero la model card no publica especificaciones de arquitectura, idiomas ni contexto del modelo original; el único dato de contexto aportado es el límite de 40.960 tokens por petición que impone el preset de Loom.

Su relevancia es doble: por un lado, es un ejemplo temprano del ecosistema Loom para GPUs AMD (aquí probado en Strix Halo a 85 W); por otro, el empaquetado es un borrador ("draft runtime") que requiere compilar `loom-serve` desde un commit concreto de `loom-port`, ya que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo. Las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia, lo que lo hace inadecuado para producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base se llama "Qwen4-35B-A3B", lo que sugiere transformer MoE con ~3B activos, pero no se documenta) |
| Parametros totales | no disponible (nombre del base: 35B) |
| Parametros activos | no disponible (nombre del base: A3B) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom); contexto nativo del modelo no disponible |
| Tipos de cuantizacion | Q4_K_M (único checkpoint empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF dentro de un paquete Loom (`.loom` + `model.json`); el checkpoint base está en GGUF |

## Arquitectura y entrenamiento

No se dispone de documentación sobre la arquitectura del modelo base ni sobre su proceso de entrenamiento. La model card de este paquete únicamente describe el empaquetado: los programas `.loom` se generaron con `loom-port` en el commit `85a695125d`, compilado contra `ROCm/hrx-system` `cffb8e5e85` con backports del runtime de `loom-port`. No hay información sobre tokens de entrenamiento, composición del dataset, RLHF ni DPO.

La innovación técnica relevante está en el runtime, no en el modelo: el paquete expone una API OpenAI (`/v1/chat/completions`), limita a una petición concurrente y 4.096 tokens de salida por defecto, y ofrece la opción `completion_spin_ns=4294967295` para espera activa en las finalizaciones de GPU. La decodificación especulativa no es aplicable: el GGUF no incluye cabecera MTP ni hay un drafter publicado para este modelo exacto.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI.
- Contexto de 40.960 tokens por petición (preset de Loom).
- Tool calling: no determinado.
- Razonamiento / modo pensamiento: no determinado.
- Esfuerzo de razonamiento configurable: no determinado.
- Decodificación especulativa: no aplicable.
- Entrada de imagen: no soportada en Loom, aunque el modelo original sí la incluiría según la model card.
- Entrada o salida de audio: no aplicable.
- Multilingüismo: no disponible.
- Concurrencia: 1 petición simultánea; máximo 4.096 tokens de salida por defecto.
- Semilla de muestreo y parámetros de sampling: no determinados.

## Casos de uso

- Inferencia local en equipos con APU AMD Strix Halo: el paquete está específicamente probado en runners Strix Halo a 85 W y ofrece un binario `loom-serve` que sirve el GGUF cuantizado Q4_K_M sin convertirlo de nuevo, útil cuando no se quiere depender de llama.cpp.
- Sustitución de llama.cpp en flujos de decodificación larga: con decodificación de 59,8 tokens/s en contexto corto y 57,4 tokens/s a 32k, Loom es entre un 10 % y un 16 % más rápido que el mejor backend de llama.cpp en decodificación, según el benchmark del autor, por lo que encaja en tareas de generación larga con prompts persistentes.
- Pruebas de integración compatibles con OpenAI: la API `/v1/chat/completions` permite conectar clientes existentes mediante `curl` o SDK sin adaptar el código, adecuado para entornos de evaluación internos.
- Servicio de chat de baja concurrencia: con una sola petición concurrente y 40.960 tokens de contexto, sirve para uso individual o equipos pequeños donde no se necesita batching.
- Experimentación con el ecosistema Loom: es un caso de prueba real para desarrolladores que quieran validar `loom-port`, `hrx-loom` o Lemonade con un MoE de 35B en cuantización Q4_K_M.
- Evaluación de modelos "uncensored": si se necesita medir el comportamiento del checkpoint base sin restricciones de alineación, el paquete permite ejecutarlo en AMD con un solo comando (`lemonade pull`) cuando la versión del runtime sea compatible.
- Procesado de documentos de hasta 32k tokens: los benchmarks de prefill cubren documentos de 1k a 32k (en torno a 170 tokens/s), lo que permite probar prompts largos aunque el coste de prefill sea notablemente alto.

## Benchmarks y rendimiento

Datos medidos en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S01-D02), a 85 W, el 24 de diciembre de 2026, comparando Loom (`loom-serve` de `loom-port 85a695125d`) con llama.cpp ROCm `llamacpp-rocm/b1416`, mismo GGUF, mismos prompts. Valores: mediana de 3 sesiones (mediana de 4 muestras para `decode_2k`; una muestra para el resto). No hay pruebas de drafting en ninguno de los dos motores.

| Metrica | Loom | Margen frente al mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 59,8 | +10 % |
| Decode tok/s, contexto 2k | 59,1 | +10 % |
| Decode tok/s, contexto 32k | 57,4 | +16 % |
| Prefill tok/s, documento 1k | 172,3 | -84 % |
| Prefill tok/s, documento 2k | 171,2 | -85 % |
| Prefill tok/s, documento 8k | 170,2 | -86 % |
| Prefill tok/s, documento 16k | 170,0 | -86 % |
| Prefill tok/s, documento 32k | 169,7 | -85 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa (tokens aceptados) | n/a | n/a |

No se han publicado resultados de benchmarks de calidad del modelo base (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación. Por el tamaño (35B totales en Q4_K_M) se intuye que supera la memoria unificada habitual de GPUs de consumo, pero el autor no publica cifra.
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada) es la única plataforma medida, en runners DevLab a 85 W.
- GPU de consumo: no hay datos que confirmen compatibilidad con tarjetas como RTX 4090; el runtime es AMD (`amdgpu://`), no CUDA.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `85a695125d` de `loom-port`, o con la futura versión de `hrx-loom` que lo incluya) y Lemonade (`lemonade pull loom-draft/master-is-six-Qwen4-35B-A3B-Uncensored-loom`), aunque la card advierte de que Lemonade y `hrx-loom` 0.3.0 todavía no pueden servirlo. Para la espera activa se requiere `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia y throughput: 59,8 tokens/s de decode en contexto corto y 172,3 tokens/s de prefill con 1k de documento en Strix Halo. No se aportan medidas de latencia de extremo a extremo.

## Comparativa con modelos similares

No hay información suficiente para comparar con otros modelos de la misma categoría (no se documentan parámetros, benchmarks de calidad ni contexto nativo). La única comparación publicada es de motor de ejecución, no de modelo:

| Aspecto | Loom (este paquete) | llama.cpp ROCm b1416 |
|---|---|---|
| Mismo GGUF | Sí | Sí |
| Decode, prompt corto | 59,8 tok/s | no disponible (referencia) |
| Decode, 32k | 57,4 tok/s | no disponible (referencia) |
| Prefill, 32k | 169,7 tok/s | no disponible (referencia) |
| Drafting | no aplicable | no aplicable |
| Estado de producción | borrador, corrección sin evidencia | estable |

## Limitaciones y advertencias

- Runtime en borrador: el paquete depende de un commit concreto de `loom-port`; `hrx-loom` 0.3.0 y Lemonade no lo sirven. Hay que compilar `loom-serve` manualmente hasta que se publique una versión compatible.
- Correctitud no verificada: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran sin evidencia en la model card, por lo que la fidelidad de las salidas frente a llama.cpp no está demostrada.
- Prefill muy lento comparado con llama.cpp: entre un 84 % y un 86 % por debajo del mejor backend de llama.cpp, lo que penaliza cargas con documentos largos.
- Una sola petición concurrente: el preset no soporta batching; el rendimiento con 4 streams no se midió.
- Funciones desconocidas: tool calling, modo razonamiento, esfuerzo de razonamiento y muestreo no están determinados.
- Entrada de imagen no soportada por Loom, aunque el checkpoint base sí la tendría según la card.
- Naturaleza "uncensored": el modelo base está desalineado por diseño; conviene revisar comportamientos y filtrar salidas antes de exponerlo a usuarios finales.
- Riesgo de alucinación: no hay benchmark; al ser un modelo sin alineamiento, la tasa de respuestas erróneas puede ser mayor.
- Licencia MIT en el paquete, pero no se documenta la licencia del checkpoint base; conviene verificar el repo de `master-is-six/Qwen4-35B-A3B-Uncensored-GGUF` antes de uso comercial.
- Idiomas no especificados: no se garantiza el apoyo a castellano ni a otros idiomas distintos del inglés.
- Solo AMD: el runtime es `amdgpu://`; no hay evidencia de ejecución en NVIDIA.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/master-is-six-Qwen4-35B-A3B-Uncensored-loom
- Modelo base: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Uncensored-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado en el empaquetado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark: https://github.com/loom-fun/loom-port/actions/runs/51528086089
