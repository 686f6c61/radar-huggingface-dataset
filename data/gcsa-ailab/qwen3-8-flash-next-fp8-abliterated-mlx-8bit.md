# GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-8bit

## Resumen

Qwen3.8-Flash-Next-FP8-Abliterated-MLX-8bit es una versión comunitaria cuantizada a 8 bits en formato MLX del modelo multimodal Qwen3.8-Flash-Next-FP8, publicada por GCSA-AiLab el 15 de diciembre de 2026. El modelo original, desarrollado por Qwen, es un modelo experimental de visión-lenguaje que anticipa la arquitectura de Qwen4 y emplea atención dispersa (*sparse attention*) para reducir el coste de procesar entradas largas. La derivada aplica modificaciones experimentales de comportamiento relacionadas con rechazos (*abliteration* mediante la herramienta Abliterix) y está pensada para investigación de comportamiento, evaluación autorizada y experimentos de despliegue compatibles.

El backbone es un *mixture of experts* (MoE) de 48 capas con 125 000 millones de parámetros totales de los que se activan 6 000 millones por token; a ello se suman 51 000 millones de parámetros en embeddings de n-gramas y 4 000 millones en un componente de predicción multi-token (MTP). La ventana de contexto nativa es de 262 144 tokens, ampliable hasta 1 000 000 con YaRN. Es relevante ahora porque ofrece una alternativa abierta (licencia Qwen Community License 1.0) con capacidades multimodales y de razonamiento ajustable, ejecutable en Apple Silicon mediante MLX, aunque el tamaño en disco —unos 220,662 GiB repartidos en 275 ficheros de pesos— condiciona fuertemente su despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atención dispersa; 48 capas; componente MTP; componentes de visión |
| Parametros totales | 125B (backbone de lenguaje) + 51B (embeddings de n-gramas) + 4B (MTP) |
| Parametros activos | 6B por token |
| Longitud de contexto | 262 144 tokens nativos; hasta 1 000 000 con YaRN |
| Tipos de cuantizacion | 8 bits (MLX 8bit); el checkpoint fuente es FP8 |
| Idiomas soportados | Multilingüe (sin listado de idiomas concreto) |
| Licencia | Qwen Community License 1.0 (`other`) |
| Formato de pesos | MLX en safetensors (275 ficheros, ~220,662 GiB) |
| Entrada / salida | Texto, imagen y vídeo → texto, código o petición de llamada a herramienta |
| Biblioteca | mlx |

## Arquitectura y entrenamiento

El modelo se basa en un transformer MoE de 48 capas cuya innovación principal es una atención dispersa que selecciona pasajes relevantes en bloques pequeños para abaratar el procesamiento de entradas largas. El backbone de lenguaje cuenta con 125B parámetros totales con 6B activos por token; adicionalmente incorpora 51B parámetros de embeddings de n-gramas y un módulo de predicción multi-token (MTP) de 4B, que en principio habilita decodificación especulativa. La derivada MLX conserva el componente MTP con su precisión original, aunque el cargador `qwen4_exp` de MLX todavía no lo utiliza.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La derivada aplica Abliterix para modificar el comportamiento relacionado con rechazos; no se han publicado tasas de rechazo comparativas ni puntuaciones generales de capacidad para esta versión modificada. Existe además una versión GGUF de la misma familia, que carece de proyector de visión independiente.

## Capacidades

- Generación de texto y razonamiento con esfuerzo de razonamiento ajustable.
- Comprensión de imágenes y vídeo: interpretación de gráficos y análisis de vídeo.
- Análisis de código a través de documentos, comparación de versiones de API y de sitios de llamada.
- Solicitud de llamadas a herramientas (*tool calling*) como salida.
- Procesamiento de entradas largas mediante atención dispersa, con contexto nativo de 262 144 tokens.
- Multilingüe según la model card, sin listado explícito de idiomas.
- Predicción multi-token (MTP) como componente separado; no soportada aún por el cargador MLX `qwen4_exp`.
- Comportamiento de rechazo modificado experimentalmente respecto al modelo base.

## Casos de uso

