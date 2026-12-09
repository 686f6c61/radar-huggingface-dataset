# Anomly/Gemma-3-270M-it-bposit8

## Resumen

Gemma-3-270M-it-bposit8 es una re-cuantización del modelo google/gemma-3-270m-it (268.098.176 parámetros) realizada por el usuario Anomly, que sustituye los pesos originales por un formato de coma flotante posicional de 8 bits denominado b-posit8. No se trata de un modelo nuevo ni de un ajuste fino: es el mismo modelo base de Google, con la misma licencia gemma, convertido a un tipo de tensor experimental (tipo GGUF 43, file type 42) que no existe en el llama.cpp estándar.

La motivación no es mejorar la calidad de las respuestas, sino garantizar inferencia determinista y verificable. El autor empaqueta el modelo junto con el perfil exacto de su runtime INVAR, en el que cada multiplicación de matrices se acumula en un quire de 256 bits con un único redondeo. El resultado declarado es que las activaciones y los logits son idénticos bit a bit en x86, CUDA y aarch64, lo que permite reproducir una respuesta servida a partir de los pesos y los token ids.

Es relevante para un nicho muy concreto: equipos que necesitan auditoría criptográfica de inferencias, reproducibilidad entre plataformas o verificación de resultados en entornos regulados. Para uso generalista, en cambio, presenta limitaciones serias de ecosistema, porque no funciona en llama.cpp estándar ni en Ollama y el visor de GGUF del Hub no reconoce el tipo de cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/gemma-3-270m-it); no se detalla en la información disponible |
| Parámetros totales | 268.098.176 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | b-posit8 (8 bits por peso más una escala potencia de dos con signo de 8 bits por cada 32 pesos; 8,25 bits por peso) |
| Idiomas soportados | inglés (language: en en la model card) |
| Licencia | gemma (licencia upstream sin cambios, incluidas restricciones de uso y atribución) |
| Formato de pesos | GGUF (general.file_type 42, tensor type 43), fichero Gemma-3-270M-it-bposit8.gguf de 0,28 GB |

## Arquitectura y entrenamiento

El modelo subyacente es google/gemma-3-270m-it, un transformer decoder-only instruction-tuned de 268 millones de parámetros. La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO en el modelo original; esos datos corresponden a la model card de Google, no a esta re-cuantización.

La innovación técnica de esta ficha es el formato numérico y el perfil de ejecución. b-posit8 usa bloques de 32 códigos con una escala potencia de dos compartida, códigos posit de 8 bits y es = 2. Cada matmul acumula en un quire de 256 bits con un solo redondeo, de modo que un runtime determinista produce activaciones y logits idénticos bit a bit en distintas arquitecturas. El autor es explícito en un punto crítico: el tipo por sí solo no garantiza reproducibilidad; en un runtime estándar sin el perfil determinista elementwise, los pesos b-posit8 divergen entre máquinas incluso más que Q8_0. La reproducibilidad es el par tipo más perfil, implementado por el perfil exacto de INVAR.

El autor reporta que el hash del volcado de grafo completo 6e742d52fe1ffc51 es idéntico en x86, en una GPU Apple M4 Pro (Metal) y en una re-ejecución sobre Tenstorrent Blackhole. La especificación del perfil es pública (docs/EXACT-PROFILE-SPEC.md en el repositorio de INVAR), con fixture de conformidad y vectores de tokenizer en go/crverify/testdata.

## Capacidades

- Generación de texto conversacional, heredada del modelo instruction-tuned de Google.
- Razonamiento y respuesta a instrucciones en inglés, con las capacidades propias de un modelo de 270M parámetros (limitadas en comparación con modelos de mayor tamaño).
- Inferencia determinista y verificable: dado el fichero de pesos y los token ids, una implementación de referencia independiente puede reproducir la respuesta servida.
- Verificación de integridad: el fichero tiene SHA-256 publicado (6445b2e5b7642734fcadf91468cb190585d2778fb7f40610910d7fbe9189500c) y el runtime permite spot-check con --spot-check y --spot-check-units.
- Ejecución multiplataforma con resultados idénticos: x86, CUDA, aarch64 y Metal, según las mediciones del autor.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking en la información disponible.
- Capacidad multilingüe: solo inglés declarado.

## Casos de uso

