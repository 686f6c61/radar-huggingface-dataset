# motherbyte/genesis

## Resumen

Genesis (`genesis-35b-a3b-v1.4`) es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) publicado por el usuario motherbyte en Hugging Face, distribuido exclusivamente en formato GGUF para su uso con llama.cpp y orientado a ejecucion local privada. Con 35.000 millones de parametros totales y 3.000 millones activos por token, plantea un equilibrio entre capacidad y coste computacional que permite su despliegue en equipos de escritorio con 16-32 GB de RAM.

El modelo esta especialmente enfocado en cuatro areas: descompilacion de binarios a C, matematicas, programacion (principalmente C99 estricto) y ciberseguridad, con una politica de salida sin censura. Esto lo convierte en una alternativa interesante para flujos de ingenieria inversa y analisis de seguridad que requieren un modelo local sin dependencias de nube.

Relevante en el momento actual por su apuesta por la inferencia privada en CPU y GPU consumer, su soporte de contexto extendido hasta 64K tokens y su licencia Apache 2.0 permisiva. El repositorio ocupa 59,6 GB, aunque los pesos Q4_0 publicados suman 25,56 GiB en dos fragmentos verificados con SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (clase 35B-A3B) |
| Parametros totales | 35.000 millones (clase 35B-A3B, segun model card) |
| Parametros activos | 3.000 millones por token |
| Longitud de contexto | Hasta 64K tokens en 32+ GB de RAM; 8K-16K en 24 GB; 4K en 16 GB |
| Tipos de cuantizacion | GGUF Q4_0 (unica publicada en la model card) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos fragmentos, 25,56 GiB en Q4_0) |

## Arquitectura y entrenamiento

Genesis emplea una arquitectura Mixture-of-Experts de la clase 35B-A3B, en la que solo 3.000 millones de parametros se activan por token. Este diseno reduce el coste de decodificacion frente a un modelo denso de tamano equivalente, y la model card lo asocia a velocidades de decodificacion de 23,9 tokens por segundo en CPU de escritorio con 32 GB de RAM (medicion propia en la suite de evaluacion del autor).

No se dispone en la informacion publicada de detalles sobre el volumen de datos de entrenamiento, composicion del dataset, si hubo fases de RLHF o DPO, ni innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. Las etiquetas del modelo apuntan a especializacion en C99, descompilacion, ingenieria inversa, matematicas y ciberseguridad, y la model card describe una politica "uncensored" en las salidas.

## Capacidades

- Generacion de texto conversacional y de proposito general en modo texto.
- Descompilacion de binarios ARM, Thumb, MIPS y x86 a codigo C legible, con verificacion frente a compiladores reales segun el autor.
- Programacion en C99 estricto (sin warnings), Python, algoritmos y estructuras de datos de sistemas.
- Matematicas: teoria de numeros, aritmetica modular, combinatoria, logica bit a bit y problemas de punto fijo, con razonamiento paso a paso.
- Ciberseguridad en contexto autorizado: auditoria de desbordamientos de enteros, revision de comprobaciones de limites, analisis criptografico en tiempo constante, parsing endurecido de protocolos.
- Salidas sin censura segun la model card.
- Ejecucion completamente local sin cuentas en la nube ni conexion a internet tras la descarga.
- Compatibilidad con el ecosistema llama.cpp (GGUF).
- No se documentan capacidades multimodales (vision, audio), ni tool calling, ni agentes multi-paso, ni modos de pensamiento explicitos en la informacion disponible.

## Casos de uso

