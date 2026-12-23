# loom-draft/aimeri-Qwen4-35B-A3B-heretic-loom

## Resumen

`loom-draft/aimeri-Qwen4-35B-A3B-heretic-loom` es un paquete de ejecucion para AMD Loom (formato `.loom` mas una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `aimeri/Qwen4-35B-A3B-heretic-GGUF`, en concreto la cuantizacion `Qwen4-35B-A3B-heretic-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` el 19 de diciembre de 2026 y su licencia es MIT. El modelo subyacente es un Qwen4 de 35B de parametros totales con arquitectura MoE y 3B de parametros activos, en una variante "heretic" (es decir, un ajuste fino que elimina o relaja los mecanismos de rechazo del modelo original).

El interes de este repositorio no reside en el modelo en si, sino en el runtime: los programas `.loom` se han generado con `loom-port` (commit `85a695125d`) contra ROCm/hrx-system (`cffb8e5e85`) y estan orientados a GPU AMD Strix Halo. El autor publica mediciones comparativas frente a llama.cpp ROCm que muestran una ventaja de entre el 13 % y el 17 % en velocidad de decodificacion, a costa de una penalizacion de entre el 82 % y el 84 % en velocidad de prefill.

Se trata, por tanto, de un artefacto experimental de un runtime en borrador: la propia model card advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo, y de que las puertas de verificacion de correccion (`kernel_tests`, `golden`, `compare`, `kl`) no tienen evidencia registrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base es un Qwen4 MoE de 35B totales y 3B activos; la arquitectura interna no se detalla en la informacion disponible) |
| Parametros totales | 35B (segun el identificador del modelo base) |
| Parametros activos | 3B (segun el identificador del modelo base) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom es un preset precompilado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`Qwen4-35B-A3B-heretic-Q4_K_M.gguf`) empaquetado como programas `.loom` y `model.json` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base mas alla de lo que indica su nombre: un transformer con mezcla de expertos (MoE) de 35B de parametros totales y 3B activos. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste por preferencias. El sufijo "heretic" del checkpoint de origen sugiere un ajuste fino de tipo abliteration, orientado a reducir los rechazos del modelo original, pero la informacion proporcionada no describe el procedimiento.

