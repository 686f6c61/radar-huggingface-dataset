# alfodaniello/Qwen3-Coder-Next-RedLite-GGUF

## Resumen

Qwen3-Coder-Next-RedLite-GGUF es una coleccion de cuantizaciones GGUF de Qwen/Qwen3-Coder-Next, un modelo MoE orientado a generacion de codigo y agentes de programacion, publicada por el usuario alfodaniello. El repositorio incluye dos variantes optimizadas para Apple Silicon: CF2 (19,32 GB), pensada para Macs de 24 GB de memoria unificada, y CG2 (33,54 GB), pensada para Macs de 48 GB. Ambas se han cuantizado a partir de la version Q8_0 de Bartowski usando su importance matrix y la misma version de llama.cpp, y estan disenadas para funcionar con Red Lite, un runtime nativo sobre Metal para esta familia de modelos, aunque son GGUFs estandar y cargan tambien en llama.cpp.

El modelo base Qwen3-Coder-Next tiene 79.674.391.296 parametros segun los metadatos del Hub y sigue una arquitectura MoE de la familia Qwen3 Next, combinando capas DeltaNet y de atencion con expertos dispersos. La propuesta de esta cuantizacion es reducir el peso de 79,7B a ~19-34 GB manteniendo calidad util en tareas de codigo: CG2 alcanza un 59,8 % en el benchmark polyglot de Aider con dos intentos, frente al 49,6 % de IQ3_XXS de Bartowski y el 25,2 % de CF2. La relevancia actual radica en que permite ejecutar un modelo de codigo de 80B en portatiles Apple con 24-48 GB de RAM unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con capas DeltaNet y de atencion (familia Qwen3 Next) |
| Parametros totales | 79.674.391.296 (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta ~96K en Mac de 48 GiB con todos los expertos en GPU (cache KV media); 128K con fallback a cache de expertos de 4 GiB; 64K recomendado en agentes; 32K en pruebas de agentes con CF2 |
| Tipos de cuantizacion | GGUF: mezcla IQ2_XXS, IQ2_XS, IQ1_M, IQ3_S, IQ3_XXS, Q4_K (segun variante) |
| Idiomas soportados | no disponible (orientado a codigo; idioma no especificado) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors disponible en el modelo base Qwen/Qwen3-Coder-Next) |

Variantes concretas del repositorio:

| Fichero | Tamano | SHA-256 |
|---|---:|---|
| `Qwen3-Coder-Next-RedLite-CF2.gguf` | 19,32 GB | `17da099e1a7b0f5caff1536ef56f5f616a7e9bccc0216bd1030d1e0855092bac` |
| `Qwen3-Coder-Next-RedLite-CG2.gguf` | 33,54 GB | `422c6ae79783d467044a2acf66cc2e32ba59ecd91c269620c65ae325b33440e9` |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3-Coder-Next es un transformer con mezcla de expertos (MoE) de la familia Qwen3 Next, que combina capas DeltaNet (lineales recurrentes) con capas de atencion clasica y expertos dispersos por capa. El repositorio cuantiza exclusivamente los pesos; no aporta informacion sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esos datos figuran como no disponibles.

Las innovaciones de esta cuantizacion se centran en recetas especificas por variante. CF2 usa proyecciones densas (DeltaNet, atencion y parte de los expertos compartidos) a Q4_K en lugar de IQ2_XXS, y expertos IQ2_XS en las capas 40-47 e IQ1_M en el resto. CG2 parte de IQ3_XXS de Bartowski reforzando con IQ3_S los expertos `ffn_down` en todas las capas y `ffn_gate` y `ffn_up` en las capas 24-47. Ambas se generaron desde Q8_0 de Bartowski con su importance matrix y la misma version de llama.cpp. La validacion de CG2 frente a llama.cpp paso con 24 tokens greedy identicos, coincidencia de logits y todas las comprobaciones del servidor.

## Capacidades

