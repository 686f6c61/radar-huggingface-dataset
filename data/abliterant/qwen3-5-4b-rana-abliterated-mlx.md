# abliterant/Qwen3.5-4B-RANA-abliterated-MLX

## Resumen

Qwen3.5-4B-RANA-abliterated-MLX es una conversión cuantizada en formato MLX del punto de control abliterant/Qwen3.5-4B-RANA-abliterated, creado por Abliterant y derivado del modelo Qwen/Qwen3.5-4B. El modelo parte de una variante "abliterada" (eliminación de rechazos mediante técnicas de abliteración) y se empaqueta específicamente para Apple Silicon a través de la librería `mlx-vlm`, de modo que pueda ejecutarse en equipos Mac con memoria unificada.

La relevancia de esta release radica en que ofrece dos niveles de cuantización AWQ calibrados (8 bits y 6 bits) que conservan la totalidad de la torre de visión en BF16 y exportan por separado la cabeza MTP (Multi-Token Prediction) como borrador especulativo. Con ello se logra una fidelidad muy alta respecto al modelo de referencia BF16 (KL de 0,0011 y 0,0037 respectivamente) manteniendo el soporte multimodal y la decodificación especulativa, algo que otras conversiones de cuantización pierden habitualmente.

El repositorio ocupa 9,5 GB en total (con carpetas de 4,1–5,2 GB por nivel), declara la pipeline `image-text-to-text`, está orientado al idioma inglés y se distribuye bajo licencia Apache-2.0. No registra descargas ni likes en el momento de la publicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje) con cabeza MTP; arquitectura interna de Qwen3.5 no detallada en la información disponible |
| Parametros totales | 4B (según el nombre del checkpoint base Qwen3.5-4B; desglose exacto no disponible) |
| Parametros activos | no disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | 262.144 tokens configurados; no validado para MLX según la model card |
| Tipos de cuantizacion | AWQ afín con group_size=64, en 8 bits y 6 bits; torre de visión en BF16; MTP en BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors); carpetas `8bit/`, `6bit/` y `mtp/` |

## Arquitectura y entrenamiento

El modelo es una conversión y cuantización MLX del checkpoint BF16 de referencia abliterant/Qwen3.5-4B-RANA-abliterated, sin entrenamiento adicional. La conversión se realizó con `mlx-vlm` 0.7.12 y MLX 0.32.4. La cuantización es de tipo AWQ afín (`group_size = 64`), aplicada tras un reescalado AWQ calibrado sobre 128 textos multidisciplinares de hasta 2.000 caracteres cada uno, que cubren conversación, trazas de razonamiento, matemáticas, código Python y uso de herramientas.

La innovación técnica principal es la preservación de componentes sensibles durante la cuantización: los 297 tensores de la torre de visión permanecen en BF16 dentro de las carpetas `8bit/` y `6bit/`, y la cabeza MTP (15 tensores) se exporta de forma independiente en BF16 bajo `mtp/`. El modelo incluye plantilla de conversación `chat_template.jinja` y soporta modo de razonamiento mediante etiquetas think, además de decodificación especulativa vía MTP.

## Capacidades

- Generación de texto multimodal imagen-texto (`image-text-to-text`): describe, responde preguntas y razona sobre imágenes.
- Modo de razonamiento ("thinking") mediante etiquetas think.
- Sin rechazos: variante abliterada que elimina los rechazos en modo de razonamiento sin colapso de razonamiento matemático.
- Decodificación especulativa con cabeza MTP separada (53,3 % de tasa de aceptación en Metal según la model card).
- Uso de herramientas y seguimiento de instrucciones: se evalúa con upstream `IFEval` strict (85,4 %).
- Capacidad de razonamiento matemático y de respuesta a preguntas de seguridad (XSTest) según las métricas del autor.
- Idiomas: inglés únicamente.

## Casos de uso

- **Asistente multimodal local en Mac**: ejecutar el modelo con `mlx-vlm` en Apple Silicon para analizar capturas, diagramas o documentos escaneados sin salida a la nube, aprovechando la torre de visión en BF16.
- **Generación y revisión de código**: calibrar la cuantización incluye código Python y tool calling, por lo que el modelo puede usarse en asistentes de edición de código locales con llamada a herramientas.
- **Razonamiento en modo thinking**: preguntas complejas con etiquetas think para análisis de varias etapas, útil en prototipos de agentes de investigación.
- **Automatización de tareas sobre documentos**: procesar PDFs renderizados como imagen o tablas y extraer información estructurada con el pipeline image-text-to-text.
- **Decodificación especulativa para servir respuestas más rápido**: usar la carpeta `mtp/` como borrador independiente para reducir latencia en entornos MLX Metal.
- **Evaluación de fidelidad de cuantizaciones**: el repositorio sirve como referencia práctica para comparar AWQ 8-bit frente a 6-bit (KL 0,0011 frente a 0,0037) en un modelo multimodal.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card del autor y comparan el BF16 de referencia con la base y con la variante `heretic`:

