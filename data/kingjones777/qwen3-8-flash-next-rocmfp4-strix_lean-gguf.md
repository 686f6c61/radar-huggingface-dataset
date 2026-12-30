# kingjones777/Qwen3.8-Flash-Next-ROCmFP4-STRIX_LEAN-GGUF

## Resumen
`Qwen3.8-Flash-Next-ROCmFP4-STRIX_LEAN-GGUF` es una cuantización en formato GGUF del modelo base `Qwen/Qwen3.8-Flash-Next`, publicada por el usuario `kingjones777`. No es un modelo nuevo: es una redistribución cuantizada con tipos de tensor propietarios ROCmFP4/ROCmFP5, orientada específicamente a la ejecución en hardware AMD con arquitectura gfx1151 (Ryzen AI Max+ 395, también conocido como Strix Halo) bajo ROCm. El repositorio incluye tres variantes del mismo modelo con distintas relaciones calidad/velocidad: LEAN (106,2 GB), FAST (113,9 GB) y COHERENT (115,2 GB).

El problema que resuelve es la inferencia de un modelo de ~177.000 millones de parámetros (según los metadatos del Hub) en una APU con memoria unificada y 128 GiB de RAM, algo imposible con cuantizaciones estándar de 8 bits o incluso 4 bits convencionales. Con ROCmFP4 los autores reportan hasta 2.263 tok/s de procesamiento de prompt y 113,0 tok/s de generación en LEAN, lo que convierte a Strix Halo en una plataforma viable para modelos de esta escala en local.

Es relevante porque demuestra que la cuantización agresiva (4 bits con kernels específicos de GPU AMD) permite sostener ventanas de contexto largo (131.072 tokens configurados) en un único equipo de consumo profesional, a cambio de requisitos no triviales: un fork concreto de `llama.cpp` o Super Roc 0.27.3+, parches de compilación y la aceptación de una pérdida medible de fidelidad respecto al modelo original (90,8 % de coincidencia en el siguiente token para LEAN).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (transformer con atención; el autor requiere una compilación de llama.cpp que soporte esta arquitectura) |
| Parámetros totales | 176.943.899.520 |
| Parámetros activos | no disponible |
| Longitud de contexto | hasta 131.072 tokens (valor usado en los ejemplos de `--context`; el modelo admite más según el README: "sin `--context` el servidor reserva la longitud máxima que el modelo puede mantener") |
| Tipos de cuantización | ROCmFP4 (variante LEAN) y ROCmFP5 (variantes FAST y COHERENT); también GGUF con nombres de tipo propietarios; el repositorio incluye además un drafter MTP cuantizado a Q8_0 / 4 bits |
| Idiomas soportados | no disponible |
| Licencia | `qwen-community-1.0` (tag `other` en el Hub) |
| Formato de pesos | GGUF, en ficheros partidos: LEAN con 3 partes (`ROCmFP4-LEAN-w3-*.gguf`), FAST y COHERENT en 3 partes (`ROCmFP5-FAST-w3-*.gguf`, `ROCmFP5-COHERENT-w3-*.gguf`); archivos `.recipe.json` asociados; drafter `mtp-Qwen3.8-Flash-Next-shared-Q8_0-head131.gguf` (FAST/COHERENT) y `-head101` (LEAN) |

## Arquitectura y entrenamiento
La arquitectura es `qwen4exp`, el identificador de arquitectura del modelo base `Qwen/Qwen3.8-Flash-Next`. Los metadatos del Hub indican 176.943.899.520 parámetros totales, lo que sitúa al modelo en la escala de ~177B. El autor no documenta en la model card detalles del entrenamiento (tokens, composición del dataset, RLHF/DPO), por lo que esos datos no están disponibles en la información proporcionada.

La innovación técnica relevante está en la cuantización, no en el modelo. ROCmFP4 y ROCmFP5 son tipos de tensor implementados en el fork `charlie12345/ROCmFPX` de `llama.cpp`, pensados para kernels HIP/ROCm dirigidos a gfx1151. Los ficheros se distribuyen acompañados de un `.recipe.json` que fija los ajustes con los que se midió cada variante. El autor reporta cifras de fidelidad frente al modelo a precisión completa mediante la métrica "misma siguiente palabra": 90,8 % para LEAN, 92,7 % para FAST y 94,4 % para COHERENT, lo que cuantifica el compromiso calidad/velocidad de cada variante.

Se incluye además soporte de decodificación especulativa mediante el bloque de multi-token prediction (MTP) del propio Qwen, extraído de la conversión de Unsloth y con una pequeña copia de 4 bits de su cabeza de salida. El autor describe un parche (`qwen4exp-mtp-graph-fork.patch`) necesario para habilitar `--spec-type draft-mtp` sobre este fork. También se señala un parche obligatorio (`qwen4exp-qsa-checkpoint-fix.patch`) que debe aplicarse antes de compilar.

