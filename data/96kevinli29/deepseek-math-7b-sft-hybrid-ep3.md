# 96kevinli29/DeepSeek-Math-7B-SFT-hybrid-ep3

## Resumen

DeepSeek-Math-7B-SFT-hybrid-ep3 es un checkpoint de ajuste supervisado (SFT) de parámetros completos sobre el modelo base deepseek-ai/deepseek-math-7b-base, desarrollado por 96kevinli29 en colaboración con la Sea-Fill Community. El modelo se ha entrenado durante tres épocas sobre 90.000 soluciones matemáticas formateadas con etiquetas think seguidas de una respuesta final enmarcada en `\boxed{}`, con el objetivo de inducir un razonamiento de cadena de pensamiento explícito antes de la respuesta. Se presenta como la contraparte de otra familia (Qwen3) de los checkpoints de SFT matemático del mismo autor.

El modelo resuelve el problema de dotar a un modelo base matemático de un formato de razonamiento estructurado y consistente, algo que el base no ofrece de forma nativa. Con 6.910.365.696 parámetros reales (aproximadamente 6,9 mil millones) y una ventana de contexto de 4.096 tokens, es un transformer causal de tipo decoder-only en la estela de la familia Llama. Su relevancia actual reside en que es un checkpoint de investigación reproducible: el autor publica el código de entrenamiento (base-model-sft-verl, sobre verl con FSDP) y documenta con precisión la composición del dataset híbrido.

No obstante, se trata de un checkpoint de investigación sin evaluación publicada en su model card, con contexto limitado a 4.096 tokens y entrenamiento exclusivamente en inglés y en dominio matemático. Es adecuado para experimentación y para estudiar el efecto del formato think en el SFT, no como modelo de producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (familia Llama, deepseek-math-7b-base) |
| Parametros totales | 6.910.365.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | en (inglés) |
| Licencia | other / deepseek (DeepSeek Model License, enlazada al repositorio de DeepSeek-Math) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base deepseek-math-7b-base: un transformer causal decoder-only de aproximadamente 6,9 mil millones de parámetros, sin mezcla de expertos ni mecanismos de atención lineal o híbridos SSM. El ajuste se realizó con SFT de parámetros completos (full-parameter SFT) durante tres épocas, usando FSDP y la librería verl sobre el clúster MeluXina de LuxProvide. El código de entrenamiento está publicado en el repositorio base-model-sft-verl del autor.

Los datos de entrenamiento son un híbrido de dos fuentes, condicionado por la ventana de 4.096 tokens del base: 30.371 trazas de razonamiento largas de OpenR1-Math-220k que caben en 3.900 tokens, y 59.829 soluciones de AMC/AIME de NuminaMath-CoT envueltas en el mismo formato think. En total, unas 90.000 soluciones. El autor advierte que dos tercios de las soluciones de entrenamiento son soluciones convencionales cortas reenvueltas como razonamiento, no trazas largas genuinas. No hay etapa de RL ni de preferencias (DPO/RLHF) tras el SFT; es un pipeline puramente supervisado y matemático.

## Capacidades

- Generación de texto y razonamiento matemático con cadena de pensamiento explícita en formato think antes de la respuesta final.
- Resolución de problemas de competición (AMC, AIME) y aritmética simbólica, con respuesta final encerrada en `\boxed{}`.
- Formato conversacional de un turno mediante la plantilla de chat incluida en el repositorio (`User: … / Assistant:  answer`).
- Generación con muestreo (temperature 0.7 en el ejemplo de la model card) y hasta 3.000 tokens nuevos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá de la traza think interna.
- Capacidad multilingüe limitada al inglés (idioma declarado: en).
- No dispone de visión, audio ni modo thinking conmutable; el razonamiento es siempre implícito en el formato de entrenamiento.

## Casos de uso

