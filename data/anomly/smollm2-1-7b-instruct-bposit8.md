# Anomly/SmolLM2-1.7B-Instruct-bposit8

## Resumen

SmolLM2-1.7B-Instruct-bposit8 es una recuantización del modelo instructivo SmolLM2-1.7B-Instruct de HuggingFaceTB, publicada por Anomly (anomly-labs) como parte del proyecto INVAR. El modelo base es un transformer decoder-only de 1.711.376.384 parámetros (aproximadamente 1,7 mil millones) entrenado originalmente por Hugging Face para generación de texto y conversación. La recuantización convierte los pesos a un formato denominado b-posit8: bloques de 32 códigos con una escala de potencia de dos y códigos posit de 8 bits (es = 2), lo que supone 8,25 bits por peso en almacenamiento, comparable a Q8_0.

La relevancia de esta ficha no reside en el modelo lingüístico en sí, sino en el objetivo de la cuantización: la inferencia determinista y reproducible. Según la model card, cada matmul acumula en un quire de 256 bits con un único redondeo, de modo que un runtime determinista produce activaciones y logits idénticos bit a bit en x86, CUDA y aarch64. Esto permite que implementaciones de referencia independientes reproduzcan una respuesta servida a partir de los pesos y los token ids, algo que las cuantizaciones convencionales no garantizan.

El modelo se distribuye como un único archivo GGUF de 1,77 GB con SHA-256 publicado, y solo funciona en el fork determinista de llama.cpp que utiliza INVAR, no en llama.cpp estándar ni en Ollama. La licencia del modelo base (apache-2.0) se mantiene sin cambios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base SmolLM2-1.7B-Instruct) |
| Parametros totales | 1.711.376.384 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | b-posit8 (bloques de 32 codigos, escala potencia de dos, 8,25 bits por peso); el modelo base dispone de otras cuantizaciones no detalladas aqui |
| Idiomas soportados | Ingles (segun la model card: `language: [en]`) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (tensor type 43, file type 42, b-posit8); archivo `SmolLM2-1.7B-Instruct-bposit8.gguf` de 1,77 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del SmolLM2-1.7B-Instruct original de Hugging Face: un transformer decoder-only denso de aproximadamente 1,7 mil millones de parámetros, ajustado para instrucciones y conversación. La model card de esta recuantización no documenta el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO), por lo que esos datos deben consultarse en la ficha original de HuggingFaceTB.

