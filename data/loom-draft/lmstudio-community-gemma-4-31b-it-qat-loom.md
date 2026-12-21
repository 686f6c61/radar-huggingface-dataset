# loom-draft/lmstudio-community-gemma-4-31B-it-QAT-loom

## Resumen

`loom-draft/lmstudio-community-gemma-4-31B-it-QAT-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF `gemma-4-31B-it-QAT-Q4_0.gguf`, publicado por el usuario `loom-draft` y derivado del repositorio `lmstudio-community/gemma-4-31B-it-QAT-GGUF`. No es un modelo entrenado desde cero ni un fine-tune: es un artefacto de portabilidad generado con la herramienta `loom-port` (sin LLM en el bucle) que empaqueta el GGUF sin modificar para el runtime Loom sobre GPUs AMD (ROCm/hrx-system).

El interés practico radica en que Loom es un runtime alternativo a llama.cpp orientado a aceleradores AMD, y este paquete permite servir Gemma 4 31B en cuantizacion QAT Q4_0 con una API compatible con OpenAI (`/v1/chat/completions`). El autor reporta mediciones en AMD Strix Halo (limite de 85 W): 8,3–10,0 tok/s de decodificacion y hasta 335,6 tok/s de prefill, con margenes de entre -15 % y +7 % frente a llama.cpp ROCm.

Es relevante ahora como experimento de runtime mas que como modelo nuevo: el propio autor lo etiqueta como "draft runtime", advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aun no pueden servirlo, y la seccion de correctitud del paquete no presenta evidencia en ninguna de las compuertas declaradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (el paquete envuelve un GGUF de Gemma 4; el autor no detalla la arquitectura interna) |
| Parametros totales | 31B (segun el nombre del checkpoint `gemma-4-31B-it-QAT`) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tabla de features del paquete) |
| Tipos de cuantizacion | Q4_0 (QAT, quantization-aware training) en el GGUF empaquetado; el paquete Loom se sirve como `q4_0-unquantized` |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` para el runtime Loom |
| Tamano del repositorio | 0,1 GB |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Descargas / likes | 211 descargas, 0 likes |
| Fechas | Creado 2026-12-15, actualizado 2026-12-20 |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado por el autor: contiene el resultado de compilar el GGUF `gemma-4-31B-it-QAT-Q4_0.gguf` (procedente de `lmstudio-community/gemma-4-31B-it-QAT-GGUF`) a programas `.loom` mediante `loom-port`, generados en el commit `85a695125d` contra ROCm/hrx-system `cffb8e5e85` con backports de runtime propios. La arquitectura del modelo subyacente es la de Gemma 4 31B instruct en su variante QAT (cuantizacion consciente del entrenamiento a Q4_0); no se proporcionan detalles sobre numero de capas, atencion, datos de entrenamiento, tokens vistos ni si hubo RLHF o DPO.

La innovacion tecnica del paquete es de infraestructura, no de modelado: Loom compila kernels especificos para el dispositivo AMD y expone un servidor con API estilo OpenAI. El paquete incluye dos ajustes de ejecucion documentados: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, con consumo de CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). No se aplica decodificacion especulativa: el GGUF no tiene cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`), con contexto de 40.960 tokens por peticion y hasta 4.096 tokens de salida.
- Capacidad de razonamiento y modo thinking: estado "not determined" en la tabla de features del paquete (el autor no lo ha verificado en este runtime).
- Tool calling / function calling: estado "not determined".
- Sampling: estado "not determined" (no se confirma que parametros de muestreo estan soportados).
- Vision por imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Audio de entrada y salida: no soportado por Loom, aunque el modelo upstream si lo tiene.
- Concurrencia: 1 peticion simultanea.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Decodificacion especulativa: no aplicable en este paquete.

## Casos de uso

- Evaluacion de runtimes AMD: servir el mismo GGUF en Loom y en llama.cpp ROCm con prompts identicos para medir diferencias de prefill y decodificacion en Strix Halo, tal como hace el propio autor con la metodologia descrita.
- Procesado de documentos largos en local: con 40.960 tokens de contexto y prefill de 196,5 tok/s a 32k, el modelo puede resumir o extraer informacion de documentos extensos en una sola pasada sobre hardware AMD integrado.
- Asistente conversacional de un solo usuario en estacion de trabajo: la concurrencia de 1 peticion y una decodificacion de 8,3–10,0 tok/s lo hacen adecuado para uso interactivo individual, no para servicio multi-cliente.
- Integracion en pipelines con interfaz OpenAI: cualquier cliente que hable `/v1/chat/completions` (SDKs de OpenAI, frameworks de agentes) puede apuntar a `http://127.0.0.1:8080` sin cambios de codigo, util para prototipos que luego se migrarian a otro backend.
- Pruebas de portabilidad de kernels: usar el paquete como banco de pruebas para validar las compuertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) antes de adoptar Loom en produccion.
- Generacion de codigo y tareas de razonamiento en local: el checkpoint base es una variante instruct de 31B con QAT, pensada para calidad cercana a FP en Q4_0, aunque en este paquete las capacidades de tool calling y thinking no estan verificadas.
- Despliegue con Lemonade: el flujo documentado (`lemonade pull loom-draft/lmstudio-community-gemma-4-31B-it-QAT-loom`) permite incorporar el modelo a un entorno Lemonade, con la salvedad de que la version publicada aun no puede servirlo.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento del runtime (no de calidad del modelo) en AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom con llama.cpp ROCm `llamacpp-rocm/b1412` sobre el mismo GGUF y los mismos prompts. Valores: mediana de 3 sesiones.

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 10,0 | -15 % |
| Decode, contexto ~2k | 9,6 | -9 % |
| Decode, contexto ~32k | 8,3 | -8 % |
| Prefill, documento 1k | 331,6 | +7 % |
| Prefill, documento 2k | 335,6 | +5 % |
| Prefill, documento 8k | 301,7 | -2 % |
| Prefill, documento 16k | 255,6 | -5 % |
| Prefill, documento 32k | 196,5 | -9 % |
| 4 streams, decode agregado | No medido | No medido |
| Decodificacion especulativa, tokens aceptados | No aplicable | No aplicable |

