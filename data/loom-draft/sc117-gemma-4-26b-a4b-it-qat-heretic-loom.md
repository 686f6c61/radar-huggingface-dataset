# loom-draft/SC117-gemma-4-26B-A4B-it-qat-heretic-loom

## Resumen

SC117-gemma-4-26B-A4B-it-qat-heretic-loom es un paquete de inferencia para la plataforma AMD Loom generado por el usuario loom-draft a partir del checkpoint GGUF SC117/gemma-4-26B-A4B-it-qat-heretic-GGUF (concretamente la variante `gemma-4-26B-A4B-it-qat-heretic-UD-Q4_K_XL.gguf`). No es un modelo nuevo, sino un artefacto de despliegue: programas `.loom` y un fichero `model.json` producidos con la herramienta loom-port, un generador automatico sin LLM intermedio.

El modelo subyacente es un Gemma 4 de 26.000 millones de parametros totales y 4.000 millones activos (nomenclatura A4B), afinado para instrucciones ("it"), cuantizado con QAT y modificado ("heretic", tipicamente asociado a la eliminacion o debilitamiento de rechazos de seguridad). El paquete esta pensado para GPUs AMD Strix Halo: aporta una API compatible con OpenAI (`/v1/chat/completions`), ventana de 40.960 tokens por peticion y soporte de un unico request concurrente.

Su relevancia es acotada pero real: demuestra el flujo de portabilidad GGUF → Loom con un runtime en estado de borrador, e incluye una comparativa medida frente a llama.cpp ROCm sobre hardware Strix Halo. El numero de descargas (88) y los likes (0) indican una adopcion muy temprana y experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (heredada del modelo base; el paquete Loom no la documenta) |
| Parametros totales | 26.000 millones (26B, segun nombre del modelo) |
| Parametros activos | 4.000 millones (A4B, segun nombre del modelo) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (unica variante incluida en este paquete) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Loom (`.loom`) generado desde GGUF; el checkpoint original es GGUF |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Servidor | API estilo OpenAI `/v1/chat/completions` en `127.0.0.1:8080` |

## Arquitectura y entrenamiento

La model card del paquete Loom no describe la arquitectura, los datos de entrenamiento ni el proceso de ajuste del modelo base. Por el nombre del checkpoint se infiere que es un Gemma 4 denso/disperso con activacion condicional (26B totales, 4B activos), afinado para instrucciones y cuantizado con tecnicas de quantizacion con conciencia de entrenamiento (QAT). El sufijo "heretic" sugiere una modificacion orientada a reducir los rechazos de seguridad, pero no hay documentacion al respecto en la informacion disponible.

La innovacion tecnica documentada pertenece al empaquetado, no al modelo: los programas `.loom` se generaron con loom-port `85a695125d` contra ROCm/hrx-system `cffb8e5e85`, con backports del runtime. El paquete recomienda habilitar espera activa de completions en GPU (`completion_spin_ns=4294967295`) y `--pool_backing=fixed` para fijar el pool de memoria. No hay MTP head en el GGUF ni drafter publicado para este modelo concreto, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto conversacional mediante una API compatible con OpenAI.
- Procesamiento de prompts largos: hasta 40.960 tokens por peticion (el benchmark muestra decodificacion estable a 32k de contexto).
- Tool calling y razonamiento con modo thinking: estado "no determinado" en la model card del autor; no se puede garantizar su funcionamiento.
- Entrada de imagen y de audio: no soportadas por Loom, aunque el modelo upstream si las tiene.
- Concurrencia limitada a 1 peticion simultanea.
- Salida maxima de 4.096 tokens por peticion (limite del preset).
- Capacidades multilingues: no disponible.

## Casos de uso

- Evaluacion experimental de Loom como alternativa a llama.cpp en GPUs AMD Strix Halo: el paquete incluye la comparativa medida y el comando reproducible, por lo que permite validar el runtime con un modelo real antes de comprometerse con el stack.
- Prototipos de chat local en un equipo Strix Halo: con 41 de los 26B parametros activos y UD-Q4_K_XL, el modelo es ejecutable en una placa unica y responde por `/v1/chat/completions` a 62,2 tok/s de decodificacion en prompt corto y 57,9 tok/s a 2k de contexto.
- Trabajo con documentos de hasta 32k tokens: el modelo decodifica a 43,4 tok/s tras un contexto de ~32k, apto para resumenes, extraccion y Q&A sobre documentos largos.
- Investigacion de alineacion y seguridad: el vinculo "heretic" permite estudiar el comportamiento de un modelo con rechazos atenuados frente a su version original.
- Desarrollo de clientes OpenAI-compatibles: la API permite apuntar un cliente existente a `127.0.0.1:8080` para depurar integraciones antes de migrar a produccion.
- Generacion de codigo y matematicas: el modelo base es de familia Gemma 4, pero el paquete no certifica estas capacidades mas alla de indicar que tool calling y razonamiento estan "no determinados".

