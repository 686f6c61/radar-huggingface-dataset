# litert-community/Qwen2.5-Coder-1.5B-Instruct

## Resumen

Qwen2.5-Coder-1.5B-Instruct convertido a LiteRT-LM es una version empaquetada del modelo de codigo de 1.500 millones de parametros de Qwen (Alibaba Cloud), preparada por la comunidad `litert-community` para ejecutarse en dispositivos locales mediante LiteRT-LM, el runtime on-device de Google (nuevo nombre de TensorFlow Lite). El objetivo es disponer de un asistente de codigo que corra en un movil, un portatil con GPU o un navegador con WebGPU sin depender de la nube.

El repositorio publica dos ficheros `.litertlm` de 1,12 GB cuantizados en int4 blockwise-32 con OCTAV en las capas lineales y embedding int8 externalizado, lo que reduce el modelo original de ~3 GB (3.100 millones de parametros en bf16) a un tamano compatible con memoria de telefono de gama alta. La relevancia practica es directa: con velocidades de decodificacion de decenas de tokens por segundo en un Galaxy S26 o un Pixel 8a, el modelo sirve para autocompletado, explicacion de fragmentos cortos y generacion de funciones pequenas en local.

La conversión se realizo con litert-torch 0.9.3 y ha ido actualizandose con correcciones especificas para GPU, incluido un fichero adicional (`_long_prompt_fix`) que arregla una corrupcion de numeros largos cuando el prompt supera los 2.048 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-Coder-1.5B-Instruct; convertido a LiteRT-LM) |
| Parametros totales | ~1,54 mil millones (base Qwen2.5-Coder-1.5B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Presupuesto KV de 4.096 tokens con seis firmas de prefill (1.024, 256, 64, 16, 4, 1). El fichero con correccion solo es necesario para prompts superiores a ~2.048 tokens en GPU |
| Tipos de cuantizacion | int4 blockwise-32 + OCTAV en capas lineales; embedding int8 externalizado |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (1,12 GB por fichero) |
| Runtime | LiteRT-LM (requiere litert-lm ≥ 0.16; en Android la ruta GPU exige ≥ 0.19.0; el fichero long_prompt_fix se probo con 0.21.0) |
| Ficheros publicados | `Qwen2.5-Coder-1.5B-Instruct_int4.litertlm` y `Qwen2.5-Coder-1.5B-Instruct_int4_long_prompt_fix.litertlm` |
| Tamano del repositorio | 4,5 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only derivado de la familia Qwen2.5-Coder de Alibaba Cloud. El proceso de esta publicacion no es de entrenamiento, sino de conversion: `litert-torch` 0.9.3 transforma los pesos a LiteRT-LM, con un script posterior que reescribe los grafos de prefill y decode para la GPU sin modificar los pesos. El bundle incluye el tokenizador oficial y las marcas ChatML de Qwen, incluido el system prompt por defecto del proveedor (`You are Qwen, created by Alibaba Cloud. You are a helpful assistant.`), con renderizado byte a byte identico al original en peticiones de un solo turno.

La cuantizacion aplica int4 blockwise con bloque de 32 en las capas lineales, complementada con OCTAV, y embedding en int8 externalizado. La conversion sin modificar mediante `litert_torch.convert` —en un modelo distinto de prueba— se valido con una diferencia de 4e-7 respecto al modelo original en un Galaxy S26 con LiteRT 2.2.0 y Android 16. Los detalles de composicion del dataset de entrenamiento original (tokens, mezcla de datos, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de codigo en lenguajes de programacion habituales, con foco en funciones cortas y bien delimitadas.
- Generacion de texto tecnico y explicaciones de fragmentos de codigo.
- Seguimiento de instrucciones conversacionales mediante plantilla ChatML con system prompt.
- Razonamiento de un solo turno orientado a tareas concretas (funciones `fib`, `reverse_words`, `is_prime`, suma maxima de sublista contigua, `count_vowels`, `flatten` pasan pruebas ejecutadas contra aserciones).
- Ejecucion en local con LiteRT-LM en GPU, CPU o WebGPU (navegador), sin conexion.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision ni audio.
- No se documentan modos de razonamiento extendido (etiquetas think).

## Casos de uso

- Autocompletado y generacion de funciones pequenas en IDE local: el modelo produce respuestas cortas continuamente y en una GPU de telefono alcanza decenas de tokens por segundo, lo que permite integrarlo en un editor sin dependencia de nube.
- Asistente de codigo offline en un movil Android: el paquete de 1,12 GB cabe en almacenamiento y ejecuta por la ruta GPU delegando la totalidad de las 1.243 operaciones en un Galaxy S26 o un Pixel 8a (LiteRT-LM 0.16.0), lo que evita latencia de red en consultas puntuales.
- Ayuda puntual a programacion en navegador: la demo web de LiteRT-LM carga una version anterior del fichero y lo ejecuta con WebGPU en Chrome headless sobre un Mac, por lo que sirve para pruebas y demos sin instalacion.
- Generacion de scripts de scripting o utilidades de una sola pantalla en entornos con GPU de sobremesa: la version `long_prompt_fix` mantiene la fidelidad numerica con prompts de 2.300 a 3.600 tokens, lo que permite pegar bloques de contexto largos y pedir una funcion concreta.
- Conversion de codigo o formateado en herramientas de escritorio: al ejecutarse por CPU o GPU local con LiteRT-LM, puede integrarse en utilidades de linea de comandos que transforman fragmentos sin enviar datos a terceros.
- Validacion de modelos on-device para investigacion: el repositorio sirve como referencia reproducible de conversion LiteRT-LM para modelos de codigo, con benchmarks de decode/prefill documentados (Galaxy S26 GPU: 44,3 tokens/s decode y 646 tokens/s de prefill para 1.024 tokens con LiteRT-LM v0.19.0), util como base para prototipos de inferencia en el borde.
- Evaluacion comparativa entre runtime on-device: al existir mediciones de CPU (29,7 tokens/s decode, 106 tokens/s prefill, TTFT 2,14 s en Galaxy S26 con v0.16.0) y GPU (10,1 tokens/s decode, 206 tokens/s prefill, TTFT 1,18 s en la misma plataforma), sirve para decidir backend segun el uso previsto.

## Benchmarks y rendimiento

| Prueba | Plataforma | Resultado |
|---|---|---|
| Sanity check de 8 preguntas | Galaxy S26 GPU, Pixel 11 Pro GPU, Mac GPU (LiteRT-LM 0.19.x), 2026-11-14 | 8/8 |
| Test de codigo (6 funciones ejecutadas contra aserciones) | Medido sobre un fichero anterior | 6/6 |
| Copia de numero de 48 digitos desde 9 prompts de 2.300 a 3.600 tokens | GeForce RTX 5080 Laptop, LiteRT-LM 0.21.0, 2026-12-23 | 9/9 con `_long_prompt_fix`; 0/9 con el fichero original |
| Decode / prefill / TTFT (ficheros edge-compat) | Galaxy S26 GPU, LiteRT-LM 0.16.0, 2026-08-24 | 10,1 tok/s · 206 tok/s · 1,18 s (1.243 ops delegadas) |
| Decode / prefill / TTFT (ficheros edge-compat) | Galaxy S26 CPU, LiteRT-LM 0.16.0, 2026-09-05 | 29,7 tok/s · 106 tok/s · 2,14 s |
| Decode / prefill | Galaxy S26 GPU, LiteRT-LM v0.19.0, 2026-11-14 (fichero publicado 2026-11-13) | 44,3 tok/s · 646 tok/s para prefill de 1.024 tokens |
| Delegacion de operaciones | Pixel 8a GPU, LiteRT-LM 0.16.0, 2026-08-19 | 1.243/1.243 ops delegadas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card advierte que no se ha comparado en la misma maquina con el hermano de 3B, por lo que no se emite juicio comparativo de calidad.

## Requisitos de hardware

- VRAM/almacenamiento: el fichero `.litertlm` ocupa 1,12 GB; el peso se ejecuta completamente en GPU o CPU sin necesidad de cargar el modelo original en bf16.
- Dispositivos validados: Galaxy S26 (GPU y CPU), Pixel 8a (GPU), Pixel 11 Pro (GPU), Mac con GPU y portatil Windows con GeForce RTX 5080 Laptop (solo GPU, LiteRT-LM 0.21.0).
- GPU de sobremesa y servidor (A100, H100, RTX 4090): no se han publicado mediciones; el runtime LiteRT-LM esta orientado a dispositivos on-device y no se documenta despliegue en esas plataformas.
- Latencia y throughput: 44,3 tok/s de decode y 646 tok/s de prefill (1.024 tokens) en Galaxy S26 GPU con LiteRT-LM v0.19.0; 29,7 tok/s de decode y 106 tok/s de prefill en CPU de la misma plataforma con v0.16.0. No se documentan mediciones de velocidad en el portatil Windows con 0.21.0.
- Despliegue: `litert-lm run` en linea de comandos (con `--backend gpu --cache no` para GPU), demo web de LiteRT-LM con WebGPU y uso desde JavaScript/Android mediante LiteRT (`com.google.ai.edge.litert:litert`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Tamano | Notas |
|---|---|---|---|---|---|---|
| litert-community/Qwen2.5-Coder-1.5B-Instruct (esta ficha) | ~1,54B | 4.096 tokens de presupuesto KV (modelo base de 32K en Qwen) | `.litertlm` int4 | Apache-2.0 | 1,12 GB | Validado en moviles y Mac; foco en velocidad y huella |
| litert-community/Qwen2.5-Coder-3B-Instruct | No especificado en esta ficha | no disponible | `.litertlm` | no disponible | 3,43 GB | Mismo org; la model card sugiere elegirlo por capacidad y el 1.5B por huella/velocidad, sin comparativa medida |
| Qwen/Qwen2.5-Coder-1.5B-Instruct (original) | ~1,54B | no disponible en esta ficha; el modelo base de Qwen publica 32K en la familia 2.5 | safetensors (upstream) | Apache-2.0 | ~3 GB en bf16 | Referencia de calidad; requiere runtime de servidor o de escritorio, no LiteRT-LM |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7B | no disponible en esta ficha | safetensors | Apache-2.0 | No aplica a esta ficha | No apto para movil por tamano |

No hay comparativas de calidad publicadas entre el 1.5B y el 3B en la misma maquina.

## Limitaciones y advertencias

- Corrupcion numerica en prompts largos: `Qwen2.5-Coder-1.5B-Instruct_int4.litertlm` puede copiar mal numeros largos cuando el prompt (incluido el system prompt y turnos previos) supera los ~2.048 tokens en GPU, sin error visible. Usar `_long_prompt_fix` en ese caso.
- Requisito de version del runtime: el fichero principal requiere litert-lm ≥ 0.16; en Android la ruta GPU exige ≥ 0.19.0. El fichero long_prompt_fix solo se ha probado con 0.21.0 en GPU.
- Plataformas no validadas: el fichero `_long_prompt_fix` no se ha probado en telefono y no se ha medido su velocidad.
- Tamano reducido del modelo: 1,54B parametros limitan el razonamiento complejo, la generacion de codigo largo o multiarchivo y la cobertura de lenguajes menos frecuentes. Las pruebas de correctitud son sanity checks (8 preguntas, 6 funciones pequenas), no benchmarks estandar.
- Alucinacion: como modelo de codigo de 1,5B, la probabilidad de inventar APIs, nombres de libreria o firmas incorrectas es alta; la model card enfatiza que las pruebas ejecutan el codigo contra aserciones, lo que hay que replicar en produccion.
- Idiomas: no hay listado de idiomas soportados; la model card solo menciona la plantilla ChatML oficial, sin documentar calidad multilingue.
- Contexto: presupuesto KV de 4.096 tokens en este paquete; el modelo original de Qwen 2.5 puede tener ventanas mayores, pero LiteRT-LM limita la longitud practica a 4.096 tokens.
- Licencia Apache-2.0: permite uso comercial con atribucion y redistribucion; las restricciones del runtime LiteRT-LM vienen del propio runtime y no estan incluidas en este repositorio.
- Repositorio de 4,5 GB: descarga grande por contener varios ficheros; para desplegar solo se necesita uno de 1,12 GB.
- Los resultados de rendimiento cambian por version del runtime y por backend (GPU vs CPU); las mediciones de v0.16.0 y v0.19.0 no son comparables directamente.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Qwen2.5-Coder-1.5B-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Hermano 3B en la misma org: https://huggingface.co/litert-community/Qwen2.5-Coder-3B-Instruct
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web de chat LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/Qwen2.5-Coder-1.5B-Instruct
- Ficha edge-compat del modelo: https://github.com/john-rocky/edge-compat/blob/main/cards/qwen25-coder-1.5b-int4/CARD.md
- Medidas Android de litert-torch: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