- Revisión de código en monorepos grandes: la ventana de 262 144 tokens (ampliable a 1M con YaRN) permite cargar múltiples ficheros y documentación en una misma inferencia para localizar parámetros obsoletos, proponer sustituciones y sugerir pruebas, como ilustra el ejemplo de la model card.
- Auditoría de APIs entre clientes: comparar versiones de una documentación de API con varios clientes y listar puntos de llamada afectados.
- Análisis de gráficos y dashboards: al aceptar imagen como entrada, puede extraer tendencias y valores de figuras en informes financieros o de producto.
- Revisión de vídeo técnico: resumir o localizar eventos en grabaciones, aprovechando la entrada de vídeo del modelo.
- Asistentes con llamadas a herramientas: generar peticiones de *tool calling* para orquestar sistemas externos dentro de agentes multi-paso.
- Investigación de seguridad y comportamiento de modelos: la variante abliterada sirve para estudiar cómo cambia la tasa de rechazo y qué efectos colaterales aparecen en las capacidades.
- Despliegue local en macOS con Apple Silicon mediante MLX para prototipos y demos de visión-lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte expresamente de que las puntuaciones oficiales solo aplican al modelo sin modificar.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible. La model card indica que el uso de memoria depende del runtime y de la longitud de contexto; el tamaño en disco es unos 220,662 GiB en 275 ficheros.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabeza en GPU consumer: no disponible; el tamaño de disco de la variante 8bit hace inviable su carga en GPUs consumer habituales, aunque no se ha confirmado con datos oficiales.
- Opciones de despliegue: MLX (`mlx`, `mlx-vlm`) en Apple Silicon; el export requiere soporte de `qwen4_exp` en el backend. Existe una familia GGUF (sin proyector de visión) para llama.cpp/Ollama, no incluida en este repo. No se mencionan vLLM ni TGI.
- Decodificación especulativa: requiere verificar el soporte MTP del backend; el cargador MLX `qwen4_exp` aún no usa el componente MTP.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-FP8 (base) | MoE 125B (6B activos) + 51B n-gram + 4B MTP | 262 144 (1M con YaRN) | Qwen Community License 1.0 | HF oficial | Checkpoint FP8 original, sin ablación |
| Qwen3.8-Flash-Next-FP8-Abliterated-MLX-8bit (esta) | Mismo backbone, cuantizado a 8 bits MLX | Idem | Qwen Community License 1.0 | HF comunidad (GCSA-AiLab) | Abliterado; cargador MLX `qwen4_exp`; ~220,662 GiB |
| Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Original-Archive | Mismo backbone en GGUF | Idem | Qwen Community License 1.0 | HF comunidad (GCSA-AiLab) | Sin proyector de visión propio; orientado a texto y código |

No hay datos de benchmarks comparativos en la información disponible, por lo que no se puede cuantificar la diferencia de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Modelo comunitario no oficial: GCSA-AiLab es un publicador externo y no el proveedor del modelo base.
- Se han ajustado experimentalmente comportamientos de rechazo que pueden alterar las salvaguardas originales; reducir el rechazo no implica mayor precisión ni capacidades intactas.
- Riesgo de alucinación y de salidas inexactas; la model card recomienda validar las salidas y aplicar medidas de seguridad antes de usar en producción.
- Contexto realmente aprovechable limitado por ficheros, runtime y memoria; 1M tokens requiere YaRN.
- El componente MTP no está soportado por el cargador MLX `qwen4_exp`, por lo que la decodificación especulativa no está disponible en este formato.
- Tamaño en disco muy elevado (~220,662 GiB), lo que condiciona el almacenamiento y la distribución.
- Restricciones de licencia: Qwen Community License 1.0; es obligatorio conservar avisos de copyright y atribución, y cumplir las leyes aplicables.
- La variante GGUF carece de proyector de visión, por lo que para texto y código conviene usar ese formato.
- Uso prohibido para actividades ilícitas o daño a terceros según la propia model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Configuración oficial: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8/blob/main/config.json
- Licencia Qwen Community License 1.0: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-8bit/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-8bit/blob/main/docs/zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-8bit/blob/main/docs/zh-TW.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-8bit/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-8bit/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-8bit/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-8bit/blob/main/docs/pt.md
- Componente MTP: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-MTP
- Archivo técnico MLX: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive/blob/main/docs/technical-en.md#mlx-quantization
- Variante GGUF: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Original-Archive/blob/main/docs/technical-en.md
- Notas originales: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive/blob/966cd241b5db68d9a8c6e1a47cdb6e49b81c3c58/README.md
- Ficheros fuente (commit 966cd241): https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive/tree/966cd241b5db68d9a8c6e1a47cdb6e49b81c3c58
- Directorio MTP en el archivo: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive/tree/966cd241b5db68d9a8c6e1a47cdb6e49b81c3c58/MTP
