# loom-draft/Xylolabs-Qwen4-35B-A3B-loom

## Resumen

`loom-draft/Xylolabs-Qwen4-35B-A3B-loom` es un paquete de despliegue en formato Loom (`.loom` y una tarjeta `model.json`) para el checkpoint GGUF `Xylolabs/Qwen4-35B-A3B-GGUF`, en su variante `Q4_K_M`. No es un modelo nuevo ni un fine-tuning: es una reempaquetado generado de forma automatica con la herramienta `loom-port` a partir del GGUF original sin modificar, pensado para ejecutarse sobre el runtime `hrx-loom` (ROCm/hrx-system) en hardware AMD, en concreto en APUs Strix Halo.

El modelo subyacente es un Qwen4 de 35.000 millones de parametros totales con arquitectura Mixture-of-Experts y aproximadamente 3.000 millones de parametros activos por token (de ahi el sufijo A3B). El interes de esta publicacion no esta en el modelo en si, sino en el motor: el autor publica mediciones frente a llama.cpp ROCm sobre un runner AMD DevLab Dispatch Strix Halo a 85 W, con una mejora declarada del 8 % en decodificacion en contexto corto y del 14 % a 32k de contexto, a costa de un prefill entre un 75 % y un 78 % mas lento.

Es relevante ahora porque documenta una via alternativa de inferencia para modelos MoE grandes en hardware AMD de consumo profesional (Strix Halo), un nicho donde las opciones de runtime son escasas. La contrapartida es que el paquete se publica como runtime en borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo, y las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como sin evidencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (heredada del modelo base Qwen4-35B-A3B; no se detalla en la informacion disponible) |
| Parametros totales | 35B (segun el nombre del modelo base) |
| Parametros activos | 3B (segun el nombre del modelo base, sufijo A3B) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); llama.cpp de referencia configurado con `-c 65536` |
| Tipos de cuantizacion | Q4_K_M (unica incluida en este paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`Qwen4-35B-A3B-Q4_K_M.gguf`) empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen4-35B-A3B: un transformer con capas Mixture-of-Experts, 35B de parametros totales y unos 3B activos por token. La informacion disponible no detalla el numero de capas, cabezas de atencion, dimension del estado oculto, regimen de atencion ni el proceso de entrenamiento (tokens vistos, composicion del dataset, RLHF, DPO). Tampoco se documenta ninguna innovacion tecnica propia de esta publicacion, ya que el GGUF no se modifica.

