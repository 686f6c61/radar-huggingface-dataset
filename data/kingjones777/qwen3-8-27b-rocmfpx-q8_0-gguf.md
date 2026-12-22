# kingjones777/Qwen3.8-27B-ROCmFPX-Q8_0-GGUF

## Resumen

Qwen3.8-27B-ROCmFPX-Q8_0-GGUF es una cuantizacion en 8 bits (tipo `Q8_0_ROCMFPX`, ftype 111) del modelo Qwen3.8-27B, publicada por el usuario kingjones777. El modelo base es un transformer de tipo mezcla de expertos (MoE) de 26.896 millones de parametros, desarrollado por Qwen, y esta cuantizacion esta orientada especificamente a hardware AMD gfx1151 (Ryzen AI MAX+ 395 / Strix Halo) con memoria unificada de 128 GB. El archivo GGUF ocupa 25,92 GiB con 8,28 bits por peso (bpw) y se ha cuantizado directamente desde el GGUF BF16 de 51,3 GiB, no desde una version de menor precision.

La relevancia de esta ficha radica en que el formato ROCmFPX no es compatible con llama.cpp estandar: requiere el fork ROCmFPX (o el motor Super Roc) para cargar el modelo. Ademas, el autor incluye una cabeza de borrador MTP (`mtp-Qwen3.8-27B-Q4_0.gguf`) que multiplica por 3,2 la velocidad de generacion (de ~7,9 tok/s a 25,07 tok/s). La cuantizacion esta pensada para aprovechar la memoria unificada de 128 GB de Strix Halo, donde un modelo de 8 bits es viable sin recurrir a precisiones inferiores.

El modelo soporta tool calling (7/8 en modo requerido y automatico), vision (con el mmproj BF16) y un modo de razonamiento opcional activable por peticion. La licencia es Apache 2.0 y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 26.895.998.464 (~26,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configurado en las pruebas del autor) |
| Tipos de cuantizacion | Q8_0_ROCMFPX (8,28 bpw); el repo tambien ofrece variantes AGENT y 4-bit ROCmFP4 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (ftype `Q8_0_ROCMFPX`, 111) + mmproj BF16 para vision + cabeza MTP Q4_0 |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura de mezcla de expertos (MoE), segun las etiquetas del repositorio. No se dispone en la informacion proporcionada de detalles sobre el numero de capas, dimensiones ocultas, numero de expertos, tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifican innovaciones como atencion lineal o decodificacion especulativa en el modelo base.

La cuantizacion si incorpora una innovacion tecnica destacable: el formato ROCmFPX, desarrollado por el equipo de ROCmFPX (Carlo Pasquale y colaboradores), que implementa formatos ROCm-FP4 y trabajo sobre llama.cpp/ggml. Esta cuantizacion concreta se ha generado desde el GGUF BF16 de 51,3 GiB, lo que preserva mayor fidelidad que una recuantizacion desde una build de menor precision. El autor incluye ademas una cabeza de borrador MTP (`mtp-Qwen3.8-27B-Q4_0.gguf`) que, segun sus mediciones, eleva la tasa de aceptacion del borrador a 0,911 y multiplica por 3,2 la velocidad de generacion respecto a ejecutar sin ella. El motor Super Roc 0.20.2 es el entorno de inferencia recomendado para Strix Halo.

## Capacidades

- Generacion de texto conversacional y de codigo (medido a 7,6 tok/s en prompts de codigo).
- Razonamiento opcional mediante modo thinking, activable por peticion con `chat_template_kwargs.enable_thinking`; por defecto desactivado en el comando de ejemplo.
- Tool calling / function calling: 7/8 en modo requerido y 7/8 en modo automatico, tanto con thinking como sin el.
- Capacidades de vision: pasa las pruebas con el archivo mmproj BF16 incluido en el repo.
- Soporte de agentes y razonamiento multi-paso (el repo hermano AGENT mejora la aceptacion de borradores a 0,953).
- Capacidades multilingues limitadas: solo ingles declarado.
- Cache de prompt: en la segunda vuelta se reutilizaron 6.962 de 6.986 tokens de prompt.
- Compatible con endpoints (etiqueta `endpoints_compatible`) y con Lemonade para despliegue local.