- Generacion de texto y codigo en Python, JavaScript, Rust y C++ (medido en el benchmark polyglot de Aider).
- Agentes de programacion multi-paso: soporte para tareas de edicion, explicacion de codigo y correccion de bugs en repositorios reales mediante el agente `pi`.
- Razonamiento sobre fragmentos de codigo largos (hasta 64K-96K de contexto en Macs de 48 GiB).
- Servidor compatible con OpenAI (`redlite serve --native --coder` en puerto 8080) para integracion con clientes tipo chat o tooling de agentes.
- Ejecucion local en Apple Silicon sobre Metal con Red Lite, y carga tambien en llama.cpp.
- Cuantizacion mixta optimizada para memoria (CF2 para 24 GB, CG2 para 48 GB).
- Modo conversacional (pipeline `text-generation`, tag `conversational`).
- No se documentan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Asistente de programacion en portatil Apple de 24 GB: usar CF2 con Red Lite y el agente `pi` para tareas de edicion, explicacion y correccion de bugs en contextos de hasta 32K. En pruebas con el agente `pi`, CF2 paso 12 de 12 tareas en M4 Pro 24 GiB (frente a 7 de 12 de IQ2_XXS), lo cual es util para desarrolladores sin GPUs dedicadas.
- Resolucion de ejercicios de programacion en multiples lenguajes: CG2 obtiene 59,8 % en polyglot de Aider con dos intentos (55,9 % Python, 69,4 % JavaScript, 50,0 % Rust, 54,5 % C++) sobre M4 Max 48 GiB, adecuado para pipelines de evaluacion o generacion de soluciones en formacion y pruebas tecnicas.
- Agente de codigo en entornos con 64K de contexto: el autor indica que "una ventana de agente de 64K importa mas que el fichero"; CG2 paso 12 de 12 tareas duras en M4 Max con 64K de ventana y decodifica a 79-98 tok/s con prompt lookup, apto para tareas que requieren explorar un repositorio entero.
- Servidor local compatible con OpenAI: `redlite serve --native --coder` expone un endpoint en el puerto 8080 que permite conectar herramientas (IDE, scripts, gateways de agentes) con formato compatible con la API de OpenAI sin salir del equipo.
- Reproduccion offline de evaluaciones de codigo: la combinacion de tamanos (19,3 GB y 33,5 GB) y su soporte en llama.cpp permite ejecutar comparaciones de perplexidad (corpus de codigo y texto) localmente, como en los experimentos del autor.
- Generacion de codigo asistida en entornos con RAM unificada limitada: CG2 con contexto de 32-64K sobre M4 Max 48 GiB mantiene todos los expertos en GPU hasta ~96K posiciones, util para sesiones de sesiones de agente de larga duracion.

## Benchmarks y rendimiento

Benchmark polyglot de Aider (127 ejercicios de Exercism en Python, JavaScript, Rust y C++, decoding greedy, hasta 6.144 tokens por respuesta, dos intentos, M4 Max 48 GiB):

| Metrica | CF2 | Bartowski IQ3_XXS | CG2 |
|---|---:|---:|---:|
| Tamano | 19,32 GB | 31,73 GB | 33,54 GB |
| Polyglot, dos intentos | 25,2 % | 49,6 % | **59,8 %** |
| Polyglot, primer intento | 9,4 % | 33,9 % | **37,0 %** |
| Python / JavaScript / Rust / C++ (dos intentos) | 35,3 / 22,4 / 22,7 / 18,2 % | 52,9 / 55,1 / 40,9 / 40,9 % | **55,9 / 69,4 / 50,0 / 54,5 %** |
| Respuestas en el limite de 6.144 tokens | 21 | 6 | 6 |
| Perplexidad en codigo | 2,537 | 1,917 | **1,870** |

Perplexidad CF2 en contexto 512 (corpus de codigo de 90 fragmentos y corpus de texto de 111 fragmentos):

| Metrica | Bartowski IQ2_XXS | CE3 | CF2 |
|---|---:|---:|---:|
| Perplexidad, codigo | 2,623 | 2,584 | **2,537** (-3,3 %, t = -4,0) |
| Perplexidad, texto | 18,53 | **18,24** | 18,72 |
| Tareas de agente (M4 Pro 24 GiB) | 7 / 12 | 11 / 12 | **12 / 12** |
| Tareas de agente (M4 Max 48 GiB) | 10 / 12 | 12 / 12 | **12 / 12** |
| Tarea mas lenta (M4 Pro) | 600 s (limite) | 506 s | **270 s** |

Tareas de agente con `pi` en copia del repositorio Red Lite (cuatro tareas x tres ejecuciones, 32K de contexto, todos los expertos en GPU): CF2 y CG2 con 12/12 en M4 Max; CG2 con 12/12 y CF2 con 9/12 en seis tareas mas duras a 64K, donde dos fallos de CF2 fueron bucles hasta el limite de 900 s. CG2 decodifica a 79-98 tok/s segun contexto con prompt lookup.

## Requisitos de hardware

