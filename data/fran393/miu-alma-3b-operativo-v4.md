# Fran393/miu-alma-3b-operativo-v4

## Resumen

MIU ALMA 3B operativo v4 es un adaptador LoRA (QLoRA de 4 bits, rango 16) publicado por Fran393 sobre el modelo base Qwen/Qwen2.5-3B-Instruct. No es un modelo completo, sino un conjunto de pesos delta que se carga junto al modelo base mediante la librería PEFT de Hugging Face. Su propósito declarado es reforzar la "especialidad operativa del ecosistema MIU", un conjunto de comportamientos y conocimientos propio del autor, sin degradar las capacidades generales que ya trae Qwen2.5-3B-Instruct.

El adaptador se entrenó con SFT sobre 922 filas del dataset Jaime333/miu-replay-sinaptico, una mezcla estratificada de datos antiguos (claims y axiomas), la versión operativa v3, "sinapsis fuertes", nodos salientes y trazas. El entrenamiento se realizó en una GPU T4 en fp16 durante 693 pasos (3 épocas), con una pérdida que descendió de 3,13 en el paso 10 a un mínimo de 0,60 en el paso 540 y terminó en 0,83 en el paso 690.

El modelo es relevante únicamente dentro del proyecto MIU del autor: no hay evaluación pública de v4, la versión anterior (v3) obtuvo 11,5/20 en un conjunto fijo de 20 preguntas, y el repositorio no registra descargas ni valoraciones. Está publicado bajo licencia Apache 2.0 y declara soporte exclusivo para español.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre Qwen2.5-3B-Instruct (transformer decoder-only) |
| Parámetros totales | No disponible (adaptador r16; el modelo base Qwen2.5-3B-Instruct tiene ~3.000 millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantización | QLoRA 4-bit durante el entrenamiento; el adaptador se distribuye en safetensors (fp16/fp32 según PEFT) |
| Idiomas soportados | Español (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base Qwen/Qwen2.5-3B-Instruct |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-3B-Instruct, un transformer decoder-only de la familia Qwen2.5. El ajuste se realizó con LoRA de rango 16 en precisión QLoRA de 4 bits, mediante SFT con la librería TRL. El dataset de entrenamiento, Jaime333/miu-replay-sinaptico, contiene 922 filas con una mezcla estratificada de datos: "suelo antiguo" (claims y axiomas), la versión operativa v3, "sinapsis fuertes", nodos salientes y trazas fuertes. El objetivo declarado es consolidar el comportamiento operativo del ecosistema MIU sin sobrescribir las habilidades previas del modelo base, mediante una estrategia de replay.

El entrenamiento se ejecutó durante 693 pasos (3 épocas) en una GPU T4 en fp16, con fecha 2026-12-14. La pérdida registrada fue de 3,13 en el paso 10, un mínimo de 0,60 en el paso 540 y 0,83 en el paso 690. El zip de origen tiene md5 688200233e732ce15feb257cf67f5f4d. No se documentan innovaciones técnicas adicionales como decodificación especulativa, atención lineal ni técnicas de RLHF o DPO.

## Capacidades

- Generación de texto en español heredada de Qwen2.5-3B-Instruct.
- Comportamiento "operativo" específico del ecosistema MIU: aplicación de claims, axiomas y trazas definidos por el autor.
- Razonamiento y código heredados del modelo base (no verificados específicamente tras el ajuste).
- Soporte de tool calling / function calling heredado del modelo base (no verificado tras el ajuste).
- Capacidades multilingües limitadas al español según la model card (el modelo base soporta más idiomas, pero el adaptador declara solo `es`).
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Automatización interna del ecosistema MIU: el adaptador aplica los axiomas y claims del proyecto del autor en flujos de decisión o generación de respuestas operativas, aprovechando el entrenamiento específico sobre el dataset miu-replay-sinaptico.
- Asistente de dominio en español: para tareas de generación de texto en castellano dentro de un dominio acotado, el adaptador añade comportamiento específico sobre el modelo base sin necesidad de reentrenar desde cero.
- Prototipado rápido con LoRA: al ser un adaptador PEFT de 0,1 GB, permite experimentar con ajustes sobre Qwen2.5-3B-Instruct en hardware modesto (una T4 fue suficiente para entrenar).
- Investigación sobre replay estratificado: el dataset y la receta (mezcla de datos antiguos y nuevos) sirven como caso de estudio para estudiar cómo consolidar conocimiento sin olvido catastrófico en modelos pequeños.
- Despliegue en entornos con recursos limitados: al combinarse con Qwen2.5-3B-Instruct cuantizado, puede ejecutarse en GPU de consumo para tareas de texto en español.
- Evaluación comparativa de versiones: útil para comparar v3 (11,5/20 en un set fijo de 20 preguntas) frente a v4 una vez se complete la evaluación pendiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para la versión v4. La model card indica que la evaluación de v4 contra el set fijo de 20 preguntas está pendiente. Como referencia, la versión anterior (Fran393/miu-alma-3b-operativo-v3) obtuvo 11,5/20 en ese mismo set.

| Modelo | Evaluación | Resultado |
|---|---|---|
| miu-alma-3b-operativo-v3 | Set fijo de 20 preguntas | 11,5/20 |
| miu-alma-3b-operativo-v4 | Set fijo de 20 preguntas | Pendiente |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible específicamente para el adaptador; depende del modelo base Qwen2.5-3B-Instruct. En fp16 el modelo base ronda los 6-7 GB de VRAM; en cuantización 4-bit, aproximadamente 2-3 GB.
- GPU recomendadas: no disponible en la información proporcionada. El entrenamiento se realizó en una NVIDIA T4, lo que indica que el ajuste cabe en GPU de gama media.
- GPU de consumo: el modelo base de 3B puede ejecutarse en GPUs de consumo con 6-8 GB de VRAM o más (por ejemplo, RTX 3060 en adelante), aunque no se documenta explícitamente.
- Opciones de despliegue: PEFT + transformers (librería declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI; el adaptador requiere cargarse junto al modelo base.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No hay datos de rendimiento publicados para v4, por lo que la comparativa se limita a características estructurales.

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| miu-alma-3b-operativo-v4 | Adaptador LoRA sobre Qwen2.5-3B-Instruct | ~3B (base) + LoRA r16 | No disponible (heredado del base) | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen2.5-3B-Instruct | Modelo completo | ~3B | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| miu-alma-3b-operativo-v3 | Adaptador LoRA sobre Qwen2.5-3B-Instruct | ~3B (base) + LoRA | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de 3B en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el adaptador hereda los sesgos del modelo base Qwen2.5-3B-Instruct y los del dataset miu-replay-sinaptico, que no está documentado en detalle.
- Riesgo de alucinación: presente, como en cualquier modelo generativo de 3B; el ajuste sobre datos propietarios del autor puede incrementar la confianza en afirmaciones del dominio MIU sin verificación externa.
- Limitaciones de contexto o idioma: la model card declara únicamente español; el contexto efectivo depende del modelo base y no se especifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el adaptador depende de Qwen2.5-3B-Instruct, cuya licencia también es Apache 2.0; conviene verificar los términos del dataset de entrenamiento.
- Caveats para producción: el modelo no tiene evaluación pública de v4, cero descargas y cero valoraciones; el rendimiento de v3 (11,5/20) sugiere un desempeño modesto en el set de evaluación del autor. No se recomienda su uso en producción sin una evaluación propia.
- Al ser un adaptador LoRA, no puede desplegarse de forma independiente: requiere cargar el modelo base Qwen/Qwen2.5-3B-Instruct y la librería PEFT.

## Enlaces

- Hugging Face: https://huggingface.co/Fran393/miu-alma-3b-operativo-v4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Versión anterior: https://huggingface.co/Fran393/miu-alma-3b-operativo-v3
- Dataset: https://huggingface.co/datasets/Jaime333/miu-replay-sinaptico