La innovación técnica de esta publicación es el formato de cuantización y el perfil de ejecución. b-posit8 almacena 8 bits por peso más una escala con signo de potencia de dos por cada 32 pesos. Sobre ese formato, el perfil exacto de INVAR impone que cada matmul acumule en un quire de 256 bits con un solo redondeo, lo que, combinado con un runtime determinista, produce activaciones y logits bit-idénticos entre x86, NVIDIA CUDA y aarch64 (comparación tensor a tensor de volcados de grafo completo). La model card advierte que el tipo de dato por sí solo no garantiza reproducibilidad: sin el perfil determinista de operaciones elementwise, b-posit8 diverge entre máquinas más que Q8_0. La reproducibilidad es la combinación de tipo más perfil, que es lo que especifica el perfil exacto de INVAR. La especificación pública está en `docs/EXACT-PROFILE-SPEC.md` del repositorio INVAR, con fixture de conformidad y vectores de tokenizador en `go/crverify/testdata`.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base instructivo SmolLM2-1.7B-Instruct.
- Razonamiento y respuesta a instrucciones en inglés.
- Generación de código y matemáticas básicas, en la medida en que lo soporte el modelo base (no verificado en la información disponible para esta recuantización).
- Inferencia determinista y reproducible bit a bit: la misma entrada y los mismos token ids producen las mismas activaciones y logits en x86, CUDA y aarch64 bajo el perfil exacto de INVAR.
- Verificación criptográfica del artefacto mediante SHA-256 publicado.
- Reproducción de respuestas servidas por implementaciones de referencia independientes a partir de los pesos y los token ids.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Auditoría de inferencia en producción: servir el modelo con `invar serve` y registrar un `worldline.jsonl` que después se verifica con `invar verify`, de modo que un tercero pueda reproducir exactamente las respuestas servidas a partir de los pesos y los token ids.
- Cumplimiento y trazabilidad regulatoria: en entornos donde hay que demostrar que una respuesta concreta se produjo con unos pesos concretos y una ejecución concreta, el par b-posit8 más perfil exacto permite reconstruir la cadena completa sin depender de la máquina original.
- Depuración de discrepancias entre plataformas: al ser bit-idéntico en x86, CUDA y aarch64, elimina la variabilidad numérica como fuente de error al comparar el comportamiento de un servicio entre clústeres heterogéneos.
- Validación de implementaciones de runtime: el fixture de conformidad y los vectores de tokenizador del repositorio INVAR permiten comprobar que un nuevo backend implementa correctamente el perfil exacto antes de desplegarlo.
- Prototipado de asistentes conversacionales en inglés: con 1,7 mil millones de parámetros y 1,77 GB de pesos, cabe en hardware modesto y sirve para iterar sobre prompts y flujos conversacionales antes de escalar a modelos mayores.
- Reproducibilidad en investigación: publicar resultados experimentales acompañados de los pesos cuantizados y el registro de verificación, de forma que otros grupos puedan replicar exactamente las generaciones citadas en un artículo.
- Verificación de integridad de artefactos: comprobar el SHA-256 del GGUF antes de cargarlo en un pipeline, como control de cadena de suministro de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta mediciones de reproducibilidad (igualdad bit a bit de volcados de grafo completo entre x86, CUDA y aarch64) y la observación de que b-posit8 sin el perfil determinista presenta mayor divergencia entre máquinas que Q8_0. No se aportan cifras de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GB solo para los pesos (archivo GGUF de 1,77 GB); hay que añadir la memoria de la caché KV y del contexto, cuyo tamaño no se detalla en la información disponible.
- GPU recomendadas: no se especifican en la model card; el perfil exacto se ha medido en NVIDIA CUDA además de x86 y aarch64, pero no se indican modelos concretos.
- GPU de consumo: por tamaño de pesos (1,77 GB) es plausible que quepa en GPUs de consumo con 4 GB o más de VRAM, pero esta afirmación no está confirmada por el autor y depende de que el fork determinista soporte dichas GPU.
- Opciones de despliegue: exclusivamente el fork determinista de llama.cpp usado por INVAR, invocado mediante `invar serve --model ... --binary llama-cli` y verificado con `invar verify`. No funciona en llama.cpp estándar ni en Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Determinismo entre plataformas | Licencia | Runtime |
|---|---|---|---|---|---|---|
| SmolLM2-1.7B-Instruct-bposit8 (esta ficha) | 1,71 B | No disponible | b-posit8 (8,25 bits/peso) | Si, con perfil exacto INVAR | Apache-2.0 | Fork determinista de llama.cpp (INVAR) |
| SmolLM2-1.7B-Instruct (original) | 1,71 B | No disponible en esta busqueda | FP16/BF16 y cuantizaciones estandar | No | Apache-2.0 | llama.cpp, transformers, vLLM, etc. |
| SmolLM2-1.7B-Instruct en Q8_0 | 1,71 B | No disponible en esta busqueda | Q8_0 (8,5 bits/peso aprox.) | No; la model card reporta menor divergencia entre maquinas que b-posit8 sin perfil | Apache-2.0 | llama.cpp estandar, Ollama |

La comparación con otras alternativas de la misma categoría (por ejemplo, Qwen2.5-1.5B-Instruct o Llama-3.2-1B-Instruct) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo se ejecuta en el fork determinista de llama.cpp que usa INVAR; no es compatible con llama.cpp estándar, Ollama ni otros runtimes convencionales.
- El visor GGUF de Hugging Face no reconoce el tipo de tensor b-posit8 (tensor type 43, file type 42), por lo que muestra que no puede determinar las variantes de cuantización; el archivo es un GGUF válido y el visor de metadatos lo lee correctamente.
- b-posit8 sin el perfil determinista de operaciones elementwise diverge entre máquinas más que Q8_0; la reproducibilidad depende de usar tipo y perfil conjuntamente.
- El modelo base está orientado al inglés (`language: [en]`); no se documenta soporte multilingüe.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de seguridad para esta recuantización; deben asumirse los del modelo base SmolLM2-1.7B-Instruct.
- La licencia Apache-2.0 se hereda del modelo base sin cambios, incluidas las restricciones de uso y los requisitos de atribución que esta imponga.
- Es un modelo de 1,7 mil millones de parámetros: su capacidad de razonamiento, código y matemáticas es limitada en comparación con modelos de mayor tamaño.
- El número de descargas (84) y de likes (0) indica una adopción muy baja; no hay evidencia de uso en producción.
- La fecha de creación indicada (2026-09-05) es posterior a la fecha actual, lo que conviene tratar como una posible anomalía de metadatos antes de confiar en la cronología del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Anomly/SmolLM2-1.7B-Instruct-bposit8
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Repositorio INVAR: https://github.com/anomly-labs/invar
- Especificación del perfil exacto: `docs/EXACT-PROFILE-SPEC.md` en el repositorio INVAR
- Fixture de conformidad y vectores de tokenizador: `go/crverify/testdata` en el repositorio INVAR