## Casos de uso

- Asistente local en Ryzen AI MAX+ 395: el modelo cabe en los 128 GB de memoria unificada de Strix Halo y ofrece 25,07 tok/s con la cabeza MTP, lo que permite conversaciones interactivas con contexto de 131.072 tokens sin depender de la nube.
- Generacion de codigo en estaciones de trabajo AMD: con 7,6 tok/s en prompts de codigo y tool calling funcional, es adecuado para completar funciones, generar tests o asistir en refactorizaciones en entornos donde no se quiere enviar codigo a servicios externos.
- Agentes con tool calling: los 7/8 en modo requerido y automatico permiten integrar el modelo en flujos de agente que invocan herramientas (busqueda, ejecucion, APIs) con razonamiento multi-paso.
- Analisis de documentos e imagenes: la capacidad de vision con mmproj BF16 permite procesar capturas, diagramas o documentos escaneados junto con texto, siempre que el contexto no supere los 131.072 tokens.
- Servidor local compatible con API OpenAI: mediante Super Roc (`superroc serve`) o Lemonade, el modelo se expone como endpoint compatible con clientes que usan la API de chat completions, lo que facilita integrarlo en pipelines existentes.
- Evaluacion de cuantizaciones en hardware AMD: el repo sirve como referencia para comparar fidelidad y velocidad entre Q8_0_ROCMFPX, la variante AGENT y la build 4-bit ROCmFP4 (38,32 tok/s), util para decidir el equilibrio precision/rendimiento en produccion.
- Prototipado de razonamiento con modo thinking: activando `enable_thinking` por peticion se puede usar el modelo para tareas de razonamiento mas complejas sin cambiar de despliegue.

## Benchmarks y rendimiento

Mediciones del autor en Ryzen AI MAX+ 395 (gfx1151, 128 GB unificados, ROCm 7.2.4), mediana de 3 ejecuciones, warm-up descartado, con flags de serving `--spec-type draft-mtp --model-draft mtp-Qwen3.8-27B-Q4_0.gguf --spec-draft-n-max 4 -ngl 999 -fa on -fit off`:

| Build | Tamano | Decode con MTP (tok/s) | Rango | Aceptacion de borrador |
|---|---|---|---|---|
| Q8_0_ROCMFPX (este) | 25,92 GiB | 25,07 | 25,07 - 25,51 | 0,911 |
| Q8_0_ROCMFPX_AGENT | 26,28 GiB | 26,62 | 26,61 - 27,15 | 0,953 |
| Q4_0_ROCMFP4_STRIX (4-bit) | 14 GiB | 38,32 | 37,91 - 38,61 | 1,000 |

Metricas detalladas de este archivo (Super Roc 0.20.2, una peticion a la vez, 2026-11-24):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 6 s |
| Prompt tok/s (p1k) | 497,4 |
| Prompt tok/s (p8k) | 505,6 |
| Generacion tok/s (p1k) | 7,76 |
| Generacion tok/s (p8k) | 7,46 |
| Generacion de codigo tok/s | 7,6 (media de 2 prompts) |
| Tool calls (requerido / automatico) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cacheado / total) | 6.962 / 6.986 |
| Contexto cargado | 131.072 tokens |
| Vision | pass |
| Drafter | off |

