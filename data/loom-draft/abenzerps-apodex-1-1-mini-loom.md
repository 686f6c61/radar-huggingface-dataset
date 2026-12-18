# loom-draft/abenzerps-Apodex-1.1-mini-loom

## Resumen

Apodex-1.1-mini es un modelo de lenguaje en formato GGUF del que solo se dispone de informacion indirecta a traves de su empaquetado para AMD Loom. El repositorio `loom-draft/abenzerps-Apodex-1.1-mini-loom` no contiene pesos nuevos: es un paquete de runtime (programas `.loom` y un `model.json`) generado con la herramienta `loom-port` a partir del checkpoint original `abenzerps/Apodex-1.1-mini-GGUF`, en cuantizacion Q4_K_M. El proposito del paquete es permitir la ejecucion del modelo sobre GPUs AMD (en concreto Strix Halo) mediante el runtime Loom, una alternativa a llama.cpp dentro del ecosistema ROCm/hrx-system.

La relevancia actual del repositorio es de infraestructura mas que de modelado: demuestra el flujo de portado de un GGUF existente a un runtime nuevo y publica mediciones de rendimiento frente a llama.cpp ROCm en el mismo hardware. El paquete se marca explicitamente como "draft runtime": requiere compilar `loom-serve` desde un commit concreto de `loom-port`, y ni la version publicada de hrx-loom 0.3.0 ni Lemonade pueden servirlo todavia sin ese paso manual.

No se dispone de informacion sobre la arquitectura interna, el numero de parametros, los datos de entrenamiento ni las capacidades del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (segun la tabla de features del paquete) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura del modelo base (tipo de transformer, atencion, capas, dimensiones) ni sobre su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). El unico dato tecnico verificable es que el checkpoint subyacente es un GGUF en cuantizacion Q4_K_M y que el paquete Loom se genero con `loom-port` (commit `c78994a957`) contra ROCm/hrx-system (`4804a0259e`), sin LLM en el bucle de generacion.

El paquete incluye programas `.loom` generados para el runtime Loom y una configuracion de preset con `max_tokens` de 4.096, concurrencia de 1 peticion y contexto de 40.960 tokens por peticion. El modelo no incluye cabeza MTP ni drafter publicado, por lo que la decodificacion especulativa no es aplicable en esta configuracion.

## Capacidades

- Generacion de texto via API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Concurrencia de 1 peticion simultanea en el preset publicado.
- Limite de salida de 4.096 tokens (`max_tokens` del preset).
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado en la model card.
- Entrada de imagen: no soportada por el runtime Loom, aunque el modelo original si la soporta segun la model card.
- Entrada/salida de audio: no aplicable.
- Muestreo: no determinado.
- Decodificacion especulativa: no aplicable (sin drafter ni cabeza MTP).

## Casos de uso

- Inferencia local en GPUs AMD Strix Halo: el paquete esta disenado para ejecutarse con `loom-serve` sobre `amdgpu://` con `--pool_backing=fixed`, lo que permite servir el modelo en hardware AMD integrado con el runtime Loom en lugar de llama.cpp.
- Servicio de chat compatible con OpenAI: el endpoint `/v1/chat/completions` permite integrar el modelo en aplicaciones existentes que ya consumen la API de OpenAI sin cambiar el codigo cliente, siempre que se acepte la limitacion de 1 peticion concurrente.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por peticion, el modelo puede recibir prompts de hasta aproximadamente 36.000-40.000 tokens de entrada; el prefill medido en Loom alcanza 1.672,5 tok/s en documentos de 8k y 1.169,1 tok/s en 32k, lo que hace viable el analisis de documentos extensos en una sola pasada.
- Evaluacion de rendimiento de runtimes alternativos: el repositorio publica comparativas frente a llama.cpp ROCm (b1410) en el mismo hardware, por lo que sirve como caso de prueba reproducible para medir el rendimiento de Loom en Strix Halo (decode 70,7 tok/s en prompt corto; 50,7 tok/s a 32k de contexto).
- Prototipado de pipelines de agentes: aunque el tool calling no esta determinado, el modelo expone una API de chat estandar que permite probar integraciones de agentes en un entorno local AMD antes de decidir el despliegue en produccion.
- Banco de pruebas de portado de GGUF a Loom: el flujo `loom-fetch` + `loom-serve` documentado permite reproducir el proceso de portado de un checkpoint GGUF a un runtime nuevo, util para equipos que evaluan migrar cargas de llama.cpp a Loom.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo a 85 W, comparado con llama.cpp ROCm `llamacpp-rocm/b1410` sobre el mismo GGUF y los mismos prompts (mediana de 3 sesiones):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 70,7 | -2 % |
| Decode tok/s, contexto 2k | 68,3 | -3 % |
| Decode tok/s, contexto 32k | 50,7 | -12 % |
| Prefill tok/s, documento 1k | 1.379,9 | +6 % |
| Prefill tok/s, documento 2k | 1.660,0 | +20 % |
| Prefill tok/s, documento 8k | 1.672,5 | +18 % |
| Prefill tok/s, documento 16k | 1.445,8 | +10 % |
| Prefill tok/s, documento 32k | 1.169,1 | +2 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

