# mlboydaisuke/Ministral-3-3B-Instruct-2512-LiteRT

## Resumen

Ministral-3-3B-Instruct-2512-LiteRT es una conversión del modelo Ministral-3-3B-Instruct-2512 de Mistral AI al formato LiteRT-LM (`.litertlm`) para inferencia en dispositivo (on-device) mediante el runtime LiteRT-LM de Google AI Edge. La conversión la firma el usuario mlboydaisuke y mantiene la licencia Apache-2.0 del modelo base. El objetivo es ejecutar un modelo instruct de 3B parámetros completamente en local, en móviles Android, iPhone y equipos de sobremesa, sin depender de servidores ni de conexión a internet.

La conversión es solo de texto: se conserva el decodificador de texto de Ministral-3 y se descarta la torre de visión Pixtral del modelo original. Los pesos se cuantizan a int4 por bloques (bloque de 32, simétrico, con recorte OCTAV) y el embedding y el lm_head quedan atados a INT8. El bundle resultante ocupa aproximadamente 2,3 GB y lleva incorporados el tokenizador y la plantilla de prompt nativa de Mistral (`[INST] … [/INST]`, token de parada `</s>`), de modo que no hacen falta ficheros auxiliares.

Es relevante ahora porque demuestra que un modelo instruct de 3B con contexto de 4096 tokens puede correr a velocidad interactiva en hardware de consumo: unos 17,6 tok/s en un iPhone 17 Pro con GPU Metal y unos 80 tok/s en un Mac con M4 Max en modo greedy. Para desarrolladores que quieren prototipar asistentes locales o integrar IA generativa en apps móviles sin nube, es una vía directa y con licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (decodificador de texto de Ministral-3; sin torre de vision) |
| Parametros totales | 3B (modelo base) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens (KV cache) |
| Tipos de cuantizacion | int4 por bloques (bloque 32, simetrico, recorte OCTAV); embedding y lm_head atados a INT8; computo entero |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (bundle LiteRT-LM de ~2,3 GB) |

## Arquitectura y entrenamiento

El modelo base es Ministral-3-3B-Instruct-2512 de Mistral AI, un transformer decoder-only denso de 3B parámetros entrenado por Mistral con datos no especificados en la información disponible. No se detalla en la model card el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, por lo que esos datos deben consultarse en la model card del modelo original.

La innovación de esta conversión es el pipeline de cuantización y empaquetado para LiteRT-LM. Los pesos se cuantizan a int4 con granularidad de bloque 32, simétrica, aplicando recorte OCTAV para reducir el error de cuantización; el embedding y el lm_head, que son sensibles, se mantienen en INT8 y atados. El embedding se externaliza para que cada sección del bundle quede por debajo de 2 GiB y pueda cargarse en iOS. El bundle incorpora tokenizador, plantilla de chat y metadatos del ejecutor. El modelo es de respuesta directa (sin etiquetas think) y termina limpiamente en `</s>`.

## Capacidades

- Generación de texto e instrucciones de un solo turno y multiturno, con plantilla de chat nativa de Mistral.
- Razonamiento aritmético y matemático de tipo chain-of-thought (el autor reporta paridad con el modelo en bf16 en GSM8K).
- Generación de código y respuesta a preguntas técnicas.
- Inferencia completamente local en dispositivo, sin red.
- Soporte de backend GPU (Metal en iOS/macOS, ML Drift en Android) y backend CPU.
- Servidor local compatible con la API de OpenAI mediante `litert-lm serve`.
- Sin capacidades de visión: la torre Pixtral del modelo base se ha eliminado en esta conversión.
- Sin modo thinking explícito (modelo de respuesta directa).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de chat dentro de apps móviles: el bundle `.litertlm` se importa directamente en Google AI Edge Gallery o se embebe con la API Kotlin de LiteRT-LM, permitiendo un asistente conversacional que funciona sin conexión y sin coste de inferencia en servidor.
- Procesamiento de texto en el dispositivo por privacidad: resúmenes, reescritura o clasificación de notas y documentos locales sin que los datos salgan del teléfono, aprovechando la inferencia entera en GPU Metal o ML Drift.
- Prototipado rápido de funciones de IA en Android e iOS: el formato `.litertlm` con tokenizador y plantilla incluidos reduce la integración a cargar un fichero y elegir backend, útil para validar ideas antes de invertir en infraestructura en la nube.
- Servidor local compatible con OpenAI para desarrollo: `litert-lm serve` expone una API compatible con OpenAI en macOS, Linux o Windows, lo que permite probar aplicaciones que usan el SDK de OpenAI contra un modelo local de 3B sin modificar el código cliente.
- Razonamiento matemático y educativo en dispositivo: la paridad reportada en GSM8K (89,0% en bf16 de referencia) lo hace adecuado para tutores o calculadoras explicadas que funcionan en un portátil o un móvil.
- Automatización de tareas de texto en equipos de sobremesa con Apple Silicon: a ~80 tok/s en un M4 Max, sirve para generar borradores, respuestas de correo o documentación técnica en local con latencia baja.
- Evaluación comparativa de cuantizaciones: al incluir el modelo base y los datos de paridad GSM8K, es útil como referencia para estudiar el impacto de la cuantización int4 por bloques en modelos de 3B.