- CF2 (19,32 GB): disenado para Macs con 24 GB de memoria unificada (M4 Pro 24 GiB probado). En esas maquinas todas las variantes de prueba mantuvieron los expertos residentes en GPU con 32K de contexto.
- CG2 (33,54 GB): disenado para Macs con 48 GB (M4 Max 48 GiB). Mantiene todos los expertos en GPU hasta ~96K posiciones con cache KV media; a 128K cae a una cache de expertos de 4 GiB.
- Al ser GGUF, tambien es viable en GPUs con VRAM suficiente: el tamano del fichero (~19,3 GB o ~33,5 GB) marca el minimo de memoria para carga completa; no se han publicado mediciones en A100, H100 ni RTX 4090 en la informacion disponible.
- Despliegue principal: Red Lite, runtime nativo Metal para Apple Silicon instalable con Homebrew (`brew tap alfofire2/redlite ...`, `brew install redlite`), con `redlite serve --native --coder` como servidor compatible con OpenAI y `redlite chat --coder` para chat en terminal.
- Alternativa: llama.cpp (validada la regresion de CG2 con 24 tokens greedy identicos al runtime nativo y coincidencia de logits).
- Throughput medido: 79-98 tok/s en CG2 sobre M4 Max 48 GiB con prompt lookup; no se han publicado cifras para CF2 ni para GPU discreta.
- Latencia: no disponible mas alla de la duracion de tareas de agente (270 s en CF2 M4 Pro para la tarea mas lenta).

## Comparativa con modelos similares

| Modelo / cuantizacion | Parametros | Contexto | Rendimiento polyglot (dos intentos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedLite CG2 | 79,7B totales (MoE) | ~96K en M4 Max 48 GiB; 128K con fallback | 59,8 % | apache-2.0 | GGUF en Hub |
| RedLite CF2 | 79,7B totales (MoE) | 32K en pruebas de agente; memoria de 24 GB | 25,2 % | apache-2.0 | GGUF en Hub |
| Bartowski IQ3_XXS | 79,7B totales (MoE) | no disponible | 49,6 % | apache-2.0 (modelo base) | GGUF en Hub |
| Bartowski IQ2_XXS | 79,7B totales (MoE) | no disponible | no disponible | apache-2.0 (modelo base) | GGUF en Hub |
| Qwen/Qwen3-Coder-Next (base) | 79,7B totales (MoE) | no disponible | no disponible | apache-2.0 | Safetensors en Hub |

La comparativa directa en el propio repositorio es frente a las cuantizaciones de Bartowski del mismo modelo base: CG2 mejora a IQ3_XXS en calidad (+10,2 puntos plurilingues en polyglot, mejor perplexidad en codigo) a cambio de ~1,8 GB mas. No se dispone de comparaciones con modelos de otra familia.

## Limitaciones y advertencias

- Prosa y generacion de texto general: el propio autor advierte que CF2 es para codigo y agentes; en prosa su perplexidad (18,72) es peor que la de IQ2_XXS de Bartowski (18,53). No recomendado para tareas generales.
- Repeticion en muestreo alto: con temperatura >= 0,7 en la variante de 2 bits (CF2) el modelo puede repetir llamadas a herramientas hasta agotar el limite de tiempo; el autor recomienda 0,3 (usado por `setup-pi` de Red Lite).
- Bucles de agente: con CF2 en el agente `pi` a 64K, dos de tres fallos en seis tareas duras fueron bucles que alcanzaron los 900 s.
- Perdida de calidad por cuantizacion: IQ1_M en la mayoria de expertos de CF2 implica degradacion notable (perplexidad de codigo 2,537 frente a 1,870 de CG2); en codigo complejo CF2 es claramente inferior.
- Contexto: a 128K en M4 Max 48 GiB los expertos dejan de caber integros en GPU y se activa una cache de 4 GiB, con impacto en rendimiento no detallado; no hay garantia de comportamiento equivalente con mas de 96K.
- Idiomas: no se documenta soporte multilingue ni comportamiento en castellano; el foco declarado es codigo en Python, JavaScript, Rust y C++.
- Licencia: apache-2.0 en el modelo base y en el repo; se debe verificar el cumplimiento de atribucion al redistribuir.
- Validacion: la comparativa frente a llama.cpp de CG2 solo cubre 24 tokens greedy y comprobaciones del servidor; en dos tests de contexto largo aparecen dos casi-empates en 100 posiciones en los que los dos tokens mas probables se intercambian, dentro de los limites de logit y KL.
- No hay datos de rendimiento en GPUs NVIDIA ni en despliegues con vLLM o TGI; el autor solo documenta Apple Silicon (Red Lite y llama.cpp).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alfodaniello/Qwen3-Coder-Next-RedLite-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
- Red Lite (runtime Metal): https://github.com/alfofire2/red-lite
- Documentacion CG2 (dev85): https://github.com/alfofire2/red-lite/blob/main/docs/REDLITE_DEV85_CODING_M4MAX.md
- Documentacion CF2 (dev63): https://github.com/alfofire2/red-lite/blob/main/docs/REDLITE_DEV63_CODER_QUANT_SAMPLING.md
- Benchmark polyglot de Aider: https://github.com/Aider-AI/polyglot-benchmark
- Agente `pi`: https://github.com/earendil-works/pi
