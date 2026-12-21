# loom-draft/lmstudio-community-Llama-3.2-3B-Instruct-loom

## Resumen

`loom-draft/lmstudio-community-Llama-3.2-3B-Instruct-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `lmstudio-community/Llama-3.2-3B-Instruct-GGUF`, en su variante `Llama-3.2-3B-Instruct-Q4_K_M.gguf`. Lo publica la organizacion `loom-draft` como parte del ecosistema Loom (ROCm/hrx-system) y se ha generado con la herramienta `loom-port` en su commit `85a695125d`, sin ningun LLM en el bucle de generacion.

El modelo subyacente es Llama 3.2 3B Instruct de Meta, un transformer denso de 3.000 millones de parametros con capacidad de instrucciones y una ventana de contexto nativa de 128.000 tokens. Este paquete concreto no modifica los pesos: su interes es el runtime, ya que Loom compila kernels especificos para la GPU AMD Strix Halo (APU con memoria unificada) y publica comparativas frente a llama.cpp ROCm en ese hardware.

Es relevante ahora porque ejemplifica una via alternativa de inferencia local sobre aceleradores AMD, con un runtime experimental que en contexto largo (32k tokens) reporta mejoras de hasta el +122 % en decodificacion frente a llama.cpp ROCm, aunque con penalizacion en prefill. Se trata, no obstante, de un runtime en estado borrador (*draft*): la version publicada de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo sin recompilar `loom-serve`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2, modelo base de Meta) |
| Parametros totales | 3B (aproximadamente 3.210 millones, segun el modelo base Llama 3.2 3B Instruct) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por peticion en el preset Loom (contexto nativo del modelo base: 128.000 tokens) |
| Tipos de cuantizacion | Q4_K_M (unica variante incluida en este paquete) |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base Llama 3.2 soporta oficialmente 8 idiomas: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programas `.loom` + `model.json` |
| Tamano del repositorio | 0,0 GB reportado por Hugging Face (no se listan ficheros de pesos) |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-compatible `/v1/chat/completions` |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.2 3B Instruct, un transformer decoder-only denso de Meta con atencion con RoPE, GQA y una ventana de contexto nativa de 128.000 tokens. Los pesos no han sido modificados en este paquete: se parte del GGUF `Llama-3.2-3B-Instruct-Q4_K_M.gguf` publicado por `lmstudio-community` y se genera un artefacto ejecutable para el runtime Loom.

La innovacion de este repositorio no esta en el entrenamiento (no hay fine-tuning ni datos nuevos) sino en el runtime: `loom-port` genera programas `.loom` y kernels especificos para AMD Strix Halo a partir del GGUF, y `loom-serve` los ejecuta con opciones como `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria). El paquete se genero con `loom-port` commit `85a695125d` contra ROCm/hrx-system `cffb8e5e85`, con backports de runtime propios. No hay decodificacion especulativa: el GGUF no incluye cabecera MTP y no se ha publicado drafter para este modelo exacto.

## Capacidades

- Generacion de texto e instrucciones en chat multi-turno (formato Instruct de Llama 3.2).
- Razonamiento basico y tareas de conocimiento general propias de un modelo de 3B.
- Generacion de codigo y matematicas de complejidad moderada (limitado por el tamano del modelo).
- Capacidades multilingues heredadas del modelo base (8 idiomas oficiales de Llama 3.2; no detalladas en la informacion de este repositorio).
- Tool calling / function calling: estado "no determinado" en la tabla de features del paquete.
- Agentes y razonamiento multi-paso: no documentado para este paquete; el modelo base Instruct lo permite parcialmente, pero el runtime reporta el apartado de razonamiento como "no aplicable".
- Modo thinking: no aplicable (no hay etiquetas think en este modelo).
- Vision y audio: no aplicable (Llama 3.2 3B es solo texto; las variantes con vision son 11B y 90B).
- API compatible con OpenAI via `loom-serve` en `/v1/chat/completions`.
- Contexto de hasta 40.960 tokens por peticion en el preset Loom, con 1 peticion concurrente y 4.096 tokens maximos de salida.

## Casos de uso

- Asistente de chat local en portatiles o mini-PC con APU AMD Strix Halo: el paquete esta optimizado para ese hardware y permite servir un chat OpenAI-compatible en local sin GPU dedicada, con 70-83 tok/s de decodificacion en contexto corto y medio.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion, el modelo puede resumir o responder preguntas sobre contratos, informes o articulos extensos; el runtime mantiene 36,8 tok/s de decodificacion a 32k de contexto, un 122 % por encima de llama.cpp ROCm en la misma maquina.
- Prototipado de agentes y pipelines con API OpenAI: al exponer `/v1/chat/completions`, se puede integrar como backend en frameworks que esperan la API de OpenAI (LangChain, LlamaIndex, clientes propios) sin cambiar el codigo cliente; el soporte de tool calling no esta confirmado en este paquete.
- Clasificacion y extraccion de informacion estructurada: tareas de etiquetado, resumen y extraccion de campos sobre lotes de texto que caben en 40k tokens, aprovechando que el modelo corre en local sin coste por token.
- Educacion y demostraciones de inferencia en AMD: util para desarrolladores que quieran evaluar el runtime Loom frente a llama.cpp en hardware Strix Halo, con un modelo pequeno y una licencia permisiva (MIT) que facilita su redistribucion.
- Generacion asistida de codigo en entornos con requisitos de privacidad: al ejecutarse en local, el codigo no sale de la maquina; adecuado para autocompletado y explicacion de fragmentos, aunque la calidad de un 3B es limitada frente a modelos mayores.
- Evaluacion de rendimiento de runtimes: el repositorio publica metodologia y resultados detallados (decode y prefill a distintos tamanos de contexto) que sirven como referencia reproducible para comparar motores de inferencia en AMD.

