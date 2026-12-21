# loom-draft/Qwen-Qwen2.5-1.5B-Instruct-loom

## Resumen

`loom-draft/Qwen-Qwen2.5-1.5B-Instruct-loom` es un paquete de ejecución para el runtime Loom de AMD (ecosistema `hrx-system` / ROCm), generado automáticamente con la herramienta `loom-port` a partir del checkpoint GGUF sin modificar `Qwen/Qwen2.5-1.5B-Instruct-GGUF` en cuantización Q4_K_M. No es un modelo nuevo ni un fine-tune: el autor no ha reentrenado pesos, sino que ha compilado el GGUF original a programas `.loom` y una tarjeta `model.json` para poder servirlo con `loom-serve` sobre GPUs AMD (en concreto, Strix Halo).

El interés es de infraestructura, no de modelado: el paquete publica mediciones comparativas frente a llama.cpp ROCm (`b1412`) sobre runners AMD DevLab Dispatch Strix Halo a 85 W, mostrando ventajas de decodificación en contexto corto y medio (+6 % y +7 %) y caídas notables en prefill de documentos largos (hasta -89 % a 32k). Se trata de un paquete en estado de borrador ("draft runtime"), que requiere compilar `loom-serve` desde un commit concreto de `loom-port` porque las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo.

