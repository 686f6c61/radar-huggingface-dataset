# Jovaz/castelao-v1

## Resumen

Castelao v1 es un adaptador LoRA en gallego sobre el modelo base `google/gemma-4-E4B-it` de Google, desarrollado por Jovaz (Joel Vázquez López). Su proposito es corregir uno de los principales deficits del modelo base en gallego: aunque Gemma 4 E4B-it obtiene puntuaciones razonables en pruebas de comprension en gallego, solo responde en gallego el 15,5 % de las veces, tendiendo a usar portugues o espanol. Castelao v1 eleva esa tasa al 90,5 % y mejora ligeramente la media de tareas de `galician_bench` de 0,503 a 0,527.

El adaptador ocupa unicamente 99 MB, se aplica sobre las proyecciones gate, up y down de los 42 bloques MLP del modelo base con rango 16, y fue entrenado en 36 minutos sobre 2 GPU NVIDIA T4. El proyecto completo, incluidos los scripts de entrenamiento y evaluacion, es abierto y esta disponible en GitHub. Esta disenado para ejecutarse en un portatil o en hardware consumer modesto, lo que lo convierte en una opcion accesible para aplicaciones en gallego.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Gemma 4 E4B-it) con adaptador LoRA sobre bloques MLP |
| Parametros totales | 8B almacenados en el modelo base; el adaptador anade 99 MB |
| Parametros activos | 4B efectivos (modelo base Gemma 4 E4B-it) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Gallego (gl) como idioma objetivo; el modelo base soporta multiples idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado exclusivamente a las proyecciones gate, up y down de los 42 bloques MLP del modelo base `google/gemma-4-E4B-it` (revision `4ecc2ba63bcac23ba4a767fc87025b1450f84c9c`). Las capas de atencion permanecen sin modificar, lo que reduce el coste computacional y el tamano del adaptador a 99 MB.

Los datos de entrenamiento consisten en 4.816 conversaciones en gallego: `proxectonos/oasst2_gl` (licencia Apache-2.0, 1.121 conversaciones, vistas dos veces) y 3.000 definiciones de `proxectonos/patrimonio_instruct` (licencia CC BY 4.0). Se verifico que ningun archivo de entrenamiento tuviera solapamiento con los conjuntos de evaluacion (comprobacion de coincidencias de 13 palabras). El entrenamiento se realizo durante 1.300 pasos, con tamano de lote 2, longitud de 512 tokens, tasa de aprendizaje 2e-4, optimizador AdamW y precision float16, calculando la perdida unicamente sobre la respuesta del asistente. La ejecucion completa duro 36 minutos en 2 GPU NVIDIA T4. No se menciona el uso de RLHF ni DPO. El modelo base Gemma 4 E4B-it tiene 8B parametros almacenados y 4B efectivos, lo que sugiere una arquitectura con parametros condicionales o comparticion de pesos, aunque no se detalla en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en gallego con alta fidelidad linguistica (90,5 % de respuestas en gallego frente al 15,5 % del modelo base).
- Comprension lectora y razonamiento en gallego evaluada en tareas como Belebele, GalCoLA, OpenBookQA, PAWS, XNLI y XStoryCloze.
- Respuestas factuales evaluadas en TruthfulQA (mc1 y mc2).
- Generacion de definiciones y contenido relacionado con el patrimonio cultural gallego, gracias al conjunto `patrimonio_instruct`.
- Reduccion drastica de bucles repetitivos: solo el 1,5 % de las respuestas presentan repeticion excesiva (distinct 4-grams < 70 %), frente al 46,0 % de Carballo-Instr3.
- Capacidad de resumicion de textos en gallego (ROUGE-1 de 0,245 frente a 0,170 de Carballo-Instr3).
- Resolucion de problemas matematicos basicos en gallego (MGSM, aunque con exact match muy bajo del 0,056).
- Soporte de tool calling / function calling: no disponible (no se menciona en la informacion proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se menciona).
- Capacidades multilingues: orientado al gallego; el modelo base Gemma 4 E4B-it puede manejar otros idiomas, pero el adaptador no esta pensado para ellos. En el repositorio de codigo existe un mecanismo `castelao.Castelao` que activa el adaptador solo cuando la conversacion esta en gallego (detectado con GlotLID), de modo que otros idiomas reciben exactamente el Gemma original.
- Capacidad especial: modo de chat del modelo base, sin caracteristicas adicionales de thinking, vision o audio documentadas para el adaptador.