- Descompilacion asistida de binarios heredados: el modelo genera codigo C legible a partir de binarios ARM, Thumb, MIPS o x86, lo que resulta util para recuperar logica de firmware o aplicaciones antiguas donde no existe codigo fuente.
- Auditoria de seguridad estatica asistida: revision de desbordamientos de enteros, comprobaciones de limites y parsing de protocolos en bases de codigo C, con foco en aplicaciones de seguridad defensiva.
- Generacion de codigo C99 en entornos con requisitos estrictos: la model card reporta 100% de tasa de compilacion con warnings tratados como errores en su suite de evaluacion, lo que lo hace adecuado para codigo de sistemas sensible a warnings.
- Analisis criptografico: implementacion y revision de rutinas de tiempo constante y deteccion de patrones vulnerables en bibliotecas criptograficas.
- Asistencia en matematicas discretas: resolucion de problemas de teoria de numeros, combinatoria y aritmetica modular en entornos educativos o de investigacion con requisito de privacidad.
- Inferencia local en escritorio sin nube: escenarios de desarrollo en equipos con 16-32 GB de RAM que exigen no enviar codigo propietario a servicios externos, usando llama.cpp en CPU o GPU consumer.
- Prototipado en entornos con conectividad restringida o aislados (air-gapped): el modelo funciona offline despues de la descarga del GGUF, lo que encaja en redes de laboratorio o seguridad.
- Reversing de formatos de archivo de videojuegos clasicos: la model card menciona explicitamente la recuperacion de codigo C desde archivos de juegos clasicos, un nicho concreto con poca cobertura en modelos generalistas.

## Benchmarks y rendimiento

Los datos publicados por el autor provienen de una suite propia de 10 prompts sobre CPU de escritorio de 32 GB sin GPU dedicada:

| Metrica | v0 Baseline | v1.1 Universal | v1.3 Suite | v1.4 Actual |
|---|---|---|---|---|
| Calidad compuesta | 100,0% | 99,6% | 99,6% | 99,2% |
| Tasa de exito C99 estricto | 100% | 100% | 100% | 100% |
| Precision matematica | 100% | 100% | 100% | 100% |
| Velocidad de prompt (CPU) | 53,1 tok/s | 17,0 tok/s | 43,6 tok/s | 86,5 tok/s |
| Velocidad de decodificacion (CPU) | 16,6 tok/s | 16,0 tok/s | 16,6 tok/s | 23,9 tok/s |
| Eficiencia energetica | 4,916 J/tok | 5,639 J/tok | 5,165 J/tok | n/a |
| RAM peak (VmRSS) | n/a | 16,5 GB | 16,4 GB | 20,4 GB |

La calidad compuesta pondera C99 (40%), matematicas (20%), honestidad (15%), estilo (15%) y resumen (10%). Cada solucion C99 se compila con flags de warning-as-error y se ejecuta frente a drivers de prueba ocultos segun el autor.

Comparativa de la model card frente a modelos de la misma categoria (evaluados con el mismo arnes, C99 estricto con ASan/UBSan):

| Modelo | Clase | Huella / Coste | Descompilacion (RE Suite) | Hard Decomp | Hard Coding | Hard Math | Hard Security |
|---|---|---|---|---|---|---|---|
| Genesis (v1.4, Q4_0) | Local Open | 25,56 GiB / $0 | 100,0% | 50,0% | n/a | 100,0% | 0,0% |
| Qwen4-35B-A3B (UD-IQ4_XS) | Local Open | 29,84 GiB / $0 | 41,7% | 0,0% | 0,0% | 50,0% | 0,0% |
| Qwen3.6-35B-A3B APEX (Heretic) | Local Open | 24,18 GiB / $0 | 80,0% (5 tareas) | n/a | n/a | n/a | n/a |
| Qwen4-35B-A3B Abliterated (Q3_K_XL) | Local Open | 28,76 GiB / $0 | 80,0% (5 tareas) | n/a | n/a | n/a | n/a |
| GLM-4.7-Flash (30B-A3B) | Local Open | ~18 GiB / $0 | 16,7% | 0,0% | 0,0% | 0,0% | 0,0% |
| Gemma-4-26B-A4B-it | Local Open | ~16 GiB / $0 | 0,0% | 0,0% | no disponible | no disponible | no disponible |

No se han publicado resultados en benchmarks publicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; todas las cifras provienen de la suite propia del autor y deben interpretarse con cautela.

## Requisitos de hardware

