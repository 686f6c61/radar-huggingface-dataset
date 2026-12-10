# looch/Qwen4-35B-A3B-UD-Q4_K_XL-Ada-v3

## Resumen

Este repositorio no contiene un modelo nuevo, sino un pack de pesos convertido, cuantizado y listo para ejecutar Qwen4-35B-A3B sobre el motor de inferencia Basalt. Lo publica el usuario looch (con atribuciones a zefstones, KurrynDev13 y al proyecto Basalt) y su objetivo es permitir que una única tarjeta consumer Ada de 16 GB de VRAM (RTX 4060 Ti) sirva un modelo MoE de 35 000 millones de parámetros con ventanas de contexto que van desde 16K hasta 1M de tokens. El modelo base es Qwen4-35B-A3B del equipo Qwen (Alibaba), una arquitectura de mezcla de expertos.

La relevancia del pack es operativa: elimina el trabajo de conversión y cuantización al usuario y empaqueta el transformer, la cabeza MTP (multi-token prediction), los tensores PLE y la torre de visión en un único fichero de formato Basalt pack v2. No es un GGUF universal: solo carga en Basalt y no funciona en llama.cpp ni en otros runtimes GGUF. La cuantización de origen es UD-Q4_K_XL de Unsloth y el pack conserva exactamente esos tensores cuantizados, por lo que la conversión es sin pérdidas respecto a la fuente cuantizada.

La licencia es Apache-2.0 en todas las capas (modelo base, cuantización y pack convertido), lo que permite uso comercial sin compra adicional de licencia. El pack ocupa 35,46 GiB en un único fichero y ofrece siete perfiles de configuración que intercambian contexto, tipo de caché KV y profundidad MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con cabeza MTP y torre de vision; port Ada sm_89 del motor Basalt |
| Parametros totales | 35 000 millones (35B, segun nombre del modelo base) |
| Parametros activos | aproximadamente 3 000 millones (A3B, segun nombre del modelo base) |
| Longitud de contexto | 16 384 a 1 048 576 tokens segun perfil (7 perfiles) |
| Tipos de cuantizacion | UD-Q4_K_XL (4-bit, origen Unsloth); KV cache int8, k8v4 o q4_0 segun perfil |
| Idiomas soportados | multilingue (la model card cita pruebas en prosa rusa y JSON) |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt pack v2 (fichero unico `.basalt`, 38 071 502 743 bytes, 17 secciones); no es GGUF universal |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con aproximadamente 35 000 millones de parametros totales y unos 3 000 millones activos por token. Incorpora una cabeza MTP (multi-token prediction) propia de Qwen4, tensores PLE (per-layer embeddings) y una torre de vision (mmproj, clip GGUF v3 con 334 tensores). Este repositorio no entrena ni ajusta nada: toma los pesos cuantizados UD-Q4_K_XL de Unsloth (revision `85a51187d937d87d799be9a10fa30732ee31432c`) y los convierte al layout que lee Basalt mediante el conversor `convert.py --compat-bf16 --no-vision`.

La innovacion tecnica del pack es el port a Ada Lovelace (sm_89) de Basalt-Ada, que anade caché KV elastica, geometria `qwen4exp` y streaming de PLE para que los expertos quepan en 16 GB de VRAM. El pack incluye siete perfiles que el motor carga bajo demanda: FAST (16K, KV int8, MTP 2, vision dinamica), BALANCED (32K, k8v4, MTP 3, vision dinamica), LONG (262K, k8v4, MTP 4, sin vision), ULTRA-512K (524K, k8v4, MTP 0), HYBRID-32K (32K, k8v4, MTP 2, sin vision), ULTRA-768K (786K, q4_0, MTP 0, experimental) y ULTRA-1M (1 048K, q4_0, MTP 0, experimental). La decodificacion especulativa se apoya en la cabeza MTP con profundidades medidas por perfil.

## Capacidades

- Generacion de texto y razonamiento en contextos largos, con ventanas de hasta 1M de tokens en perfiles experimentales.
- Generacion de codigo y JSON estructurado (el perfil FAST mide 99,6 tok/s en codigo y 99,5 tok/s en JSON).
- Razonamiento agentico y multi-paso (el perfil BALANCED mide 102,3 tok/s en tareas agenticas; HYBRID-32K mide 18,91 s en una auditoria de herramientas).
- Soporte de tool calling y function calling, con la advertencia de que en contextos de 768K y 1M aparecieron errores de entrega de llamadas que se mitigaron con un recordatorio corto en el prompt.
- Capacidades de vision en los perfiles FAST y BALANCED (torre mmproj incluida, coste aproximado del 2% en decodificacion); desactivada en los perfiles largos.
- Multilingue, con mediciones en prosa rusa (91,5 tok/s en FAST).
- Modo de decodificacion especulativa mediante cabeza MTP con profundidad configurable (0 a 4).
- Continuacion de conversaciones de 512K mediante guardado y restauracion de estado en disco.

## Casos de uso

