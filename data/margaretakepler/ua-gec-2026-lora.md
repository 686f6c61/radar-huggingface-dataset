# margaretakepler/ua-gec-2026-lora

## Resumen

`margaretakepler/ua-gec-2026-lora` es un adaptador LoRA para corrección gramatical de ucraniano (GEC, *Grammatical Error Correction*), construido sobre el modelo base `INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0`. Lo desarrolla el usuario `margaretakepler` como entrega final para la competición de Kaggle "Ukrainian Grammatical Error Correction MSc 2026" (tarea de la UCU). Su función es recibir un documento en ucraniano y devolver la versión corregida completa, no solo una lista de errores.

El adaptador se entrenó sobre los 1.418 documentos del `train.csv` de la competición y es la media exacta de dos adaptadores LoRA entrenados con la misma receta y semillas distintas (`seed42` y `seed7`), cuyos rangos se concatenan, manteniendo un único adaptador sobre un único modelo base. El repositorio ocupa 2,2 GB y contiene pesos en formato safetensors gestionados con la librería `peft`.

Su relevancia es acotada pero clara: demuestra un flujo de ajuste fino eficiente (LoRA sobre un modelo de 4,3B en bf16) para una tarea lingüística de bajo recurso como la corrección gramatical en ucraniano, con un coste de entrenamiento e inferencia asequible en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Gemma 3 (modelo base MamayLM-Gemma-3-4B-IT-v1.0) |
| Parametros totales | 4,3B en el modelo base; el adaptador LoRA suma r=128 sobre todas las proyecciones de atención y MLP (número exacto de parámetros del adaptador no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor indica inferencia en bf16; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base se carga por separado |
| Libreria | peft |
| Tamano del repositorio | 2,2 GB |
| Modelo base | INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 (revisión `d412311be458242624cf1206c0679fa2fd0defdb`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MamayLM-Gemma-3-4B-IT-v1.0, un modelo de la familia Gemma 3 de Google ajustado para ucraniano por INSAIT-Institute. El ajuste se realizó con LoRA de rango 128 y alpha 128 sobre todas las proyecciones de atención y MLP. El entrenamiento usó 2 épocas, tasa de aprendizaje 0,0002 con schedule coseno, y la pérdida se calculó únicamente sobre la parte corregida (loss on the correction only). La decodificación es greedy.

Los datos de entrenamiento son los 1.418 documentos UA-GEC del `train.csv` de la competición. El adaptador final es la media exacta de dos adaptadores entrenados con la misma receta y semillas 42 y 7, cuyos rangos se concatenan. El autor advierte que el modelo también se entrenó sobre los 150 documentos de validación de UA-GEC, por lo que no existe una puntuación de validación limpia sobre ese conjunto; la misma receta sin esos documentos alcanzó F1 62,7 en validación. No se documenta el número de tokens de entrenamiento ni la composición detallada del dataset más allá de los documentos citados.

## Capacidades

- Corrección gramatical de documentos completos en ucraniano: devuelve la versión corregida entera del texto de entrada.
- Corrección a nivel de edición (edición de palabras, puntuación y ortografía), evaluada con la métrica de F1 a nivel de edición de la competición.
- Generación de texto en ucraniano heredada del modelo base MamayLM-Gemma-3-4B-IT-v1.0.
- Decodificación greedy para resultados deterministas.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento (etiquetas think).
- Capacidad multilingüe: no disponible; el adaptador está orientado exclusivamente a ucraniano.

## Casos de uso

- Corrección automática de documentos administrativos en ucraniano: el adaptador puede procesar textos completos y devolver la versión corregida, útil para normalizar comunicaciones oficiales antes de su publicación.
- Revisión de artículos periodísticos y editoriales: integrado en un pipeline de prepublicación, corrige errores gramaticales y de puntuación en ucraniano con una pasada greedy determinista.
- Limpieza de corpus para entrenamiento de modelos: se puede usar para normalizar texto ucraniano recopilado de fuentes diversas antes de incorporarlo a un dataset de preentrenamiento o ajuste fino.
- Corrección de redacciones y trabajos académicos: el modelo devuelve el texto corregido completo, lo que facilita la revisión de trabajos de estudiantes en ucraniano.
- Herramienta de apoyo en plataformas de aprendizaje de ucraniano: permite mostrar al usuario la versión corregida de sus textos y señalar implícitamente los errores mediante la comparación de original y corregido.
- Preprocesado en sistemas de atención al cliente: normaliza mensajes de usuarios en ucraniano antes de pasarlos a un sistema de clasificación o respuesta automática.
- Evaluación comparativa de métodos GEC: sirve como referencia reproducible (receta, semillas y métrica documentadas) para investigaciones sobre corrección gramatical en lenguas eslavas.

## Benchmarks y rendimiento

El autor publica únicamente la evaluación sobre `val_omni` (100 documentos OmniGEC no usados en entrenamiento), con la métrica de F1 a nivel de edición de la competición:

| Conjunto | F1 | Precisión | Recall |
|---|---:|---:|---:|
| val_omni | 38,1 | 55,6 | 29,0 |

No hay puntuación sobre el conjunto `val` de UA-GEC porque el modelo se entrenó también con esos 150 documentos; la misma receta sin ellos alcanzó F1 62,7 en validación. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12 GB libres con el modelo base de 4,3B en bf16 y batch size 8; el autor indica reducir `--batch-size` para menos memoria.
- GPU recomendadas: no se especifican modelos concretos; cualquier GPU con al menos 12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100) debería ser suficiente en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más de VRAM; con cuantización no documentada no se puede confirmar para GPUs de 8 GB.
- Opciones de despliegue: el autor proporciona `predict.py` que lee `gec_config.json` del repositorio para el modelo base y el prompt; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni especificaciones de modelos comparables en la información proporcionada. Como referencia estructural, el único punto de comparación documentado es la misma receta sin los documentos de validación de UA-GEC, que obtuvo F1 62,7 en validación frente al F1 38,1 en `val_omni` del adaptador final. No hay comparativa con otros sistemas GEC para ucraniano.

## Limitaciones y advertencias

- El adaptador se entrenó también con los 150 documentos de validación de UA-GEC, por lo que las métricas sobre ese conjunto están contaminadas y no son válidas como evaluación independiente.
- El rendimiento en `val_omni` es bajo en recall (29,0) pese a una precisión aceptable (55,6), lo que indica que el modelo deja sin corregir una parte importante de los errores.
- El modelo está especializado exclusivamente en ucraniano; no se documenta comportamiento en otros idiomas.
- La licencia no está disponible, lo que impide confirmar si se permite uso comercial; además, el uso está condicionado por la licencia del modelo base MamayLM-Gemma-3-4B-IT-v1.0.
- Riesgo de alucinación y de introducir cambios no solicitados en el texto: al devolver el documento corregido completo, cualquier error de generación afecta al texto final.
- No se documenta la longitud máxima de contexto soportada, lo que limita el procesamiento de documentos largos sin fragmentación.
- No se documentan cuantizaciones ni opciones de despliegue en servidores de inferencia estándar (vLLM, TGI, Ollama), lo que complica su integración en producción.
- El repositorio tiene 58 descargas y 0 likes en el momento de la consulta; es un artefacto de competición, no un modelo con soporte o mantenimiento continuado.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/margaretakepler/ua-gec-2026-lora
- Modelo base MamayLM-Gemma-3-4B-IT-v1.0: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- No se han encontrado en la búsqueda web enlaces adicionales relevantes (papers, blogs, repositorios o demos) sobre este modelo.
