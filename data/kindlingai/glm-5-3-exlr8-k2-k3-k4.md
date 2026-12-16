# kindlingai/glm-5.3-exlr8-k2-k3-k4

## Resumen

GLM-5.3 exlr8 (K2/K3/K4) es una cuantización de GLM-5.3, un modelo MoE de 744.000 millones de parámetros desarrollado por Z.ai (zai-org), publicada por kindlingai en el formato propietario exlr8. El checkpoint almacena cada experto enrutado a tres anchos distintos (K2, K3 y K4) dentro de un codebook trellis `mul1`, de modo que un perfil de anchos decide en tiempo de carga qué versión usa cada experto. Está pensado para servir el modelo en dispositivos de memoria unificada de clase NVIDIA GB10 con tamaños de tensor-parallel entre 3 y 7.

La relevancia de esta ficha radica en que demuestra una vía práctica para ejecutar un MoE de 744B en hardware de consumo o estación de trabajo (GB10), algo inviable en BF16. La versión 1.0 re-codifica el núcleo denso de las capas 0-77 a trellis K6 con GPTQ, almacena `kv_b_proj` en `int8 g64` y re-codifica los expertos K4 de las capas 43-67 en el codebook `pmul1x`, con mejoras medidas de KL de entre el 0,6 % y el 10,6 % según el perfil.