## Benchmarks y rendimiento

El repositorio publica mediciones de throughput del runtime Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` en runners AMD DevLab Dispatch Strix Halo a 85 W, con el mismo GGUF y los mismos prompts:

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 70,3 | -24 % |
| Decode, contexto 2k | 82,7 | +13 % |
| Decode, contexto 32k | 36,8 | +122 % |
| Prefill, documento 1k | 1662,5 | -37 % |
| Prefill, documento 2k | 1390,5 | -47 % |
| Prefill, documento 8k | 592,6 | -73 % |
| Prefill, documento 16k | 317,6 | -82 % |
| Prefill, documento 32k | 165,1 | -87 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

Metodologia: mediana de 6 sesiones (mediana de muestras por sesion: 3 muestras para decode_32k y prefill_8k, 4 para decode_2k, 1 para el resto); Loom medido por el cliente y llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Medicion del 2026-12-20 en AMD Strix Halo (runner X2-LA03-S04-D08), Linux, hrx-loom `loom-serve` de loom-port `85a695125d`. El margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. Los margenes dentro de ±3 % se consideran empate por ruido del runner.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la informacion disponible. La seccion de correctitud del repositorio muestra que las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia" (❌ no evidence).

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_K_M de 3B ocupa aproximadamente 2 GB en disco; en inferencia se necesita del orden de 2,5-3,5 GB de memoria para pesos y KV cache segun contexto (con 40k tokens de contexto la KV cache anade varios cientos de MB). No se proporciona una cifra oficial en el repositorio.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), unica plataforma validada en las mediciones publicadas.
- GPU recomendadas: no se documentan otras GPU; el runtime Loom apunta a `amdgpu://` y no hay datos para A100, H100 o RTX 4090.
- En consumer GPU: no hay evidencia de ejecucion en RTX 4090 u otras GPU de consumo; el soporte documentado es solo AMD Strix Halo.
- Opciones de despliegue: `loom-serve` (con `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`), Lemonade (`lemonade pull loom-draft/lmstudio-community-Llama-3.2-3B-Instruct-loom`), o compilacion manual de `loom-serve` con Bazel desde el commit `85a695125d` de loom-port (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`). El paquete no es compatible con vLLM, llama.cpp, Ollama ni TGI tal cual, porque usa el formato `.loom` propio.
- Latencia y throughput: 70,3 tok/s de decode en prompt corto, 82,7 tok/s a 2k de contexto y 36,8 tok/s a 32k; prefill de 1662,5 tok/s a 1k y 165,1 tok/s a 32k (mediciones en Strix Halo a 85 W con espera activa en GPU).
- Concurrencia: 1 peticion concurrente por defecto; el benchmark de 4 streams no se midio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Este paquete (Llama-3.2-3B-Instruct-loom) | 3B | 40.960 tokens en preset (128k nativo) | `.loom` + `model.json` sobre hrx-loom | MIT | Runtime borrador, solo AMD Strix Halo validado |
| lmstudio-community/Llama-3.2-3B-Instruct-GGUF | 3B | 128k nativo (segun runtime) | GGUF | MIT (licencia del modelo base) | Mismo checkpoint, formato estandar; ejecutable en llama.cpp, Ollama, LM Studio |
| Llama 3.2 3B Instruct (Meta, safetensors) | 3B | 128k nativo | safetensors | Llama 3.2 Community License | Version original de Meta; requiere vLLM/TGI/transformers |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens nativos | safetensors, GGUF | Apache 2.0 | Alternativa de tamano similar con contexto menor; soporte multilingue amplio |

La comparativa de rendimiento frente a llama.cpp ROCm es la unica publicada: Loom gana en decode a partir de 2k de contexto (hasta +122 % a 32k) y pierde en prefill (entre -37 % y -87 %). No hay datos de calidad comparada con otros modelos de 3B en la informacion disponible.

## Limitaciones y advertencias

- Runtime en estado borrador: los programas se generaron con loom-port `85a695125d` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia"; no hay verificacion publicada de que las salidas coincidan con la referencia de llama.cpp.
- Plataforma unica validada: solo AMD Strix Halo (Linux, runners DevLab); no hay datos de ejecucion en otras GPU AMD, NVIDIA ni CPU.
- Penalizacion en prefill: entre -37 % y -87 % frente a llama.cpp segun tamano de documento, lo que afecta a cargas con prompts largos.
- Concurrencia limitada a 1 peticion; el rendimiento con 4 streams no se ha medido.
- Tool calling y muestreo figuran como "no determinados" en la tabla de features; no asumir soporte en produccion.
- Contexto efectivo del preset: 40.960 tokens, inferior a los 128.000 nativos del modelo base; maximo de salida de 4.096 tokens.
- Sesgos y alucinaciones: heredados del modelo base Llama 3.2 3B Instruct; no hay evaluacion de sesgos en este repositorio. Un modelo de 3B tiene mayor propension a errores facticos que modelos mayores.
- Licencia: el repositorio declara MIT, pero el modelo base Llama 3.2 tiene su propia licencia de comunidad (Llama 3.2 Community License) con restricciones de uso comercial para empresas de mas de 700 millones de usuarios mensuales; conviene verificar la compatibilidad antes de uso comercial.
- Tamano del repositorio reportado de 0,0 GB: no se listan los ficheros de pesos en la informacion disponible; verificar la descarga completa antes de desplegar.
- Idiomas soportados no detallados en este repositorio; el modelo base soporta oficialmente 8 idiomas, pero no hay evaluacion especifica en este paquete.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-Llama-3.2-3B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/lmstudio-community/Llama-3.2-3B-Instruct-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor de modelos): https://lemonade-server.ai/docs/guide/install/
- Run de benchmark DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50582931689
