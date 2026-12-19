# josenavegantesjr/nemotron-bolt-e4b-reescrita-ptbr-lora

## Resumen

Este repositorio contiene un adapter LoRA entrenado sobre el modelo NVIDIA Nemotron 3.5 Bolt E4B en formato MLX cuantizado a 4 bits, desarrollado por el usuario josenavegantesjr. El adapter está especializado en tareas de reescritura de textos en portugués de Brasil: formalización, paráfrasis, simplificación, transformación a preguntas y respuestas, adaptación de portugués europeo a brasileño y corrección ortográfica y de puntuación.

El modelo base, según la model card, emplea arquitectura Gemma 4 con 42 capas y es de propósito general para texto. El adapter añade 3,11 millones de parámetros entrenables (el 0,042 % del modelo base) y ocupa aproximadamente 12,5 MB en disco. Se entrenó con `mlx-lm` 0.32.2 mediante QLoRA sobre la versión 4-bit del modelo base, con un conjunto de 10.383 ejemplos de entrenamiento y 433 de validación, y posteriormente se realizó un entrenamiento incremental (v2) orientado a revisión de traducción médica.

Su relevancia radica en que demuestra un flujo de ajuste fino eficiente en hardware de consumo (Apple M5 Pro con 14 GB de memoria, 1 hora y 40 minutos de entrenamiento) para una tarea lingüística concreta en una variante del portugués, algo poco frecuente en adapters publicados. No obstante, el repositorio no declara licencia propia y no publica benchmarks estandarizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre NVIDIA Nemotron 3.5 Bolt E4B (arquitectura Gemma 4, 42 capas) |
| Parametros totales | 3,11 M parametros entrenables en el adapter (0,042 % del modelo base); parametros totales del modelo base: no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 512 tokens durante el entrenamiento v1; 1024 tokens en el entrenamiento incremental v2; longitud de contexto del modelo base: no disponible |
| Tipos de cuantizacion | Base en MLX 4-bit; adapter en safetensors (adapters.safetensors, ~12,5 MB) |
| Idiomas soportados | Portugues (pt), con enfasis en portugues de Brasil (pt-BR) |
| Licencia | No disponible en el repositorio; la model card indica que el uso queda sujeto a los terminos del modelo base (NVIDIA Nemotron 3.5 Bolt E4B / Gemma 4) y de las fuentes de datos |
| Formato de pesos | safetensors (adapter LoRA), libreria mlx |

## Arquitectura y entrenamiento

El adapter se entrena mediante LoRA (QLoRA sobre la base MLX 4-bit) aplicado a las 8 ultimas capas del modelo base, en los modulos `self_attn.{q,k,v,o}_proj` y `mlp.{gate,up,down}_proj`. La configuracion v1 usa rank 8, escala 20,0, dropout 0,0, optimizador AdamW con tasa de aprendizaje 1e-4, batch size 1, longitud maxima de secuencia 512 y 14.680 iteraciones (aproximadamente 1,41 epocas), con enmascaramiento del prompt (`mask_prompt: true`) de modo que la perdida se calcula solo sobre la respuesta.

El conjunto de datos v1 suma 10.383 ejemplos de entrenamiento y 433 de validacion, con secuencias de entre 31 y 480 tokens (media de 155) en formato de mensajes. Las fuentes son `ClassiCC-Corpus/curio-rewrite-edu-dataset` (1.728 ejemplos), `Polygl0t/gigaverbo-v2-sft` configuracion `rewriting` (4.767), `cnmoro/TextSimplification-PTBR-330k` filtrado (2.363), `FreedomIntelligence/alpaca-gpt4-portuguese` filtrado por reescritura (1.152) y `laiarodrigo/portuguese-variant-data` (373). La perdida de validacion pasa de 2,92 en el modelo base a 1,08 con el adapter.

La version incremental v2 (diciembre de 2026) parte de los pesos de la v1 y anade 1.026 ejemplos de entrenamiento y 112 de validacion con el prompt de revisor de traduccion medica PT-BR, pares de rascunho telegrafico a texto corregido extraidos de un proyecto real de traduccion medica auditado por humanos. La configuracion v2 usa rank 8, escala 20, 8 ultimas capas, AdamW con lr 3e-5, 600 iteraciones, acumulacion de gradiente 4, batch 1 y secuencia maxima 1024. La perdida de validacion en el conjunto incremental pasa de 0,417 con los pesos v1 a 0,332 en la iteracion 300 y 0,413 en la 600.

## Capacidades

- Reescritura de textos en portugues de Brasil: formalizacion, parafraseo, simplificacion y ajuste de estilo.
- Transformacion de texto en pares de preguntas y respuestas.
- Adaptacion entre variantes del portugues (PT-PT a PT-BR).
- Correccion ortografica y de puntuacion.
- Revision de traduccion medica PT-BR en el modo incremental v2, con enfasis en segmentos con dosis y valores numericos.
- Generacion de texto y conversacion en formato de mensajes (roles user/assistant) mediante `apply_chat_template`.
- Soporte de modo de razonamiento desactivable en la plantilla de chat (`enable_thinking=False` en el ejemplo de la model card).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni matematicas avanzadas.

## Casos de uso

