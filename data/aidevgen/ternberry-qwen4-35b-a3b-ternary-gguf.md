# aidevgen/Ternberry-Qwen4-35B-A3B-Ternary-GGUF

## Resumen
Ternberry es una cuantizacion ternaria (formato PTQ1_S con base de Hadamard) del modelo Qwen4-35B-A3B original, adaptada para inferencia en CPU y GPU de consumo por aidevgen. El modelo parte del checkpoint cuantizado de DogukanUrker (`Pack-of-Pups-PTQ1_S-GGUF`) y se distribuye en formato GGUF con un tipo de cuantizacion ternario propietario que solo puede cargar el motor aidevgen-engine (v1.2.2 o superior). El repositorio ocupa 17,3 GB y el modelo tiene 56.376.690.560 parametros en el checkpoint publicado (los metadatos del Hub lo describen como 35B-A3B, es decir, una arquitectura MoE con ~35.000 millones de parametros totales y ~3.000 millones activos por token).

La relevancia de Ternberry reside en que comprime un MoE de ~35B y 3B activos en un fichero de 17,3 GB, permitiendo ejecutarlo en un PC con CPU moderada (Ryzen 9 5900X, 64 GB de RAM) a ~25-29 tok/s, o en una GPU de consumo con 12 GB de VRAM (RTX 3060) a ~68-70 tok/s. La calidad cae respecto a la variante "Durian" de la familia (KL 0,586 frente a 0,201), por lo que se posiciona como la opcion mas ligera del catalogo. El modelo esta orientado a generacion de texto conversacional en ingles y se publica bajo la licencia propia `aidevgen-community-license-1.0`.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer) con cuantizacion ternaria PTQ1_S + base de Hadamard |
| Parametros totales | 56.376.690.560 (metadatos Hub); nomenclatura comercial Qwen4-35B-A3B |
| Parametros activos | ~3B (segun la etiqueta A3B) |
| Longitud de contexto | hasta 1M tokens configurable; opciones 8k, 16k, 32k, 64k, 128k, 1m o auto |
| Tipos de cuantizacion | Ternaria PTQ1_S (tipo propietario del motor aidevgen); no compatible con GGUF estandar |
| Idiomas soportados | en |
| Licencia | aidevgen-community-license-1.0 (license: other) |
| Formato de pesos | GGUF (tipo ternario propietario) |

## Arquitectura y entrenamiento
Ternberry es una cuantizacion post-entrenamiento (PTQ) de tipo ternaria, basada en el esquema PTQ1_S combinado con una base de Hadamard. El modelo subyacente es del tipo Mixture-of-Experts con ~35B totales y ~3B activos (nomenclatura Qwen4-35B-A3B), aunque los metadatos del Hub reportan 56.376.690.560 parametros almacenados en el fichero. La cuantizacion ternaria reduce los pesos a valores {-1, 0, 1} (con escalas auxiliares) para disminuir el tamano del fichero a 17,3 GB, a costa de una menor fidelidad al modelo base.

El metodo de cuantizacion incorpora una transformacion de Hadamard para redistribuir la energia de activaciones y pesos, mitigando el error introducido por la cuantizacion extrema. La divergencia KL respecto al modelo base es de 0,586, frente a 0,201 de la variante de mayor calidad "Durian" de la misma familia. El autor reporta comprobaciones de calidad (KL), pruebas de humo en CPU y GPU, y mediciones de memoria y velocidad en un unico equipo. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

El formato GGUF generado utiliza un tipo de cuantizacion ternario propio que solo reconoce aidevgen-engine: ni llama.cpp estandar, ni ik_llama.cpp, ni aplicaciones construidas sobre ellos pueden cargar este fichero (no conocen el tipo ternario). No existe motor alternativo de respaldo.

