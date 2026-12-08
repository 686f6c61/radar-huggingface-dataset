# Anomly/SmolLM2-135M-Instruct-bposit8

## Resumen

SmolLM2-135M-Instruct-bposit8 es una requantización del modelo SmolLM2-135M-Instruct de HuggingFaceTB, publicada por el usuario Anomly. No es un modelo nuevo entrenado desde cero, sino una conversión de los pesos originales a un tipo tensorial denominado b-posit8 (tipo de tensor GGUF 43, tipo de fichero 42), orientado a la reproducción bit a bit de la inferencia. El objetivo declarado es servir como artefacto de referencia para el perfil exacto del runtime INVAR, de código abierto, que garantiza activaciones y logits idénticos en distintas arquitecturas de hardware.

El modelo conserva la arquitectura, el tamaño (134.515.008 parámetros) y el comportamiento del SmolLM2-135M-Instruct original, un transformer decoder-only de 135 millones de parámetros diseñado para instrucciones en inglés. La contribución técnica no está en las capacidades lingüísticas, sino en el formato numérico y en el ecosistema de verificación asociado: cada producto matricial se acumula en un quire de 256 bits con un único redondeo, lo que permite que implementaciones de referencia independientes reproduzcan una respuesta servida a partir de los pesos y los identificadores de token.

Es relevante ahora porque aborda un problema creciente en producción: la no determinación de la inferencia cuantizada entre máquinas. El autor documenta que b-posit8 por sí solo diverge entre máquinas más que Q8_0 en un runtime convencional; la reproducibilidad es la combinación de tipo y perfil de ejecución. El modelo solo funciona en el fork determinista de llama.cpp que usa INVAR, no en llama.cpp estándar ni en Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | b-posit8 (8 bits por peso mas una escala potencia de dos con signo de 8 bits cada 32 pesos; 8,25 bits por peso) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (general.file_type 42, tensor type 43) |

## Arquitectura y entrenamiento

El modelo base SmolLM2-135M-Instruct es un transformer decoder-only de 135 millones de parámetros, y esta publicación no modifica su arquitectura ni sus pesos de forma sustantiva: es una requantización. El proceso de conversión transforma los pesos originales en bloques de 32 códigos b-posit8 con una escala potencia de dos con signo por bloque, lo que resulta en un almacenamiento de 8,25 bits por peso, comparable en tamaño a Q8_0. El fichero GGUF resultante ocupa 0,14 GB y tiene SHA-256 `f09fe23eb1ec46dfedfd4c6603c2928b3e349190c13b39b7993be8251b52d6d0`.