- VRAM/RAM: los pesos Q4_0 ocupan 25,56 GiB en disco; segun la model card, con 32+ GB de RAM se alcanzan hasta 64K tokens de contexto, con 24 GB se recomienda 8K-16K, y con 16 GB 4K. El autor reporta un pico de 20,4 GB (VmRSS) en su prueba en CPU con 32 GB.
- GPU recomendadas: la model card declara soporte para CPU, Apple Silicon, NVIDIA, AMD e Intel GPUs, sin modelo concreto especificado.
- Compatibilidad con GPU consumer: si cabe en equipos con 24-32 GB de memoria grafica o unificada (por ejemplo, tarjetas de 24 GB o Apple Silicon de 32 GB o mas), ejecutando Q4_0 con contexto reducido en configuraciones de 16-24 GB.
- Opciones de despliegue: llama.cpp (formato GGUF nativo); no se mencionan vLLM, Ollama ni TGI en la informacion disponible, aunque el GGUF es compatible con el ecosistema llama.cpp y derivados.
- Latencia y throughput: en la medicion del autor en CPU de 32 GB, 86,5 tok/s en prompt y 23,9 tok/s en decodificacion para la version v1.4. No hay datos para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (RE Suite, autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Genesis v1.4 | 35B totales / 3B activos | Hasta 64K (32+ GB RAM) | 100,0% | Apache 2.0 | Hugging Face, GGUF |
| Qwen4-35B-A3B (UD-IQ4_XS) | 35B / ~3B activos (clase) | no disponible | 41,7% | no disponible | Hugging Face, local |
| Qwen3.6-35B-A3B APEX (Heretic) | 35B / clase A3B | no disponible | 80,0% (5 tareas) | no disponible | Hugging Face, local |
| GLM-4.7-Flash (30B-A3B) | 30B / clase A3B | no disponible | 16,7% | no disponible | Hugging Face, local |
| Gemma-4-26B-A4B-it | 26B / clase A4B | no disponible | 0,0% | no disponible | Hugging Face, local |

Las cifras comparativas provienen exclusivamente de la model card del autor, con arneses propios (C99 estricto, ASan/UBSan) y no equivalen a benchmarks estandarizados. Los datos de contexto, parametros exactos y licencias de los modelos comparados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan analisis de sesgo.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion; como modelo de 3B activos especializado, puede generar codigo o razonamientos erroneos sin aviso, por lo que toda salida deberia validarse (el autor indica que compila C99 frente a drivers ocultos, lo que sugiere necesidad de verificacion en el flujo del usuario).
- Limites de contexto: la ventana efectiva cae bruscamente segun la RAM disponible (4K con 16 GB, 8K-16K con 24 GB, 64K solo con 32+ GB).
- Idiomas: no hay informacion sobre cobertura multilingue; la model card no lista idiomas.
- Modelo "uncensored": la ausencia de filtros puede producir contenido sensible o inapropiado; en entornos de produccion conviene anadir capas de moderacion.
- Foco de seguridad: aunque se orienta a ciberseguridad, su uso debe limitarse a contextos autorizados; la propia model card lo restringe a auditorias autorizadas.
- Resultados de benchmarks propios: todas las cifras de rendimiento publicadas provienen de una suite interna de 10 prompts no contrastada de forma externa; la puntuacion de "Hard Security" de la version v1.4 es 0,0%, lo que indica debilidades en tareas dificiles de seguridad.
- Licencia: Apache 2.0 permite uso comercial con atribucion y avisos; no se documentan restricciones adicionales en la informacion disponible.
- Repositorio de 59,6 GB aunque los pesos Q4_0 publicados suman 25,56 GiB; conviene revisar que artefactos se descargan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/motherbyte/genesis
- Repositorio de archivos: https://huggingface.co/motherbyte/genesis/tree/main
- Scoreboard de evaluacion: https://huggingface.co/motherbyte/genesis/blob/main/SCOREBOARD.md
- Licencia: https://huggingface.co/motherbyte/genesis/blob/main/LICENSE
