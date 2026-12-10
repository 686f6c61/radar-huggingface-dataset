# Betelgeuse-AI/sagittarius-a

## Resumen

Sagittarius-A es un cabezal de borrador (draft head) para decodificacion especulativa, desarrollado por Betelgeuse-AI para acelerar la inferencia de Qwen4-35B-A3B. No es un modelo de lenguaje autonomo: es un componente auxiliar de 395 millones de parametros que propone bloques de tokens que el modelo objetivo verifica despues. Se distribuye en formato GGUF con cuantizacion MXFP4 y esta pensado para ejecutarse con el runtime propio del autor, `bel-server`, mediante el tipo de especulacion `draft-dflash2`.

El modelo implementa una arquitectura DFlash2 de 5 bloques de borrador con 81 tensores, y emplea seleccion adaptativa de anchura (hasta 7 tokens propuestos por ronda mas el token de correccion del objetivo). Su relevancia practica esta en las cifras publicadas por el autor: sobre una RTX 3060 de 12 GB con un objetivo Qwen4-35B-A3B en UD-IQ4_XS, el throughput en cargas de codigo pasa de 63,3 tok/s a unos 195,3 tok/s en pico, es decir, aproximadamente el triple.

Es un artefacto experimental y muy acoplado: solo funciona con Qwen4-35B-A3B como objetivo y con compilaciones recientes de Betelgeuse que soporten borradores MXFP4. La licencia es Apache-2.0 y el checkpoint se publica sin modificaciones respecto al que usa el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 (cabezal de borrador para decodificacion especulativa), 5 bloques, 81 tensores, arquitectura GGUF `dflash` |
| Parametros totales | 395.158.784 (safetensors); 210.301.952 bytes de tensores en el GGUF |
| Parametros activos | no disponible (no es MoE; el objetivo Qwen4-35B-A3B si lo es) |
| Longitud de contexto | no disponible como valor propio; depende del objetivo y del runtime (probado hasta 512K con BasinKV) |
| Tipos de cuantizacion | MXFP4 (file type 15) en pesos; normas y metadatos en FP32; KV del borrador en BF16 en tiempo de ejecucion |
| Idiomas soportados | no disponible (heredados del tokenizador del objetivo en tiempo de ejecucion) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (212 MB de archivo, 0,2 GB de repo) |

## Arquitectura y entrenamiento

Sagittarius-A es un cabezal de borrador especulativo, no un transformer generativo completo. Consta de 5 bloques DFlash2 que proponen secuencias cortas de tokens candidatos; el modelo objetivo (Qwen4-35B-A3B) verifica esos candidatos y el runtime confirma el prefijo aceptado mas un token de correccion del propio objetivo. El checkpoint se publica tal cual se usa en produccion, sin modificaciones, y el autor no documenta el proceso de entrenamiento, el volumen de datos ni si hubo ajuste por RLHF o DPO.

Los detalles tecnicos destacables son la cuantizacion MXFP4 de los pesos con normas en FP32, el uso de KV en BF16 para el borrador (`-ctkd bf16 -ctvd bf16`) y la seleccion adaptativa de anchura (`--spec-draft-adaptive`), que ajusta dinamicamente cuantos tokens se proponen por ronda, hasta 7 mas el token del objetivo. El runtime admite verificacion por lotes (`--spec-verify batched`) o secuencial. Los tokenizers y embeddings no forman parte del checkpoint: se heredan del objetivo en tiempo de ejecucion a traves de la ruta DFlash2 de Betelgeuse.

## Capacidades

- Aceleracion de decodificacion especulativa sobre Qwen4-35B-A3B: propone bloques de tokens que el objetivo verifica, multiplicando el throughput comprometido.
- Seleccion adaptativa de anchura del borrador, con hasta 7 tokens propuestos por ronda.
- Verificacion por lotes o secuencial, configurable en el runtime.
- Funcionamiento con contexto corto (4K) y con modos de KV respaldado en host (BasinKV) hasta 512K, con 1M solo en configuraciones muy especificas.
- No genera texto de forma autonoma, no soporta tool calling por si mismo, no tiene modo de razonamiento propio ni capacidades de vision o audio: todas esas funciones residen en el modelo objetivo.
- El soporte multilingue depende enteramente del tokenizador y del objetivo Qwen4-35B-A3B.

## Casos de uso

- Servicio de generacion de codigo de baja latencia: con el objetivo en UD-IQ4_XS y verificacion por lotes, el autor mide 195,3 tok/s en pico (unos 190 sostenidos) frente a 63,3 tok/s sin el borrador, lo que lo hace adecuado para asistentes de codigo interactivos en hardware de gama media.
- Chat con razonamiento activado: en una prueba de chat en Rust con 512 tokens y thinking activo se alcanzan 98,9 tok/s (60 tokens de razonamiento y 451 visibles), util para aplicaciones conversacionales que necesitan respuestas largas con latencia contenida.
- Prompts cortos y prosa adaptativa: con la seleccion adaptativa de anchura se obtienen 104,7 tok/s, adecuado para cargas mixtas donde no siempre conviene proponer bloques largos.
- Ventanas de contexto muy largas con KV respaldado en host: el modo BasinKV a 512K con 8K poblados alcanza 128,9 tok/s (frente a 58,7 tok/s sin borrador) con una cache de 2560 MiB, util para analisis de documentos extensos o repositorios completos.
- Despliegue en estaciones de trabajo con una sola GPU consumer: el benchmark de referencia usa una RTX 3060 de 12 GB, de modo que sirve para prototipos y entornos de desarrollo sin aceleradores de datacenter.
- Evaluacion de tecnicas de decodificacion especulativa: al ser un checkpoint experimental con metricas de aceptacion publicadas (por ejemplo, 110/112 en la prueba de codigo y 393/559 en chat con thinking), resulta util para investigar el equilibrio entre anchura del borrador y tasa de aceptacion.

