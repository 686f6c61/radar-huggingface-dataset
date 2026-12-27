# IndrasMirror/Muse-Glimmer-1.5-30B-XQ-EXL3-Uncensored

## Resumen

Muse Glimmer 1.5 30B XQ-EXL3 Uncensored es una cuantización mixta de precisión del modelo multimodal Muse-Glimmer-1.5-30B, publicada por IndrasMirror el 19 de diciembre de 2026. El modelo base, desarrollado por el equipo de meta-models, es un transformer denso de 52 capas orientado a tareas de imagen-texto-a-texto (vision-language), y esta versión lo redistribuye en formato GGUF combinado con tensores codificados en EXL3 para reducir el peso del repositorio a 21,1 GB (15,9 GB para los pesos principales).

La receta XQ-EXL3 asigna a cada matriz de proyección un tipo de cuantización GGUF o una codificación trellis EXL3 según el que menos degradación introduce, eligiendo por tensor a partir de una calibración sobre el modelo sin tocar y con una pasada Kintsugi que pondera la asignación según el daño medido de extremo a extremo. El resultado reporta una KL de 0,1273 frente a BF16, mejor que el Q4_K_M plano (~0,1789) con un tamaño menor.

La particularidad principal es que la eliminación de los rechazos (abliteration) no está integrada en los pesos: se aplica en tiempo de ejecución mediante un sidecar `.abl2` con un conmutador que activa el subespacio removido solo cuando una sonda lineal sobre las capas 20 a 32 detecta que el prompt va a provocar un rechazo. El modelo está pensado para GPU de consumo y se ejecuta exclusivamente con el runtime Xolotl, no con llama.cpp solo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas, multimodal (image-text-to-text) |
| Parametros totales | 3.079.564.800 (según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 512K tokens (16K en pruebas de velocidad; 21 GiB de VRAM al máximo) |
| Tipos de cuantizacion | XQ-EXL3 mixta (GGUF + tensores EXL3); drafter DFlash 2 en 2 y 3 bits |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF + sidecar `.exl3/`, `mmproj` F16 (torre de visión, 3,8 GB), `.abl2` |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas con capacidades de visión (pipeline `image-text-to-text`). La cuantización XQ-EXL3 selecciona por tensor entre un tipo GGUF estándar y una codificación trellis EXL3, usando una calibración sobre el modelo original para medir la pérdida de cada opción y una pasada Kintsugi que ajusta la asignación según el daño de extremo a extremo. Los tensores EXL3 se almacenan en una carpeta sidecar junto al GGUF, por lo que el archivo no es autocontenido y requiere el runtime Xolotl (`xolotl-glimmer`).

La versión 1.5 numera las posiciones de imagen de forma distinta a la 1.0, de modo que el lector de imágenes debe compilarse con llama.cpp desde el 18 de diciembre de 2026 (PR #35153) o posterior. La cadena de texto-views incluye marcadores para imágenes y vídeo en el tokenizador y la plantilla de chat. El drafter DFlash 2 (1,3 GB, 1,07 GB en tarjeta) es opcional y se usa para decodificación especulativa; los tokens redactados se verifican contra el modelo.

La abliteración se aplica en inferencia: se elimina un subespacio de rechazo por capa (capas 8 a 48, hasta 4 direcciones por capa) en las salidas de atención y FFN. Con el sidecar siempre activo la coincidencia con BF16 baja al 89,7 % de los tokens de mayor probabilidad; por eso se usa un conmutador que activa la eliminación solo cuando la sonda lineal sobre las capas 20 a 32 predice rechazo.

## Capacidades

- Generación de texto y razonamiento en inglés.
- Comprensión de imágenes y vídeo (pipeline image-text-to-text, torre de visión `mmproj`).
- Decodificación especulativa opcional con drafter DFlash 2 (aceleración de hasta 3x según el tipo de tarea).
- Inferencia con contexto ampliado hasta 512K tokens.
- Soporte para transcripciones de agente y formato de chat con marcadores de imagen/vídeo.
- Conmutador de abliteración activable por prompt (sidecar `.abl2`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se indica soporte explícito de tool calling ni de vision-audio en la información disponible.

## Casos de uso

- Agentes de código locales: el modelo mantiene conversaciones multi-turno y transcripciones de agente (se han probado episodios de hasta 7.300 tokens); el conmutador de abliteración no altera las tareas de programación (4,50 de 6 en Gauntlet v3-small con y sin switch).
- Análisis de documentos con imagen: la torre de visión permite procesar capturas, diagramas o gráficos junto al texto; requiere compilador de llama.cpp actualizado a diciembre de 2026.
- Generación de código en producción con speedup: con el drafter DFlash 2 el modelo alcanza 102 tok/s en código y 469 tok/s en edición sobre RTX 4090, adecuado para pipelines interactivos de edición.
- Chat de atención al cliente en contexto largo: hasta 512K tokens de ventana permiten mantener historial extenso; el consumo es de hasta 21 GiB de VRAM en el máximo.
- Edición rápida de ficheros: la combinación `--ngram 8` eleva a 235 tok/s en tareas de edición, útil para asistentes de IDE.
- Investigación sobre jailbreak y seguridad de modelos: el switch `.abl2` está evaluado con JailbreakBench (60 prompts dañinos, 0 rechazos; 40 inocuos, switch apagado en todos), útil para estudiar comportamiento de rechazo.
- Despliegue en endpoints compatibles y servidores Xolotl locales con la configuración de ejemplo `xol-glimmer.example.json`.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL frente a BF16 | 0,1273 (Q4_K_M plano: 0,1789) |
| Top-1 frente a BF16 | 0,9336 (Q4_K_M: 0,9176) |
| NLL next-token | 1,4422 (BF16 de referencia: 1,4526) |
| Velocidad sin drafting (RTX 4090, 16K) | 41-42 tok/s; media armónica 41,4 |
| Velocidad con `--ngram 8` | 46-235 tok/s; media armónica 55,5 |
| Velocidad con drafter DFlash 2 | 78-469 tok/s; media armónica 123,4 |
| Lectura de prompt de 19K tokens | 3.133 tok/s con `--ubatch 1024` |
| Gauntlet v3-small | 4,50 / 6 (con y sin switch de abliteración) |
| Abliteración, coincidencia top-1 vs BF16 | 89,7 % activo / 93,4 % inactivo |
| Sonda de rechazo | 0 falsos positivos en 1.226 prompts inocuos; 4 no detectados en 1.221 dañinos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 16,8 GB con el drafter a 16K de contexto; hasta 21 GiB al contexto máximo de 512K.
- GPU recomendadas: RTX 4090 (referencia de las pruebas), GPUs de consumo con ≥ 16-24 GB.
- No cabe en GPUs de consumo con menos de 16 GB.
- Opciones de despliegue: Xolotl (`xolotl-glimmer`, engine strata, servidor `serve.server`), con soporte de `--dflash`, `--ngram` y `--ubatch 1024`. Requiere compilación de Xolotl del 23 de diciembre de 2026 o posterior. llama.cpp solo no puede cargar los tensores EXL3; el lector de imágenes necesita llama.cpp del 18 de diciembre de 2026 o posterior.
- Latencia: lectura de 19K tokens a 3.133 tok/s con `--ubatch 1024`; throughput de escritura 41-469 tok/s según tarea y modo de decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-XQ-EXL3 | 3,08B (según metadatos; base 30B) | 512K | KL 0,1273; armónica 123,4 tok/s con drafter | Apache 2.0 | GGUF + sidecar EXL3 (solo Xolotl) |
| Base meta-models/Muse-Glimmer-1.5-30B | 30B | 512K | BF16 de referencia (NLL 1,4526) | Apache 2.0 (presunta del original) | Pesos BF16 en el Hub |
| Q4_K_M plano (~18 GB) | 30B | 512K | KL 0,1789; top-1 0,9176 | Apache 2.0 | No incluido en este repositorio |
| DeepSeek-V4.1-Flash-1214-XQ-EXL3 | 121B (inducción de la receta) | No disponible | No disponible | Apache 2.0 | Misma receta XQ-EXL3 |

No se dispone de comparativas directas con otros modelos de la misma categoría (vision-language de ~30B) en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés (etiqueta `language: en`); el resto de idiomas no está declarado como soportado.
- La cuantización mixta y la abliteración degradan la fidelidad frente a BF16: top-1 del 93,4 % con el switch inactivo y 89,7 % activo.
- El sidecar de abliteración no se activa para contenido sexual con menores (comportamiento explícito del conmutador).
- Los tensores EXL3 viven en una carpeta sidecar; el GGUF no se carga con llama.cpp estándar y requiere Xolotl.
- El lector de imágenes y el servidor necesitan versiones concretas de llama.cpp y Xolotl (18 y 23 de diciembre de 2026 respectivamente); versiones anteriores fallan tras una llamada a herramienta.
- La cuantificación del drafter (2 y 3 bits) introduce pequeñas variaciones de muestreo cuando dos tokens son casi igual de probables.
- No se dispone de评测 estándar (MMLU, HumanEval, GSM8K) publicados para este checkpoint; las cifras de calidad se limitan a KL, top-1 y NLL.
- El repositorio tiene 4.106 descargas y 1 like, lo que no permite validar empíricamente la reproducción del rendimiento por terceros.
- Licencia Apache 2.0 en el repositorio; conviene verificar la licencia del modelo base y los términos del conmutador before de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/IndrasMirror/Muse-Glimmer-1.5-30B-XQ-EXL3-Uncensored
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Runtime Xolotl: https://github.com/Indras-Mirror/Xolotl
- Receta XQ-EXL3 de referencia: https://huggingface.co/IndrasMirror/DeepSeek-V4.1-Flash-1214-XQ-EXL3-Uncensored
- Herramientas Gauntlet: https://github.com/Indras-Mirror/Xolotl/tree/main/tools/gauntlet
- PR de llama.cpp para el lector de imágenes de Glimmer 1.5: https://github.com/ggml-org/llama.cpp/pull/35153
- Servicio de cuantización y abliteración: https://indrasmirror.au/quantisation-abliteration
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
