# eliehabib/kinglet-2b-localscribe-q8

## Resumen

Kinglet-2B (Action, Q8_0 GGUF) es una exportación cuantizada en formato GGUF del modelo base LiquidAI/d1-2B, sobre el que se ha fusionado algebraicamente un adaptador LoRA de acción (sahilmahendrakar/Kinglet-2B, rango 16, alpha 32, 153 módulos LoRA del tronco de lenguaje). El resultado es un modelo de aproximadamente 1.728 millones de parámetros, orientado a la coincidencia de comandos en inglés natural dentro de la aplicación Local Scribe, en su sección Settings → Labs → Act, sobre Macs con Apple Silicon mediante `llama.cpp` (build b13638, soporte `lfm3`).

El modelo está pensado como un decision model conversacional de ámbito reducido: interpretar instrucciones en inglés y mapearlas a acciones dentro de la aplicación, no como un asistente generalista. Su relevancia actual radica en que demuestra un flujo reproducible de adaptación de un modelo pequeño (LiquidAI/d1-2B) con LoRA y su posterior conversión a GGUF Q8_0 para inferencia totalmente local en hardware de consumo Apple, con un único fichero de 1,84 GB.

La distribución se realiza bajo la LFM Open License v1.0, que permite uso comercial a personas y entidades con ingresos anuales inferiores a 10 millones de dólares. El modelo solo declara soporte de inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/d1-2B; el export usa `lfm3` en llama.cpp) |
| Parametros totales | 1.728.801.600 (~1,73 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (fichero GGUF de 1.846.247.680 bytes) |
| Idiomas soportados | en (ingles) |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | GGUF (Q8_0); export intermedio F16 via `convert_hf_to_gguf.py` |

## Arquitectura y entrenamiento

No se dispone de detalles de la arquitectura interna del modelo base LiquidAI/d1-2B en la información proporcionada: no se especifica si es un transformer denso, un modelo híbrido o de estado espacial, ni el número de capas, dimensiones o mecanismo de atención. El export se etiqueta con `lfm3`, lo que indica que `llama.cpp` lo procesa con el soporte de la familia LFM3.

El proceso de construcción sí está documentado: se parte de LiquidAI/d1-2B (commit `8d1a2371d74692795ed438fef5c425f2978c80f0`), se fusiona algebraicamente el adaptador LoRA de acción `sahilmahendrakar/Kinglet-2B` (commit `e372a5465c8f4fe39a48f9029d8c78930e30c6b9`, rango 16, alpha 32, 153 módulos LoRA del tronco de lenguaje) sobre los pesos BF16, y después se convierte a F16 con `convert_hf_to_gguf.py` y se cuantiza a Q8_0 con `llama-quantize`. Todo el pipeline es reproducible mediante el script `tools/export_kinglet_gguf.py` de Local Scribe. No se informa del número de tokens de entrenamiento, la composición del dataset ni de si hubo RLHF o DPO.

## Capacidades

- Coincidencia de comandos en inglés natural para la función Act de Local Scribe: interpreta instrucciones del usuario y las asigna a acciones de la aplicación.
- Modelo de decisión conversacional (`decision-model`, `conversational`): clasificación y selección de acciones más que generación abierta de texto largo.
- Inferencia local en Apple Silicon mediante Metal y `llama.cpp`.
- Compatible con endpoints (`endpoints_compatible` en los metadatos del Hub).
- Soporte multilingüe: únicamente inglés declarado.
- No se documentan capacidades de generación de código, matemáticas, visión, audio, tool calling ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Coincidencia de comandos en Local Scribe Act: el modelo recibe una frase en inglés del usuario y decide qué acción de la aplicación corresponde ejecutar; es su caso de uso principal y el motivo de la existencia del export.
- Automatización de escritorio en Mac con Apple Silicon: al ejecutarse con `llama.cpp` sobre Metal, permite clasificar intenciones sin conexión a red ni envío de datos a servicios externos.
- Enrutado de intenciones en asistentes locales: puede actuar como primer clasificador que decide a qué módulo o herramienta derivar una petición, dado su tamaño reducido (1,73 B) y su perfil de modelo de decisión.
- Prototipado de aplicaciones de voz a acción: combinado con un motor de transcripción local, se usa para convertir transcripciones en comandos ejecutables dentro de un flujo de escritorio.
- Evaluación de pipelines de adaptación LoRA + GGUF: sirve como ejemplo reproducible (script de export, commits fijados, hash del fichero) para equipos que quieran replicar el proceso con otros adaptadores sobre LiquidAI/d1-2B.
- Despliegue en entornos con requisitos de privacidad: al ser un fichero GGUF único de 1,84 GB ejecutable en local, encaja en escenarios donde no se permite sacar datos del dispositivo.
- Integración vía API compatible con endpoints: los metadatos indican `endpoints_compatible`, por lo que puede servirse desde un endpoint HTTP local para que otras aplicaciones del sistema consuman la clasificación de acciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada para inferencia: el fichero Q8_0 ocupa 1.846.247.680 bytes (~1,72 GiB); con overhead de contexto y buffers de `llama.cpp`, se puede estimar un uso en torno a 2-2,5 GB de memoria unificada, aunque no se publican cifras oficiales.
- GPU recomendadas: el export está orientado explícitamente a Apple Silicon con Metal; no se documentan GPUs NVIDIA ni AMD.
- GPU de consumo: por tamaño, cabría en GPUs de consumo con 4 GB o más de VRAM, pero el autor solo valida el camino Apple Silicon + Metal.
- Opciones de despliegue: `llama.cpp` build b13638 con soporte `lfm3` (ruta oficial documentada); no se mencionan vLLM, Ollama, TGI ni otros servidores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Kinglet-2B Action Q8_0 (este) | ~1,73 B | no disponible | GGUF Q8_0 | LFM Open License v1.0 (comercial < 10 M USD) | Base LiquidAI/d1-2B + LoRA de accion; solo ingles; orientado a Apple Silicon |
| LiquidAI/d1-2B | ~2 B (según nombre) | no disponible | safetensors (modelo base) | no disponible en la informacion | Modelo base sin el adaptador de accion |
| sahilmahendrakar/Kinglet-2B | no disponible | no disponible | adaptador LoRA (rango 16, alpha 32) | no disponible en la informacion | Adaptador de accion, no un modelo autonomo |

No se dispone de datos de rendimiento ni de contexto para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Ámbito muy restringido: es un modelo de decisión para comandos en inglés dentro de Local Scribe; no debe esperarse calidad de asistente generalista.
- Solo inglés declarado; cualquier uso en otro idioma queda fuera de lo soportado.
- No se documentan sesgos conocidos, pero tampoco se ha publicado ninguna evaluación de sesgo o seguridad.
- Riesgo de alucinación en la selección de acciones: al tratarse de un clasificador de intenciones, puede asignar una acción incorrecta ante frases ambiguas; no hay datos de precisión publicados.
- Longitud de contexto no disponible, lo que impide planificar usos con prompts largos.
- Licencia: LFM Open License v1.0 permite uso comercial solo a personas y entidades con ingresos anuales inferiores a 10 millones de dólares (Sección 5); por encima de ese umbral se requiere licencia adicional.
- Dependencia de una versión concreta de `llama.cpp` (b13638) con soporte `lfm3`; versiones antiguas pueden no cargar el modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (23 de diciembre de 2026): no hay evidencia de uso en producción por terceros.
- Integridad verificable: hash SHA-256 `d56e57464700cf2ccc28b573d1e8e599c37577285fb9fbcbb39b84a744fc3eef` para `kinglet-2B-Q8_0.gguf`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eliehabib/kinglet-2b-localscribe-q8
- Modelo base LiquidAI/d1-2B: https://huggingface.co/LiquidAI/d1-2B
- Adaptador LoRA sahilmahendrakar/Kinglet-2B: https://huggingface.co/sahilmahendrakar/Kinglet-2B
- Licencia LFM Open License v1.0: fichero `LICENSE` incluido en el repositorio del modelo
- `llama.cpp` (build b13638, soporte `lfm3`): no se proporciona enlace en la información disponible