- Normalizacion editorial de articulos y notas de prensa en portugues de Brasil: el adapter convierte registros coloquiales o telegraficos en textos formales, como muestran los ejemplos de la model card (por ejemplo, de "A gente nao conseguiu terminar o trampo..." a "A equipe nao conseguiu concluir a tarefa..."). Es adecuado porque la tarea de formalizacion domina el conjunto de entrenamiento.
- Simplificacion de textos periodisticos o juridicos para publico general: el entrenamiento con `TextSimplification-PTBR-330k` y `gigaverbo-v2-sft` (configuracion rewriting) prepara al adapter para reducir complejidad sintactica sin perder el contenido.
- Localizacion de contenidos de Portugal a Brasil: la fuente `portuguese-variant-data` (373 ejemplos) permite adaptar vocabulario y construcciones PT-PT (por ejemplo, "equipa", "utilizadores") a PT-BR ("equipe", "usuarios").
- Correccion ortotipografica en pipelines de publicacion: el adapter corrige faltas de acento y puntuacion en textos breves (ejemplo de la model card con "reuniao" y "ninguem"), util como paso de postprocesado antes de publicar.
- Revision de traducciones medicas: la version v2 se entreno sobre pares de rascunho telegrafico a texto final de un proyecto de traduccion medica auditado por humanos, con prioridad en segmentos con dosis y valores; es aplicable como revisor automatico previo a la revision humana.
- Generacion de bancos de preguntas y respuestas: la transformacion en preguntas y respuestas del dataset `curio-rewrite-edu-dataset` permite convertir fragmentos divulgativos en items de evaluacion o material didactico.
- Prototipado en local sobre Apple Silicon: al ser un adapter MLX de 12,5 MB sobre una base 4-bit, se puede cargar y ejecutar en un Mac con memoria unificada moderada (el entrenamiento se hizo en un M5 Pro con 14 GB) para experimentar con reescritura sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). Los unicos datos numericos son las perdidas de entrenamiento y validacion descritas en la seccion de arquitectura y entrenamiento.

## Requisitos de hardware

- VRAM o memoria unificada estimada: no disponible de forma explicita; el entrenamiento del adapter v1 se realizo en un Apple M5 Pro con 14 GB de memoria unificada, lo que da una cota inferior practica para inferencia con la base MLX 4-bit.
- GPU recomendadas: no se documentan GPU NVIDIA; el flujo esta disenado para Apple Silicon mediante MLX.
- Cabe en GPU de consumo: no hay datos para GPU NVIDIA o AMD; en Apple Silicon, si, segun el hardware de entrenamiento citado.
- Opciones de despliegue: `mlx-lm` 0.32.2 o superior (carga con `adapter_path` apuntando a una carpeta local), fusion del adapter al modelo base con `python -m mlx_lm fuse` para generar un modelo 4-bit combinado. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas. A nivel estructural, el adapter se distingue de otros adapters LoRA para portugues por su enfoque especifico en reescritura y por su formato MLX, pero no hay cifras que permitan compararlo con modelos como los adapters LoRA para PT-BR de la comunidad o con modelos de reescritura de proposito general.

| Modelo | Parametros del adapter | Contexto de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| josenavegantesjr/nemotron-bolt-e4b-reescrita-ptbr-lora | 3,11 M entrenables (~12,5 MB) | 512 (v1) / 1024 (v2) | No disponible (sujeta al modelo base) | Hugging Face, libreria mlx |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no declarada en el repositorio: el uso comercial queda condicionado a los terminos del modelo base (NVIDIA Nemotron 3.5 Bolt E4B / Gemma 4) y de las fuentes de datos, que deben revisarse antes de desplegar.
- Dependencia de MLX: el adapter esta pensado para `mlx-lm` en Apple Silicon; no se documenta compatibilidad con otros runtimes (vLLM, llama.cpp, TGI).
- Ventana de contexto corta en entrenamiento (512 tokens en v1, 1024 en v2): textos mas largos pueden degradar la calidad de la reescritura.
- Riesgo de alucinacion: como cualquier modelo generativo, puede introducir contenido no presente en el texto original al parafrasear o simplificar; no se han publicado evaluaciones de fidelidad.
- Sesgos: no se documentan analisis de sesgos; el conjunto de datos incluye textos periodisticos, educativos y de traduccion medica, lo que puede sesgar el estilo hacia esos registros.
- Cobertura limitada a portugues: el adapter se entreno solo en PT-BR; no se garantiza comportamiento en otros idiomas.
- El entrenamiento incremental v2 muestra una perdida de validacion que sube de 0,332 en la iteracion 300 a 0,413 en la 600, lo que sugiere sobreajuste en la fase final; la model card indica que se acompano de conferencia adicional, pero el texto disponible esta truncado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/josenavegantesjr/nemotron-bolt-e4b-reescrita-ptbr-lora
- Modelo base: https://huggingface.co/lmstudio-community/NVIDIA-Nemotron-3.5-Bolt-E4B-MLX-4bit
- Dataset `ClassiCC-Corpus/curio-rewrite-edu-dataset`: https://huggingface.co/datasets/ClassiCC-Corpus/curio-rewrite-edu-dataset
- Dataset `Polygl0t/gigaverbo-v2-sft`: https://huggingface.co/datasets/Polygl0t/gigaverbo-v2-sft
- Dataset `cnmoro/TextSimplification-PTBR-330k`: https://huggingface.co/datasets/cnmoro/TextSimplification-PTBR-330k
- Dataset `FreedomIntelligence/alpaca-gpt4-portuguese`: https://huggingface.co/datasets/FreedomIntelligence/alpaca-gpt4-portuguese
- Dataset `laiarodrigo/portuguese-variant-data`: https://huggingface.co/datasets/laiarodrigo/portuguese-variant-data