Sin la cabeza MTP el modelo rinde a ~7,9 tok/s; con ella alcanza 25,07 tok/s (factor 3,2x). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 25,92 GiB para el archivo Q8_0_ROCMFPX, mas la cabeza MTP Q4_0 y el mmproj BF16 si se usan vision y decodificacion especulativa. En Strix Halo se emplea memoria unificada de 128 GB.
- GPU recomendadas: Ryzen AI MAX+ 395 (gfx1151, Strix Halo) es el objetivo principal. Hay una build de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas.
- En consumer GPU: no cabe en GPUs de consumo con menos de 26 GB de VRAM; en GPUs con memoria insuficiente el motor puede mantener capas en memoria del sistema a menor velocidad.
- Opciones de despliegue: Super Roc 0.20.2 (recomendado), ROCmFPX (fork de llama.cpp), Lemonade (`lemonade pull Qwen3.8-27B-ROCmFPX-Q8_0`). llama.cpp estandar no carga este modelo.
- Latencia y throughput: 497,4-505,6 tok/s de prompt processing; 7,76 tok/s de generacion sin MTP; 25,07 tok/s con MTP; 38,32 tok/s en la build 4-bit. Carga en 6 s.
- Nota sobre MTP: la ruta `draft-mtp` con modelo separado tiene errores conocidos en la linea legacy de ROCmFPX (Windows 11 / gfx1151 / HIP SDK 7.2); el autor recomienda compilar el repo oficial ROCmFPX, donde se verifico funcionamiento a 24-31 tok/s con tool calling operativo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tok/s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-ROCmFPX-Q8_0 (este) | 26,9 B | 131.072 | 25,07 con MTP / 7,76 sin MTP | Apache 2.0 | GGUF ROCmFPX |
| Qwen3.8-27B-ROCmFPX-Q8_0-AGENT | 26,9 B | no disponible | 26,62 con MTP (aceptacion 0,953) | Apache 2.0 | GGUF ROCmFPX |
| Qwen3.8-27B-ROCmFP4-STRIX (4-bit) | 26,9 B | no disponible | 38,32 con MTP (aceptacion 1,000) | Apache 2.0 | GGUF ROCmFP4 |

No se dispone de datos de comparacion con modelos de otros proveedores (por ejemplo Llama o Mistral de tamano similar) en la informacion proporcionada. Las tres variantes comparadas son cuantizaciones del mismo modelo base Qwen3.8-27B; la diferencia esta en precision, tamano (25,92 GiB frente a 14 GiB) y velocidad.

## Limitaciones y advertencias

- Compatibilidad restringida: llama.cpp estandar no carga el tipo `Q8_0_ROCMFPX`; es necesario el fork ROCmFPX o Super Roc. Los comandos "Use this model" autogenerados por el Hub no son validos.
- Rendimiento dependiente de MTP: sin la cabeza de borrador la generacion cae a ~7,9 tok/s, un tercio de la velocidad con MTP.
- Errores conocidos en la ruta MTP de la linea legacy de ROCmFPX en Windows 11 / gfx1151 / HIP SDK 7.2 (cinco errores encadenados, incluido un desajuste de anchura de fila en el buffer de embeddings del borrador); se recomienda el repo oficial ROCmFPX.
- Idioma: solo ingles declarado; el rendimiento en castellano u otros idiomas no esta documentado.
- Contexto: 131.072 tokens configurados en las pruebas; no se especifica si el modelo base soporta longitudes mayores.
- Sesgos y alucinaciones: no se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible; al ser un modelo cuantizado en 8 bits, la fidelidad respecto al BF16 no se cuantifica en la ficha.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.8-27B y del formato ROCmFPX.
- Hardware: las velocidades publicadas solo aplican a Strix Halo; en otras GPUs AMD el rendimiento es desconocido y puede requerir descargar capas a memoria del sistema.
- Vision: requiere el archivo mmproj BF16 adicional; sin el, la capacidad de vision no esta disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-27B-ROCmFPX-Q8_0-GGUF
- Variante AGENT: https://huggingface.co/kingjones777/Qwen3.8-27B-ROCmFPX-Q8_0-AGENT-GGUF
- Variante 4-bit ROCmFP4: https://huggingface.co/kingjones777/Qwen3.8-27B-ROCmFP4-STRIX-MTP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Fork ROCmFPX (legacy): https://github.com/charlie12345/ROCmFPX
- Repo oficial ROCmFPX: https://github.com/ROCmFPX/ROCmFPX
- PR #109 (parche linea legacy): https://github.com/charlie12345/ROCmFPX/pull/109
- Motor Super Roc: https://github.com/kingjones30/superroc
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue #4 (reportes de compatibilidad): https://github.com/kingjones30/superroc/issues/4
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
