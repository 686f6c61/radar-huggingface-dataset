# jiuban09/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic

## Resumen
DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic es un ajuste fino derivado de Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B, un modelo de razonamiento de 4B parametros destilado a partir de respuestas generadas por DeepSeek-V4-Pro en modo Max Effect. El autor del repositorio, jiuban09, ha aplicado sobre ese modelo base una ablacion selectiva de rangos arbitrarios (Arbitrary-Rank Ablation, ARA) mediante la herramienta Heretic v2.0.0, cuyo objetivo es reducir la tasa de rechazos del modelo original manteniendo al maximo el comportamiento previo.

El modelo resuelve un problema concreto: el modelo base, pese a su enfoque matematico y STEM, presentaba una tasa de rechazo de 99/100 en las pruebas del autor. Tras la intervencion Heretic, esa cifra baja a 5/100 con una divergencia KL de 0.0378 respecto al original, lo que indica que la mayor parte de la distribucion de salida se conserva. Es relevante para quienes necesitan un modelo de 4B con razonamiento estructurado y baja tasa de negativa a responder, desplegable en hardware modesto.

Arquitectonicamente es un transformer denso de 4.539.265.536 parametros (4,54B), sin mezcla de expertos, con capacidades multimodales de imagen a texto segun los tags del repositorio, y con soporte declarado para seis idiomas: ingles, chino, coreano, japones, espanol y ruso. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5), tags qwen3_5, image-text-to-text |
| Parametros totales | 4.539.265.536 (4,54B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (repo en safetensors; se menciona evaluacion MTP-Q8) |
| Idiomas soportados | Ingles, chino, coreano, japones, espanol, ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo base es un ajuste fino de Qwen3.5-4B orientado a razonamiento, destilado a partir de respuestas de DeepSeek-V4-Pro en modo Max Effect. El pipeline de entrenamiento sigue la misma receta que la version de 9B del mismo autor e incluye aproximadamente 250.000 muestras centradas en matematicas y STEM, con SFT (supervised fine-tuning) como etapa principal segun los tags. Los tags tambien mencionan distillation y mtp (multi-token prediction), lo que sugiere que el entrenamiento incorpora prediccion multi-token como objetivo auxiliar.

La intervencion Heretic v2.0.0 aplica una ablacion de rangos arbitrarios (ARA) sobre las capas 16 a 32 del modelo, con los siguientes hiperparametros: preserve_good_behavior_weight 0.9854, steer_bad_behavior_weight 0.0002, overcorrect_relative_weight 0.6587 y neighbor_count 10. Esta tecnica modifica direcciones en el espacio de activaciones para suprimir el comportamiento de rechazo sin reentrenar los pesos de forma convencional, lo que explica la baja divergencia KL (0.0378) respecto al modelo original.

## Capacidades
- Generacion de texto y razonamiento multi-paso con descomposicion explicita de problemas, aprendida por destilacion de un profesor de mayor capacidad.
- Razonamiento matematico y cientifico (STEM), con aproximadamente 250.000 muestras de entrenamiento especificas del dominio.
- Capacidades multimodales de imagen a texto segun el tag image-text-to-text del repositorio.
- Soporte multilingue en ingles, chino, coreano, japones, espanol y ruso.
- Baja tasa de rechazo: 5/100 en las pruebas del autor frente a 99/100 del modelo base.
- Etiquetas think para modos de razonamiento explicito, segun los tags reasoning del modelo base.
- Compatibilidad con text-generation-inference y endpoints_compatible para despliegue como API.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.

## Casos de uso
- Tutoria de matematicas y ciencias: el modelo puede descomponer problemas de algebra, calculo o fisica en pasos intermedios gracias a su entrenamiento con 250.000 muestras STEM y a los patrones de solucion multi-paso heredados de DeepSeek-V4-Pro.
- Generacion de explicaciones tecnicas sin rechazos: en escenarios de documentacion cientifica o educativa donde el modelo base declinaria responder por sus filtros, esta version mantiene la respuesta con una tasa de rechazo del 5%.
- Despliegue en hardware de consumo: con 4,54B parametros, cabe en GPUs de gama media y permite inferencia local en entornos con recursos limitados, util para prototipos y pruebas offline.
- Procesamiento de documentos con imagenes: gracias al tag image-text-to-text, puede emplearse para extraer y razonar sobre contenido de figuras, diagramas o capturas en flujos de analisis documental.
- Atencion multilingue en seis idiomas: adecuado para asistentes que deban alternar entre ingles, chino, coreano, japones, espanol y ruso en una misma sesion.
- Investigacion sobre alineacion y censura: la publicacion de los hiperparametros ARA y de las metricas de rechazo y KL lo convierte en un caso de estudio reproducible para analizar tecnicas de ablacion y su impacto en el comportamiento del modelo.
- Integracion como endpoint compatible: el tag endpoints_compatible facilita servirlo detras de una API compatible con TGI en pipelines de generacion existentes.

## Benchmarks y rendimiento
Los unicos datos publicados en la informacion disponible son las metricas de la intervencion Heretic:

| Metrica | Este modelo | Modelo original (Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B) |
|---|---|---|
| Rechazos | 5/100 | 99/100 |
| Divergencia KL | 0.0378 | 0 (por definicion) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: con 4,54B parametros en safetensors (fp16/bf16), aproximadamente 9 GB de pesos; en cuantizacion de 8 bits unos 4,5-5 GB y en 4 bits unos 2,5-3 GB, mas overhead de contexto y cache KV (estimaciones a partir del tamano del repo de 9,3 GB, no confirmadas por el autor).
- GPU recomendadas: A100 o H100 para despliegue de produccion con alta concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16 con comodidad.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 8 bits, y en tarjetas de 6-8 GB en 4 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag tgi), y por compatibilidad de formato safetensors, vLLM y llama.cpp/Ollama previa conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (jiuban09) | 4,54B | No disponible | Razonamiento STEM destilado, sin censura | Apache 2.0 | 5/100 rechazos, KL 0.0378 |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B | 4,54B | No disponible | Razonamiento STEM destilado | Apache 2.0 | 99/100 rechazos, modelo base |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic | ~9B (segun nombre) | No disponible | Version 9B sin censura | No disponible | Misma receta Heretic, mayor tamano |
| xtools-at/Qwen3.5-4B-DeepThought-STEM | ~4B | No disponible | Ajuste cientifico sobre este modelo | No disponible | Derivado del mismo linaje |

