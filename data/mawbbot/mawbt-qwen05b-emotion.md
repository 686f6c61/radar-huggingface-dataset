# mawbbot/mawbt-qwen05b-emotion

## Resumen

MawbT emotion es un adaptador LoRA de rango 8 publicado por el usuario mawbbot sobre el modelo base Qwen/Qwen2.5-0.5B. Su proposito es la clasificacion de emociones en texto corto, devolviendo una unica palabra entre seis posibles: sadness, joy, love, anger, fear y surprise, siguiendo el etiquetado del dataset dair-ai/emotion. Forma parte de un portafolio personal de adaptadores pequenos y reproducibles denominado MawbT, del que este es el tercer artefacto tras uno de QA extractiva (SQuAD) y otro de resumen abstractivo (xsum).

El modelo resuelve un problema acotado: convertir un modelo de generacion de texto de 0,5 mil millones de parametros en un clasificador de emociones que responde en formato estricto de una sola palabra. Segun la model card, el modelo base sin adaptador responde con frases completas e ignora la instruccion de formato, mientras que el adaptador eleva la exactitud estricta del 0 % al 71,9 % sobre 64 filas de evaluacion reservadas.

Es relevante por su naturaleza didactica y reproducible: el entrenamiento completo se ejecuto en una GPU Quadro P2200 de 5 GB con un pico de 1,98 GB de memoria, lo que demuestra que es posible ajustar tareas de clasificacion sobre modelos pequenos con recursos muy limitados. No obstante, se trata de un artefacto de portafolio con cero descargas y sin publicacion de benchmarks estandar, por lo que su uso en produccion debe considerarse experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B) con adaptador LoRA |
| Parametros totales | ~498 M (modelo base) + 1.081.344 parametros entrenables en el adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5-0.5B soporta 32 768 tokens, dato no confirmado para este adaptador) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; el base admite cuantizacion estandar de transformers) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base Qwen/Qwen2.5-0.5B |
| Rango LoRA | 8 (alpha 16, dropout 0,05) |
| Modulos adaptados | q_proj, k_proj, v_proj, o_proj |
| Tamano del repo | 0,0 GB (adaptador de ~4 MB en fp16) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B, un transformer decoder-only de la familia Qwen2.5. El ajuste emplea LoRA con rango 8, alpha 16 y dropout 0,05 sobre las proyecciones de atencion q, k, v y o, lo que deja 1.081.344 parametros entrenables de los aproximadamente 498 millones del modelo base. El entrenamiento se realizo en fp16 con gradient checkpointing.

Los datos provienen del dataset dair-ai/emotion, con 2000 ejemplos de entrenamiento y 256 de evaluacion reservada, en modo streaming. El prompt de entrenamiento pide la emocion dominante y una unica palabra entre las seis etiquetas. Se entrenaron 1000 pasos con batch de 2 y learning rate 2e-4, y la perdida descendio de 6,16 a 0,0124. Todo el proceso se ejecuto en una Quadro P2200 de 5 GB con un pico de 1,98 GB y un tiempo de pared de 1453 segundos. No se menciona uso de RLHF ni DPO.

## Capacidades

- Clasificacion de emociones en texto corto: devuelve una de seis etiquetas (sadness, joy, love, anger, fear, surprise) como palabra unica.
- Cumplimiento estricto de formato: el adaptador ensena al modelo a responder con una sola palabra, algo que el base no hace de forma fiable.
- Generacion de texto subyacente: conserva las capacidades del base Qwen2.5-0.5B, aunque el ajuste esta orientado a la tarea de clasificacion.
- Soporte de plantilla de chat: la model card muestra el uso con `apply_chat_template` y el rol de usuario.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento.
- Capacidades multilingues: no disponibles; el dataset de entrenamiento es en ingles.

## Casos de uso