## Capacidades
- Generación de texto conversacional en pipeline `text-generation`, con etiqueta `conversational`.
- Procesamiento de contexto largo: el ejemplo de referencia arranca el servidor con `--context 131072`, y el README menciona que el modelo puede mantener ventanas aún mayores.
- Razonamiento con modo de pensamiento (thinking) conmutable: las mediciones se hicieron con "thinking off", y la actualización del recipe de LEAN del 29 de diciembre de 2026 buscaba una llamada a herramientas más fiable con el pensamiento desactivado.
- Llamada a herramientas (tool calling): el autor afirma explícitamente que la última versión de LEAN "llama a herramientas de forma fiable con el pensamiento desactivado".
- Decodificación especulativa con el bloque MTP del modelo original, soportada mediante parche en el fork de llama.cpp y también, según el README, en el motor Super Roc.
- Compatibilidad con endpoints (`endpoints_compatible`) según las etiquetas del Hub.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión, audio o modalidades adicionales: no disponibles en la información proporcionada.

## Casos de uso
- Asistente conversacional local con contexto largo: ejecutado con `superroc serve ... --context 131072`, el modelo puede sostener conversaciones de decenas de miles de tokens en una única máquina Strix Halo de 128 GiB, sin depender de la nube.
- Análisis de repositorios de código en local: la combinación de ventana de 131k tokens y velocidad de prompt de hasta 2.263 tok/s (LEAN) permite ingerir ficheros completos o varios módulos en una sola pasada y trabajar con ellos en un portátil o mini-PC con Ryzen AI Max+ 395.
- Generación de código en tareas de programación: el autor midió velocidades de generación superiores en código que en prosa (84,3 tok/s frente a 63,4 tok/s en LEAN con prompts de 4K), lo que favorece tareas de autocompletado o generación de funciones.
- Automatización de agentes con llamada a herramientas: LEAN declara tool calling fiable con el pensamiento desactivado, apto para flujos de múltiples pasos donde la latencia importa.
- Servicio de inferencia local con API compatible: los endpoints compatibles y los ficheros `.recipe.json` permiten levantar un servidor HTTP local al estilo OpenAI con `superroc serve`, útil para integrar el modelo en pipelines internos sin salida a internet.
- Evaluación e investigación comparativa de cuantizaciones: las tres variantes (LEAN, FAST, COHERENT) con métricas de coincidencia del siguiente token y de tok/s permiten medir el impacto real de la cuantización en calidad y velocidad sobre hardware ROCm.
- Despliegue de decodificación especulativa: con el parche MTP y el drafter incluido se puede activar `--spec-type draft-mtp` para reducir la latencia de generación en entornos con buen headroom de cómputo.

## Benchmarks y rendimiento
El autor publica mediciones en la model card (no son benchmarks académicos tipo MMLU o HumanEval, sino de rendimiento y fidelidad):

| Variante | Tamaño | Prompt, hasta (tok/s) | Generación, hasta (tok/s) | Coincidencia siguiente palabra |
|---|---:|---:|---:|---:|
| LEAN | 106,2 GB | 2.263 | 113,0 | 90,8 % |
| FAST | 113,9 GB | 2.179 | 104,0 | 92,7 % |
| COHERENT | 115,2 GB | 2.060 | 96,0 | 94,4 % |

Detalle por tipo de texto y longitud de prompt (cuatro textos públicos de 3.200 a 46.000 tokens, pensamiento desactivado, temperatura 0, una petición a la vez, caché de prompt vacía, 128 tokens escritos):

| Variante | prosa 4K | código 4K | prosa 32K | código 32K |
|---|---:|---:|---:|---:|
| LEAN | 2.225 / 63,4 | 2.263 / 84,3 | 2.229 / 57,0 | 2.156 / 83,5 |
| FAST | 1.929 / 57,4 | 2.123 / 88,8 | 2.179 / 55,2 | 2.117 / 77,0 |
| COHERENT | 1.900 / 46,9 | 1.995 / 79,7 | 2.060 / 45,9 | 2.037 / 75,1 |

Cifra adicional: Super Roc en Strix Halo, 2.171 tok/s de procesamiento de prompt sobre un prompt de 8.192 tokens (release 0.22.8, benchmark del motor) y 86,5 tok/s de generación en Lemonade (Super Roc 0.26.6, mediana de tres ejecuciones). El autor aclara que los tres ficheros de este repositorio no se han medido con Super Roc.