## Casos de uso

- Atencion al cliente en gallego: el modelo puede gestionar conversaciones multi-turno en gallego con alta fidelidad linguistica, evitando respuestas en portugues o espanol, y con baja tendencia a bucles repetitivos. El mecanismo `castelao.Castelao` permite usar el modelo base original para usuarios que no hablen gallego.
- Generacion de contenido cultural y patrimonial en gallego: entrenado con 3.000 definiciones del patrimonio instruct, es adecuado para redactar fichas, explicaciones y articulos divulgativos sobre el patrimonio gallego.
- Educacion y materiales didacticos en gallego: puede generar resumenes y responder preguntas de comprension lectora (Belebele 0,817), util para plataformas educativas que necesiten contenido en gallego.
- Chatbots locales en gallego para administraciones publicas: con 4B parametros efectivos y un adaptador de 99 MB, puede desplegarse en hardware modesto para atender consultas ciudadanas en gallego sin depender de servicios en la nube.
- Evaluacion de calidad linguistica en gallego: el modelo sirve como referencia para comparar la fidelidad linguistica de otras soluciones, gracias a las metricas publicadas (90,5 % de respuestas en gallego, 1,5 % de bucles).
- Resumicion automatica de noticias o documentos en gallego: obtiene ROUGE-1 de 0,245, superior a Carballo-Instr3 (0,170), lo que lo hace viable para boletines o resumenes de prensa.
- Asistente de escritura en gallego para desarrolladores y estudiantes: puede generar definiciones, explicaciones y respuestas conversacionales, aunque la generacion matematica precisa sigue siendo limitada (MGSM exact match 0,056).

## Benchmarks y rendimiento

Los siguientes resultados provienen de la model card y se obtuvieron con lm-eval 0.4.13, zero-shot, sin plantilla de chat, sobre todos los elementos de cada tarea y en una sola ejecucion. Los numeros de Gemma 4 E4B-it se puntuaron con el token de inicio `<bos>` anadido manualmente.

| Metrica | Gemma 4 E4B-it | Castelao v1 | Carballo-Instr3 (8B) |
|---|---|---|---|
| galician_bench (media de 9 tareas de opcion multiple) | 0,503 | **0,527** | 0,480 |
| Belebele (comprension lectora) | **0,846** | 0,817 | 0,479 |
| TruthfulQA mc1 / mc2 | 0,310 / 0,414 | **0,338 / 0,427** | 0,289 / 0,372 |
| Global PIQA (escrito nativamente) | 0,650 | **0,770** | 0,750 |
| Respuestas en gallego (200 preguntas, GlotLID) | 15,5 % | 90,5 % | **94,5 %** |
| Respuestas con bucles repetitivos (distinct 4-grams < 70 %) | — | **1,5 %** | 46,0 % |

Resultados por tarea de `galician_bench` para Castelao v1 (con mas/menos un error estandar): Belebele 0,817 ± 0,013; GalCoLA 0,506; OpenBookQA 0,316; Parafrases 0,575; PAWS 0,626; XNLI 0,488; XStoryCloze 0,653; TruthfulQA mc1 0,338; TruthfulQA mc2 0,427.

Tareas de escritura (no comparables directamente: Castelao v1 evaluado en todos los elementos, Carballo-Instr3 en los primeros 200 elementos):

| Tarea | Castelao v1 (todos los elementos) | Carballo-Instr3 (200 elementos) |
|---|---|---|
| Resumicion, ROUGE-1 | **0,245** | 0,170 |
| TruthfulQA respuestas abiertas, BLEU acc | **0,509** | 0,465 |
| TruthfulQA respuestas abiertas, ROUGE-1 acc | 0,513 | **0,605** |
| MGSM matematicas, exact match | **0,056** | 0,000 |