La licencia es `glm-5.3` (etiquetada como `other`), y los componentes auxiliares (torre de visión y drafter especulativo) se distribuyen por separado bajo CC BY-NC-ND 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención DSA (glm_moe_dsa); 256 expertos enrutados x 75 capas MoE más capa MTP 78 y capas densas 0-2 |
| Parametros totales | 744.000 millones (744B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | exlr8 (trellis K2/K3/K4 por experto, codebooks `mul1` y `pmul1x`); núcleo denso en trellis K6 `mul1-f16`; `kv_b_proj` en `int8 g64`; perfiles de anchos `bit200`, `bit225`, `bit227`, `bit280`, `bit322`, `bit387` y variantes ajustadas `qh280`, `qh322`, `qh387` |
| Idiomas soportados | no disponibles (la evaluación de KL cubre reasoning, prosa, código, coding agéntico, chino, structured y otros idiomas) |
| Licencia | glm-5.3 (`other`); sidecars bajo CC BY-NC-ND 4.0 |
| Formato de pesos | exlr8 (`exlr8-v4` metadata), con manifiestos safetensors para los perfiles ajustados; requiere el motor `kindlingai/tessera` >= v0.7.0 |

## Arquitectura y entrenamiento

GLM-5.3 es un transformer de mezcla de expertos con atención DSA, 256 expertos enrutados distribuidos en 75 capas MoE, una capa MTP (multi-token prediction) en la posición 78 y capas densas en las posiciones 0-2. El checkpoint base es `zai-org/GLM-5.3-BF16`; los datos de entrenamiento (tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

La innovación técnica de esta publicación es el formato exlr8: codificación trellis con un codebook `mul1`, redondeo E4M3 obligatorio en todos los loaders y un layout de ficheros con identificadores de conjunto de pesos. Cada experto enrutado se guarda a tres anchos (K2, K3, K4) y el perfil elegido determina cuál se carga. La versión 1.0 añade GPTQ sobre el Hessian de entrada para el núcleo denso y `kv_b_proj`, y un codebook `pmul1x` para los expertos K4 de las capas 43-67. Los perfiles ajustados (`qh280`, `qh322`, `qh387`) son manifiestos safetensors que sustituyen normas por capa y vectores de escala de expertos tras verificar checksums, sin añadir bytes a los pesos.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, `conversational`).
- Razonamiento multi-paso y modo de razonamiento explícito: las métricas de la model card separan "reasoning" del resto de categorías.
- Generación de código y coding agéntico, evaluados de forma independiente en la tabla de KL.
- Soporte multilingüe, con chino y "otros idiomas" medidos por separado.
- Salida estructurada (categoría "structured" en la evaluación).
- Capacidades multimodales mediante el sidecar `kindlingai/glm-5.3-vision` (torre de visión BF16 y proyector multimodal, licencia CC BY-NC-ND 4.0).
- Decodificación especulativa mediante el drafter `kindlingai/glm-5.3-kfly` para el motor Tessera.
- Soporte de tensor-parallel (TP=3 a TP=7) para despliegue en memoria unificada.
- No se documenta en la información disponible soporte explícito de tool calling ni de function calling.

## Casos de uso

- Despliegue local de un MoE de 744B en estaciones GB10: con 4 Sparks en TP=4 y el perfil `qh387`, se obtiene la menor KL de la tabla (−10,6 % frente a 0.7), lo que permite ejecutar el modelo en memoria unificada sin GPU de centro de datos.
- Razonamiento y resolución de problemas complejos: el perfil `qh387` reduce el texto de razonamiento un 3,7 % frente a normas solas, lo que indica que los perfiles ajustados están optimizados específicamente para tareas de reasoning.
- Asistencia a programación y coding agéntico: la evaluación de KL incluye coding agéntico como categoría propia, con mejoras de hasta −3,9 % en `bit227`, lo que lo hace adecuado para integración en pipelines de desarrollo.
- Generación de salida estructurada (JSON, esquemas): la categoría "structured" se mide de forma separada, útil para extracción de datos y APIs.
- Aplicaciones multilingües con foco en chino: la evaluación cubre chino y otros idiomas por separado, con cambios de KL próximos a cero en chino.
- Investigación sobre cuantización de MoE: el formato exlr8 con anchos por experto y perfiles ajustados sirve como banco de pruebas para estudiar el compromiso entre tamaño y calidad (KL frente a BF16).
- Servicio multimodal: combinando el checkpoint con el sidecar de visión `kindlingai/glm-5.3-vision`, se habilita entrada de imagen, aunque con licencia CC BY-NC-ND 4.0 en ese componente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card publica métricas de KL de vocabulario completo frente al modelo BF16 sobre posiciones generadas por el modelo en 200 filas reservadas:

| Perfil | KL 0.7 | KL 1.0 | Cambio | Reasoning | Prosa | Código | Coding agéntico | Chino | Structured | Otros idiomas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `bit200` | 0,1217 | 0,1210 | −0,6 % ± 0,2 | −1,6 % | −0,7 % | +0,1 % | −2,7 % | −0,1 % | +0,7 % | −1,0 % |
| `bit225` | 0,0988 | 0,0979 | −0,9 % ± 0,3 | −2,7 % | −0,7 % | −0,5 % | −3,6 % | +0,0 % | +2,7 % | −1,5 % |
| `bit227` | 0,0946 | 0,0939 | −0,7 % ± 0,3 | −2,0 % | −0,7 % | +0,5 % | −3,9 % | −0,0 % | no disponible | no disponible |

Mejoras de los perfiles ajustados frente a la misma configuración en 0.7 (KL de vocabulario completo, texto generado por el modelo):

| Configuración | Perfil | Cambio en KL |
|---|---|---:|
| 4 Sparks (TP=4) | `bit387` | −9,1 % ± 0,9 |
| 4 Sparks (TP=4), ajustado | `qh387` | −10,6 % ± 0,9 |
| 4 Sparks (TP=4), ajustado, menor | `qh322` | −8,2 % ± 0,7 |
| 3 Sparks (TP=3) | `qh280` | −6,9 % ± 0,5 |

## Requisitos de hardware

- VRAM: el repositorio completo ocupa 1.807,9 GB, pero el tamaño efectivo en inferencia depende del perfil de anchos elegido (`bit200` a `bit387`); no se especifica el tamaño exacto por perfil en la información disponible.
- GPU objetivo: dispositivos de memoria unificada de clase NVIDIA GB10, servidos en tensor-parallel de 3 a 7 (configuraciones de 3 o 4 Sparks documentadas).
- No se documenta compatibilidad con GPUs de consumo tipo RTX 4090 ni con A100/H100; el formato exlr8 está diseñado para GB10 y requiere el motor Tessera.
- Motor de despliegue: `kindlingai/tessera` v0.7.0 o posterior. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLM-5.3 exlr8 (este) | 744B MoE | no disponible | glm-5.3 (`other`) | Hugging Face y ModelScope |
| GLM-5.3 BF16 (base) | 744B MoE | no disponible | glm-5.3 | Hugging Face (`zai-org/GLM-5.3-BF16`) |
| Alternativas de 700B+ MoE | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada es contra el propio GLM-5.3 BF16, mediante KL de vocabulario completo; no se ofrecen comparativas con otros modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- La licencia `glm-5.3` está etiquetada como `other`; es necesario revisar el fichero LICENSE antes de cualquier uso comercial.
- Los sidecars de visión y del drafter especulativo (`kindlingai/glm-5.3-vision` y `kindlingai/glm-5.3-kfly`) están bajo CC BY-NC-ND 4.0, lo que prohíbe el uso comercial y las obras derivadas de esos componentes.
- El formato exlr8 es propietario y solo lo carga el motor Tessera; no hay soporte documentado en ecosistemas estándar (vLLM, llama.cpp, TGI).
- La cuantización introduce degradación medible frente a BF16: la KL va de 0,0939 en `bit227` a 0,1217 en `bit200`; en `bit225` la categoría structured empeora un +2,7 %.
- Los perfiles ajustados (`qh280`, `qh322`, `qh387`) aplican cambios parciales de escalas (50 % o 70 %) porque el cambio completo empeoraba el texto de razonamiento; son compromisos, no mejoras universales.
- Los datos de entrenamiento, sesgos, idiomas soportados y longitud de contexto no están disponibles, lo que limita la evaluación de riesgos de alucinación y de sesgo.
- El tamaño del repositorio (1.807,9 GB) exige almacenamiento considerable aunque el perfil cargado sea menor.

## Enlaces

- Hugging Face: https://huggingface.co/kindlingai/glm-5.3-exlr8-k2-k3-k4
- ModelScope (espejo): https://www.modelscope.ai/models/kindlingai/glm-5.3-exlr8-k2-k3-k4
- Sidecar de visión: https://huggingface.co/kindlingai/glm-5.3-vision
- Drafter especulativo: https://huggingface.co/kindlingai/glm-5.3-kfly
- Motor Tessera: https://github.com/kindlingai/tessera
- Formato exlr8: https://github.com/kindlingai/exlr8/blob/main/FORMAT.md
- Repositorio exlr8: https://github.com/kindlingai/exlr8
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-BF16
