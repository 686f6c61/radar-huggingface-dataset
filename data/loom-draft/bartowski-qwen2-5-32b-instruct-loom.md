# loom-draft/bartowski-Qwen2.5-32B-Instruct-loom

## Resumen

`loom-draft/bartowski-Qwen2.5-32B-Instruct-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `bartowski/Qwen2.5-32B-Instruct-GGUF`, en concreto la cuantizacion `Qwen2.5-32B-Instruct-Q4_K_M.gguf`. Lo publica el perfil `loom-draft` y se ha generado con la herramienta `loom-port`, que traduce el GGUF a programas ejecutables sobre el runtime ROCm `hrx-system`. No es un modelo nuevo ni un fine-tuning: es un artefacto de portabilidad para ejecutar Qwen2.5-32B-Instruct en GPU AMD mediante el stack Loom.

El interes practico esta en el rendimiento medido en AMD Strix Halo (APU con memoria unificada) con limite de potencia de 85 W: la decodificacion a 32k de contexto alcanza 7,2 tok/s, un 71 % por encima del mejor backend de llama.cpp ROCm/Vulkan en la misma maquina, mientras que el prefill queda entre un 27 % y un 49 % por debajo. Es, por tanto, un paquete orientado a cargas de contexto largo y decodificacion sostenida en hardware AMD de gama integrada, no a maximizar el procesamiento de prompts.

El estado del proyecto es de borrador: los programas se generaron con un commit concreto de `loom-port` y requieren un `loom-serve` compilado desde ese mismo commit, ya que la version publicada `hrx-loom 0.3.0` y Lemonade todavia no pueden servirlos. El repo ocupa 0,0 GB y no incluye los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), empaquetado como programas Loom sobre runtime ROCm `hrx-system` |
| Parametros totales | 32B (heredados del modelo base Qwen2.5-32B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens por peticion (preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen, `Qwen2.5-32B-Instruct-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | Programas `.loom` + `model.json` (generados desde GGUF); el GGUF original no se incluye en el repo |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-32B-Instruct, un transformer decoder-only denso de 32.000 millones de parametros con atencion por query/key/value agrupada, RoPE y ventana de contexto nativa de 32.768 tokens en la version Instruct. No hay datos en la informacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; esos detalles pertenecen a la model card de Qwen2.5-32B-Instruct, que no se ha facilitado.

La innovacion de este paquete no esta en el modelo sino en el runtime: `loom-port` genera programas `.loom` especificos para el dispositivo a partir del GGUF sin modificar los pesos, y `loom-serve` expone una API compatible con OpenAI (`/v1/chat/completions`). El preset fija 32.768 tokens de contexto, 4.096 tokens maximos de salida y una concurrencia de 1 peticion. El paquete no incluye cabecera MTP ni drafter, por lo que la decodificacion especulativa no aplica. La decodificacion usa espera activa de completions en GPU (`completion_spin_ns=4294967295`) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`).

## Capacidades

- Generacion de texto conversacional multi-turno con hasta 32.768 tokens de contexto por peticion.
- Razonamiento, codigo y matematicas heredados de Qwen2.5-32B-Instruct (no verificados en este paquete: las puertas de correctitud `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence").
- API compatible con OpenAI en `/v1/chat/completions` en `127.0.0.1:8080`.
- Tool calling / function calling: no determinado ("not determined" en la tabla de features).
- Muestreo (sampling): no determinado.
- Modo de razonamiento o thinking: no aplicable.
- Vision, audio y decodificacion especulativa: no aplicables.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Asistente conversacional local en un equipo con APU AMD Strix Halo: el preset de 32.768 tokens de contexto permite mantener historiales largos de conversacion en memoria unificada sin GPU dedicada, con 11,1 tok/s en prompt corto y 10,7 tok/s tras 2k tokens de contexto.
- Analisis de documentos extensos con generacion larga: la ventana de 32k y la decodificacion de 7,2 tok/s a 32k de contexto lo hacen adecuado para resumir o responder preguntas sobre informes de decenas de miles de tokens, aunque el prefill (146,4 tok/s a 32k) penaliza documentos muy largos.
- Prototipado de aplicaciones con API OpenAI: al exponer `/v1/chat/completions`, se puede apuntar un cliente existente a `http://127.0.0.1:8080` y sustituir una API en la nube por inferencia local sin cambiar el codigo de integracion.
- Evaluacion de rendimiento en hardware AMD: el paquete incluye mediciones reproducibles frente a llama.cpp ROCm `b1412` en runners DevLab Dispatch, util para comparar stacks de inferencia sobre la misma maquina y el mismo GGUF.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete y del modelo base facilita su uso en productos internos o comerciales, siempre que se cumplan las condiciones de la licencia de Qwen2.5.
- Generacion de codigo asistida en local: aunque el tool calling no esta determinado, el modelo base Qwen2.5-32B-Instruct es competente en codigo y el paquete permite ejecutarlo sin salida a red, con un maximo de 4.096 tokens de salida por peticion.
- Banco de pruebas para portabilidad de pesos: util para validar el flujo `loom-port` -> `loom-fetch` -> `loom-serve` sobre un GGUF Q4_K_M de 32B antes de portar modelos propios.

## Benchmarks y rendimiento