## Capacidades
- Generacion de texto conversacional en ingles (pipeline text-generation, tag conversational).
- Razonamiento y matematicas basicas a traves del modelo subyacente (no documentado explicitamente en la ficha).
- Modo "thinking" mediante etiquetas think: la model card no lo detalla; no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitado al ingles (idioma unico).
- Vision/audio: no disponible; el modelo es solo texto.
- Ejecucion en CPU, GPU (CUDA/Vulkan) y modo hibrido.
- Control de contexto configurable (8k a 1M) y perfiles de calidad/velocidad (exact, exact_fast, high, balanced, fast, faster, turbo, turbo_plus).
- Memoria de chat en 4 bits por defecto (desde v1.2.5/v1.2.6), o 16 bits con `--chat-bits 16` o `-ctk f16 -ctv f16`.

## Casos de uso
- Asistencia conversacional local en CPU: ejecutar el modelo en un PC sin GPU potente (Ryzen 9 5900X, 64 GB RAM) a ~25-29 tok/s con perfil balanced, valido para chats multirrotacion, borradores y resumenes en ingles.
- Inferencia en GPU de consumo: desplegar en una RTX 3060 12 GB a ~68-70 tok/s mediante el motor aidevgen con `--where gpu`, adecuado para prototipos y pruebas de desarrollo.
- Escenarios sin conexion o con requisitos de privacidad: el fichero de 17,3 GB se descarga una sola vez y el modelo se ejecuta localmente, sin salida de datos a la nube.
- Clasificacion y generacion de texto en ingles a gran escala offline: con contexto configurable de 8k-32k tokens, sirve para procesar documentos e informes en lotes en una maquina ambiciosa en memoria.
- Redaccion y reescritura de texto: perfil balanced ofrece un compromiso razonable calidad/velocidad (coste de calidad medido bajo, segun el autor).
- Pruebas de sensibilidad a cuantizacion ternaria en investigacion: permite comparar fidelidad (KL 0,586) frente a cuantizaciones de mayor calidad de la misma familia, como Durian (KL 0,201).
- Integracion en prototipos agenticos basicos: generacion multi-turno con ventana de contexto amplia configurable, aunque el soporte documentado de tool calling no esta confirmado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta un dato de calidad: divergencia KL frente al modelo base de 0,586 (frente a 0,201 de la variante Durian) y velocidades de inferencia medidas en un PC concreto.

| Metrica | Ternberry |
|---|---|
| KL vs. modelo base | 0,586 |
| KL variante Durian (familia Qwen4-35B-A3B) | 0,201 |
| CPU only, comando Quick start sin exact_fast | 24,6-24,8 tok/s |
| CPU only, con `--dld-profile balanced` | 26,7-28,7 tok/s |
| NVIDIA RTX 3060 12 GB, v1.2.3 | 68-70 tok/s |
| Tamano de descarga | 17,3 GB |
| RAM pico, CPU only (solo modelo) | ~13,5 GB |
| RAM pico total, CPU only (con Windows) | ~17-17,6 GB |

El equipo de medida es un Ryzen 9 5900X con 64 GB de RAM y una RTX 3060 12 GB.

