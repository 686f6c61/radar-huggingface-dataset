# botdevhq/Mistral-5-Nano-95B-MLX-48GB

## Resumen

Mistral-5-Nano-95B-MLX-48GB es una conversión cuantizada en formato MLX del modelo Mistral AI NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario botdevhq (bot.dev) el 18 de diciembre de 2026 y actualizada el 28 de diciembre del mismo año. El objetivo es específico: hacer caber un modelo de arquitectura Mixture-of-Experts (MoE) con 95.000 millones de parámetros totales y 7.000 millones activos en el working set de GPU estándar de 36 GiB de un Mac de 48 GB de memoria unificada, algo que la versión en precisión completa no permite.

La conversión conserva todos los expertos del modelo original, pero asigna más bits a los expertos que más sufren con la compresión. El resultado ocupa 37,03 GiB en disco, de los que 33,90 GiB se cargan para texto (el shard de visión, de 3,11 GiB, permanece descargado durante las conversaciones de solo texto). Según el autor, alcanza el 96,7 % de la fidelidad de los pesos originales de Mistral medida como probabilidad del siguiente token en 71.454 posiciones y 262.144 candidatos por posición.

Es relevante para desarrolladores que quieren ejecutar localmente un modelo MoE de gran escala en Apple Silicon, sin servidor externo, con soporte de contexto largo (128.000 tokens), decodificación especulativa automática de tres tokens (MTP-3) y una licencia de pesos abiertos que exige revisar las cláusulas 2 y 3 en determinados casos de uso comercial.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) derivada del base model `mistralai/NemoChonk-Nano-95B-A7B-Preview`; tipo de transformer no especificado en la información disponible |
| Parámetros totales | 95B (según el identificador y la model card) |
| Parámetros activos | 7B (según el identificador A7B) |
| Longitud de contexto | Hasta 128K tokens (131.072), verificado con dos slots de prefix cache en un Mac M4 Pro de 64 GB |
| Tipos de cuantización | Conversión MLX con asignación variable de bits por experto (más bits en los expertos más sensibles a la compresión); niveles exactos no disponibles |
| Idiomas soportados | 44 idiomas declarados: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiqueta `other`) |
| Formato de pesos | MLX (`safetensors`), shard de visión separado de 3,11 GiB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de tipo Mixture-of-Experts con 95B de parámetros totales y 7B activos por token, heredado de `mistralai/NemoChonk-Nano-95B-A7B-Preview`. El repositorio no documenta composición del dataset, número de tokens de entrenamiento, ni si hubo RLHF, DPO u otras etapas de ajuste por preferencias; tampoco se detalla el esquema de atención (lineal, completa o híbrida). Lo que sí se documenta es la innovación técnica principal de esta publicación: una cuantización selectiva que mantiene todos los expertos y reparte los bits de precisión según la sensibilidad de cada experto a la compresión, calibrada con 70 textos, 10 materias, 71.454 posiciones y el conjunto completo de 262.144 elecciones de token.

A nivel de decodificación, el runtime botdev-metal activa automáticamente MTP-3 (predicción de múltiples tokens, tres candidatos por paso) en chip M4 Pro, sin banderas adicionales. En dos prompts cortos de programación (Python y C++), el autor mide 37,3 tok/s de velocidad base frente a 46,8 tok/s con predicción especulativa de tres tokens. También se verificó una ventana de 128.000 tokens con dos slots de prefix cache: lectura de un prompt de 122,1K a 466,7 tok/s, escritura a 39,7 tok/s y 99,96 % de reutilización de caché en la consulta de seguimiento (0,65 s de tiempo hasta el primer token, 38,5 tok/s).

## Capacidades

- Generación de texto y conversación multi-turno con ventana de hasta 128.000 tokens.
- Razonamiento y matemáticas en prompts sin formato (remate de 46,9 tok/s en promedio sobre dos prompts de código y uno de matemáticas; 44,5 tok/s en formato chat).
- Generación de código Python y C++, con mediciones específicas del autor.
- Procesamiento de visión mediante un shard separado de 3,11 GiB que se carga bajo demanda.
- Soporte multilingüe en 44 idiomas (europeos, asiáticos, semíticos, indoarios y otros).
- Decodificación especulativa automática de tres tokens (MTP-3) en M4 Pro mediante el runtime botdev-metal.
- Uso de contexto largo con reutilización de caché de prefijos (dos slots, 99,96 % de reutilización medida).
- Soporte de tool calling, function calling y modo agente: no disponible en la información proporcionada.
- Modo razonamiento con etiquetas think o sistema de thinking: no disponible en la información proporcionada.