La innovacion tecnica relevante de este repositorio es el propio runtime Loom: los programas `.loom` se generan con `loom-port` sin intervencion de un LLM en el bucle, a partir del GGUF sin modificar. El paquete usa un pool de memoria de respaldo fijo (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`), que consume CPU mientras hay trabajo en vuelo en la GPU. No hay cabecera MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto conversacional mediante una API compatible con OpenAI (`/v1/chat/completions`).
- Soporte de tool calling: no determinado en la informacion disponible.
- Modo de razonamiento o thinking: no determinado; el autor indica explicitamente que no se ha evaluado.
- Esfuerzo de razonamiento (reasoning effort): no determinado.
- Entrada de imagen: no soportada por Loom, aunque el modelo de origen si la admite.
- Entrada o salida de audio: no aplicable.
- Contexto de hasta 40.960 tokens por peticion.
- Concurrencia: 1 peticion simultanea.
- Salida maxima: 4.096 tokens (valor de `max_tokens` del preset).
- Decodificacion especulativa: no aplicable (sin cabecera MTP ni drafter).
- Capacidades multilingues: no disponible.

## Casos de uso

- Evaluacion comparativa de runtimes en GPU AMD: el paquete permite medir Loom frente a llama.cpp ROCm sobre el mismo GGUF, el mismo runner y los mismos prompts, con resultados reproducibles (decode de 52,9 tok/s en prompt corto y 50,6 tok/s a 32k de contexto).
- Prototipado de agentes conversacionales en local: con 40.960 tokens de contexto por peticion y una API compatible con OpenAI, se puede integrar en clientes que ya hablan el protocolo de OpenAI sin adaptadores adicionales.
- Experimentacion con modelos "heretic" en entornos de investigacion: el checkpoint de origen relaja los rechazos, lo que interesa en estudios sobre comportamiento de modelos y seguridad, siempre que el uso cumpla la licencia MIT y las politicas aplicables.
- Desarrollo de kernels y compiladores para Strix Halo: los programas `.loom` sirven como caso de prueba de `loom-port` y de hrx-system en una GPU de memoria unificada con limite de 85 W.
- Servicio local de un solo usuario: con una sola peticion concurrente y 4.096 tokens de salida maxima, encaja en escenarios de asistencia personal o generacion de documentos largos donde no se requiere concurrencia.
- Analisis de documentos de hasta 32k tokens: aunque el prefill es lento (167,8 tok/s a 32k, un 84 % por debajo de llama.cpp), el decode posterior se mantiene estable (50,6 tok/s), lo que resulta util para tareas de resumen o preguntas sobre documentos extensos en las que el coste de prefill se amortiza en una sola pasada.

## Benchmarks y rendimiento

Mediciones del autor en runners AMD DevLab Dispatch Strix Halo con limite de potencia de 85 W, comparando Loom (espera activa) frente a llama.cpp ROCm `llamacpp-rocm/b1412` con los mismos argumentos de servidor (`-ngl 99 -cram 0 -c 65536 -np 1`). Medianas de 3 sesiones.

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 52,9 | +13 % |
| Decode, contexto de 2k | 52,3 | +14 % |
| Decode, contexto de 32k | 50,6 | +17 % |
| Prefill, documento de 1k | 171,1 | -82 % |
| Prefill, documento de 2k | 170,3 | -84 % |
| Prefill, documento de 8k | 169,4 | -84 % |
| Prefill, documento de 16k | 168,3 | -84 % |
| Prefill, documento de 32k | 167,8 | -84 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

El techo roofline no se calculo. Las mediciones se realizaron el 19 de diciembre de 2026 en el runner X2-LA03-S01-D08 con hrx-loom `loom-serve` de loom-port `85a695125d` (hrx-system `cffb8e5`), y la fuente es la ejecucion 50527942092 de DevLab Dispatch. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base es de 35B parametros en cuantizacion Q4_K_M, lo que situa el peso de los pesos en torno a 20 GB, aunque la informacion proporcionada no confirma la cifra.
- GPU objetivo: AMD Strix Halo (memoria unificada), con limite de potencia de 85 W en las mediciones del autor.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que se sirve con `--device=amdgpu://`.
- Cabe en GPU de consumo: no disponible para este runtime; el paquete esta orientado a APU Strix Halo, no a tarjetas graficas discretas de consumo.
- Opciones de despliegue: `loom-serve` de hrx-loom (requiere compilar desde el commit `85a695125d` de loom-port mientras no haya una release que lo incluya) y Lemonade, aunque la model card advierte de que la version publicada de Lemonade todavia no puede servir estos programas.
- Latencia y throughput: decode de 52,9 tok/s en prompt corto y 50,6 tok/s a 32k de contexto; prefill de 171,1 tok/s a 1k y 167,8 tok/s a 32k. Una sola peticion concurrente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/aimeri-Qwen4-35B-A3B-heretic-loom` | 35B totales / 3B activos | 40.960 tokens (preset Loom) | 52,9 tok/s decode, 171,1 tok/s prefill (Strix Halo) | MIT | Paquete `.loom` para AMD Loom, runtime en borrador |
| `aimeri/Qwen4-35B-A3B-heretic-GGUF` (modelo base) | 35B totales / 3B activos | no disponible | no disponible | MIT (segun el paquete derivado) | GGUF en Hugging Face, ejecutable con llama.cpp |
| llama.cpp ROCm `b1412` sobre el mismo GGUF | 35B totales / 3B activos | 65.536 tokens configurados (`-c 65536`) | Inferior en decode (margen de -13 % a -17 %), muy superior en prefill (+82 % a +84 %) | MIT | Disponible y estable |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `85a695125d` de loom-port.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", por lo que no hay garantia de que la salida coincida con la de llama.cpp ni con la matematica exacta del modelo.
- Prefill muy lento: entre el 82 % y el 84 % por debajo de llama.cpp, lo que penaliza cargas con prompts largos o documentos extensos.
- Concurrencia limitada a una sola peticion simultanea y salida maxima de 4.096 tokens.
- Sin soporte de imagen en Loom, aunque el modelo de origen si la admite.
- Tool calling, modo de razonamiento, esfuerzo de razonamiento y muestreo no determinados: no deben asumirse en produccion.
- El ajuste "heretic" del modelo base relaja los rechazos, lo que incrementa el riesgo de generar contenido que el modelo original bloquearia; debe evaluarse antes de cualquier despliegue publico.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de calidad publicados.
- Idiomas soportados no disponibles.
- La licencia MIT cubre el paquete, pero el uso comercial del modelo subyacente y del runtime debe verificarse por separado.
- Mediciones realizadas en un unico tipo de hardware (Strix Halo a 85 W) y con runners que varian entre sesiones; no son extrapolables a otras GPU.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/aimeri-Qwen4-35B-A3B-heretic-loom
- Modelo base GGUF: https://huggingface.co/aimeri/Qwen4-35B-A3B-heretic-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark en DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50527942092