## Limitaciones y advertencias
- La ablacion Heretic suprime el comportamiento de rechazo, pero no elimina los sesgos subyacentes del modelo base ni garantiza respuestas correctas en dominios sensibles; la ausencia de rechazo no equivale a calidad factual.
- Riesgo de alucinacion: como todo modelo de 4B destilado, puede generar razonamientos plausibles pero incorrectos, especialmente en matematicas de varios pasos fuera de la distribucion de entrenamiento.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar tareas de contexto largo con garantias.
- El rendimiento multilingue fuera de los seis idiomas declarados no esta evaluado; el espanol figura en la lista pero sin metricas especificas.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo deriva de un ajuste fino de Qwen3.5 y de respuestas destiladas de DeepSeek-V4-Pro; conviene revisar las condiciones de los modelos originales antes de un despliegue comercial.
- La model card no documenta el numero de tokens de entrenamiento totales ni la composicion exacta del dataset mas alla de las 250.000 muestras STEM.
- El repositorio tiene 309 descargas y 0 likes en el momento de la consulta, con una unica version publicada; no hay evidencia de validacion independiente de las metricas de rechazo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jiuban09/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Modelo base: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B
- Version 9B sin censura: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Ajuste STEM derivado: https://huggingface.co/xtools-at/Qwen3.5-4B-DeepThought-STEM
- Heretic: https://heretic-project.org