## Benchmarks y rendimiento

Rendimiento medido por el autor en Loom vs llama.cpp ROCm (`llamacpp-rocm/b1415`) con el mismo GGUF, en AMD DevLab Dispatch Strix Halo a 85 W, mediana de 3 sesiones:

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decodificacion, prompt corto | 62,2 | -7 % |
| Decodificacion, contexto 2k | 57,9 | +0 % |
| Decodificacion, contexto 32k | 43,4 | -9 % |
| Prefill, documento 1k | 272,6 | -82 % |
| Prefill, documento 2k | 274,5 | -82 % |
| Prefill, documento 8k | 264,2 | -83 % |
| Prefill, documento 16k | 252,8 | -81 % |
| Prefill, documento 32k | 236,0 | -77 % |
| 4 flujos, decodificacion agregada | no medido | no disponible |
| Decodificacion especulativa | n/a (sin drafter) | n/a |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. En cuanto a correctitud, las puertas `kernel_tests`, `golden` y `compare` aparecen como "sin evidencia" o sin resultado publicado; el autor no acredita paridad token a token con llama.cpp.

## Requisitos de hardware

- VRAM estimada: no disponible; el GGUF es UD-Q4_K_XL sobre un modelo de 26B (orden de magnitud de ~15-17 GB en Q4, calculo estimativo no publicado por el autor).
- GPU objetivo: AMD Strix Halo (memoria unificada), con el runtime hrx-loom sobre AMDGPU.
- GPU Nvidia: no soportada por el runtime Loom segun la documentacion del paquete.
- Opciones de despliegue: `lemonade pull loom-draft/SC117-gemma-4-26B-A4B-it-qat-heretic-loom`, o bien `loom-fetch` + `loom-serve` (ambos con `pipx install "hrx-loom[hf]==0.3.0"`). Requiere construir `loom-serve` desde el commit `85a695125d` de loom-port porque hrx-loom 0.3.0 publicado y Lemonade aun no sirven estos programas.
- Latencia/throughput: 62,2 tok/s de decodificacion en prompt corto y 272,6 tok/s de prefill a 1k en Strix Halo a 85 W; ver tabla de benchmarks.

## Comparativa con modelos similares

| Aspecto | SC117-gemma-4-26B-A4B-it-qat-heretic-loom | SC117/gemma-4-26B-A4B-it-qat-heretic-GGUF | llama.cpp ROCm b1415 + mismo GGUF |
|---|---|---|---|
| Formato | Loom (`.loom` + `model.json`) | GGUF UD-Q4_K_XL | GGUF UD-Q4_K_XL |
| Motor | loom-serve (borrador) | Cualquiera compatible con GGUF | llama.cpp |
| Decodificacion 2k | 57,9 tok/s | no disponible | 57,9 tok/s (base de comparacion) |
| Prefill 8k | 264,2 tok/s | no disponible | ~83 % mas rapido que Loom |
| Contexto por peticion | 40.960 tokens | no disponible | configurable (ejemplo: 65.536) |
| Concurrencia | 1 | no disponible | configurable con `-np` |
| Licencia | MIT | MIT (heredada) | MIT (heredada) |
| Estado | Borrador, no apto para produccion | Generico | Estable |

No se dispone de comparativas con otros modelos de la misma categoria (por ejemplo, otras variantes de Gemma o alternativas de ~25B activos) en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas actuales no pueden servirse con hrx-loom 0.3.0 ni con Lemonade; es necesario compilar `loom-serve` desde el commit indicado.
- Sin evidencia de correctitud: las pruebas de kernel, la comparacion dorada frente a llama.cpp y la comparacion token a token no estan acreditadas en la informacion disponible.
- Rendimiento inferior a llama.cpp en prefill: margenes de -77 % a -83 % en todas las longitudes de documento, y de -7 % a -9 % en decodificacion con prompt corto y contexto de 32k.
- Modalidades perdidas: Loom no soporta entrada de imagen ni de audio, aunque el modelo upstream si las tiene.
- Tool calling, razonamiento y muestreo clasico: estado "no determinado"; no se recomienda asumir su funcionamiento en produccion.
- Un solo request concurrente y 4.096 tokens de salida maxima por peticion.
- Licencia MIT en el paquete: verificar la licencia del modelo base y de cada componente antes de uso comercial.
- El sufijo "heretic" implica politicas de rechazo atenuadas; no es apropiado para despliegues de cara al publico sin evaluacion de riesgo de contenido.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Idiomas soportados no declarados; no se puede garantizar calidad en castellano.
- Mediciones en runners DevLab que varian entre sesiones; la variabilidad declarada es de +-3 %.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/SC117-gemma-4-26B-A4B-it-qat-heretic-loom
- Checkpoint base GGUF: https://huggingface.co/SC117/gemma-4-26B-A4B-it-qat-heretic-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit usado de loom-port: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de medicion (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/51264114614
- `info.json` con throughput en bruto: incluido en el repositorio del paquete