Metodologia relevante: Loom se sirve con espera activa (`completion_spin_ns=4294967295`), llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin barrido de tuning en ninguno de los dos motores. Un margen dentro de +-3 % se considera empate por el ruido del runner. Roofline no calculada. Medicion del 2026-12-17 en el runner X2-LA03-S04-D07.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El tamano del repositorio es de 0,1 GB, lo que corresponde al paquete de runtime y no al peso completo del modelo.
- GPU recomendadas: el paquete esta orientado a AMD Strix Halo (APU con memoria unificada), medido en AMD DevLab Dispatch Strix Halo a 85 W.
- Compatibilidad con GPU de consumo: no disponible; el runtime Loom se documenta sobre `amdgpu://`, sin datos de otras GPUs.
- Opciones de despliegue: `loom-serve` (requiere compilar desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), `hrx-loom[hf]==0.3.0` para `loom-fetch`, y `lemonade pull` (aunque la model card advierte que Lemonade y hrx-loom 0.3.0 no pueden servir estos programas todavia).
- Latencia y throughput: decode de 70,7 tok/s en prompt corto y 50,7 tok/s a 32k de contexto; prefill entre 1.169,1 y 1.672,5 tok/s segun longitud del documento (Strix Halo, 85 W).

## Comparativa con modelos similares

No se dispone de datos de parametros, contexto ni calidad de modelos comparables en la informacion proporcionada. La unica comparativa disponible es de motor de inferencia, no de modelo:

| Aspecto | Loom (este paquete) | llama.cpp ROCm b1410 |
|---|---|---|
| Modelo | Apodex-1.1-mini Q4_K_M | Apodex-1.1-mini Q4_K_M |
| Hardware | Strix Halo, 85 W | Strix Halo, 85 W |
| Decode corto | 70,7 tok/s | ~72,1 tok/s (margen -2 %) |
| Prefill 8k | 1.672,5 tok/s | ~1.417,4 tok/s (margen +18 %) |
| Estado | draft runtime, requiere build manual | version estable publicada |

## Limitaciones y advertencias

- El paquete es un "draft runtime": requiere compilar `loom-serve` desde un commit concreto de `loom-port`; hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia.
- Concurrencia limitada a 1 peticion simultanea en el preset publicado.
- Salida maxima de 4.096 tokens por peticion.
- La entrada de imagen no esta soportada por Loom aunque el modelo original la soporte.
- Tool calling, razonamiento/thinking y muestreo estan marcados como "no determinado" en la model card.
- Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence": no hay validacion publicada de que los kernels generados reproduzcan la salida de referencia de llama.cpp.
- No hay datos de sesgos, riesgo de alucinacion, idiomas soportados ni calidad del modelo base.
- La licencia es MIT, sin restricciones comerciales conocidas, pero se hereda la del modelo base `abenzerps/Apodex-1.1-mini-GGUF`, cuyos terminos no se detallan en la informacion disponible.
- El margen de rendimiento frente a llama.cpp es negativo en decode (-2 % a -12 %) y positivo en prefill (+2 % a +20 %); la diferencia de 32k en decode (-12 %) queda fuera del ruido declarado de +-3 %.
- La busqueda web no ha devuelto informacion relevante sobre el modelo: los resultados corresponden a Loom (herramienta de grabacion de video) y a la marca de ropa Loom, no al runtime.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/abenzerps-Apodex-1.1-mini-loom
- Modelo base GGUF: https://huggingface.co/abenzerps/Apodex-1.1-mini-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (GitHub Actions): https://github.com/loom-fun/loom-port/actions/runs/49981794678