- Experimentación académica sobre SFT matemático: sirve para estudiar cómo afecta el formato think al comportamiento de un modelo base matemático, ya que el autor publica el código y la receta de datos de forma reproducible.
- Generación de soluciones paso a paso para problemas de competición: el modelo produce trazas de razonamiento y una respuesta final en `\boxed{}`, útil para construir datasets sintéticos de CoT matemático que luego se filtran o verifican.
- Evaluación comparativa entre familias: al ser la contraparte de los checkpoints Qwen3-SFT-Math del mismo autor, permite comparar el efecto del mismo pipeline de SFT sobre arquitecturas distintas.
- Filtrado y anotación de corpus matemáticos: puede generar soluciones candidatas para problemas de NuminaMath-CoT u otros conjuntos, que después se validan con un verificador simbólico.
- Tutoría matemática de un solo turno en inglés: con prompts que quepan en 4.096 tokens, puede explicar la resolución de un problema concreto con pasos intermedios.
- Reproducción de experimentos de investigación: dado que se documentan datasets, épocas, hardware y framework, es adecuado para replicar resultados y analizar la influencia del número de épocas o de la mezcla de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que es un checkpoint de investigación y que no se reporta ninguna evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 14 GB solo para pesos, más overhead de activaciones y caché KV; presupuesto práctico de 16-20 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 7-8 GB de pesos, con margen para contexto.
- VRAM estimada en cuantización de 4 bits: aproximadamente 4-5 GB de pesos; no se publican pesos GGUF en el repositorio, por lo que habría que generarlos a partir de los safetensors.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue con contexto completo y concurrencia; RTX 4090 (24 GB) para inferencia en fp16 de una sola petición.
- Cabe en GPU de consumo: sí, en RTX 4090 en fp16 y en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (soporte nativo documentado), text-generation-inference (tag endpoints_compatible) y vLLM; llama.cpp u Ollama requerirían convertir previamente los pesos a GGUF.
- Latencia y throughput: no disponible; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Entrenamiento | Licencia | Evaluación publicada |
|---|---|---|---|---|---|
| DeepSeek-Math-7B-SFT-hybrid-ep3 | 6,91 B | 4.096 | SFT matemático, 90K soluciones, 3 épocas | DeepSeek Model License | No |
| deepseek-ai/deepseek-math-7b-base (modelo base) | ~7 B | 4.096 | Preentrenamiento + entrenamiento matemático del autor original | DeepSeek Model License | Sí, en su model card original |
| Qwen3-4B-SFT-Math (mismo autor) | ~4 B | no disponible en esta ficha | SFT matemático del mismo pipeline | según Qwen3 | No |
| Qwen3-8B-SFT (SeaFill2025) | ~8 B | no disponible en esta ficha | SFT matemático del mismo pipeline | según Qwen3 | No |

La comparación relevante es con el modelo base del que deriva: este checkpoint añade el formato think y el estilo de respuesta en `\boxed{}`, pero no aporta una mejora de capacidad demostrada al no haber evaluación. Frente a los checkpoints Qwen3 del mismo autor, la diferencia principal es la familia arquitectónica y el tamaño, no el pipeline de entrenamiento.

## Limitaciones y advertencias

- Contexto de solo 4.096 tokens: prompt y respuesta deben caber juntos en esa ventana, lo que limita problemas largos y conversaciones multi-turno.
- Dos tercios de los datos de entrenamiento son soluciones cortas reenvueltas como razonamiento, no trazas largas genuinas; el modelo puede producir razonamientos aparentes pero poco profundos.
- Entrenamiento exclusivamente matemático y sin etapa de RL: el rendimiento en tareas generales, código o diálogo no está respaldado por el entrenamiento.
- Idioma limitado al inglés; no se garantiza calidad en castellano u otros idiomas.
- Riesgo de alucinación en pasos intermedios y en la respuesta final; conviene verificar con un comprobador simbólico.
- No se reportan evaluaciones ni análisis de sesgos; no hay evidencia de robustez en producción.
- Licencia DeepSeek Model License: es necesario revisar sus términos para uso comercial, ya que no es una licencia permisiva tipo Apache 2.0.
- Checkpoint de investigación con muy poca adopción (124 descargas, 0 likes en el momento de la consulta); no hay garantía de mantenimiento.
- El repositorio no incluye pesos cuantizados, por lo que el despliegue eficiente exige conversión previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/DeepSeek-Math-7B-SFT-hybrid-ep3
- Modelo base: https://huggingface.co/deepseek-ai/deepseek-math-7b-base
- Licencia del modelo base: https://github.com/deepseek-ai/DeepSeek-Math/blob/main/LICENSE-MODEL
- Dataset OpenR1-Math-220k: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset NuminaMath-CoT: https://huggingface.co/datasets/AI-MO/NuminaMath-CoT
- Código de entrenamiento del autor: https://github.com/96kevinli29/base-model-sft-verl
- Framework verl: https://github.com/volcengine/verl
- Checkpoint Qwen3-4B-SFT-Math del mismo autor: https://huggingface.co/96kevinli29/Qwen3-4B-SFT-Math
- Checkpoint Qwen3-8B-SFT de SeaFill2025: https://huggingface.co/SeaFill2025/Qwen3-8B-SFT
- Comunidad Sea-Fill: https://huggingface.co/SeaFill2025