Notas de metodologia: margen calculado como `(Loom / max(ROCm, Vulkan) - 1) x 100 %`; un margen dentro de +-3 % se considera empate; sin barrido de ajuste en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; medido el 2026-12-20 en el runner X2-LA03-S02-D03. El roofline no se calculo.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El checkpoint es de 31B en Q4_0, lo que tipicamente requiere del orden de 17–20 GB de memoria para pesos, mas overhead de contexto; el paquete Loom reserva un pool fijo con `--pool_backing=fixed`.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), segun las mediciones del autor en runners DevLab a 85 W.
- Compatibilidad con GPU consumer: no se documenta soporte para NVIDIA ni para GPUs AMD discretas; el unico dispositivo medido es Strix Halo via ROCm.
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, aunque el autor indica que hay que compilarlo desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) o Lemonade (`lemonade pull`). No hay soporte documentado para vLLM, TGI, Ollama o llama.cpp con este paquete.
- Latencia y throughput: 8,3–10,0 tok/s de decodificacion y 196,5–335,6 tok/s de prefill en Strix Halo a 85 W, segun la tabla anterior.
- Memoria de CPU: la espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo de GPU en vuelo.

## Comparativa con modelos similares

| Aspecto | Este paquete (Loom) | llama.cpp ROCm b1412 (mismo GGUF) | Checkpoint GGUF original (lmstudio-community) |
|---|---|---|---|
| Modelo | Gemma 4 31B it QAT Q4_0 | Gemma 4 31B it QAT Q4_0 | Gemma 4 31B it QAT Q4_0 |
| Formato | `.loom` + `model.json` | GGUF | GGUF |
| Runtime | Loom (hrx-loom, draft) | llama.cpp ROCm | Cualquier runtime GGUF (llama.cpp, Ollama, LM Studio) |
| Decode, prompt corto | 10,0 tok/s | Mejor que Loom en un 15 % | Depende del runtime |
| Prefill 1k | 331,6 tok/s (+7 %) | Referencia | Depende del runtime |
| Contexto | 40.960 tokens | Configurable (`-c 65536` en el benchmark) | Segun runtime |
| Concurrencia | 1 peticion | Configurable (`-np`) | Segun runtime |
| Vision / audio | No soportado por Loom | No evaluado en la comparativa | Soportado por el modelo upstream |
| Licencia | MIT | MIT (runtime) | MIT |
| Madurez | Draft, sin evidencia de correctitud | Runtime establecido | Checkpoint publicado |

No se dispone de datos para comparar con otros modelos de 31B de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron con `loom-port` `85a695125d` y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia; hay que compilar `loom-serve` desde ese commit concreto.
- Sin evidencia de correctitud: las cuatro compuertas declaradas (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence". No hay verificacion publicada de que la salida coincida con la referencia de llama.cpp.
- Capacidades sin determinar: tool calling, razonamiento/thinking y sampling aparecen como "not determined".
- Sin vision ni audio: Loom no soporta entrada de imagen ni audio, aunque el modelo upstream si.
- Concurrencia limitada a 1 peticion: no apto para cargas multi-cliente sin escalado horizontal.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo.
- Rendimiento inferior a llama.cpp en decodificacion (-8 % a -15 %) y en prefill a partir de 8k (-2 % a -9 %); solo gana en prefill de 1k y 2k (+5 % a +7 %).
- Hardware restringido: solo se ha medido en AMD Strix Halo a 85 W; no hay datos para otras GPUs.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion proporcionada; al ser un checkpoint instruct de 31B en Q4_0, se aplican los riesgos habituales de los modelos generativos, pero no hay evaluaciones publicadas aqui.
- Licencia MIT declarada en el paquete; el uso comercial del modelo subyacente depende de los terminos del checkpoint base de Gemma, que no se detallan en esta ficha.
- El repo pesa 0,1 GB, por lo que los pesos no estan incluidos: se descargan en tiempo de ejecucion con `loom-fetch`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-gemma-4-31B-it-QAT-loom
- Checkpoint GGUF base: https://huggingface.co/lmstudio-community/gemma-4-31B-it-QAT-GGUF
- Herramienta de generacion loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade Server: https://lemonade-server.ai/docs/guide/install/
- Ejecucion del benchmark (DevLab Dispatch run 50581707244): https://github.com/loom-fun/loom-port/actions/runs/50581707244