- Auditoría de inferencia en entornos regulados: el modelo permite reconstruir una respuesta servida a partir de los pesos y los token ids, lo que facilita demostrar ante un auditor qué cómputo produjo una salida concreta. Es adecuado por el perfil determinista, no por su calidad lingüística.
- Reproducibilidad entre plataformas en CI: un pipeline puede ejecutar el mismo prompt en x86 y en aarch64 y comparar el hash del volcado de grafo (6e742d52fe1ffc51) para detectar regresiones numéricas en el runtime o en el hardware.
- Verificación de integridad de artefactos: antes de desplegar, comprobar con sha256sum que el GGUF coincide con el digest publicado, integrándolo en un gate de despliegue.
- Pruebas de conformidad de nuevos runtimes: la especificación pública y los fixtures de conformidad permiten validar que una implementación alternativa de b-posit8 y del quire de 256 bits produce los mismos resultados.
- Prototipado de bajo coste en local: con 0,28 GB de fichero y 268M de parámetros, cabe en cualquier máquina para pruebas de integración del stack INVAR sin necesidad de GPU dedicada.
- Investigación en formatos numéricos: sirve como banco de pruebas para comparar el comportamiento de posit de 8 bits frente a Q8_0 en divergencia entre máquinas y en estabilidad numérica.
- Docencia y demostraciones de trazabilidad: ilustra de forma práctica la diferencia entre cuantización convencional y cuantización con perfil determinista, con métricas medibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la igualdad del hash del volcado de grafo entre plataformas (6e742d52fe1ffc51) y la observación cualitativa de que b-posit8 sin perfil determinista diverge más que Q8_0 entre máquinas. No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 0,28 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o más, incluyendo iGPU y Apple Silicon.
- GPU recomendadas: no se especifican modelos concretos; el autor ha validado x86, CUDA, Apple M4 Pro (Metal) y Tenstorrent Blackhole.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño del modelo y del fichero.
- Opciones de despliegue: exclusivamente el fork determinista llama-cpp-et a través de INVAR (invar serve --model ... --binary llama-cli). No funciona en llama.cpp estándar, Ollama ni otros runtimes convencionales.
- Latencia y throughput: no disponibles en la información proporcionada.
- Almacenamiento: 0,3 GB de repositorio; el GGUF individual ocupa 0,28 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-3-270M-it-bposit8 | 268.098.176 | no disponible | GGUF b-posit8 (tipo 43) | gemma | Solo runtime INVAR / llama-cpp-et |
| google/gemma-3-270m-it (original) | 268M aprox. | no disponible en esta ficha | safetensors, GGUF estándar | gemma | Ecosistema amplio (Transformers, llama.cpp, Ollama) |
| Cuantizaciones Q8_0 del mismo modelo base | 268M aprox. | no disponible | GGUF Q8_0 | gemma | llama.cpp estándar y derivados |

La comparación relevante no es de calidad, sino de propiedades de ejecución: frente al original y a un Q8_0, esta versión ofrece determinismo bit a bit entre plataformas a cambio de perder compatibilidad con el ecosistema estándar. No se dispone de benchmarks que permitan comparar rendimiento en tareas.

## Limitaciones y advertencias

- El modelo solo se ejecuta en el fork determinista llama-cpp-et mediante INVAR; no funciona en llama.cpp estándar ni en Ollama.
- El visor de GGUF del Hub no reconoce el tipo de cuantización y muestra "not able to determine the quantization variants"; el fichero es un GGUF válido y el visor de metadatos lo lee correctamente.
- La reproducibilidad bit a bit exige el perfil determinista completo; usar los pesos b-posit8 en un runtime sin ese perfil produce divergencia entre máquinas, medida por el autor como superior a la de Q8_0.
- Capacidad lingüística limitada al inglés declarado; no hay información sobre otros idiomas.
- Con 268M de parámetros, la calidad de razonamiento, código y matemáticas es la del modelo base pequeño de Google, no la de modelos de mayor escala.
- Riesgo de alucinación presente, como en cualquier modelo generativo de este tamaño; no se documentan mitigaciones específicas.
- Sesgos: no se documentan sesgos conocidos en la información disponible; se heredan los del modelo base.
- Licencia gemma sin cambios: se aplican las restricciones de uso y los requisitos de atribución del upstream. Es imprescindible revisarlos antes de cualquier uso comercial.
- La fecha de creación indicada (2026-09-05) es posterior a la fecha actual de referencia habitual; conviene verificar la vigencia del artefacto y del runtime antes de adoptarlo.
- Dependencia de un runtime de nicho mantenido por un único autor: riesgo de mantenimiento y de soporte a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Anomly/Gemma-3-270M-it-bposit8
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Repositorio INVAR: https://github.com/anomly-labs/invar
- Especificación del perfil exacto: docs/EXACT-PROFILE-SPEC.md dentro del repositorio de INVAR
- Fixtures de conformidad y vectores de tokenizer: go/crverify/testdata dentro del repositorio de INVAR
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