## Casos de uso

- Programación asistida local en un Mac de 48 GB: el modelo presenta código en Python y C++, y el MTP-3 automático mejora el throughput de 37,3 a 46,8 tok/s en prompts de código cortos, lo que permite usarlo como asistente de autocompletado y refactorización sin salir del equipo.
- Revisión de repositorios completos en contexto largo: con 128.000 tokens verificados y dos slots de prefix cache, se pueden cargar ficheros y diffs extensos y mantener consultas iterativas con reutilización del 99,96 % del prefijo, útil para auditorías y revisiones de código en local.
- Análisis de documentación multilingüe: con 44 idiomas declarados, el modelo puede resumir, traducir y extraer información de contratos técnicos o documentación en castellano, francés, alemán, japonés, coreano, árabe, hindi o vietnamita en un mismo pipeline.
- Despliegue en investigación sin GPU de datacenter: al caber en el working set de 36 GiB de GPU de un Mac de 48 GB (con un pico medido de 35,79 GiB en un Mac de 64 GB), permite experimentar con un MoE de 95B totales y 7B activos sin alquilar H100/A100.
- Escritura asistida de documentación técnica: la combinación de razonamiento multilingüe y prompts sin formato puede generar especificaciones, guías y fichas con 40-47 tok/s, suficiente para flujos interactivos.
- Prototipado de agentes de visión en local: el shard de visión de 3,11 GiB se carga solo cuando hace falta, de modo que un desarrollador puede arrancar primero el modo texto (33,90 GiB) y activar después la entrada de imágenes sin reconfigurar el entorno.
- Evaluación de cuantizaciones frente al modelo original: con el dato de 96,7 % de fidelidad de pérdida frente a los pesos de Mistral, este checkpoint sirve como referencia experimental para medir el impacto de la compresión selectiva por experto en tareas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor solo reporta fidelidad de cuantización y medidas de rendimiento motor:

| Métrica | Valor | Contexto |
|---|---|---|
| Fidelidad frente a pesos originales | 96,7 % de pérdida sin cuantizar | 70 textos, 10 materias, 71.454 posiciones, 262.144 candidatos |
| Lectura de prompt 4K | 561,4 tok/s (mediana de 561,4 / 561,2 / 561,4) | Mac M4 Pro de 64 GB, tres ejecuciones por CLI |
| Generación base en código | 37,3 tok/s | Prompts cortos de Python y C++ |
| Generación con MTP-3 | 46,8 tok/s (48,5 y 45,1 tok/s) | Mismos dos prompts de código |
| Prompts sin formato (2 código + 1 mate) | 46,9 tok/s | Mac M4 Pro de 64 GB |
| Prompts en formato chat | 44,5 tok/s | Mismos tres prompts |
| Conversación multi-turno de 32K | 47,1 tok/s | Ejecución de código |
| Lectura de prompt 122,1K | 466,7 tok/s | Contexto 128K, dos slots de prefix cache |
| Escritura en 128K | 39,7 tok/s | Misma prueba |
| Tiempo hasta primer token con caché | 0,65 s (38,5 tok/s) | Reutilización del 99,96 % |
| Memoria GPU en arranque | 34,72 GiB | Mac M4 Pro de 64 GB |
| Pico de memoria GPU | 35,79 GiB | Por debajo del límite de 36 GiB de un Mac de 48 GB |
| Pico adicional de memoria wired | 36,28 GiB | Mac M4 Pro de 64 GB |

## Requisitos de hardware

