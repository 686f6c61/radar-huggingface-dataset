# Aayush9029/Manina-4B-HD-1.1-MLX-8bit

## Resumen

Manina-4B-HD-1.1-MLX-8bit es una conversión al formato MLX, cuantizada a 8 bits, del modelo multimodal Manina-4B-HD-1.1 desarrollado por Manina AI (Henry Yuan). Se trata de un modelo de image-text-to-text especializado en GUI grounding: dada una captura de pantalla y una descripción textual de un elemento de interfaz, devuelve su caja delimitadora en coordenadas normalizadas 0-1000 mediante una respuesta JSON con la clave `bbox_2d`. Esta conversión concreta la firma Aayush9029 y está pensada para ejecución en Apple Silicon mediante la librería `mlx-vlm`.

El modelo se construye sobre la arquitectura Qwen3.5 (tag `qwen3_5`, familia `Qwen35` en `mlx-swift-lm`) con un cabezal espacial de lectura (`manina_hd.py`, `locator.safetensors`) copiado sin cambios del repositorio original. Cuenta con 4.539.265.536 parámetros totales (aproximadamente 4,5 mil millones) y un repositorio de 5,2 GB en safetensors cuantizados. Su orientación es claramente la de agente móvil: localizar elementos de UI para automatización de interacción en dispositivos.