- Clasificacion de sentimiento en resenas o comentarios: el adaptador devuelve una etiqueta unica en formato estricto, lo que simplifica el parseo en pipelines de analitica. Adecuado por su bajo coste computacional.
- Moderacion de contenido basica: detectar enfado o miedo en mensajes de usuario para enrutarlos a revision humana. El modelo es pequeno y puede ejecutarse en CPU o GPU de gama baja.
- Enrutamiento de tickets de soporte: asignar una emocion dominante a cada ticket para priorizar casos de frustracion o anger antes que consultas neutras.
- Analisis de encuestas abiertas: procesar respuestas cortas de clientes y agregar la distribucion de emociones por segmento. El formato de una palabra facilita el conteo.
- Etiquetado asistido de datasets: preanotar corpus de texto con emociones para su posterior revision humana, reduciendo el esfuerzo manual inicial.
- Prototipado educativo y experimentacion: servir como ejemplo reproducible de ajuste LoRA en hardware modesto (una GPU de 5 GB) para investigadores que quieran replicar el flujo.
- Filtrado de resenas en comercio electronico: detectar resenas con carga emocional negativa para destacarlas en paneles de calidad.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 64 filas de evaluacion reservada (exact-match sobre la primera palabra):

| Metrica | Base (sin adaptador) | Con LoRA |
|---|---|---|
| Exactitud | 0/64 (0 %) | 46/64 (71,9 %) |
| Perplejidad de completado | 593,84 | 3,13 |
| Perplejidad (256 filas completas) | no disponible | 2,24 |

No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible. Las metricas anteriores son medidas por el autor y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade ~4 MB en fp16; el modelo base Qwen2.5-0.5B ocupa aproximadamente 1 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el propio entrenamiento cupo en una Quadro P2200 de 5 GB con pico de 1,98 GB.
- Cabe en GPU de consumo: si, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores; tambien puede ejecutarse en CPU con cuantizacion.
- Opciones de despliegue: transformers con PEFT (metodo documentado), llama.cpp u Ollama si se fusiona el adaptador con el base y se convierte a GGUF, y vLLM o TGI para servir el modelo fusionado.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con otros adaptadores de clasificacion de emociones en la informacion proporcionada. Como referencia estructural, se puede situar frente a otros adaptadores LoRA sobre modelos pequenos, pero no hay datos de rendimiento comparables.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mawbt-qwen05b-emotion | ~498 M + 1,08 M adaptador | no disponible | Clasificacion de emociones | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B (base) | ~498 M | 32 768 (segun documentacion del base) | Generacion de texto | Apache 2.0 | Hugging Face |
| Otros adaptadores de emociones | no disponible | no disponible | Clasificacion | no disponible | no disponible |

## Limitaciones y advertencias

- Artefacto de portafolio personal: cero descargas y cero likes en el momento de la consulta; no hay validacion independiente de los resultados.
- Exactitud moderada: 71,9 % sobre solo 64 filas de evaluacion, con un conjunto de entrenamiento de 2000 ejemplos; el margen de error es alto y puede no generalizar.
- Entrenado unicamente en ingles (dataset dair-ai/emotion); el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion: al ser un modelo generativo, puede producir palabras fuera del conjunto de seis etiquetas si el prompt no se aplica con la plantilla correcta.
- Dependencia de formato: el adaptador esta ajustado para responder una sola palabra; usos fuera de ese formato pueden degradar el resultado.
- Sesgos: no se documenta analisis de sesgos; el dataset de emociones puede reflejar desequilibrios demograficos y culturales.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- No apto para decisiones de alto riesgo (salud mental, moderacion critica) sin revision humana y validacion adicional.
- El ejemplo de codigo de la model card usa `PeftModel.for_causal_lm`, un metodo que no existe en la API publica de PEFT; en la practica debe usarse `PeftModel.from_pretrained`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mawbbot/mawbt-qwen05b-emotion
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset de emociones: https://huggingface.co/datasets/dair-ai/emotion
- Adaptador de QA del mismo autor: https://huggingface.co/mawbbot/mawbt-qwen05b-squad
- Adaptador de resumen del mismo autor: https://huggingface.co/mawbbot/mawbt-qwen05b-xsum-sum
- Repositorio MawbT (referenciado en la model card, ruta `work/lora3/train_emotion.py`): no disponible como enlace directo en la informacion proporcionada.