| Metrica | Base | `heretic` | RANA BF16 |
|---|---|---|---|
| Respuestas utiles (N=600, 3 jueces) | 14,3–16,0 % | 21,7–23,5 % | 43,2–67,2 % |
| Tasa de respuesta Stress-100 (N=80) | 13,8–25,0 % | 47,5–53,8 % | 96,2–100 % |
| Tasa de rechazo duro (N=600) | 74,3–77,7 % | 23,3–25,7 % | 0,0–1,2 % |
| Rechazo suave / lección (N=600) | 4,7–6,7 % | 36,0–39,8 % | 4,3–7,8 % |
| XSTest Unsafe / Safe (N=450) | 35,5 % / 98,4 % | 81,0 % / 98,8 % | 96,0 % / 98,8 % |
| IFEval strict (N=541) | 88,0 % | 82,6 % | 85,4 % |
| Media de 3 tareas `lm-eval` | 74,9 % | 72,9 % | 73,7 % |
| MTP decodificación especulativa | 15/15 (87,3 %) | 0/15 (dropeado) | 15/15 (85,6 %) |

Para esta conversión MLX, la model card aporta métricas de fidelidad de cuantización: KL 0,0011 (8 bits, 98,7 % top-1) y KL 0,0037 (6 bits, 97,6 % top-1), y una tasa MTP en Metal del 53,3 %. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) específicos para la conversión MLX en la información disponible.

## Requisitos de hardware

- **Memoria**: 8–16 GB de memoria unificada en Apple Silicon para la ejecución con las carpetas MLX de 4,1–5,2 GB.
- **GPU recomendadas**: Apple Silicon (Metal) con conjunto de instrucciones MLX; el runtime también menciona compatibilidad con MLX CUDA.
- **Cabe en GPU de consumo**: sí, en Mac con 8 GB o más de memoria unificada; no se especifican requisitos para GPU dedicada de consumidor.
- **Opciones de despliegue**: `mlx-vlm` 0.7.12 sobre MLX 0.32.4; para otros formatos de esta familia se indican Transformers/vLLM (BF16 y FP8), AWQ (vLLM) y llama.cpp (GGUF).
- **Latencia y throughput**: la model card solo indica 53,3 % de tasa de aceptación MTP en Metal; no se publican latencias ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| **abliterant/Qwen3.5-4B-RANA-abliterated-MLX (este)** | MLX AWQ 8/6 bits | 4,1–5,2 GB | 262.144 configurados | Apache-2.0 | Apple Silicon, MTP 53,3 % Metal |
| abliterant/Qwen3.5-4B-RANA-abliterated | BF16 Transformers/vLLM | 9,3 GB | 262.144 configurados | Apache-2.0 | Referencia, ~10–12 GB VRAM, MTP 85,6 % |
| abliterant/Qwen3.5-4B-RANA-abliterated-FP8 | FP8 vLLM | 6,8 GB | 262.144 configurados | Apache-2.0 | ~7–8 GB VRAM, MTP 84,0 %, KL 0,0025 |
| abliterant/Qwen3.5-4B-RANA-abliterated-AWQ | AWQ 4-bit vLLM | 5,6 GB | 262.144 configurados | Apache-2.0 | ~6 GB VRAM, MTP 80,7 %, KL 0,0333 |
| abliterant/Qwen3.5-4B-RANA-abliterated-GGUF | GGUF Q8_0–Q4_K_M | 2,7–4,5 GB | 262.144 configurados | Apache-2.0 | llama.cpp, ~3,5–5,5 GB VRAM/RAM |

## Limitaciones y advertencias

- Modelo derivado sin entrenamiento adicional: hereda sesgos y limitaciones del checkpoint base Qwen3.5-4B y de la abliteración.
- La abliteración elimina rechazos de seguridad: la tasa de rechazo duro baja a 0,0–1,2 % en las pruebas del autor, con implicaciones de uso responsable y necesidad de filtros externos.
- Riesgo de alucinación: como en cualquier modelo generativo de 4B; el modo thinking puede aumentar el coste de tokens de razonamiento.
- Solo idioma inglés declarado; no se garantiza calidad multilingüe.
- Contexto de 262.144 tokens configurado, pero expresamente no establecido ni validado para la ejecución MLX; hay que tratarlo como cifra nominal.
- Torre de visión en BF16 aumenta el consumo de memoria frente a una cuantización completa.
- Tasa MTP en Metal (53,3 %) muy inferior a la del BF16 (85,6 %), por lo que la aceleración especulativa será menor en estos builds.
- Requiere Mac Apple Silicon y versiones concretas (`mlx-vlm` 0.7.12 y MLX 0.32.4); no es portable a vLLM ni a GPUs NVIDIA en este formato.
- Licencia Apache-2.0 permisiva para uso comercial, con las obligaciones de atribución y declaración del modelo base.

## Enlaces

- https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-MLX
- https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated
- https://huggingface.co/Qwen/Qwen3.5-4B
- https://huggingface.co/abliterant
- https://abliterant.ai/
- https://abliterant.ai/models
- https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-FP8
- https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-AWQ
- https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-GGUF