La relevancia de esta ficha radica en que documenta una variante de despliegue local (Apple Silicon) de un modelo de grounding, con licencia estrictamente no comercial, y con una evaluación acotada a 100 muestras de ScreenSpot-v2. Es un artefacto derivado, no un modelo nuevo: la autoría intelectual y los pesos originales pertenecen a Manina AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (`qwen3_5`) con cabezal espacial de lectura para bounding boxes |
| Parametros totales | 4.539.265.536 (aproximadamente 4,5 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afín (affine), group size 64; existe referencia bf16 del modelo original |
| Idiomas soportados | no disponible |
| Licencia | Manina Research License 1.0 (uso limitado a investigación no comercial) |
| Formato de pesos | safetensors en formato MLX (librería `mlx`), cuantización 8-bit |
| Tamano del repositorio | 5,2 GB |
| Pipeline | image-text-to-text |
| Modelo base | manina-ai/Manina-4B-HD-1.1 (derivado a su vez de Manina-4B-HD-1.0) |
| Herramienta de conversion | `mlx-vlm` 0.8.4 |

## Arquitectura y entrenamiento

La información disponible no detalla el proceso de entrenamiento del modelo original: no se especifican el número de tokens, la composición del dataset, ni si hubo RLHF, DPO o aprendizaje supervisado específico para grounding. Lo que sí se documenta es la arquitectura de despliegue: un backbone de texto Qwen3.5 combinado con codificación de imagen y un cabezal de lectura espacial (`manina_hd.py` junto con `locator.safetensors`) que produce directamente coordenadas de caja delimitadora. La salida se normaliza al rango 0-1000 sobre las dimensiones de la imagen.

La innovación técnica relevante en este repositorio es la conversión y cuantización a MLX 8-bit con cuantización afín de grupo 64, realizada con `mlx-vlm` 0.8.4. Según la model card, los ficheros `locator.safetensors` y `manina_hd.py` se copian sin modificar del repositorio original, mientras que los pesos de texto usan la ruta `bbox_2d`. El modelo admite desactivar el modo de razonamiento mediante `enable_thinking: false` en la plantilla de chat (etiquetas think), lo que se recomienda para inferencia de grounding.

## Capacidades

- GUI grounding: localiza un elemento de interfaz descrito en lenguaje natural dentro de una captura de pantalla y devuelve `{"bbox_2d": [x1, y1, x2, y2]}` en coordenadas 0-1000.
- Respuesta estructurada en JSON, apta para consumo programático directo.
- Procesamiento image-text-to-text: entrada conjunta de imagen y prompt textual.
- Orientación a agentes móviles: pensado para automatización de interacción sobre pantallas de dispositivos.
- Modo de razonamiento configurable (etiquetas think), desactivable para reducir latencia.
- Integración con `mlx-vlm` (Python) y `mlx-swift-lm` (`MLXVLM`, clase `Qwen35`) para aplicaciones nativas en Apple Silicon.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Visión general, audio u otras modalidades: no disponible más allá del grounding de UI.

## Casos de uso

- Automatización de pruebas de interfaz móvil: dado un identificador semántico ("botón compartir en la barra superior"), el modelo devuelve la caja del elemento para que un framework de test (Appium, XCUITest) pulse en las coordenadas correctas sin depender de selectores frágiles.
- Agentes de operación en dispositivo: un agente que recibe instrucciones en lenguaje natural puede usar el modelo para localizar cada control antes de ejecutar toques, encadenando pasos multi-paso sobre la pantalla.
- Asistencia a accesibilidad: localizar controles descritos por el usuario para resaltarlos o ampliarlos, útil en aplicaciones de ayuda a personas con dificultades visuales o motoras.
- RPA sobre aplicaciones sin API: extraer coordenadas de elementos en capturas para automatizar flujos de trabajo en apps que no exponen interfaz programática.
- Etiquetado y anotación de datasets de UI: generar cajas candidatas sobre capturas para revisión humana, acelerando la construcción de corpus de grounding.
- Prototipado local en Apple Silicon: desarrolladores que necesitan probar pipelines de grounding en un Mac (M4 Pro u similar) sin GPU dedicada, con 6,6 GB de memoria pico en 8 bits.
- Extracción de layout en capturas: localizar regiones descritas (barras, menús, botones) para análisis de estructura de pantalla en herramientas de QA.

## Benchmarks y rendimiento

Evaluación publicada en la model card sobre 100 muestras móviles de ScreenSpot-v2, en un M4 Pro, decodificación greedy y una sola pasada:

| Variante | Hit rate | Latencia por llamada | Memoria pico |
|---|---|---|---|
| bf16 (referencia) | 94 / 100 | aproximadamente 3,6 s | 10,3 GB |
| 8bit (este repositorio) | 94 / 100 | aproximadamente 4,4 s | 6,6 GB |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales para este modelo.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 6,6 GB de pico en la variante 8-bit (dato medido en M4 Pro); la referencia bf16 requiere aproximadamente 10,3 GB.
- Hardware objetivo: Apple Silicon (M-series). La model card cita M4 Pro como plataforma de medida.
- GPU NVIDIA (A100, H100, RTX 4090): no es el objetivo de esta conversión MLX; no disponible para este formato.
- ¿Cabe en GPU de consumo? En el ecosistema Apple, sí: 6,6 GB de memoria pico permite ejecución en Macs con 16 GB o más de memoria unificada. Para GPUs de consumo NVIDIA habría que recurrir a la versión original del modelo, no a este repositorio.
- Despliegue: `mlx-vlm` en Python (comando `python3 -m mlx_vlm.generate`) y `mlx-swift-lm` (`MLXVLM`, `Qwen35`) en Swift. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para estos pesos MLX.
- Latencia: aproximadamente 4,4 s por llamada en 8-bit y aproximadamente 3,6 s en bf16 (M4 Pro, greedy, una pasada, 100 muestras). Throughput no disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks ni especificaciones de modelos comparables de grounding de UI (por ejemplo, variantes especializadas de grounding en la familia Qwen-VL u otros modelos de agente móvil), por lo que la comparación cuantitativa no está disponible. A modo de referencia estructural:

| Modelo | Parametros | Contexto | Formato | Licencia | Uso comercial |
|---|---|---|---|---|---|
| Manina-4B-HD-1.1-MLX-8bit (este) | 4,5 B | no disponible | MLX safetensors 8-bit | Manina Research 1.0 | No |
| Manina-4B-HD-1.1 (original) | 4,5 B | no disponible | safetensors (bf16) | Manina Research 1.0 | No |
| Manina-4B-HD-1.0 (predecesor) | no disponible | no disponible | safetensors | Manina Research 1.0 | No |

## Limitaciones y advertencias

- Licencia estrictamente no comercial: Manina Research License 1.0 limita el uso a investigación no comercial. No apta para producción comercial sin licencia adicional del titular.
- Es un artefacto derivado: los cambios se limitan al formato y la cuantización de pesos; cualquier mérito del modelo corresponde a Manina AI y Henry Yuan.
- Evaluación muy acotada: solo 100 muestras móviles de ScreenSpot-v2; no hay evidencia publicada sobre escritorio, web u otros dominios.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado; en tareas de grounding, una caja incorrecta puede provocar acciones erróneas en un agente, por lo que conviene validar la salida antes de ejecutar toques.
- Idiomas soportados: no disponible; no se garantiza comportamiento multilingüe en las descripciones de elementos.
- Longitud de contexto: no disponible; puede limitar el análisis de pantallas muy densas o prompts largos.
- Dependencia del ecosistema Apple: los pesos MLX no son directamente utilizables en stacks NVIDIA/CUDA; para esos entornos hay que usar el modelo original.
- Formato de salida restringido a una caja por consulta (`bbox_2d`); no está documentada la localización de múltiples elementos en una sola llamada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy reducido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Aayush9029/Manina-4B-HD-1.1-MLX-8bit
- Modelo base: https://huggingface.co/manina-ai/Manina-4B-HD-1.1
- Predecesor: https://huggingface.co/manina-ai/Manina-4B-HD-1.0
- Paper: https://arxiv.org/abs/2612.00985
- Librería de conversión e inferencia: `mlx-vlm` (versión 0.8.4)
- Librería Swift: `mlx-swift-lm` (`MLXVLM`, `Qwen35`)
- Licencia: fichero `LICENSE` del repositorio (Manina Research License 1.0)
