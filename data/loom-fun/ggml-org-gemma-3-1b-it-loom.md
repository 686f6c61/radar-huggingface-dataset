# loom-fun/ggml-org-gemma-3-1b-it-loom

## Resumen

`loom-fun/ggml-org-gemma-3-1b-it-loom` es un paquete de despliegue para AMD Loom, no un modelo entrenado desde cero. Empaqueta el checkpoint GGUF sin modificar `gemma-3-1b-it-Q4_K_M.gguf` de `ggml-org/gemma-3-1b-it-GGUF` (la version cuantizada a 4 bits del Gemma 3 1B instruct de Google) junto con programas `.loom` y un fichero `model.json` que describen como ejecutarlo sobre las GPU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon AI PRO R9700 (gfx1201, 32 GB). El autor, `loom-fun`, lo ha generado con su flujo `loom-skills`.

El interes practico esta en el runtime, no en los pesos: el paquete incluye mediciones de rendimiento frente a llama.cpp (ROCm y Vulkan) sobre el mismo GGUF, con ganancias de entre el 5 % y el 49 % en decodificacion y prefill segun la fila. Para quien tenga hardware AMD reciente y quiera servir un modelo pequeno de 1B con contexto de 64k tokens, esto ofrece un punto de partida reproducible con instrucciones de `lemonade pull` y `loom-serve`.

El modelo subyacente es Gemma 3 1B instruct, un transformer denso de ~1.000 millones de parametros con ventana de contexto de 32k tokens (128k en la variante 1B segun la documentacion de Google; el preset de Loom configura `-c 65536` en las pruebas de llama.cpp). La licencia del paquete es MIT; los pesos de Gemma 3 tienen su propia licencia de Google, que conviene revisar por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 3 1B instruct, pesos sin modificar) |
| Parametros totales | ~1.000 millones (1B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; el preset de Loom usa 65.536 en las pruebas de llama.cpp |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras cuantizaciones del base no incluidas en este paquete |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT (paquete); pesos Gemma 3 sujetos a la licencia de Google |
| Formato de pesos | GGUF (Q4_K_M) + programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 3 1B instruct de Google, un transformer denso de aproximadamente 1.000 millones de parametros. No hay informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos detalles pertenecen a la documentacion oficial de Gemma 3, no a este paquete. El checkpoint se distribuye cuantizado a Q4_K_M y sin modificaciones respecto al original de `ggml-org`.

La innovacion de este repositorio no es de modelado sino de runtime. Loom es un motor de inferencia para GPU AMD que compila programas `.loom` especificos por dispositivo (gfx1151 para Strix Halo, gfx1201 para R9700) y expone un servidor compatible con la API de chat completions de OpenAI en `127.0.0.1:8080`. El paquete incluye dos presets (`chat` y `chat-r9700`) con parametros como `completion_spin_ns=4294967295` (espera activa de completaciones GPU) y `--pool_backing=fixed` (pool de memoria precomprometido), que son los que se usaron en las mediciones de rendimiento.

## Capacidades

- Generacion de texto conversacional en modo instruct, con plantilla de chat compatible con la API de OpenAI (`/v1/chat/completions`).
- Razonamiento basico y respuesta a preguntas de dominio general, limitado por el tamano de 1B parametros.
- Generacion de codigo sencillo y explicaciones tecnicas breves; no es un modelo especializado en programacion.
- Soporte multilingue heredado de Gemma 3, aunque la lista exacta de idiomas no esta disponible en la informacion proporcionada.
- Servicio HTTP local con multiples peticiones concurrentes: las pruebas reportan 4 streams agregados a 663,9 tok/s en Strix Halo.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en este paquete.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo con GPU AMD: el paquete se sirve con `loom-serve` en `127.0.0.1:8080` y responde a peticiones estilo OpenAI, lo que permite integrarlo en clientes existentes sin adaptadores.
- Prototipado rapido de aplicaciones de chat en hardware Strix Halo o R9700: el modelo de 1B en Q4_K_M ocupa poco y arranca rapido, ideal para iterar en local antes de pasar a modelos mayores.
- Procesamiento de documentos de hasta 32k tokens: la ventana de contexto del modelo base y el preset de 65.536 tokens permiten resumir o extraer informacion de textos largos en una sola pasada.
- Benchmarking de motores de inferencia AMD: el repositorio incluye tablas comparativas frente a llama.cpp ROCm y Vulkan con la misma carga, util para evaluar Loom en un entorno propio.
- Servicio de bajo consumo en equipos con memoria unificada: Strix Halo comparte memoria entre CPU y GPU, y el preset `--pool_backing=fixed` reserva el pool por adelantado, lo que ayuda a predecir el consumo.
- Generacion de respuestas en lote con concurrencia moderada: los 4 streams agregados a 663,9 tok/s en Strix Halo permiten atender varias conversaciones simultaneas con latencias aceptables.
- Educacion y demos offline: al ser un modelo pequeno y un paquete autocontenido, se puede desplegar en un portatil o mini-PC con GPU AMD sin dependencia de servicios en la nube.

## Benchmarks y rendimiento

Rendimiento del runtime Loom frente a llama.cpp sobre el mismo GGUF, en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151):

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode, prompt corto | 193,7 | +5 % | 72 % |
| Decode, contexto 2k | 187,5 | +11 % | 71 % |
| Decode, contexto 32k | no medido | no medido | no medido |
| Prefill, documento 1k | 10.731,0 | +36 % | 26 % |
| Prefill, documento 2k | 11.602,1 | +41 % | 29 % |
| Prefill, documento 8k | 11.802,5 | +32 % | 30 % |
| Prefill, documento 16k | 10.740,3 | +31 % | 29 % |
| Prefill, documento 32k | no medido | no medido | no medido |
| 4 streams, decode agregado | 663,9 | +49 % | 66 % |
| Decodificacion especulativa | no aplica | no aplica | no aplica |