No hay resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- Los ficheros pesan 106,2 GB (LEAN), 113,9 GB (FAST) y 115,2 GB (COHERENT), en tres partes cada uno. El repositorio completo ocupa 408,2 GB.
- El destino anunciado es una APU Ryzen AI Max+ 395 / Strix Halo (gfx1151) con 128 GiB de RAM compartida; las mediciones se hicieron en un equipo de 128 GB y perfil de energía "performance", con unos 140 W para todo el chip bajo carga. Con un límite de potencia menor, el chip es más lento.
- No encaja en GPUs de consumo discretas estándar (24 GB o 48 GB) por tamaño del descriptor completo. No hay datos de VRAM para GPU discreta en la información disponible.
- Requiere ROCm y una compilación de `llama.cpp` que incluya `qwen4exp` y los tipos ROCmFP4. El `llama.cpp` estándar no carga estos ficheros. El fork indicado es `kingjones30/ROCmFPX`, con `cmake -DGGML_HIP=ON -DGPU_TARGETS=gfx1151 -DGGML_NATIVE=ON -DCMAKE_BUILD_TYPE=Release`, y hay que aplicar los parches incluidos (`qwen4exp-qsa-checkpoint-fix.patch` siempre; `qwen4exp-mtp-graph-fork.patch` para usar `--spec-type draft-mtp`).
- Alternativa de motor: Super Roc 0.27.3 o posterior, con `superroc serve`, que consume el `.recipe.json` de cada variante. El autor advierte que versiones anteriores a 0.22.6 podían calcular parte de un prompt incorrectamente si otro programa usaba la GPU a la vez; 0.22.7 añade fences de ordenación en los dos kernels que construyen las máscaras de selección de atención.
- Throughput de referencia: hasta 2.263 tok/s de prompt y 113,0 tok/s de generación (LEAN, prompt corto en código); 2.156 tok/s y 83,5 tok/s en código con 32K de contexto. La generación de código es habitualmente más rápida que la de prosa.
- `--context` es la longitud de chat en tokens: un valor menor reduce el consumo de memoria. Sin ese parámetro, el servidor reserva la longitud máxima que el modelo puede mantener.

## Comparativa con modelos similares

| Variante / modelo | Parámetros | Contexto | Velocidad (gen.) | Fidelidad | Licencia |
|---|---|---:|---:|---:|---|
| Qwen3.8-Flash-Next ROCmFP4 LEAN (3 partes) | 176.943.899.520 (totales) | 131.072 tokens en el ejemplo; más según el modelo | 113,0 tok/s (máx.) | 90,8 % | qwen-community-1.0 |
| Qwen3.8-Flash-Next ROCmFP5 FAST (3 partes) | 176.943.899.520 (totales) | 131.072 tokens en el ejemplo | 104,0 tok/s (máx.) | 92,7 % | qwen-community-1.0 |
| Qwen3.8-Flash-Next ROCmFP5 COHERENT (3 partes) | 176.943.899.520 (totales) | 131.072 tokens en el ejemplo | 96,0 tok/s (máx.) | 94,4 % | qwen-community-1.0 |

Alternativas externas de la misma categoría (mismo modelo en otro formato): la conversión de Unsloth `unsloth/Qwen3.8-Flash-Next-GGUF`, de la que procede el drafter MTP; y la cuantización `qwen4exp` que consume Super Roc mediante su propia model sheet con cifras de otros ficheros Flash-Next. Los datos concretos de rendimiento de esas alternativas no están disponibles en la información proporcionada.

## Limitaciones y advertencias
- No es un modelo entrenado desde cero: es un artefacto de cuantización con tipos de tensor propietarios. La fidelidad respecto al modelo original está medida y limitada: LEAN coincide con el siguiente token del modelo a precisión completa solo en el 90,8 % de los casos; FAST en el 92,7 % y COHERENT en el 94,4 %. En producción conviene asumir ese porcentaje como coste medible.
- Los ficheros no hechos para `llama.cpp` estándar: requieren un fork concreto con parches aplicados a mano antes de `cmake`. Sin `qwen4exp-qsa-checkpoint-fix.patch` aplicado, no se garantiza el funcionamiento.
- Las cifras de rendimiento provienen de un equipo concreto (Ryzen AI Max+ 395, 128 GB, perfil "performance", ~140 W), con prompts públicos de 3,2K a 46K tokens, una única petición simultánea y la caché de prompt vacía. No son extrapolables a cargas concurrentes ni a configuraciones de potencia menores.
- No se han publicado datos de sesgos, riesgo de alucinación, cobertura lingüística ni evaluaciones de seguridad del modelo base en la información disponible.
- La licencia `qwen-community-1.0` no es una licencia permisiva estándar; hay que revisar sus términos antes de cualquier uso comercial, y no se detallan las obligaciones concretas en la información proporcionada.
- El autor advierte de que los tres ficheros no se han medido en Super Roc; las cifras de Super Roc corresponden a otros ficheros de la familia Flash-Next.
- El tag `license:other` y el `license_name: qwen-community-1.0` aparecen de forma incoherente entre las etiquetas del Hub y los metadatos del README; conviene comprobar la licencia en el repositorio del modelo base.
- Algunos ficheros han sido actualizados tras su publicación (por ejemplo, el recipe de LEAN el 29 de diciembre de 2026, con 5-9 % de velocidad a cambio de mejor adherencia a herramientas); verifica siempre que usas la versión vigente del `.recipe.json`.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-ROCmFP4-STRIX_LEAN-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Fork de llama.cpp con ROCmFPX y `qwen4exp`: https://github.com/kingjones30/ROCmFPX
- ROCmFPX original: https://github.com/charlie12345/ROCmFPX
- Motor Super Roc: https://github.com/kingjones30/superroc
- Release Super Roc 0.27.3: https://github.com/kingjones30/superroc/releases/tag/v0.27.3
- Model sheet de Super Roc: https://github.com/kingjones30/superroc#models
- Conversión GGUF de Unsloth del modelo base: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Prompts usados para las mediciones: https://github.com/JohannesBertens/strix-benchmarks
