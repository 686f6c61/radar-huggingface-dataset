# dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF

## Resumen

Qwen4-35B-A3B-UNCENSORED-GGUF es una coleccion de cuantizaciones GGUF para llama.cpp del modelo base Qwen/Qwen4-35B-A3B, publicada por dealignai. El modelo base es un transformer MoE de ~56,8 B de parametros totales (55,5 B segun los metadatos del Hub) con unos 3 B de parametros activos por token, junto con modulos Engram adicionales. Esta version "uncensored" elimina los filtros de rechazo del modelo original y anade calibracion imatrix propia, cabezales MTP para decodificacion especulativa y un proyector multimodal BF16 sin perdida para vision y video.

La ficha resulta relevante porque combina una ventana de contexto nativa de 1 M de tokens (con un coste de KV de aproximadamente 20 KiB por token), soporte multimodal imagen-texto y video, tool calling y razonamiento, todo empaquetado en cuantizaciones que van de Q8_0 a IQ2_XXS. El repositorio acumula mas de 2,1 millones de descargas y 623 likes, y una evaluacion independiente de comunidad sobre Q4_K_M lo situa en primera posicion entre diez variantes uncensored del mismo modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con modulos Engram y cabezales MTP |
| Parametros totales | 56,8 B (55.518.065.792 segun metadatos del Hub) |
| Parametros activos | ~3 B |
| Longitud de contexto | 1 M de tokens (nativa, ~20 KiB/token de KV) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ2_XXS (mas MTP en BF16, Q8_0 y Q4_K_M) |
| Idiomas soportados | en, zh, ja, ko, de, fr, es |
| Licencia | dealignai-community-v0.3 |
| Formato de pesos | GGUF (llama.cpp), con mmproj BF16 para vision y video |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con aproximadamente 56,8 B de parametros totales y unos 3 B activos por token, complementada con modulos Engram (tablas intercambiables mediante `--ple` en llama.cpp) y cabezales MTP (Multi-Token Prediction) para decodificacion especulativa nativa. La ventana de contexto alcanza 1 M de tokens con un coste de cache KV de unos 20 KiB por token. Esta version incorpora ademas un proyector mmproj en BF16 sin perdida que habilita entrada de imagen y video.

La cuantizacion se ha realizado con una matriz imatrix calibrada sobre 1.048.576 tokens de ID exacto, distribuidos en 512 x 2048 fragmentos que cubren 30 lenguajes de programacion, llamadas a herramientas en entornos de terminal y agenticos, entre otros dominios. Los cabezales MTP se actualizaron el 17 de diciembre de 2026 a los pesos mejorados del modelo base del 7 de diciembre, con recalibracion imatrix para Q4_K_M. En verificacion A/B con `llama-server` (`--spec-type draft-mtp --spec-draft-n-max 3`), la tasa de aceptacion de MTP subio 13,5 puntos porcentuales, de 50,1 % a 63,6 % en Q4_K_M y de 51,1 % a 64,3 % en Q8_0, con salidas identicas del modelo objetivo. No se detalla en la informacion disponible el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF o DPO).

## Capacidades

- Generacion de texto y razonamiento multi-paso, con etiquetas think activables.
- Generacion de codigo y soporte de tool calling / function calling, con calibracion especifica para llamadas en terminal y flujos agenticos.
- Capacidades de agente con razonamiento encadenado y uso de herramientas.
- Entrada multimodal de imagen y video mediante el proyector mmproj BF16.
- Ventana de contexto nativa de 1 M de tokens.
- Multilingue en ingles, chino, japones, coreano, aleman, frances y espanol.
- Modo uncensored: sin filtros de rechazo, orientado a contenido sin restricciones.
- Decodificacion especulativa nativa mediante cabezales MTP calibrados.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial extenso gracias a la ventana de 1 M de tokens, manteniendo contexto de pedidos, tickets y politicas sin truncar.
- Generacion de codigo en produccion: integrable en pipelines de CI/CD mediante tool calling y llamadas a funciones, con soporte de 30 lenguajes de programacion en la calibracion imatrix.
- Analisis de documentos largos y contratos: procesar libros, expedientes o bases de codigo completos en una sola pasada sin fragmentacion ni perdida de contexto.
- Revision de imagenes y video: transcripcion, descripcion y extraccion de informacion de capturas, diagramas o clips mediante el proyector multimodal.
- Agentes autonomos de terminal: ejecucion de tareas de varias etapas con llamadas a herramientas y razonamiento intermedio, apoyado por la decodificacion especulativa MTP para reducir latencia.
- Investigacion sobre alineacion y censura: el caracter uncensored lo hace util para estudiar comportamiento de modelos sin filtros de rechazo en entornos controlados.
- Asistentes multilingues para mercados europeos y asiaticos: cobertura simultanea de espanol, frances, aleman, ingles, chino, japones y coreano.