La innovación técnica reside en el perfil exacto de INVAR: cada producto matricial acumula en un quire de 256 bits con un único redondeo, de modo que un runtime determinista produce activaciones y logits bit a bit idénticos en x86, CUDA y aarch64. El autor reporta que el hash de volcado de grafo completo `68edecdc52a5e19e` es idéntico en x86 con gcc, en CPU y GPU Metal de un Apple M4 Pro, en una NVIDIA RTX 5090 con CUDA en perfil exacto, en una compilación RISC-V bajo QEMU y en una reejecución en Tenstorrent Blackhole. No se dispone de información sobre los datos de entrenamiento del modelo base ni sobre procesos de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base instruido.
- Razonamiento básico y respuesta a instrucciones propias de un modelo de 135 millones de parámetros.
- Inferencia determinista y verificable: el par tipo b-posit8 más perfil exacto permite reproducir bit a bit una respuesta a partir de los pesos y los identificadores de token.
- Verificación de conformidad mediante fixtures y vectores de tokenizador incluidos en el repositorio INVAR (`go/crverify/testdata`).
- Compatibilidad con endpoints según los tags del repositorio (`endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Auditoría de inferencia reproducible: usar el modelo como referencia para comprobar que un despliegue concreto produce exactamente los mismos logits que la implementación canónica de INVAR, comparando hashes de volcado de grafo entre máquinas.
- Verificación de cadenas de suministro de modelos: el fichero incluye un SHA-256 publicado que permite validar la integridad de los pesos antes de confiar en ellos, adecuado para pipelines de seguridad de artefactos.
- Desarrollo y pruebas de runtimes deterministas: sirve como fixture de conformidad para implementaciones alternativas que quieran adoptar el perfil exacto especificado en `docs/EXACT-PROFILE-SPEC.md`.
- Reproducción de respuestas servidas en entornos regulados: al poder regenerar una respuesta a partir de los pesos y los identificadores de token, encaja en escenarios donde se exige trazabilidad completa de una salida del modelo.
- Validación cruzada entre arquitecturas: útil para ingenieros que necesitan comprobar equivalencia numérica entre x86, CUDA, aarch64, RISC-V o aceleradores como Tenstorrent Blackhole.
- Prototipado de asistentes conversacionales ligeros en inglés: con 135 millones de parámetros y 0,14 GB, puede ejecutarse en entornos con recursos muy limitados para pruebas de integración de extremo a extremo con verificación determinista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta mediciones de reproducibilidad: el hash de volcado de grafo completo `68edecdc52a5e19e` coincide en x86 con gcc, Apple M4 Pro (CPU y GPU Metal), NVIDIA RTX 5090 (CUDA en perfil exacto), RISC-V bajo QEMU y Tenstorrent Blackhole. También señala que b-posit8 por sí solo, sin el perfil determinista, presenta una divergencia entre máquinas mayor que Q8_0.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF ocupa 0,14 GB, por lo que cabe holgadamente en cualquier GPU con al menos 1 GB de memoria libre, incluyendo el propio almacenamiento de contexto.
- GPU recomendadas: no se especifican requisitos mínimos; el autor ha validado ejecución en Apple M4 Pro (Metal), NVIDIA RTX 5090 (CUDA) y Tenstorrent Blackhole, además de CPU x86 y RISC-V bajo QEMU.
- Cabe en GPU de consumo: sí, con amplio margen, dado el tamaño del modelo y del fichero.
- Opciones de despliegue: exclusivamente el fork determinista de llama.cpp usado por INVAR (`llama-cpp-et`), invocado mediante `invar serve` con `llama-cli` como binario. No funciona en llama.cpp estándar ni en Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-135M-Instruct-bposit8 | 134.515.008 | no disponible | GGUF b-posit8 (tipo 42/43) | apache-2.0 | Hugging Face, solo runtime INVAR |
| SmolLM2-135M-Instruct (base) | 135M | no disponible en esta ficha | safetensors, GGUF estándar | apache-2.0 | Hugging Face, llama.cpp, Ollama, vLLM |
| Cuantizaciones Q8_0 de SmolLM2-135M-Instruct | 135M | no disponible | GGUF Q8_0 | apache-2.0 | Hugging Face, llama.cpp, Ollama |

La diferencia principal frente a las alternativas no es de rendimiento lingüístico, sino de determinismo y portabilidad de la verificación: b-posit8 con el perfil exacto de INVAR ofrece reproducibilidad bit a bit entre máquinas, mientras que Q8_0 y otras cuantizaciones estándar divergen entre plataformas. A cambio, el modelo solo es ejecutable en un fork específico de llama.cpp, lo que reduce drásticamente su interoperabilidad.

## Limitaciones y advertencias

- No funciona en llama.cpp estándar ni en Ollama: requiere el fork determinista `llama-cpp-et` que usa INVAR.
- El visor GGUF de Hugging Face no reconoce el tipo de cuantización y muestra "not able to determine the quantization variants"; el fichero es un GGUF válido y el visor de metadatos lo lee correctamente.
- b-posit8 sin el perfil determinista de INVAR diverge entre máquinas más que Q8_0; la reproducibilidad depende del par tipo más perfil, no del tipo por sí solo.
- El modelo base es de 135 millones de parámetros, por lo que su calidad de razonamiento, conocimiento factual y seguimiento de instrucciones es limitada en comparación con modelos de mayor tamaño.
- Idioma limitado al inglés según la model card; no se documentan capacidades multilingües.
- Riesgo de alucinación inherente a un modelo pequeño, agravado por su escaso conocimiento factual.
- Licencia apache-2.0 heredada del modelo base, con las mismas obligaciones de atribución y restricciones de uso que el original.
- El autor no publica datos de benchmarks de calidad, por lo que no hay evidencia cuantitativa de rendimiento en tareas estándar.
- Verificar siempre el SHA-256 del fichero antes de usarlo, tal como recomienda el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Anomly/SmolLM2-135M-Instruct-bposit8
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Repositorio INVAR: https://github.com/anomly-labs/invar
- Especificación del perfil exacto: `docs/EXACT-PROFILE-SPEC.md` en el repositorio INVAR
- Fixtures de conformidad y vectores de tokenizador: `go/crverify/testdata` en el repositorio INVAR