Rendimiento medido el 2026-12-19 en AMD Strix Halo (runner DevLab Dispatch X2-LA03-S03-D02, limite de 85 W), frente a llama.cpp ROCm `b1412` con los mismos prompts y el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 11,1 | -1 % | no calculado |
| Decode tok/s, contexto 2k | 10,7 | +2 % | no calculado |
| Decode tok/s, contexto 32k | 7,2 | +71 % | no calculado |
| Prefill tok/s, documento 1k | 229,8 | -27 % | no calculado |
| Prefill tok/s, documento 2k | 158,7 | -49 % | no calculado |
| Prefill tok/s, documento 8k | 203,7 | -28 % | no calculado |
| Prefill tok/s, documento 16k | 175,7 | -30 % | no calculado |
| Prefill tok/s, documento 32k | 146,4 | -27 % | no calculado |
| 4 streams, decode agregado | no medido | no medido | no calculado |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable | no calculado |

Metodologia: mediana de 3 sesiones (mediana de 4 muestras para `decode_2k`, una muestra para el resto); Loom con espera activa y preset del paquete, llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin barrido de ajuste en ninguno de los dos motores; margenes dentro de +-3 % se consideran empate. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible, y las puertas de correctitud del paquete figuran sin evidencia.

## Requisitos de hardware

- VRAM/memoria: el modelo es un Q4_K_M de 32B, lo que situa los pesos en torno a 19-20 GB; en Strix Halo se usa memoria unificada, por lo que el requisito real es disponer de al menos ~24 GB de memoria del sistema asignables a GPU.
- GPU recomendadas: el paquete esta generado y medido para AMD Strix Halo (APU con memoria unificada) bajo ROCm; no hay datos para GPU NVIDIA ni para GPU AMD discretas.
- GPU de consumo: cabe en APUs Strix Halo con 32 GB o mas de memoria unificada; no hay datos de ejecucion en RTX 4090 u otras GPU de consumo.
- Despliegue: `loom-serve` compilado desde el commit `85a695125d` de `loom-port` (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o Lemonade una vez que una release de `hrx-loom` incluya esa revision. La version publicada `hrx-loom 0.3.0` y Lemonade no pueden servir estos programas todavia.
- Flujo de ejecucion: `loom-fetch huggingface:loom-draft/bartowski-Qwen2.5-32B-Instruct-loom:chat --output=Qwen2.5-32B-Instruct` y `loom-serve --model=Qwen2.5-32B-Instruct '--device=amdgpu://?completion_spin_ns=4294967295' --pool_backing=fixed`.
- Latencia y throughput: 11,1 tok/s de decode en prompt corto, 7,2 tok/s a 32k de contexto y 146,4-229,8 tok/s de prefill segun longitud del documento, con concurrencia de 1 peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/bartowski-Qwen2.5-32B-Instruct-loom` | 32B (Q4_K_M) | 32.768 tokens | 11,1 tok/s decode corto, 7,2 tok/s a 32k en Strix Halo | MIT | Paquete Loom en HF, runtime en borrador |
| `bartowski/Qwen2.5-32B-Instruct-GGUF` | 32B (Q4_K_M) | 32.768 tokens (segun preset) | Referencia llama.cpp ROCm/Vulkan en la misma maquina | MIT | GGUF publico en HF |
| Qwen2.5-32B-Instruct (original) | 32B | 32.768 tokens | No disponible en la informacion proporcionada | Licencia Qwen2.5 | Pesos en HF |

La comparativa se limita al mismo modelo en distintos empaquetados, porque la informacion proporcionada no incluye datos de modelos alternativos de 32B. El paquete Loom gana en decode a contexto largo (+71 % a 32k) y pierde en prefill (-27 % a -49 %) frente a llama.cpp ROCm en Strix Halo.

## Limitaciones y advertencias

- Estado de borrador: los programas requieren un `loom-serve` compilado desde el commit `85a695125d` de `loom-port`; las releases publicadas de `hrx-loom` y Lemonade no los sirven todavia, lo que complica el despliegue en produccion.
- Correctitud sin verificar: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", por lo que no hay garantia publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Funcionalidades sin determinar: tool calling y muestreo aparecen como "not determined"; no se debe asumir soporte de function calling sin probarlo.
- Concurrencia limitada a 1 peticion simultanea y maximo de 4.096 tokens de salida por peticion, lo que restringe escenarios de servidor multiusuario.
- Prefill mas lento que llama.cpp (hasta un 49 % en documentos de 2k tokens), penalizando cargas con prompts largos y salidas cortas.
- Riesgo de alucinacion y sesgos del modelo base Qwen2.5-32B-Instruct: no hay datos especificos en la informacion proporcionada; son los propios de un modelo de lenguaje de 32B y deben evaluarse antes de uso en produccion.
- Idiomas soportados no disponibles en la informacion proporcionada.
- Licencia MIT en el paquete, pero el modelo base Qwen2.5 tiene su propia licencia; conviene revisar ambas antes de uso comercial.
- El repo no incluye los pesos GGUF (0,0 GB): hay que descargar el GGUF original de `bartowski/Qwen2.5-32B-Instruct-GGUF` o usar `loom-fetch`.
- Las mediciones se hicieron en runners DevLab Dispatch que varian entre sesiones, con una sola muestra en la mayoria de filas, lo que limita la precision de las cifras.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen2.5-32B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/bartowski/Qwen2.5-32B-Instruct-GGUF
- Repositorio loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Runtime ROCm hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50534107690