La licencia declarada es MIT y el modelo base es Qwen2.5-1.5B-Instruct, un transformer denso de 1.5B parámetros con 32.768 tokens de contexto por petición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen2.5-1.5B-Instruct); pesos compilados a programas `.loom` |
| Parametros totales | 1.5B (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible en la ficha del paquete (el modelo base Qwen2.5 es multilingüe) |
| Licencia | MIT |
| Formato de pesos | Paquete Loom (`.loom` + `model.json`), derivado de GGUF |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct-GGUF |
| Concurrencia | 1 petición concurrente |
| Max tokens de salida | 4.096 (preset `max_tokens`) |
| API servida | `/v1/chat/completions` compatible con OpenAI |

## Arquitectura y entrenamiento

El paquete no introduce arquitectura ni entrenamiento nuevos: reproduce el checkpoint `qwen2.5-1.5b-instruct-q4_k_m.gguf` de Qwen2.5-1.5B-Instruct, un transformer denso de 1.5B parámetros, mediante `loom-port` (commit `85a695125d`), que genera kernels y programas `.loom` sin bucle de LLM en el proceso de generación. El runtime objetivo es `ROCm/hrx-system` (commit `cffb8e5e85`) con los backports de `loom-port`.

No se documentan en la información disponible datos de entrenamiento, composición del dataset ni etapas de RLHF/DPO propias; corresponden al modelo base de Qwen y no se detallan en esta ficha. La innovación técnica relevante es de ejecución: compilación AOT del grafo a kernels Loom para GPUs AMD, con opciones de servidor como `completion_spin_ns=4294967295` (espera activa de completaciones GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria), que son las empleadas en las mediciones publicadas.

## Capacidades

- Generación de texto y chat multi-turno vía API OpenAI-compatible (`/v1/chat/completions`).
- Contexto de 32.768 tokens por petición, con hasta 4.096 tokens de salida por defecto.
- Capacidades heredadas del modelo base Qwen2.5-1.5B-Instruct (razonamiento básico, código y matemáticas elementales), aunque no se documentan en la ficha del paquete.
- Tool calling: estado "no determinado" en la tabla de features del autor.
- Sampling: estado "no determinado".
- Razonamiento / thinking: no aplicable según el autor.
- Decodificación especulativa: no aplicable (no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto).
- Visión y audio: no aplicable.
- Concurrencia: 1 petición simultánea.

## Casos de uso

- Inferencia local en GPUs AMD Strix Halo: el paquete está pensado para servir Qwen2.5-1.5B-Instruct con `loom-serve` sobre `amdgpu://`, aprovechando la espera activa de completaciones para maximizar la tasa de decodificación en contexto corto (167,6 tok/s medidos).
- Asistentes conversacionales ligeros en el borde: con 32.768 tokens de contexto y una sola petición concurrente, encaja en escenarios de un único usuario (asistente personal, CLI de chat) donde no se requiere batching.
- Evaluación de rendimiento de runtimes: el paquete incluye `info.json` con cifras crudas y metodología, útil para comparar Loom frente a llama.cpp ROCm en el mismo hardware y los mismos prompts.
- Integración con Lemonade: el flujo `lemonade pull loom-draft/Qwen-Qwen2.5-1.5B-Instruct-loom` permite desplegar el paquete desde el gestor de modelos de Lemonade (aunque el autor advierte que la versión publicada aún no puede servirlo).
- Pruebas de compilación AOT para desarrolladores de kernels: al estar generado con `loom-port`, sirve como caso de prueba reproducible para validar kernels Loom contra el GGUF de referencia.
- Procesamiento de documentos de hasta 32k tokens en una sola petición: viable para resúmenes o extracción de información en local, aunque el prefill medido cae a 325,4 tok/s a 32k, por lo que no es adecuado para cargas de ingesta masiva.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en AMD DevLab Dispatch Strix Halo (límite de 85 W), Loom frente a llama.cpp ROCm `b1412`, mismo GGUF y mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 167,6 | +6 % |
| Decode tok/s, contexto 2k | 161,7 | +7 % |
| Decode tok/s, contexto 32k | 75,1 | -18 % |
| Prefill tok/s, documento 1k | 4178,1 | -29 % |
| Prefill tok/s, documento 2k | 3028,4 | -49 % |
| Prefill tok/s, documento 8k | 1213,0 | -75 % |
| Prefill tok/s, documento 16k | 634,9 | -83 % |
| Prefill tok/s, documento 32k | 325,4 | -89 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa | no aplicable | no aplicable |

Metodología: mediana de 6 sesiones (mediana de muestras por sesión: 3 para decode_32k y prefill_8k, 4 para decode_2k, 1 para el resto); Loom cronometrado por el cliente, llama.cpp por su servidor; sin barrido de tuning en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; margen calculado como (Loom / max(ROCm, Vulkan) - 1) × 100 %. Medido el 2026-12-20 en el runner X2-LA03-S04-D01.

No hay benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. La sección de correctitud del autor marca como "sin evidencia" las puertas `kernel_tests`, `golden`, `compare` y `kl`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; para un GGUF Q4_K_M de 1.5B el peso ronda 1 GB, más la caché KV para 32.768 tokens.
- GPU objetivo: AMD Strix Halo (medido en runners AMD DevLab Dispatch a 85 W). El servidor se invoca con `--device=amdgpu://`.
- GPU consumer: no se documenta compatibilidad con GPUs NVIDIA ni con GPUs AMD discretas distintas de Strix Halo.
- Despliegue: `loom-serve` desde `hrx-loom[hf]==0.3.0` (con la salvedad de que hay que compilarlo desde el commit `85a695125d` de `loom-port`), o vía Lemonade con `lemonade pull`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 167,6 tok/s de decode en prompt corto, 161,7 tok/s a 2k y 75,1 tok/s a 32k; prefill de 4178,1 tok/s a 1k y 325,4 tok/s a 32k. Concurrencia limitada a 1 petición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| loom-draft/Qwen-Qwen2.5-1.5B-Instruct-loom | 1.5B | 32.768 | Paquete Loom (`.loom`), runtime `loom-serve` | MIT | Borrador; requiere compilar `loom-serve` desde commit concreto |
| Qwen/Qwen2.5-1.5B-Instruct-GGUF | 1.5B | 32.768 | GGUF Q4_K_M, llama.cpp | MIT (modelo base) | Referencia de comparación del autor; sin compilación AOT |
| Qwen2.5-1.5B-Instruct (formato original) | 1.5B | 32.768 | safetensors, Transformers/vLLM | MIT | Mismo modelo sin cuantizar; no medido en esta ficha |

No se dispone de datos de rendimiento de los modelos alternativos en el mismo hardware dentro de la información proporcionada, salvo las cifras de llama.cpp ROCm usadas como referencia en la tabla de benchmarks.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de `loom-port` `85a695125d` y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos; hay que compilar `loom-serve` desde ese commit.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia" en la ficha del autor, por lo que no hay garantía publicada de que la salida coincida token a token con llama.cpp.
- Rendimiento degradado en contexto largo: el prefill cae entre un 29 % y un 89 % frente a llama.cpp según el tamaño del documento, y el decode a 32k es un 18 % más lento.
- Concurrencia de 1 petición: no apto para cargas multiusuario sin escalado horizontal.
- Tool calling y sampling sin determinar: no se debe asumir soporte de function calling en producción.
- Sin visión, audio, modo thinking ni decodificación especulativa.
- Idiomas soportados no documentados en la ficha del paquete; las capacidades multilingües dependen del modelo base Qwen2.5.
- Sesgos y riesgo de alucinación: no documentados en la información disponible; son los inherentes al modelo base Qwen2.5-1.5B-Instruct.
- Licencia MIT declarada por el autor del paquete; el uso comercial está permitido por la licencia, pero la ausencia de validación de correctitud desaconseja su uso en producción sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen2.5-1.5B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de referencia DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50629351611