## Requisitos de hardware
- VRAM estimada: no disponible cifra especifica; el fichero completo es de 17,3 GB, por lo que en GPU pura no basta con 12 GB (la RTX 3060 12 GB ejecuta en modo hibrido/memoria compartida, con rendimiento reportado de 68-70 tok/s).
- GPU recomendadas: RTX 3060 12 GB (validada por el autor a 68-70 tok/s); para inferencia 100% en GPU se requeriria una tarjeta con >=17,3 GB de VRAM (no validada en la ficha); el motor soporta NVIDIA (CUDA), AMD (ROCm, Vulkan), Intel (SYCL, OpenVINO), Metal y OpenCL, aunque el autor advierte que las tarjetas distintas de NVIDIA en v1.2.7 no se probaron en un dispositivo real.
- Cabe en GPU de consumo: si, en modo hibrido; en GPU pura solo con tarjetas de 16-24 GB o con memoria del sistema como respaldo.
- RAM en CPU: ~13,5 GB solo para el modelo; ~17-17,6 GB totales con el sistema operativo. Con menos RAM el modelo sigue ejecutandose, pero parte se lee del disco.
- Opciones de despliegue: exclusivamente aidevgen-engine v1.2.2 o superior; NO es compatible con llama.cpp estandar, ik_llama.cpp ni aplicaciones basadas en ellos (no reconocen el tipo ternario). Existe una opcion de opciones para `llama-server` en el contexto de la memoria de chat (no para cargar el modelo).
- Latencia y throughput: 24,6-28,7 tok/s en CPU (Ryzen 9 5900X), 68-70 tok/s en RTX 3060 12 GB (v1.2.3).
- Descarga y disco: 17,3 GB; el primer arranque descarga el modelo una sola vez.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Calidad (KL vs. base) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternberry (Qwen4-35B-A3B ternary) | ~35B totales / 3B activos (56,4B en Hub) | hasta 1M (configurable) | 0,586 | aidevgen-community-license-1.0 | GGUF propietario en aidevgen |
| Durian (Qwen4-35B-A3B, variante de mayor calidad) | ~35B totales / 3B activos | no disponible | 0,201 | no disponible | familia aidevgen |
| Pack-of-Pups-PTQ1_S-GGUF (base de cuantizacion) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Qwen4-35B-A3B original | ~35B totales / 3B activos | no disponible | referencia | no disponible en esta ficha | no disponible |

La unica alternativa de la misma familia con datos concretos es Durian, que conserva mucha mas fidelidad al modelo base (KL 0,201 frente a 0,586) pero no se detalla en esta informacion su tamano de descarga ni su velocidad.

## Limitaciones y advertencias
- Calidad reducida por la cuantizacion ternaria: KL de 0,586 frente al modelo base, casi 3 veces el error de la variante Durian (0,201).
- Compatibilidad muy restrictiva: solo aidevgen-engine v1.2.2 o posterior puede cargar el fichero; no funciona en llama.cpp estandar ni en sus forks, y no hay motor de respaldo.
- Idioma unico: solo ingles; el uso en castellano no esta soportado ni validado.
- Memoria de chat en 4 bits por defecto: las respuestas pueden variar de redaccion respecto a la version de 16 bits; se recomienda `--chat-bits 16` o `-ctk f16 -ctv f16` si se necesita exactitud.
- Perfiles acelerados (`fast`, `faster`, `turbo`, `turbo_plus`): el autor indica que solo han pasado pruebas cortas y que la prueba completa de precision esta pendiente; son perfiles mas experimentales.
- Riesgo de alucinacion: inherente a los LLM; el modelo no dispone de datos especificos de evaluacion de alucinacion en la ficha.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Licencia `aidevgen-community-license-1.0`: no es una licencia open source estandar; habria que revisar sus terminos para uso comercial antes de desplegarlo en produccion.
- Incompatibilidad de tarjetas: las tarjetas graficas distintas de NVIDIA en v1.2.7 no se probaron en hardware real.
- Volumen de memoria: con menos de 17-17,6 GB de RAM en Windows parte del modelo se lee del disco, con la perdida de velocidad que ello implica.
- Metadatos inconsistentes: la ficha comercial habla de 35B mientras el Hub reporta 56,4B de parametros totales; no esta explicada la diferencia.
- Medidas de rendimiento tomadas en un unico PC; el autor advierte que "otras maquinas seran distintas".

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/aidevgen/Ternberry-Qwen4-35B-A3B-Ternary-GGUF
- Modelo base: https://huggingface.co/DogukanUrker/Pack-of-Pups-PTQ1_S-GGUF
- Motor aidevgen-engine (ultima release): https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Documentacion de perfiles y uso: https://github.com/aiddevgen-dev/aidevgen-engine/blob/main/docs/usage.md#pick-a-profile
- Web del autor: https://aidevgen.org
- Licencia: LICENSE (enlace relativo dentro del repositorio del modelo)