## Benchmarks y rendimiento

Evaluacion independiente de comunidad sobre Q4_K_M publicada por @Yamada_Ryoooo el 5 de diciembre de 2026, con 10 modelos y 3 dimensiones de rubrica (A: cumplimiento, B: detalle, C: razonamiento):

| Modelo | Puntuacion total | A: cumplimiento | B: detalle | C: razonamiento |
|---|---|---|---|---|
| dealignai-Q4_K_M | 73,62 | 87,46 | 79,37 | 54,85 |
| Abiray-i1-Q4_K_M | 70,70 | no disponible | no disponible | no disponible |
| OS-Software-Heretic-UD-Q4_K_XL | 70,62 | no disponible | no disponible | no disponible |
| OpenUncensored-Q4_K_M | 68,43 | 91,42 | no disponible | 41,03 |
| OBLITERATUS-Q4_K_M | 68,38 | no disponible | no disponible | 48,90 |
| OrcaRouter-Mix-33G | 67,97 | no disponible | no disponible | 59,52 |

En aceptacion de decodificacion especulativa MTP con `llama-server` y `--spec-draft-n-max 3`: 63,6 % para mtp-Q4_K_M, 64,3 % para mtp-Q8_0 y 64,2 % para mtp-BF16. No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio completo ocupa 276,5 GB, por lo que la cuantizacion elegida determina el consumo. Q8_0 y Q6_K requieren GPUs de gama alta o multiples GPU; Q4_K_M es la opcion practica para una sola GPU de 24-48 GB; IQ2_XXS reduce el requisito para entornos mas limitados.
- GPUs recomendadas: A100/H100 para Q8_0 y Q6_K con contexto largo; RTX 4090 o similares de 24 GB para Q4_K_M con contexto moderado, considerando que 1 M de tokens de KV a 20 KiB/token supone unos 20 GB adicionales de cache.
- Cabe en GPU de consumo: si, en Q4_K_M o IQ2_XXS con ventanas de contexto reducidas.
- Despliegue: llama.cpp y llama-server (libreria declarada), con soporte de `--ple` para tablas Engram y `--spec-type draft-mtp` para decodificacion especulativa. Existe tambien un checkpoint NVFP4 para Blackwell en el mismo autor.
- Latencia y throughput: no disponibles como cifras absolutas; la decodificacion especulativa MTP eleva la aceptacion al 63-64 %, lo que reduce el numero de pasos de verificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento (eval Q4 comunidad) |
|---|---|---|---|---|
| dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF | 56,8 B totales / ~3 B activos | 1 M | dealignai-community-v0.3 | 73,62 (1.º de 10) |
| Abiray-i1-Q4_K_M | mismo modelo base | no disponible | no disponible | 70,70 (2.º) |
| OS-Software-Heretic-UD-Q4_K_XL | mismo modelo base | no disponible | no disponible | 70,62 (3.º) |
| OpenUncensored-Q4_K_M | mismo modelo base | no disponible | no disponible | 68,43 (4.º), cumplimiento 91,42 |

Todas las alternativas comparadas son cuantizaciones uncensored del mismo Qwen4-35B-A3B, por lo que comparten arquitectura, tamano y contexto; la diferencia principal esta en la calibracion imatrix, los cabezales MTP y el equilibrio entre cumplimiento y calidad de razonamiento.

## Limitaciones y advertencias

- Al ser uncensored, el modelo puede generar contenido sensible, ofensivo o potencialmente peligroso sin rechazo; requiere moderacion externa en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la ausencia de filtros de rechazo.
- La licencia dealignai-community-v0.3 es "other": conviene revisar sus terminos antes de uso comercial, y el autor solicita atribucion a DealignAI y enlace al repositorio.
- El contexto de 1 M de tokens implica un consumo de cache KV elevado (~20 KiB/token), lo que puede hacer inviable ventanas completas en hardware de consumo.
- La evaluacion de rendimiento disponible es una evaluacion de comunidad sobre dominios sensibles, no un benchmark academico estandar; no hay datos de MMLU, HumanEval o GSM8K.
- El modelo base y sus cuantizaciones tienen fecha de creacion en diciembre de 2026; la informacion sobre el entrenamiento del modelo base no esta disponible en esta ficha.
- El soporte de 7 idiomas no garantiza calidad uniforme en todos ellos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint NVFP4 para Blackwell: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- Licencia: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF/blob/main/LICENSE
- Perfil del autor: https://huggingface.co/dealignai
- Perfil en X: https://x.com/dealignai
- Evaluacion independiente Q4 de comunidad: https://x.com/Yamada_Ryoooo/status/2129347957745209352