- Atencion al cliente automatizada con contexto largo: el perfil LONG (262 144 tokens) permite mantener historiales de conversacion multi-turno muy extensos sin truncar, con 42,1 tok/s medidos sobre un prompt de 261 916 tokens.
- Generacion de codigo en produccion: el perfil FAST ofrece 99,6 tok/s en decodificacion de codigo y soporta tool calling, lo que permite integrarlo en pipelines de CI/CD o asistentes de IDE sobre una sola RTX 4060 Ti de 16 GB.
- Analisis de documentos extensos: el perfil ULTRA-512K procesa prompts de 523 710 tokens en 233,89 s en frio y permite guardar el estado (5,01 GB en 2,43 s) para reanudar la conversacion en 1,47 s.
- Agentes con auditoria de herramientas: el perfil HYBRID-32K (74,3 tok/s, 18,91 s en auditoria de herramientas) encaja en flujos agenticos que necesitan verificar llamadas a funciones sin renunciar a velocidad.
- Procesamiento multimodal ligero: los perfiles FAST y BALANCED incluyen vision con un coste del 2% en decodificacion, utiles para tareas de descripcion de imagenes o extraccion de datos de capturas.
- Despliegue local en estaciones de trabajo con una sola GPU consumer: el pack evita compilaciones y conversiones en el lado del usuario; basta con copiar el fichero en `models\`, ejecutar `setup.ps1` y `start.ps1`, y conectar un cliente compatible con la API de OpenAI en `http://127.0.0.1:18246/v1`.
- Investigacion sobre contextos extremos: los perfiles ULTRA-768K y ULTRA-1M permiten experimentar con ventanas de 786K y 1M de tokens (prefill de 2 290,5 y 2 043,3 tok/s respectivamente) aunque sean experimentales.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de velocidad del propio pack en la maquina de referencia (RTX 4060 Ti 16 GB, Ryzen 7 7800X3D, 32 GB DDR5, NVMe, Windows 11, driver 616.64), no resultados de benchmarks academicos como MMLU o HumanEval.

| Perfil | Contexto | KV | MTP | Vision | Medicion |
|---|---:|---|---:|---|---|
| Qwen4-FAST | 16 384 | int8 | 2 | dinamica | 99,6 tok/s (codigo), 99,5 (JSON), 91,5 (prosa rusa) |
| Qwen4-BALANCED | 32 768 | k8v4 | 3 | dinamica | 114,3 tok/s (JSON), 102,3 (agentico) |
| Qwen4-LONG | 262 144 | k8v4 | 4 | off | 42,1 tok/s sobre prompt de 261 916 tokens |
| Qwen4-ULTRA-512K | 524 288 | k8v4 | 0 | off | prefill en frio 523 710 tokens: 233,89 s; guardado de estado 5,01 GB / 2,43 s; restauracion 1,47 s; repeticion 17,54 s |
| Qwen4-HYBRID-32K | 32 768 | k8v4 | 2 | off | 74,3 tok/s; auditoria de herramientas 18,91 s |
| Qwen4-ULTRA-768K | 786 432 | q4_0 | 0 | off | experimental: 785 904 tokens, prefill 2 290,5 tok/s, 354,58 s |
| Qwen4-ULTRA-1M | 1 048 576 | q4_0 | 0 | off | experimental: 1 048 045 tokens, prefill 2 043,3 tok/s, 525,25 s |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 16 GB en tarjeta NVIDIA Ada (sm_89); el autor indica que con menos no caben los expertos y que con mas no se probo.
- GPU recomendadas: RTX 4060 Ti 16 GB (maquina de referencia medida); cualquier GPU Ada de 16 GB deberia ser compatible por arquitectura, aunque no se han publicado mediciones en otras tarjetas.
- RAM del sistema: 32 GB; el motor reserva 6 GiB y el lanzador detiene el servidor si quedan menos de 3 GiB libres.
- Disco: aproximadamente 45 GB libres para el pack, mas hasta 16 GB para conversaciones de 512K aparcadas.
- Sistema: Windows 11 x64, bibliotecas CUDA 13 en modo usuario, Microsoft VC++ 2015-2022 x64, Python 3.12+ y pagefile gestionado por el sistema (no desactivarlo).
- Despliegue: motor Basalt (archivo `gpu-inference-lab-engine-win-x64-cuda13-v1.zip` de las releases de zefstones/gpu-inference-lab); no es compatible con vLLM, llama.cpp, Ollama ni TGI al no ser un GGUF universal.
- Latencia y throughput: ver tabla de benchmarks; concurrencia limitada a 1 peticion (una segunda peticion paralela no cabe en 16 GB).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks ni especificaciones de modelos alternativos comparables de la misma categoria (MoE de aproximadamente 35B con unos 3B activos) que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Los perfiles de 768K y 1M son experimentales: aparecieron errores de entrega de tool calls que solo se mitigaron con un recordatorio corto en el prompt; una repeticion a 768K difirio de la respuesta en frio en un solo caracter.
- La continuacion de estado en disco a 512K se valido una sola vez, de extremo a extremo, sobre una tarea sintetica.
- La velocidad de borrador MTP depende del contenido; las profundidades por perfil son el mejor valor medido, no una garantia.
- Concurrencia 1: no admite una segunda peticion paralela en 16 GB de VRAM.
- La vision solo esta activa en FAST y BALANCED; en los perfiles largos esta desactivada.
- El build del motor Basalt-Ada usado lleva parches locales sobre un commit concreto; otro build es un programa distinto y puede dar cifras diferentes.
- Las mediciones provienen de una sola maquina y mayoritariamente de ejecuciones unicas de extremo a extremo; no son extrapolables a otro hardware, prompts o builds.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; al ser un pack de pesos sin ajuste adicional, hereda los del modelo base Qwen4-35B-A3B.
- Licencia Apache-2.0 permite uso comercial, pero al redistribuir el pack deben conservarse el texto de la licencia y las atribuciones de la tabla de procedencia.

## Enlaces

- Repositorio del pack: https://huggingface.co/looch/Qwen4-35B-A3B-UD-Q4_K_XL-Ada-v3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion de origen (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor Basalt: https://github.com/jesdga95/basalt
- Port Basalt-Ada: https://github.com/KurrynDev13/Basalt-Ada
- Releases del motor (gpu-inference-lab): https://github.com/zefstones/gpu-inference-lab/releases