- VRAM/memoria unificada: 34,72 GiB en arranque y 35,79 GiB de pico medido en un Mac M4 Pro de 64 GB, con 36,28 GiB de pico adicional de memoria wired; el objetivo declarado es el working set de GPU de 36 GiB de un Mac de 48 GB, aunque el autor indica que no ha confirmado el encaje en un Mac físico de 48 GB.
- Almacenamiento: descarga de 37,03 GiB en disco; 33,90 GiB cargados en modo texto y 3,11 GiB adicionales para el shard de visión, que permanece descargado en chat de texto.
- GPU recomendadas: Apple Silicon (M4 Pro con 64 GB es la plataforma de todas las mediciones); GPU CUDA (A100, H100, RTX 4090) no son compatibles con este formato MLX.
- GPU de consumo: encaja en Mac de 48 GB y 64 GB de memoria unificada; no encaja en Mac de 32 GB ni inferiores, ni tampoco en GPUs de consumo con 24 GB.
- Despliegue: librería MLX y runtime botdev / botdev-metal; vLLM, llama.cpp, Ollama y TGI no están soportados por ser formatos distintos.
- Latencia y throughput: según las mediciones del autor, 37,3 tok/s base y 46,8 tok/s con MTP-3 en código, 44,5-47,1 tok/s en chat y multi-turno de 32K, 466,7 tok/s de lectura de prompt a 122,1K y 0,65 s de primer token con caché caliente.
- Contexto configurable por la aplicación según memoria libre y número de conversaciones abiertas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato/Plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| Mistral-5-Nano-95B-MLX-48GB (este) | 95B totales, 7B activos | 128K | MLX, Mac de 48 GB | mistral-5-ecosystem-open-weight-license | Conversión cuantizada del siguiente |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales, 7B activos | No disponible | Pesos originales de Mistral AI | Licencia del modelo base | Referencia de fidelidad: 96,7 % de pérdida; no cabe en 36 GiB de GPU estándar |
| Estándar Mistral 5 Nano 95B para Mac de 96 GB | 95B totales, 7B activos | 128K | MLX | mistral-5-ecosystem-open-weight-license | Divulgado en la model card por tamaño de máquina; fidelidad superior; requiere 96 GB |

No se dispone de más modelos comparables en la misma categoría en la información proporcionada. Los tres analizados comparten la misma base, de modo que la comparación real es de formato y fidelidad, no de arquitectura.

## Limitaciones y advertencias

- La fidelidad está documentada como 96,7 % de pérdida frente a los pesos originales de Mistral; el 3,3 % restante implica una degradación medible en las probabilidades de token y, potencialmente, en tareas exigentes de código o razonamiento. La evaluación se hizo con promedios agregados, no por tarea individual.
- El encaje en un Mac físico de 48 GB no está confirmado: el autor realizó todas las mediciones en un Mac M4 Pro de 64 GB y extrapoló al límite de 36 GiB de GPU de un Mac de 48 GB.
- El shard de visión de 3,11 GiB y las mediciones de texto sugieren que la modalidad visual no es el camino de rendimiento optimizado; no hay datos de rendimiento multimodal publicados.
- Riesgo de alucinación: no hay datos del modelo base ni del cuantizado en la información disponible; el comportamiento es el del base `mistralai/NemoChonk-Nano-95B-A7B-Preview`.
- Sesgos: no hay análisis de sesgos publicado en el repositorio; la cobertura de 44 idiomas no garantiza calidad homogénea fuera de los idiomas principales.
- Licencia: el modelo se publica bajo `mistral-5-ecosystem-open-weight-license`, y el autor remite a las secciones 2 y 3 del `LICENSE.md` para quienes ofrezcan el modelo como servicio o cuyos grupos superen los 1.000 millones de dólares de ingresos en 12 meses consecutivos, en cuyo caso puede requerirse una licencia separada de Mistral. Es obligatorio mantener la licencia y la atribución junto al modelo.
- Restricción de plataforma: la conversión es MLX y, por tanto, exclusiva de Apple Silicon; no existe variante GGUF ni CUDA en el repositorio.
- La ventana de 128.000 tokens está verificada con dos slots de prefix cache y sin swap en un Mac de 64 GB; contextos largos con multiple chats abiertos o en un Mac de 48 GB pueden no sostener las mismas cifras.
- El recuento de parámetros del repositorio figura como "alcance del recuento de parámetros sin verificar": hay que tomar los 95B/7B como cifras del identificador y de la model card, no como pesos medidos.

## Enlaces

- [Ficha de Hugging Face: botdevhq/Mistral-5-Nano-95B-MLX-48GB](https://huggingface.co/botdevhq/Mistral-5-Nano-95B-MLX-48GB)
- [Modelo base en Hugging Face: mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- [Guía de instalación de bot.dev en Mac](https://bot.dev/local)
- [Contacto de licencias de Mistral AI](https://mistral.ai/contact/)
- [LICENSE.md del repositorio](https://huggingface.co/botdevhq/Mistral-5-Nano-95B-MLX-48GB/blob/main/LICENSE.md)
