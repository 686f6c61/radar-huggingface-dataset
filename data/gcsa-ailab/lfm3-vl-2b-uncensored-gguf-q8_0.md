# GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q8_0

## Resumen

LFM3-VL-2B-Uncensored-GGUF-Q8_0 es una cuantizacion en formato GGUF (tipo Q8_0) del modelo multimodal LiquidAI/LFM3-VL-2B, publicada por el usuario GCSA-AiLab. El modelo base es un modelo de vision-lenguaje (image-text-to-text) de aproximadamente 1.728 millones de parametros, disenado por Liquid AI para despliegue en dispositivos edge. Esta variante concreta aplica una modificacion de comportamiento de rechazo (etiquetada como "abliterix" en los tags) y se distribuye unicamente en cuantizacion Q8_0, junto con un proyector de vision en F16 para entrada de imagenes.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de ~1,7B parametros en hardware de consumo mediante llama.cpp, con un peso en disco de unos 2,072 GiB para el modelo mas el proyector de vision. Es un caso de uso de inferencia local con entrada de imagen y texto en ingles y chino, con licencia LFM Open License v1.0 y restricciones de uso comercial que conviene revisar antes de integrarlo en produccion.

No se dispone de informacion publicada sobre arquitectura interna detallada, datos de entrenamiento ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text de Liquid AI) |
| Parametros totales | 1.728.801.600 (~1,73B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica cuantizacion publicada en este repo); proyector de vision en F16 |
| Idiomas soportados | en, zh |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | GGUF (LFM3-VL-Q8_0.gguf) + proyector de vision mmproj-LFM3-VL-F16.gguf |
| Tamano del repo | 2,2 GB (descarga ~2,072 GiB) |
| Pipeline | image-text-to-text |
| Libreria | gguf |
| Modelo base | LiquidAI/LFM3-VL-2B |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base LiquidAI/LFM3-VL-2B: no se especifica si emplea transformer denso, atencion lineal, arquitectura hibrida u otra variante, ni se documenta el numero de tokens de entrenamiento, la composicion del dataset o si hubo fases de RLHF o DPO. Lo unico verificable es que se trata de un modelo multimodal de tipo image-text-to-text con unos 1,73B de parametros y que requiere un proyector de vision separado (mmproj) para procesar imagenes.

La modificacion respecto al modelo base consiste en un ajuste de comportamiento de rechazo (denominado "abliterix" en los tags y "Uncensored" en el nombre), que segun la propia model card "puede debilitar las salvaguardas". No se documenta la tecnica concreta empleada para dicho ajuste ni el volumen de datos utilizado. La cuantizacion Q8_0 se ha generado para su uso con llama.cpp, y el proyector de vision se mantiene en F16 para preservar la calidad de la entrada visual.

## Capacidades

- Generacion de texto conversacional (tag "conversational").
- Comprension de imagenes y texto combinados (pipeline image-text-to-text), siempre que se cargue el proyector de vision mmproj-LFM3-VL-F16.gguf.
- Soporte multilingue limitado a ingles y chino (en, zh).
- Comportamiento de rechazo reducido respecto al modelo base, orientado a usos donde el modelo original declina responder.
- No se documenta soporte de tool calling, function calling, modo de razonamiento, agentes multi-paso, audio ni otras capacidades especiales en la informacion disponible.

## Casos de uso

- Descripcion y etiquetado de imagenes en local: el modelo puede recibir una imagen junto con una instruccion de texto y generar una descripcion o etiquetas, ejecutandose en llama.cpp con el proyector F16 y un peso total de ~2 GiB en disco, adecuado para estaciones de trabajo sin GPU dedicada.
- Clasificacion visual asistida en flujos edge: al ser un modelo de ~1,73B en Q8_0, cabe en dispositivos con poca memoria y permite clasificar o resumir contenido visual sin enviar datos a la nube.
- Prototipado de asistentes multimodales en ingles o chino: util para validar pipelines de preguntas y respuestas sobre imagenes antes de escalar a modelos mayores.
- Investigacion sobre comportamiento de rechazo y seguridad: la variante "Uncensored" permite estudiar como cambia la tasa de rechazo respecto al modelo base en tareas concretas, con fines de evaluacion de alineamiento.
- Generacion de descripciones accesibles para contenido visual: el modelo puede producir texto alternativo o resumenes de imagenes en ingles y chino, integrable en herramientas de accesibilidad.
- Analisis de documentos con imagenes en entornos aislados: en escenarios sin conexion donde no se permite subir imagenes a servicios externos, un modelo GGUF local de este tamano ofrece una alternativa desplegable en llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo Q8_0 ocupa ~2,072 GiB en disco; en memoria, el peso del modelo mas el proyector F16 y el contexto adicional requieren aproximadamente 2,5-3,5 GB de RAM/VRAM, dependiendo de la longitud de contexto configurada (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: al tratarse de un modelo de ~1,73B en Q8_0, cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores; tambien es viable en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con 4 GB o mas de VRAM; tambien en modo CPU-only.
- Opciones de despliegue: llama.cpp (requiere una build que soporte LFM3-VL y el proyector F16), y backends compatibles con GGUF. La model card menciona oMLX para la descarga, pero no confirma que pueda ejecutar el modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-VL-2B-Uncensored-GGUF-Q8_0 | ~1,73B | no disponible | lfm1.0 | GGUF Q8_0 + mmproj F16 | Variante uncensored del base |
| LiquidAI/LFM3-VL-2B (base) | ~1,73B | no disponible | lfm1.0 | safetensors (original) | Modelo base oficial, con salvaguardas intactas |
| Otros modelos VL de ~2B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- La modificacion "Uncensored" reduce los rechazos y puede debilitar las salvaguardas del modelo base; la propia model card advierte de revisar la calidad y seguridad de las salidas para la tarea concreta.
- Riesgo de alucinacion no cuantificado; al ser un modelo de ~1,73B, la fidelidad factual en tareas complejas es limitada.
- Soporte de idiomas restringido a ingles y chino; no se garantiza un buen rendimiento en castellano.
- La licencia LFM Open License v1.0 impone condiciones especificas de uso comercial y de redistribucion; es obligatorio conservar avisos de licencia, copyright y atribucion, y revisar los terminos antes de uso en produccion.
- El repositorio solo publica la cuantizacion Q8_0; no hay variantes Q4, Q5 ni otras disponibles en este repo.
- Requiere una build de llama.cpp que soporte LFM3-VL y cargar el proyector mmproj para entrada de imagen; sin el proyector, el modelo no procesa imagenes.
- El tamano en disco excluye la memoria de ejecucion; una descarga correcta no garantiza que el backend pueda ejecutar el modelo.
- No se documentan datos de entrenamiento, arquitectura interna ni benchmarks, lo que dificulta evaluar su rendimiento frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q8_0
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Licencia LFM Open License v1.0: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q8_0/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q8_0/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q8_0/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q8_0/blob/main/docs/zh-TW.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q8_0/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q8_0/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q8_0/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q8_0/blob/main/docs/pt.md
- Guia original: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF/blob/528aa4253b5483f6373878f7b71dcf73bace8971/README.md
- Archivos fuente: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF/tree/528aa4253b5483f6373878f7b71dcf73bace8971
