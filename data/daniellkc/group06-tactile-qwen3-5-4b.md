# DanielLKC/group06-tactile-qwen3.5-4b

## Resumen

`DanielLKC/group06-tactile-qwen3.5-4b` es un ajuste fino de parámetros completos del modelo visión-lenguaje `Qwen/Qwen3.5-4B` orientado a percepción táctil y robótica. Lo desarrolla el Grupo 06 del proyecto final de la asignatura Deep Learning (Parte B, Dirección G) del MSc en Inteligencia Artificial Aplicada e Ingeniería (AIAI) del Imperial College London, bajo el identificador de autor `DanielLKC`.

El modelo parte del checkpoint base de Qwen3.5-4B (4.539.265.536 parámetros según los metadatos del Hub) y se adapta en dos fases mediante `MS-Swift`: un preentrenamiento intermedio con descripciones deterministas de física táctil y mecánica de contacto (6.930 muestras, 1,5 épocas), seguido de un SFT multitarea mixto de 2 épocas que combina ocho benchmarks táctiles estructurados, un 22 % de diálogos multirronda de explicabilidad para ingenieros de robótica y sensores, y un 12 % de repetición de datos de la fase anterior.

Su relevancia radica en que traslada capacidades de razonamiento multimodal de un VLM generalista a un dominio muy específico (sensores táctiles tipo GelSight y similares) manteniendo la resolución nativa de las imágenes táctiles (640x480, `MAX_PIXELS=307200`) y sin redistribuir los conjuntos de datos originales. El pipeline declarado en el Hub es `robotics`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5-4B (`AutoModelForImageTextToText`), modelo visión-lenguaje de tipo transformer multimodal |
| Parámetros totales | 4.539.265.536 (metadatos del Hub) |
| Parámetros activos | No aplica (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en `safetensors`; el repo ocupa 9,1 GB) |
| Idiomas soportados | No disponibles (la model card no declara lista de idiomas; los datos de ajuste son en inglés) |
| Licencia | No disponible |
| Formato de pesos | `safetensors` (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal de `Qwen/Qwen3.5-4B`, cargada con `AutoModelForImageTextToText`, y se somete a un ajuste de parámetros completos en dos etapas ejecutadas con el framework `MS-Swift` sobre una NVIDIA RTX PRO 6000 Blackwell de 96 GB de VRAM, a la resolución táctil nativa de 640x480 (`MAX_PIXELS=307200`).

La etapa 1 (preentrenamiento intermedio con anclaje) recorre 1,5 épocas sobre 6.930 descripciones deterministas de física táctil y mecánica de contacto, construidas estrictamente a partir de la verdad de referencia del split de entrenamiento. La etapa 2 (SFT multitarea mixto explicable) entrena durante 2 épocas combinando los ocho benchmarks táctiles estructurados, un 22 % de diálogos multirronda en lenguaje natural dirigidos a ingenieros de robótica y sensores, y un 12 % de repetición de los datos de la etapa 1 para mitigar el olvido catastrófico. La model card declara integridad estricta del protocolo: cero datos de la Parte A del curso, cero subconjuntos GelSight de `TacVerse` y evaluación 100 % sobre conjuntos de test reales retenidos sin solapamiento de objetos, sesiones ni identificadores de contacto. No se mencionan RLHF, DPO ni innovaciones de decodificación especulativa o atención lineal.

## Capacidades

- Comprensión de imágenes táctiles a resolución nativa 640x480, con interpretación de contactos, fuerzas y geometría de superficies.
- Clasificación y verificación de agarre: detección de agarre (`fos_grasp`), verificación de elevación (`fos_lift_verify`) y agarre multi-paso (`fos_multistep_grasp`).
- Reconocimiento de objetos a partir de lectura táctil (`ofr_object`).
- Estimación de rugosidad (`tag_hardrough`) y de material (`tag_material`).
- Predicción de nivel de fuerza (`tv_force_level`) y de forma del objeto en contacto (`tv_shape`).
- Generación de descripciones táctiles en lenguaje natural (`tvl_desc`).
- Diálogos multirronda de explicabilidad orientados a ingeniería de robótica y sensores (entrenados explícitamente en la etapa 2).
- Capacidades generales heredadas del VLM base (razonamiento multimodal, generación de texto); no se documenta soporte específico de tool calling ni de modo de razonamiento extendido.

## Casos de uso

- Verificación de agarre en brazos robóticos: antes de elevar un objeto, el modelo clasifica la imagen táctil y decide si el contacto es estable; en el benchmark `fos_lift_verify` alcanza un 98,0 % de exactitud, lo que lo hace adecuado para lazo cerrado de manipulación.
- Clasificación de materiales y rugosidad en inspección automatizada: con un 91,7 % en `tag_material`, puede integrarse en líneas de control de calidad donde la cámara no basta y se requiere lectura táctil.
- Estimación de fuerza de contacto en tareas de ensamblaje: el modelo infiere el nivel de fuerza a partir de la huella táctil (`tv_force_level`, 48,7 %), útil como señal auxiliar en control de fuerza cuando no hay sensor de par dedicado.
- Reconocimiento de objetos por tacto en entornos sin visibilidad: con un 79,9 % en `ofr_object`, es aplicable a pinzas que operan dentro de contenedores opacos o en manipulación a ciegas.
- Asistente de explicabilidad para ingenieros de sensores: los diálogos multirronda de la etapa 2 permiten consultar en lenguaje natural por qué el modelo clasifica un contacto como inestable, facilitando depuración de pipelines de percepción.
- Reconstrucción de forma de objetos en contacto: `tv_shape` con un 79,0 % permite estimar geometría local de la pieza agarrada para ajustar la política de manipulación.
- Generación de descripciones táctiles para registro y anotación: `tvl_desc` puede producir etiquetas textuales de contactos en bases de datos de robótica, aunque su rendimiento en esta tarea es inferior al del modelo base (29,8 % frente a 32,3 %).

## Benchmarks y rendimiento

Resultados sobre 1.850 muestras reales retenidas, repartidas en 5 conjuntos de datos y 8 sensores, según la model card:

| Tarea | Zero-shot Qwen3.5-4B | Group 06 Tactile-VLM (Acc) | Group 06 Tactile-VLM (Macro F1) |
|---|---:|---:|---:|
| `fos_grasp` | 53,3 % | 68,0 % | 67,0 % |
| `fos_lift_verify` | 66,0 % | 98,0 % | 98,0 % |
| `fos_multistep_grasp` | 52,0 % | 69,3 % | 68,5 % |
| `ofr_object` | 0,0 % | 79,9 % | 78,1 % |
| `tag_hardrough` | 31,3 % | 53,3 % | 51,7 % |
| `tag_material` | 79,7 % | 91,7 % | 82,0 % |
| `tv_force_level` | 24,7 % | 48,7 % | 48,4 % |
| `tv_shape` | 25,3 % | 79,0 % | 79,5 % |
| `tvl_desc` | 32,3 % | 29,8 % | 29,0 % |
| Media in-domain (8 tareas) | 41,54 % | 73,48 % | — |

La mejora media es de 31,94 puntos porcentuales sobre el modelo base en las ocho tareas in-domain. La única regresión es `tvl_desc`, donde el ajuste empeora 2,5 puntos respecto al zero-shot. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: en torno a 9-10 GB solo para pesos (4,54 mil millones de parámetros a 2 bytes), más el coste de activaciones y del procesador de imagen táctil a 640x480; el repo completo ocupa 9,1 GB.
- GPU de referencia usada en entrenamiento: NVIDIA RTX PRO 6000 Blackwell de 96 GB, con ajuste de parámetros completos en dos etapas.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más (RTX 4080, RTX 4090, RTX 5080/5090) en `bfloat16`; en 12 GB requeriría cuantización a 8 bits, y en 8 GB a 4 bits, opciones no publicadas por el autor.
- Opciones de despliegue: `transformers >= 5.2` con `AutoModelForImageTextToText` y `AutoProcessor` (requiere `trust_remote_code=True` y `max_pixels=307200`). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI; al ser un VLM multimodal con procesador de imagen, llama.cpp y Ollama no son opciones directas sin conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento táctil | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `DanielLKC/group06-tactile-qwen3.5-4b` | 4,54 B | No disponible | 73,48 % media in-domain (8 tareas) | No disponible | Hugging Face, 0 descargas |
| `Qwen/Qwen3.5-4B` (base) | 4,54 B | No disponible | 41,54 % media in-domain (8 tareas) | No disponible | Hugging Face |
| Otros VLM táctiles de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa con el modelo base es la única disponible en la información proporcionada: el ajuste aporta 31,94 puntos porcentuales de media en las tareas táctiles evaluadas. No se han identificado en la información disponible alternativas comparables de VLM táctiles de tamaño similar.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica licencia en el Hub ni en la model card, por lo que el uso comercial queda sin autorización explícita y debe consultarse con el autor.
- Rendimiento desigual: `tv_force_level` (48,7 %) y `tvl_desc` (29,8 %) quedan lejos de un uso fiable en producción; `tvl_desc` incluso empeora respecto al modelo base.
- Evaluación limitada a un dominio estrecho: los resultados provienen de 1.850 muestras de 5 conjuntos y 8 sensores; no hay evidencia de generalización a sensores táctiles no vistos.
- Riesgo de alucinación en descripciones en lenguaje natural: al ser un VLM generativo, las explicaciones de contacto pueden ser plausibles pero incorrectas; conviene validar contra la lectura del sensor.
- Idiomas no declarados: los datos de ajuste están en inglés y no se documenta cobertura multilingüe.
- Longitud de contexto no disponible: no se puede planificar el uso en conversaciones largas sin consultar la configuración del modelo base.
- Requiere `trust_remote_code=True` en `transformers >= 5.2`, lo que implica ejecutar código del repositorio y revisar su procedencia antes de desplegar.
- Modelo de proyecto académico con 0 descargas y 0 likes en el Hub: no hay evidencia de mantenimiento, soporte ni validación externa.
- No se redistribuyen los conjuntos de datos de entrenamiento, lo que dificulta la reproducción completa del ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/DanielLKC/group06-tactile-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios de código ni demos adicionales.