El paper de Carballo (Rodriguez, Suarez y Gamallo, Findings of ACL 2025) reporta 0,490 para Carballo-Instr3 en las mismas 9 tareas con su propio arnes; la re-ejecucion con este arnes da 0,480. No se ejecuto evaluacion de traduccion (FLORES).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Gemma 4 E4B-it tiene 8B parametros almacenados y 4B efectivos. En precision bfloat16 (16 bits) requiere aproximadamente 16 GB solo para los pesos del modelo base, mas la memoria para el adaptador (99 MB) y el contexto. Con cuantizacion a 8 bits se estima en torno a 8-9 GB; con cuantizacion a 4 bits, en torno a 4-5 GB. Estas estimaciones son orientativas y no se han publicado cifras oficiales.
- GPU recomendadas: para inferencia sin cuantizar en bfloat16, se necesitan al menos 16-24 GB de VRAM, por lo que encajan GPU como NVIDIA A100 (40/80 GB), H100 (80 GB) o RTX 4090 (24 GB). El entrenamiento se realizo en 2 GPU NVIDIA T4 (16 GB cada una) con precision float16.
- Cabe en GPU consumer: si, en GPU con al menos 16 GB (RTX 4080, RTX 4090) sin cuantizar; con cuantizacion a 4 u 8 bits podria caber en tarjetas de 8-12 GB, aunque no hay datos verificados.
- Opciones de despliegue: al ser un adaptador PEFT, se puede cargar con la libreria `transformers` y `peft` como se muestra en la model card. No se indica soporte explicito para vLLM, llama.cpp, Ollama o TGI, pero al estar basado en Gemma 4, las herramientas que soporten ese modelo base podrian servir. El repositorio de GitHub incluye una envoltura `castelao.Castelao` que activa el adaptador solo cuando la conversacion es en gallego (GlotLID).
- Latencia y throughput: no disponible. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | galician_bench | Belebele | Respuestas en gallego | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Castelao v1 | 8B almacenados, 4B efectivos + 99 MB LoRA | no disponible | **0,527** | 0,817 | 90,5 % | Apache-2.0 | Hugging Face (`Jovaz/castelao-v1`) |
| Gemma 4 E4B-it | 8B almacenados, 4B efectivos | no disponible | 0,503 | **0,846** | 15,5 % | no disponible | Hugging Face (`google/gemma-4-E4B-it`) |
| Llama-3.1-Carballo-Instr3 | 8B | no disponible | 0,480 | 0,479 | **94,5 %** | no disponible | Hugging Face (Proxecto Nos) |

La comparativa muestra que Castelao v1 lidera en la media de `galician_bench` (0,527) y en fidelidad de respuestas en gallego frente al modelo base (15,5 %), aunque no alcanza a Carballo-Instr3 en ese ultimo indicador (94,5 %). Carballo-Instr3 obtiene 0,480 en la re-ejecucion con el mismo arnes. No se dispone de informacion sobre el contexto de ninguno de los tres modelos en la documentacion proporcionada. La licencia de Gemma 4 E4B-it y de Carballo-Instr3 no aparece en la informacion disponible.

## Limitaciones y advertencias

- Es un modelo de 4B parametros efectivos: comete errores factuales y puede responder con seguridad sobre informacion incorrecta, tanto en gallego como en otros idiomas.
- Las respuestas en gallego pueden tomas prestadas formas del espanol o del portugues; aproximadamente 1 de cada 10 respuestas no esta en gallego.
- Todas las puntuaciones son de una sola ejecucion y en modo zero-shot; los resultados pueden variar con otras ejecuciones.
- No se ha evaluado la traduccion (FLORES) ni se ha realizado una evaluacion de seguridad mas alla del ajuste propio de Gemma. No debe usarse para consejo medico, legal ni en otros escenarios de alto riesgo.
- Las tareas de escritura no son comparaciones directas: Castelao v1 se evaluo con todos los elementos, mientras que Carballo-Instr3 se evaluo con los primeros 200 elementos de cada tarea.
- La licencia del adaptador es Apache-2.0, pero el uso esta condicionado a los terminos de la licencia del modelo base `google/gemma-4-E4B-it`, que no se detalla en la informacion proporcionada.
- La cuantizacion, longitud de contexto y rendimiento (latencia/throughput) no estan documentados, por lo que deben validarse antes de su uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jovaz/castelao-v1
- Repositorio de codigo (incluye entrenamiento, evaluacion y resultados): https://github.com/Joel-Vazquez-Lopez/castelao
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Conjunto de datos `proxectonos/oasst2_gl`: https://huggingface.co/datasets/proxectonos/oasst2_gl
- Conjunto de datos `proxectonos/patrimonio_instruct`: https://huggingface.co/datasets/proxectonos/patrimonio_instruct
- Imagen de resultados (dot plot de las 9 tareas de galician_bench): https://raw.githubusercontent.com/Joel-Vazquez-Lopez/castelao/main/docs/img/results-light.svg