Rendimiento en AMD Radeon AI PRO R9700 (gfx1201, 32 GB):

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode, prompt corto | 399,5 | +24 % | 52 % |
| Decode, contexto 2k | 377,5 | +20 % | 50 % |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible; las tablas anteriores son exclusivamente de throughput. La metodologia indica medianas de 6 sesiones (4 para los 4 streams), comparacion contra llama.cpp ROCm `b1374` y Vulkan `b12211`, y roofline calculado a 216 GB/s y 59 TFLOP/s para Strix Halo.

## Requisitos de hardware

- VRAM estimada: un GGUF Q4_K_M de 1B ocupa aproximadamente 0,7-1 GB; con contexto de 32k-64k y pool fijo, el consumo total se situa en el rango de 2-4 GB, aunque la cifra exacta no esta publicada en la informacion proporcionada.
- GPU soportadas explicitamente: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- Cabe en GPU consumer AMD recientes con memoria suficiente; no se documenta soporte para GPU NVIDIA ni Apple Silicon en este paquete.
- Despliegue: `loom-serve` (runtime Loom, `hrx-loom[hf]==0.3.0` via pipx) o Lemonade con `lemonade pull loom-fun/ggml-org-gemma-3-1b-it-loom`. No se mencionan vLLM, TGI, Ollama ni llama.cpp como opciones de este paquete, aunque el GGUF subyacente es compatible con llama.cpp.
- Throughput medido: 193,7 tok/s de decode y hasta 11.802 tok/s de prefill en Strix Halo; 399,5 tok/s de decode en R9700.
- Nota: `completion_spin_ns=4294967295` activa espera activa en CPU durante el trabajo de GPU, lo que mejora la latencia a costa de consumo de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| gemma-3-1b-it-loom (este) | ~1B | 32k (preset 64k) | GGUF Q4_K_M + `.loom` | MIT (paquete) | Runtime AMD Loom |
| ggml-org/gemma-3-1b-it-GGUF | ~1B | 32k | GGUF | Licencia Gemma 3 | Pesos base, sin runtime |
| Llama 3.2 1B Instruct | ~1,2B | 128k | safetensors/GGUF | Licencia Llama 3.2 | Modelo generalista pequeno |
| Qwen2.5 1.5B Instruct | ~1,5B | 32k | safetensors/GGUF | Apache 2.0 | Modelo generalista pequeno |

La comparacion relevante es con el propio GGUF base: este paquete no cambia los pesos, solo anade el runtime y los presets por GPU. Frente a Llama 3.2 1B y Qwen2.5 1.5B, las diferencias de calidad no se pueden evaluar con los datos disponibles; no hay benchmarks de calidad publicados en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete no incluye pesos nuevos ni fine-tuning: cualquier limitacion de Gemma 3 1B instruct (alucinaciones, razonamiento limitado, errores en matematicas complejas) se hereda intacta.
- Con 1B parametros, la calidad en tareas de razonamiento multi-paso, codigo y matemáticas es notablemente inferior a modelos de 7B o superiores; no es adecuado como sustituto de un modelo grande en produccion exigente.
- La licencia MIT cubre el paquete de Loom, pero los pesos de Gemma 3 estan sujetos a la licencia de Google; hay que verificar los terminos de uso comercial de Gemma 3 por separado.
- El soporte esta limitado a dos GPU AMD concretas (gfx1151 y gfx1201); no se documenta compatibilidad con otras GPU, y el rendimiento fuera de esas plataformas no esta medido.
- Las cifras de rendimiento se midieron en runners de AMD DevLab con sesiones distintas para Loom y llama.cpp, y el propio autor advierte que los runners difieren entre sesiones y que llama.cpp no se remidio para este paquete.
- Las filas de contexto 32k no se midieron; el comportamiento con contextos muy largos no esta validado.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU de forma continua durante la inferencia, lo que puede ser problematico en equipos con CPU limitada o en despliegues con muchas instancias.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-fun/ggml-org-gemma-3-1b-it-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/gemma-3-1b-it-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmarks Loom (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/46554497177
- Ejecucion de benchmarks llama.cpp: https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300498
