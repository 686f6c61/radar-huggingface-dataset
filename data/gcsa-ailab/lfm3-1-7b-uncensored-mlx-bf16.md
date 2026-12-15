# GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-BF16

## Resumen

LFM3-1.7B-Uncensored-MLX-BF16 es una variante del modelo LiquidAI/LFM3-1.7B, un modelo de lenguaje de 1.728.801.536 parámetros (aproximadamente 1,73 mil millones) publicado por GCSA-AiLab. Se distribuye en formato MLX en precisión BF16, pensado para ejecución en hardware de Apple (silicio M-series) mediante la librería MLX. El sufijo "Uncensored" y la etiqueta "abliterix" indican que se ha modificado el comportamiento de rechazo del modelo original, reduciendo las negativas a responder ciertas peticiones.

El modelo está orientado a despliegue en el borde (edge deployment) y generación de texto conversacional, con soporte declarado para chino (zh) e inglés (en). El repositorio ocupa 3,5 GB y contiene un único archivo de pesos de aproximadamente 3,237 GiB. Se distribuye bajo la licencia LFM Open License v1.0, derivada del modelo base de LiquidAI.

Su relevancia radica en ofrecer una versión cuantizada en BF16 y adaptada a MLX de un modelo pequeño, lo que permite ejecución local en portátiles Apple sin necesidad de GPU dedicada, aunque con las advertencias de seguridad propias de un modelo con los mecanismos de rechazo debilitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-1.7B; arquitectura exacta no especificada en la información) |
| Parametros totales | 1.728.801.536 (~1,73 B) |
| Parametros activos | no disponible (no es MoE según la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (esta release); el repo hermano LFM3-1.7B-Uncensored-MLX sugiere otras variantes MLX, pero no se detallan |
| Idiomas soportados | zh, en |
| Licencia | LFM Open License v1.0 (license: other) |
| Formato de pesos | safetensors (formato MLX, librería mlx) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base LiquidAI/LFM3-1.7B en la información proporcionada. La model card indica únicamente que se trata de un modelo de generación de texto conversacional, con 1.728.801.536 parámetros, y que esta release es una conversión a MLX en BF16 del modelo original. La etiqueta "abliterix" sugiere una técnica de ablación de direcciones de rechazo (abliteration), pero no se documenta el procedimiento, los datos de entrenamiento ni el número de tokens utilizados.

Tampoco se especifica si hubo ajuste por RLHF, DPO u otras técnicas de alineación, ni la composición del dataset. La model card advierte que la evaluación de origen cubre el modelo BF16 original y que el comportamiento del export debe verificarse en las tareas propias.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline declarado (text-generation, conversational).
- Soporte multilingüe limitado a chino e inglés (zh, en).
- Comportamiento de rechazo debilitado ("Uncensored" / "abliterix"), lo que amplía el rango de peticiones a las que el modelo responde.
- Ejecución en hardware Apple mediante MLX.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Ejecución local en Mac con silicio Apple: el formato MLX BF16 permite cargar el modelo en portátiles M-series sin GPU dedicada, útil para prototipado y pruebas offline.
- Investigación sobre alineación y seguridad: al ser una variante con los mecanismos de rechazo modificados, sirve para estudiar cómo cambia el comportamiento del modelo respecto al original LiquidAI/LFM3-1.7B.
- Generación de texto conversacional en inglés y chino: el modelo está etiquetado como conversacional y soporta ambos idiomas, adecuado para asistentes simples en esos idiomas.
- Prototipado de aplicaciones de chat en el borde: con ~1,73 B de parámetros, encaja en escenarios de baja latencia y recursos limitados.
- Evaluación comparativa de exportaciones MLX: la model card sugiere verificar el export en tareas propias, por lo que sirve como banco de pruebas frente al modelo original.
- Desarrollo de pipelines de generación de texto en entornos sin GPU NVIDIA: al depender de MLX, se integra en flujos macOS donde CUDA no está disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el archivo de pesos ocupa ~3,237 GiB en BF16; se requiere memoria adicional para el runtime (no cuantificada en la información).
- Hardware objetivo: Apple Silicon (M-series) mediante MLX, según la librería declarada.
- GPU recomendadas: no disponible; el formato MLX está orientado a Apple Silicon, no a GPU NVIDIA.
- ¿Cabe en consumer GPU? No disponible para GPU NVIDIA; para Apple Silicon, el tamaño de pesos (~3,24 GiB) sugiere que cabe en equipos con 8 GB o más de memoria unificada, aunque no se confirma en la información.
- Opciones de despliegue: MLX (librería declarada); la model card menciona "oMLX u otro backend" sin confirmar compatibilidad. No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-BF16 | ~1,73 B | no disponible | LFM Open License v1.0 | MLX BF16 (safetensors) | Hugging Face (0 descargas, 0 likes) |
| LiquidAI/LFM3-1.7B (modelo base) | ~1,73 B (según base) | no disponible | no disponible en la información | no disponible | Hugging Face |
| GCSA-AiLab/LFM3-1.7B-Uncensored-MLX | no disponible | no disponible | no disponible | MLX (variantes) | Hugging Face |

No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La modificación del comportamiento de rechazo ("Uncensored") puede debilitar las salvaguardas; la propia model card advierte de revisar la calidad y seguridad de las salidas.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados.
- Idiomas limitados a chino e inglés; no se declara soporte para castellano.
- Longitud de contexto no disponible, lo que impide evaluar su idoneidad para tareas de contexto largo.
- Licencia LFM Open License v1.0 con condiciones específicas; es necesario revisar el archivo LICENSE antes de uso comercial y conservar avisos de atribución al redistribuir.
- La model card indica que una descarga correcta no garantiza que el backend pueda ejecutar el modelo; se requiere un runtime con soporte explícito de LFM3.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.
- No se documentan capacidades de tool calling, agentes ni visión, por lo que no es adecuado para esos escenarios sin verificación previa.

## Enlaces

- Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-BF16
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repo hermano MLX: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-BF16/blob/main/LICENSE
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-BF16/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-BF16/blob/main/docs/zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-BF16/blob/main/docs/zh-TW.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-BF16/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-BF16/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-BF16/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-BF16/blob/main/docs/pt.md