Lo especifico de este repositorio es el empaquetado: `loom-port` (commit `85a695125d`) genera programas Loom a partir del GGUF, compilados contra ROCm/hrx-system (`cffb8e5e85`) con backports de runtime. El preset fija 40.960 tokens de contexto por peticion, 4.096 tokens maximos de salida y concurrencia de 1 peticion. El autor indica que no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa queda marcada como no aplicable. No se ha calculado el roofline de rendimiento.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida maxima de 4.096 tokens por respuesta (limite del preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: no determinado en la model card.
- Razonamiento y modo thinking: no determinado en la model card.
- Nivel de esfuerzo de razonamiento: no determinado.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada o salida de audio: no aplicable.
- Muestreo: no determinado.

## Casos de uso

- Asistente conversacional local en estacion de trabajo AMD Strix Halo: el paquete se sirve con `loom-serve` o con Lemonade (cuando la version publicada soporte el runtime) y expone un endpoint compatible con OpenAI, de modo que cualquier cliente que hable ese protocolo puede conectarse sin cambios. El limite de una peticion concurrente lo hace adecuado para uso individual, no para servicio multiusuario.
- Analisis de documentos largos en local: con 40.960 tokens de contexto se pueden procesar informes, contratos o expedientes completos en una sola peticion. Hay que tener en cuenta que el prefill ronda los 246-251 tokens/s, por lo que un documento de 32k tokens tarda del orden de dos minutos en procesarse antes de empezar a generar.
- Generacion de codigo asistida en el editor: la decodificacion de 45,8-47,1 tokens/s a 85 W permite completar fragmentos de codigo con latencia interactiva aceptable en un unico flujo, siempre que el prompt quepa en el contexto disponible y se acepte la falta de verificacion de correccion documentada.
- Prototipado de agentes y flujos multi-paso en local: el modelo puede encadenar razonamiento sobre contextos largos sin salir del equipo, aunque el soporte de tool calling no esta determinado y habria que validarlo antes de disenar un pipeline de agentes.
- Evaluacion comparativa de runtimes en hardware AMD: el paquete incluye mediciones reproducibles frente a llama.cpp ROCm (`llamacpp-rocm/b1413`) con la misma cuantizacion, los mismos prompts y el mismo runner, lo que lo convierte en una referencia util para medir el estado de Loom en Strix Halo.
- Banco de pruebas de cuantizacion Q4_K_M en MoE de 35B: permite medir consumo de VRAM, throughput de decodificacion y degradacion de calidad frente a cuantizaciones mayores del mismo modelo base, usando la infraestructura de `golden` y `kl` descrita en la tarjeta (aunque todavia sin resultados publicados).
- Despliegue en entornos con requisitos de licencia permisiva: al ser MIT, el paquete se puede integrar en productos propietarios sin obligaciones de atribucion mas alla del aviso de copyright, sujeto a las condiciones del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Si se publican mediciones de rendimiento del runtime Loom frente a llama.cpp ROCm en un runner AMD DevLab Dispatch Strix Halo a 85 W:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decodificacion tok/s, prompt corto | 47,1 | +8 % |
| Decodificacion tok/s, contexto 2k | 46,3 | +8 % |
| Decodificacion tok/s, contexto 32k | 45,8 | +14 % |
| Prefill tok/s, documento 1k | 248,1 | -75 % |
| Prefill tok/s, documento 2k | 249,4 | -77 % |
| Prefill tok/s, documento 8k | 246,1 | -78 % |
| Prefill tok/s, documento 16k | 251,2 | -77 % |
| Prefill tok/s, documento 32k | 250,9 | -77 % |
| Decodificacion agregada, 4 flujos | no medido | no medido |
| Tokens aceptados en decodificacion especulativa | no aplicable | no aplicable |

Metodologia declarada: comparacion contra llama.cpp ROCm `llamacpp-rocm/b1413` con el mismo GGUF, el mismo runner y los mismos prompts; Loom servido con espera activa (`completion_spin_ns=4294967295`); valores medianos de 3 sesiones; sin barrido de ajuste en ninguno de los dos motores; argumentos de llama.cpp `-ngl 99 -cram 0 -c 65536 -np 1`; medido el 2026-12-21 en un runner X2-LA03-S01-D06. Un margen dentro de +-3 % se considera empate. El roofline no se ha calculado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 35B de parametros en Q4_K_M (aproximadamente 4,5 bits por peso mas escalas) el peso del modelo ronda los 20 GB, a lo que hay que sumar la cache KV para 40.960 tokens de contexto; la cifra exacta no se publica.
- GPU objetivo: APUs AMD Strix Halo, unicas plataformas sobre las que se han publicado mediciones (runner AMD DevLab Dispatch, limite de potencia de 85 W).
- GPU recomendadas: no se documentan alternativas. El runtime `hrx-loom` apunta a ROCm (`--device=amdgpu://`), por lo que no hay soporte documentado para CUDA.
- Cabe en GPU de consumo: si, en el sentido de que Strix Halo es un APU de gama alta con memoria unificada; no hay datos para tarjetas discretas de consumo como RTX 4090.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, aunque el paquete requiere compilar `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) y Lemonade (`lemonade pull loom-draft/Xylolabs-Qwen4-35B-A3B-loom`), aunque esta ultima todavia no puede servir estos programas. La descarga del paquete se hace con `loom-fetch`.
- Latencia y throughput: decodificacion de 45,8-47,1 tokens/s y prefill de 246-251 tokens/s segun las mediciones publicadas en Strix Halo a 85 W. Un prompt de 32k tokens implica del orden de 130 segundos de prefill.
- Ajustes de ejecucion relevantes: `--pool_backing=fixed` reserva el pool de memoria del preset al arranque en lugar de crecer de forma elastica; `completion_spin_ns=4294967295` activa espera activa de las finalizaciones de GPU, lo que consume CPU mientras hay trabajo en vuelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs-Qwen4-35B-A3B-loom (este) | 35B totales / 3B activos | 40.960 tokens (preset Loom) | 47,1 tok/s decodificacion, 248 tok/s prefill en Strix Halo a 85 W | MIT | Hugging Face, 88 descargas, 0 likes |
| Xylolabs/Qwen4-35B-A3B-GGUF (modelo base) | 35B totales / 3B activos | no disponible en la informacion proporcionada | Referencia de comparacion en las mediciones (llama.cpp ROCm, margenes del 8 % y 14 % en decodificacion) | no disponible en la informacion proporcionada | Hugging Face |
| llama.cpp ROCm (`llamacpp-rocm/b1413`) sobre el mismo GGUF | 35B totales / 3B activos | 65.536 tokens configurados (`-c 65536`) | Base de comparacion: un 8 % mas lento en decodificacion corta y un 14 % mas lento a 32k, pero un 75-78 % mas rapido en prefill | no aplicable (runtime) | GitHub / builds publicas |

No se dispone de datos de otros modelos Qwen4 ni de alternativas MoE de tamano comparable en la informacion proporcionada, por lo que la comparativa se limita al modelo base y al runtime de referencia.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con loom-port `85a695125d` contra ROCm/hrx-system `cffb8e5e85`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia. Hasta que exista una release con esa revision hay que compilar `loom-serve` a mano.
- Sin evidencia de correccion: las cuatro puertas de la model card (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence". No hay verificacion publicada de que la salida coincida token a token con la referencia de llama.cpp ni de que las probabilidades se acerquen a las del modelo en f32.
- Prefill mucho mas lento que llama.cpp: entre un 75 % y un 78 % por debajo en todos los tamanos de documento medidos (1k a 32k). Para cargas dominadas por prompts largos, llama.cpp es la opcion claramente mejor.
- Concurrencia limitada a 1 peticion: no apto para servir a varios usuarios simultaneos sin instancias adicionales.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que no se puede acelerar la decodificacion por esa via.
- Sin soporte de imagen en Loom, aunque el modelo upstream si la tenga. No hay soporte de audio.
- Tool calling, razonamiento y parametros de muestreo sin determinar: no se puede asumir que funcionen en produccion sin validarlos.
- Sesgos y riesgo de alucinacion: no hay informacion publicada sobre sesgos, datos de entrenamiento ni evaluaciones de fiabilidad del modelo base en la informacion disponible.
- Idiomas soportados: no disponible; no se puede confirmar el comportamiento en castellano.
- Repositorio de 0,0 GB: el peso real del paquete no se refleja en el tamano reportado por Hugging Face, lo que sugiere que los ficheros se referencian o descargan por otra via (`loom-fetch`).
- Trazabilidad: la licencia MIT del paquete no implica necesariamente que el modelo base tenga la misma licencia; no se documenta la licencia de `Xylolabs/Qwen4-35B-A3B-GGUF`.
- Rendimiento medido en un unico tipo de hardware (Strix Halo a 85 W) y con runners que varian entre sesiones; los margenes dentro de +-3 % se consideran ruido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/Xylolabs-Qwen4-35B-A3B-loom
- Modelo base GGUF: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit concreto de loom-port: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor de modelos): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50736761227