## Benchmarks y rendimiento

Datos medidos por el autor en una RTX 3060 de 12 GB con i5-12400 y objetivo Qwen4-35B-A3B en UD-IQ4_XS, decodificacion greedy (temperatura 0), throughput comprometido:

| Carga de trabajo | Sin Sagittarius-A | Con Sagittarius-A |
|---|---:|---:|
| Codigo (verificador por lotes) | 63,3 tok/s | 195,3 tok/s pico (~190 sostenido) |
| Prosa/prompts cortos con anchura adaptativa | 63,3 tok/s | 104,7 tok/s |
| Chat en Rust (thinking activo, 512 tok) | no disponible | 98,9 tok/s (60 de razonamiento / 451 visibles) |
| Modo BasinKV 512K, 8K poblados | 58,7 tok/s | 128,9 tok/s (cache 2560 MiB) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son exclusivamente de throughput y aceptacion del borrador.

## Requisitos de hardware

- VRAM del borrador: minima; el archivo GGUF ocupa 212 MB y el KV del borrador se mantiene en BF16.
- VRAM total: la determina el objetivo Qwen4-35B-A3B cuantizado. En el benchmark de referencia, el conjunto cabe en una RTX 3060 de 12 GB con el objetivo en UD-IQ4_XS y descarga parcial de expertos a CPU (`--n-cpu-moe 25`).
- GPU recomendadas: RTX 3060 12 GB (validada por el autor); por encima, cualquier GPU con VRAM suficiente para el objetivo cuantizado (RTX 4090, A100, H100) deberia funcionar, aunque no hay cifras publicadas para esas configuraciones.
- Cabe en GPU consumer: si, segun la configuracion validada.
- Despliegue: exclusivamente mediante Betelgeuse `bel-server` con `--spec-type draft-dflash2` y soporte MXFP4 para borradores. No es compatible con llama.cpp, vLLM, Ollama ni TGI, ni con los tipos de borrador Inkling DSpark.
- Contexto largo: los modos de 512K o mas exigen la ruta de KV respaldado en host (BasinKV) y una compilacion reciente; la capacidad de 1M solo funciona con una cache de expertos de 1024 MiB y mucha presion de RAM en maquinas de 16 GB.
- Latencia y throughput: los medidos en la tabla anterior; no hay datos para otros objetivos ni para otras GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Throughput medido | Licencia | Disponibilidad |
|---|---|---:|---|---|---|---|
| Sagittarius-A (Betelgeuse-AI) | Borrador especulativo DFlash2 para Qwen4-35B-A3B | 395 M | dependiente del objetivo (hasta 512K probado) | 195,3 tok/s pico en codigo (RTX 3060) | Apache-2.0 | Hugging Face + runtime Betelgeuse |
| Inkling DSpark | Borrador especulativo (familia distinta) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Borradores EAGLE/Medusa genericos | Cabezales de borrador para decodificacion especulativa | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible no incluye cifras comparables de otros borradores sobre el mismo objetivo, por lo que la comparativa cuantitativa queda limitada a la unica familia mencionada por el autor (DSpark), de la que solo se sabe que es incompatible.

## Limitaciones y advertencias

- Experimental: el verificador por lotes (`--spec-verify batched`) no es identico bit a bit a la verificacion secuencial en todos los prompts; para trayectorias exactas hay que usar el modo secuencial.
- Entrenado exclusivamente para Qwen4-35B-A3B; con otros objetivos borrara mal o directamente fallara al cargar.
- No es un modelo autonomo: sin el objetivo y sin el runtime Betelgeuse no hace nada util.
- Los modos de 512K o mas requieren la ruta de KV respaldado en host y compilaciones recientes; 1M exige 1024 MiB de cache de expertos y mucha RAM en maquinas de 16 GB.
- La tasa de aceptacion depende del contenido (110/112 en codigo frente a 393/559 en chat con thinking), de modo que la ganancia de throughput no es uniforme entre cargas.
- No hay informacion publicada sobre sesgos, riesgo de alucinacion ni cobertura idiomatica del borrador; esos riesgos recaen en el modelo objetivo.
- Licencia Apache-2.0, permisiva para uso comercial, pero la atribucion del modelo objetivo Qwen4-35B-A3B corresponde al equipo Qwen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Betelgeuse-AI/sagittarius-a
- Repositorio del runtime Betelgeuse: https://github.com/Betelgeuse-AI/Betelgeuse
- Modelo objetivo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