## Benchmarks y rendimiento

| Benchmark / metrica | Resultado |
|---|---|
| GSM8K (n=100, greedy, 0-shot chain-of-thought) — bf16 de referencia | 89,0% |
| GSM8K (n=100, greedy, 0-shot chain-of-thought) — esta cuantizacion int4 | dato truncado en la informacion disponible |
| Velocidad de decodificacion en iPhone 17 Pro (GPU Metal) | ~17,6 tok/s (carga en 7,6 s) |
| Velocidad de decodificacion en Mac M4 Max (greedy) | ~80 tok/s |

No se han publicado en la información disponible resultados de MMLU, HumanEval ni otros benchmarks del modelo base.

## Requisitos de hardware

- VRAM/RAM estimada: el bundle pesa ~2,3 GB; en Android con GPU se necesita aproximadamente el doble (~4,6 GB) por la caché de pesos de ML Drift, por lo que el backend GPU solo se ofrece en dispositivos de ~12 GB o más.
- En un móvil de 8 GB (por ejemplo, Pixel 8a) solo está disponible el backend CPU y hay que liberar RAM antes de cargar (reiniciar o cerrar apps hasta ~4 GB libres) para evitar que el proceso muera por OOM.
- GPU de escritorio: funciona en Apple Silicon (M4 Max reportado a ~80 tok/s) y en macOS/Linux/Windows mediante el CLI de LiteRT-LM; no se especifican requisitos para GPUs NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en equipos con suficiente memoria unificada o VRAM (el modelo ocupa ~2,3 GB en disco y algo más en memoria durante la inferencia).
- Opciones de despliegue: runtime LiteRT-LM (`litert_lm_main` con `--backend gpu` o CPU), CLI `litert-lm` (`run`, `serve`), API Kotlin `com.google.ai.edge.litertlm:litertlm-android` y la app Google AI Edge Gallery (v1.0.16+ importa desde Hugging Face; 1.0.15+ admite `.litertlm`).
- Latencia: carga de 7,6 s en iPhone 17 Pro; decodificación de ~17,6 tok/s en iPhone 17 Pro y ~80 tok/s en Mac M4 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ministral-3-3B-Instruct-2512-LiteRT (este) | 3B | 4096 | `.litertlm` int4 | Apache-2.0 | Solo texto; optimizado para on-device; ~17,6 tok/s en iPhone 17 Pro |
| mistralai/Ministral-3-3B-Instruct-2512 | 3B | no disponible | safetensors (bf16) | Apache-2.0 | Modelo base original, con torre de vision Pixtral; referencia GSM8K 89,0% |
| Qwen3-1.7B (`.litertlm`) | 1,7B | no disponible | `.litertlm` | no disponible | Alternativa mas ligera recomendada por el autor para moviles de 8 GB; puede usar GPU |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión solo de texto: se ha eliminado la torre de visión Pixtral, por lo que no procesa imágenes.
- El contexto efectivo está limitado a 4096 tokens de KV cache, inferior al del modelo base si este soporta ventanas mayores.
- El modelo es de respuesta directa, sin etiquetas think; no se debe esperar razonamiento explícito extendido.
- Riesgo de alucinación inherente a un modelo de 3B: no es adecuado para tareas que exijan alta precisión factual sin verificación.
- En Android con GPU, el consumo de memoria es aproximadamente el doble del tamaño del modelo; en dispositivos de 8 GB solo funciona en CPU y puede requerir liberar RAM manualmente.
- El CLI `litert-lm` (versiones 0.14.0 a 0.19.2) puede importar descargas incompletas desde la caché de Hugging Face sin comprobar el tamaño, provocando errores de bus o de fichero; hay que borrar la caché y reimportar.
- Si se importó el modelo antes del 2026-09-21 (17:16 UTC), la copia local corresponde a la versión anterior del fichero; hay que eliminar la caché y volver a importar.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar la model card del modelo base de Mistral para condiciones adicionales de uso aceptable.
- No se especifican los idiomas soportados; el rendimiento en castellano no está documentado.
- El modelo tiene pocas descargas (61) y un solo like en el momento de la consulta, por lo que su validación por la comunidad es limitada.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/mlboydaisuke/Ministral-3-3B-Instruct-2512-LiteRT
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Repositorio LiteRT-LM (Google AI Edge): https://github.com/google-ai-edge/LiteRT-LM
- App Google AI Edge Gallery: https://github.com/google-ai-edge/gallery
- Releases de Google AI Edge Gallery: https://github.com/google-ai-edge/gallery/releases
- Guía de importación de modelos locales: https://github.com/google-ai-edge/gallery/wiki/6.-Importing-Local-Models-(optional)
- API Kotlin de LiteRT-LM (primeros pasos): https://github.com/google-ai-edge/LiteRT-LM/blob/main/docs/api/kotlin/getting_started.md
