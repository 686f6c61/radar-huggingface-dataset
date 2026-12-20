# ecogpt/humanizer-v195b-AWQ

## Resumen

EcoGPT Humanizer v195b (AWQ Int4) es un ajuste fino de tipo "humanizer" de un solo paso derivado de `mistralai/Mistral-Large-Instruct-2411`, desarrollado por Karsten Palmer para la plataforma EcoGPT. Su objetivo es reescribir borradores de texto para que suenen a escritura humana natural, preservando hechos, cifras, nombres propios, citas y estructura del original. Es un modelo denso de 122.600 millones de parámetros (122,6B totales y activos), distribuido en cuantización AWQ de 4 bits con `compressed-tensors` y `lm_head` en BF16.

El modelo resulta relevante porque ataca una tarea muy concreta —la reescritura con voz humana y fidelidad factual— en lugar de ofrecer un asistente generalista, y lo hace con un conjunto de parámetros de decodificación "certificados" y una plantilla de prompt fija. El repositorio ocupa 64,9 GB y está pensado para ejecutarse en una GPU de 80 GB o en cuatro GPU de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral-Large-Instruct-2411) |
| Parametros totales | 122,6B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de despliegue usa `--max-model-len 4096`) |
| Tipos de cuantizacion | AWQ Int4 (`compressed-tensors`, `lm_head` en BF16); la familia incluye BF16, FP8, INT8, NVFP4, W4A16, GGUF y MLX de 3 a 8 bits |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Mistral AI Research License (MRL-0.1), uso no comercial / solo investigacion |
| Formato de pesos | Safetensors (AWQ / compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino denso de 122,6B parámetros sobre `mistralai/Mistral-Large-Instruct-2411`. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esa información figura como no disponible. Lo que sí se especifica es que se trata de un "one-shot writing humanizer": recibe un borrador y devuelve una única reescritura, sin diálogo multi-turno.

La cuantización AWQ de 4 bits se describe como "domain-calibrated", con `lm_head` mantenido en BF16 y un peso total de aproximadamente 65 GiB. El autor publica además una familia completa de cuantizaciones (FP8, INT8, NVFP4 híbrido y puro, W4A16, GGUF y MLX de 3 a 8 bits) y modelos "Mini" destilados de 27B, 14B y 9B para consumo doméstico.

## Capacidades

- Reescritura de texto en un solo paso para que suene a escritura humana, manteniendo voz, registro y punto de vista.
- Preservación explícita de hechos, nombres propios, números, fechas, citas directas, URL, marcadores de posición y encabezados.
- Mantenimiento de la estructura de párrafos y de listas numeradas o con viñetas.
- Control de longitud cercano al original (ratio de longitud mediano de 1,18x en la prueba interna).
- Retención de números medida en 0,906 en la prueba interna de 16 documentos.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponibles (el modelo está diseñado para una única pasada).
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: no se declaran modo de razonamiento, visión ni audio.

## Casos de uso

- Reescritura de borradores académicos o de estudiante: el modelo recibe un texto y devuelve una versión con voz humana manteniendo citas, cifras y estructura, lo que encaja con el conjunto de evaluación `student_docs_30` que el autor reporta.
- Humanización de contenido corporativo y memorandos: la plantilla de prompt exige preservar encabezados de sección, salvaguardas y matices, útil para reescribir comunicados internos sin alterar datos.
- Publicación de artículos de blog y newsletters: con contexto de hasta 4096 tokens en el ejemplo de despliegue, permite reescribir secciones completas en una sola pasada.
- Preparación de textos para revisión editorial: el modelo mantiene la estructura de párrafos y listas, de modo que el editor puede comparar original y reescritura sin perder puntos.
- Reescritura de documentación técnica en inglés: la retención de números (0,906) y la preservación de URL y marcadores lo hacen adecuado para textos con referencias y cifras.
- Filtrado o normalización de estilo en pipelines de contenido: al ser un modelo de una sola pasada con parámetros de decodificación fijos, se integra en un pipeline determinista de reescritura por lotes.

## Benchmarks y rendimiento

La model card reporta resultados de referencia en una sola pasada (`K=1`) para el maestro BF16 y cuantizaciones primarias. No se incluyen resultados del checkpoint AWQ en esa tabla.

| Checkpoint | Tamano | Live GPTZero 5.0b (All-112) | DualDet-v3 All-112 (GZ / PG / Joint) | RegMech |
|---|---:|---:|---:|---:|
| `ecogpt/humanizer-v195b` (BF16 master) | 228,4 GiB | 89/112 (79,5%) | 91 / 104 / 91 | 92,9% |
| `ecogpt/humanizer-v195b-FP8` (`FP8_BLOCK`) | 115,0 GiB | 89/112 (79,5%) | 88 / 105 / 88 | 93,8% |
| `ecogpt/humanizer-v195b-nvfp4` (Hybrid NVFP4+FP8) | 79,64 GiB | 90/112 (80,4%) | 93 / 104 / 92 | 91,1% |

En `student_docs_30`, el BF16 se certifica con 93,3% Live GZ5, 90,0% Live PG41, 86,7% Live Joint y 100% Mech.

Prueba interna de 16 documentos (`DualDet-v3-9B`, `K=1`): DualDet GZ5 8/16 (50,0%), PG41 11/16 (68,8%), Joint 8/16 (50,0%); fidelidad mecánica 62,5%, ratio de longitud mediano 1,18x, retención de números 0,906 y 0 bucles o salidas defectuosas.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 65 GiB de pesos; con overhead de inferencia se necesita una GPU de 80 GB o cuatro GPU de 24 GB, según indica el autor.
- GPU recomendadas: una A100 80 GB, H100 80 GB o similar; también funciona en 4× RTX 4090 (24 GB cada una).
- Cabe en GPU de consumo: no en una sola tarjeta de consumo; sí repartido en cuatro RTX 4090.
- Opciones de despliegue: el ejemplo oficial usa vLLM (`vllm serve ecogpt/humanizer-v195b-AWQ --tensor-parallel-size 1 --max-model-len 4096 --enable-prefix-caching --generation-config vllm`). La familia incluye variantes GGUF y MLX para otros entornos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| EcoGPT Humanizer v195b AWQ | 122,6B densos | No disponible (ejemplo a 4096) | No publicado para AWQ; BF16 89/112 en Live GPTZero 5.0b | MRL-0.1 (no comercial) | Hugging Face |
| EcoGPT Humanizer v195b BF16 | 122,6B densos | No disponible | 89/112 Live GPTZero 5.0b; 92,9% RegMech | MRL-0.1 (no comercial) | Hugging Face |
| EcoGPT Humanizer v195b NVFP4 Hybrid | 122,6B densos | No disponible | 90/112 Live GPTZero 5.0b; 91,1% RegMech | MRL-0.1 (no comercial) | Hugging Face |
| Mistral-Large-Instruct-2411 (modelo base) | No disponible | No disponible | No disponible | MRL-0.1 (no comercial) | Hugging Face |

No se dispone de datos de modelos humanizer alternativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al estar entrenado solo en inglés, el comportamiento en otros idiomas no está garantizado.
- Riesgo de alucinación: la plantilla de prompt prohíbe explícitamente inventar detalles o conocimiento externo, pero no hay evaluación publicada de tasa de alucinación.
- Limitaciones de contexto e idioma: el modelo está etiquetado solo para inglés y el ejemplo de despliegue limita la longitud a 4096 tokens; documentos más largos requieren troceado.
- Restricciones de licencia: la licencia MRL-0.1 es de uso no comercial y solo para investigación; cualquier uso comercial requiere una licencia separada de Mistral AI.
- Atribución obligatoria: según la sección 2.3 de la MRL, cualquier uso, derivado, benchmark o publicación debe acreditar a EcoGPT con enlaces a ecogpt.com y al repositorio del modelo.
- Caveat de producción: el modelo está diseñado para una sola pasada con parámetros de decodificación fijos (`temperature=1.02`, `top_p=0.96`, `min_p=0.020`, `presence_penalty=0.09`); desviarse de ellos puede degradar el comportamiento certificado. No se han publicado métricas del checkpoint AWQ concretas, solo del BF16 y otras cuantizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/ecogpt/humanizer-v195b-AWQ
- Modelo base: https://huggingface.co/mistralai/Mistral-Large-Instruct-2411
- Variante BF16: https://huggingface.co/ecogpt/humanizer-v195b
- Variante FP8: https://huggingface.co/ecogpt/humanizer-v195b-FP8
- Variante NVFP4 Hybrid: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Variante GGUF: https://huggingface.co/ecogpt/humanizer-v195b-GGUF
- Mini 27B: https://huggingface.co/ecogpt/humanizer-mini-27b
- Mini 14B: https://huggingface.co/ecogpt/humanizer-mini-14b
- Mini 9B: https://huggingface.co/ecogpt/humanizer-mini-9b
- Autor en Hugging Face: https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/
- Sobre EcoGPT: https://ecogpt.com/about
- Estudio EcoGPT: https://ecogpt.com/study
- ecogpt.co: https://www.ecogpt.co/
- Contacto comercial de Mistral AI: https://mistral.ai/contact/
