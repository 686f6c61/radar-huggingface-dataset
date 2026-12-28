# eyupcanakman/streamed-experts-qwen35

## Resumen

`streamed-experts-qwen35` es un artefacto de investigación publicado por Eyüp Can Akman que contiene únicamente los tensores entrenados (atención, routers, expertos compartidos y sus compuertas) de un experimento de destilación sobre Qwen3.5-35B-A3B-Base. La idea explorada es fragmentar cada experto del modelo MoE en cuatro piezas, de modo que el router seleccione ocho piezas por capa en lugar de ocho expertos completos, lo que equivale aproximadamente al peso de dos expertos.

El experimento quedó inacabado el 23 de octubre de 2026 por falta de tiempo de GPU, y el propio autor lo etiqueta como un "experimento sin terminar" que no sirve para ejecutar Qwen en local. Se entrenó durante 100 millones de tokens para imitar las probabilidades de siguiente token del modelo original, y el resultado es una recuperación parcial de calidad (0.771 en MMLU frente a 0.829, y 0.820 en GSM8K frente a 0.850) pero sin ninguna ganancia práctica en tamaño descargado o rendimiento frente a modelos densos pequeños.

Su relevancia es académica: documenta la curva de degradación al trocear expertos y deja constancia de que ni la destilación ni los esquemas posteriores de 16 piezas lograron superar a un Qwen3 1.7B denso. No es un modelo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts derivada de Qwen3.5-35B-A3B (expertos troceados en 4 piezas; base con atención transformér) |
| Parametros totales | 1.493.985.920 en el checkpoint publicado (no incluye el banco de expertos completo, embeddings ni capa de salida) |
| Parametros activos | 8 piezas por capa equivalen al peso de 2 expertos; dato exacto de parámetros activos no disponible |
| Longitud de contexto | no disponible en la model card (evaluación con prompts truncados a 2.048 tokens) |
| Tipos de cuantizacion | Piezas de experto redondeadas a 4 bits en las pruebas reportadas; pesos publicados en bfloat16; no hay GGUF |
| Idiomas soportados | no disponible (hereda el tokenizador del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors` 2.99 GB, `piece_order.safetensors` 10 MB) |

## Arquitectura y entrenamiento

Es una variante de mixture-of-experts sobre Qwen3.5-35B-A3B-Base. En el modelo original, cada experto es una red de dos capas y el router elige 8 expertos por capa y token. En esta versión cada experto se corta en 4 piezas y el router elige 8 piezas por capa, lo que suma el peso de 2 expertos. El checkpoint incluye 570 tensores (atención, routers, expertos compartidos y compuertas, y una escala por capa) junto con `piece_order.safetensors`, la permutación que agrupa las 512 unidades internas de cada experto en sus 4 piezas.

El entrenamiento consistió en 100 millones de tokens para replicar las probabilidades de siguiente token del modelo publicado (destilación a nivel de token), usando texto procedente de FineWeb-Edu, FineMath, codeparrot-clean y Wikipedia. No hay información sobre RLHF ni DPO. El autor señala que no se limitó el número de piezas distintas por documento: sobre un documento de 512 tokens se tocaron unas 346 piezas por capa, unos 5.612 MB de piezas en total. Las ejecuciones con expertos cortados en 16 piezas citadas en el write-up no están incluidas en el repositorio.

## Capacidades

- Generación de texto autoregresiva únicamente tras reconstruir el modelo base completo: los archivos publicados no son un modelo cargable por sí solos.
- Razonamiento y respuesta a preguntas de opción múltiple: 0.771 en MMLU (57 materias, 14.042 preguntas).
- Resolución de problemas aritméticos de primaria: 0.820 en GSM8K (primeros 400 problemas).
- Enrutamiento aprendizaje: routers entrenados que seleccionan piezas de experto por capa y token.
- Capacidades en castellano: no verificadas ni documentadas.
- Tool calling, uso de agentes, modo thinking, visión o audio: no documentados.
- No hay soporte en llama.cpp ni archivo GGUF.

## Casos de uso

- Reproducción de investigación sobre fragmentación de expertos en MoE: cargar Qwen3.5-35B-A3B-Base, aplicar `piece_order.safetensors` con el módulo `qwen_pieces` del repositorio y copiar los tensores por nombre para medir la pérdida de calidad frente al modelo original.
- Estudio de destilación por probabilidades de token: usar el checkpoint como referencia para comparar destilados entrenados con el pipeline del autor (transformers 5, fla-core 0.5.2, flash-linear-attention 0.5.2).
- Análisis de coste de descarga de piezas: medir cuántas piezas se activan por documento (aproximadamente 346 por capa en un documento de 512 tokens) para evaluar el compromiso entre memoria descargada y calidad.
- Validación de benchmarks reproducibles: reejecutar MMLU completo y GSM8K parcial con los mismos prompts truncados a 2.048 tokens y comparar con las cifras publicadas (0.771 y 0.820).
- Comparación de esquemas de troceado: emplear este checkpoint (4 piezas) como línea base frente a los esquemas de 16 piezas del write-up que no se publican.
- Revisión metodológica en entornos educativos: usar el repositorio como caso práctico de cómo se documenta un experimento fallido en IA abierto y cuánto de un modelo grande se puede destilar con recursos limitados.

## Benchmarks y rendimiento

| Configuracion | MMLU | GSM8K |
|---|---:|---:|
| Modelo publicado, 8 expertos por capa | 0.829 | 0.850 |
| 8 piezas de 4 por experto, antes de entrenar | 0.509 | 0.173 |
| Estos pesos | 0.771 | 0.820 |

Metodología: MMLU sobre las 14.042 preguntas completas (error estándar aproximado de 0.003); GSM8K sobre los primeros 400 problemas; ambos con cinco ejemplos resueltos antes de la pregunta y prompts truncados a 2.048 tokens. En las filas de piezas solo las piezas de experto se redondearon a 4 bits; el resto se ejecutó en bfloat16. El autor indica que en variantes posteriores de 16 piezas el mejor entrenado obtuvo 0.406 frente a 0.570 de un Qwen3 1.7B denso de 887 MB.

## Requisitos de hardware

- Requiere además el checkpoint completo de Qwen/Qwen3.5-35B-A3B-Base, unos 72 GB de archivos; los archivos de este repositorio (aproximadamente 3 GB) no forman un modelo cargable.
- El autor ejecutó las pruebas en una tarjeta de 96 GB de VRAM con transformers 5, fla-core 0.5.2 y flash-linear-attention 0.5.2; no probó tarjetas más pequeñas.
- VRAM estimada para inferencia: no disponible; en el esquema original con expertos en 4 bits se documentaron unos 5.612 MB de piezas tocadas por capa en un documento de 512 tokens.
- GPU recomendadas: tarjeta de 96 GB como la usada por el autor (por ejemplo H100 o A100 de 80/96 GB); no hay datos para RTX 4090 ni consumer GPU.
- Despliegue: no hay GGUF ni soporte en llama.cpp; no hay integración documentada con vLLM, TGI u Ollama. La única vía es el código del repositorio del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | GSM8K | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| streamed-experts-qwen35 (este) | 1.49B en el checkpoint publicado | no disponible | 0.771 | 0.820 | Apache-2.0 | Hugging Face; requiere Qwen3.5-35B-A3B-Base (72 GB) |
| Qwen3.5-35B-A3B-Base (modelo original) | 35B MoE, 8 expertos activos por capa | no disponible | 0.829 | 0.850 | Apache-2.0 | Hugging Face |
| Qwen3 1.7B denso | 1.7B | no disponible | 0.570 | no disponible | informacion no disponible | Hugging Face |
| Esquema de 16 piezas del autor | no disponible | no disponible | 0.406 | no disponible | Apache-2.0 | no publicado |

## Limitaciones y advertencias

- Es un artefacto de investigación inacabado; el autor recomienda no usarlo para ejecutar Qwen en local.
- No es un modelo completo: faltan banco de expertos, tabla de embeddings, capa de salida y demás pesos no entrenados; `from_pretrained` no puede cargarlo.
- No hay GGUF ni soporte en llama.cpp; no se ha validado en tarjetas de menos de 96 GB.
- El código de ejemplo de la model card no fue ejecutado por el autor contra estos archivos; hay que integrarlo manualmente con `remote_experts/qwen_pieces.py`.
- Riesgo de alucinación: no cuantificado, pero la degradación de MMLU (-0.058) y GSM8K (-0.030) respecto al modelo original indica menor fiabilidad.
- Sesgos: no documentados; el entrenamiento usó FineWeb-Edu, FineMath, codeparrot-clean y Wikipedia, con los sesgos propios de esas fuentes.
- Idiomas: no hay evaluación ni lista de idiomas; el tokenizador es el del modelo base.
- Licencia Apache-2.0 compatible con uso comercial, pero el autor no recomienda producción; el código en GitHub es MIT salvo el código copiado de SmallThinker, en Apache-2.0.
- Los esquemas prometedores de 16 piezas no están publicados, por lo que las conclusiones sobre reducción de descarga no son reproducibles con este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/eyupcanakman/streamed-experts-qwen35
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B-Base
- Write-up del proyecto: https://lab.eyupcanakman.com/streamed-experts/
- Código y logs: https://github.com/eyupcanakman/ai-ml-lab/tree/main/streamed-experts
