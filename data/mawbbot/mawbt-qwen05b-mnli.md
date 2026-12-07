# mawbbot/mawbt-qwen05b-mnli

## Resumen

MawbT NLI LoRA (adapter #4) es un adaptador PEFT/LoRA de rango 8 entrenado sobre el modelo base Qwen/Qwen2.5-0.5B para la tarea de inferencia de lenguaje natural (NLI). Dado un par premisa-hipotesis, el adaptador clasifica la relacion semantica en una de tres etiquetas: `entailment`, `neutral` o `contradiction`. Lo desarrolla mawbbot (MawbT) como cuarto artefacto de una cartera de adaptadores LoRA pequenos y reproducibles orientados a la autosuficiencia.

El interes del adaptador reside en su naturaleza demostrativa: parte de un modelo causal de apenas ~498M parametros y, con solo 1.081.344 parametros entrenables (r=8, alpha=16), consigue elevar la precision en formato estricto sobre un conjunto de evaluacion retenido del 40,6% al 87,5%, reduciendo la perplejidad de completado de 41,88 a 1,14. El entrenamiento se completo en una GPU Quadro P2200 de 5 GB con un pico de 2,50 GB de memoria, lo que ilustra que es posible ajustar tareas de clasificacion semantica en hardware consumer muy modesto.

No se trata de un modelo fundacional nuevo ni de un sistema de proposito general: es un adaptador especializado que debe cargarse junto al modelo base Qwen2.5-0.5B mediante la libreria PEFT. Su relevancia actual es practica para quienes quieren un clasificador NLI ligero, reproducible y desplegable en entornos con recursos limitados, o como referencia metodologica para entrenar adaptadores de tareas concretas sobre modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only causal (Qwen2.5-0.5B) |
| Parametros totales | ~498M (modelo base) + 1.081.344 entrenables en el adaptador |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-0.5B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponibles (la model card no los declara; el dataset MNLI es predominantemente ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA); requiere el modelo base Qwen/Qwen2.5-0.5B |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con rango 8, alpha 16 y dropout 0,05 sobre las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` del transformer causal Qwen2.5-0.5B en fp16. El modelo base es un decoder-only de ~498M parametros; el adaptador anade 1.081.344 parametros entrenables. La tarea se formula como generacion de una unica palabra de etiqueta dentro del vocabulario `{entailment, neutral, contradiction}`, con el mapeo MNLI `0=contradiction, 1=neutral, 2=entailment`.

El entrenamiento se realizo sobre el dataset `setfit/mnli` con 2.000 ejemplos de entrenamiento y 256 de evaluacion retenidos (en streaming), durante 1.000 pasos con batch 2, learning rate 2e-4 y gradient checkpointing. La perdida descendio de 4,1451 a 0,0048. Todo el proceso se ejecuto en una Quadro P2200 de 5 GB en fp16, con un pico de memoria de 2,50 GB y un tiempo de pared de 1.696 segundos. Los artefactos de entrenamiento (`work/lora4/train.log`, `work/lora4/train_metrics.json`) y el script `work/lora4/train_mnli.py` estan disponibles en el repositorio MawbT para reproducibilidad. No se menciona uso de RLHF ni DPO; el ajuste es supervisado sobre la tarea de clasificacion.

## Capacidades

- Clasificacion de inferencia de lenguaje natural (NLI) en tres clases: `entailment`, `neutral`, `contradiction`.
- Generacion de una unica palabra de etiqueta como respuesta a un prompt con premisa e hipotesis.
- Formato conversacional mediante `apply_chat_template` del tokenizador de Qwen2.5.
- Discriminacion real del par premisa-hipotesis: frente al modelo base, que colapsa a la etiqueta mayoritaria `neutral`, el adaptador responde segun la relacion semantica.
- No soporta tool calling, function calling, agentes, vision ni audio segun la informacion disponible.
- Capacidades multilingues: no declaradas; el dataset de entrenamiento es MNLI, predominantemente en ingles.

## Casos de uso

- Clasificacion NLI en pipelines de procesamiento de lenguaje: dado un par de frases, el adaptador devuelve la relacion semantica, util para tareas de verificacion de afirmaciones a pequena escala sobre hardware modesto.
- Deteccion de contradicciones en bases de conocimiento: comparar afirmaciones de un documento con hechos almacenados y marcar pares contradictorios para revision humana.
- Filtrado de pares en generacion aumentada por recuperacion (RAG): verificar si un fragmento recuperado implica o contradice la consulta del usuario antes de pasarlo al generador.
- Etiquetado asistido de datos: preanotar pares premisa-hipotesis en ingles para construir conjuntos de entrenamiento NLI de mayor tamano, con revision humana posterior.
- Educacion y evaluacion de comprension lectora: comprobar si una respuesta de un estudiante se sigue logicamente de un texto de referencia.
- Prototipado e investigacion en entornos con recursos limitados: servir como referencia reproducible de ajuste LoRA sobre un modelo de 0,5B en una GPU consumer de 5 GB, replicable con los scripts publicados.
- Moderacion de contenido basada en implicacion: detectar si una afirmacion de un usuario contradice una politica o un hecho verificado.

## Benchmarks y rendimiento

Resultados sobre 64 filas retenidas, respuesta de una palabra, exact-match sobre la primera palabra:

| Metrica | Base (sin adaptador) | + LoRA |
|---|---|---|
| Precision (accuracy) | 26/64 (40,6%) | 56/64 (87,5%) |
| Perplejidad de completado | 41,88 | 1,14 |
| Perplejidad (256 filas completas) | no disponible | 1,21 |

El modelo base puntua 40,6% por pura probabilidad previa (responde `neutral` casi siempre), sin leer el par. El adaptador eleva la precision en formato estricto de 40,6% a 87,5% y reduce la perplejidad de completado de 41,88 a 1,14. No se han publicado resultados en benchmarks estandar de NLI (MNLI dev/test, SNLI, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade ~4 MB de pesos; el modelo base Qwen2.5-0.5B en fp16 ocupa aproximadamente 1 GB, y en cuantizacion de 4 bits alrededor de 0,3-0,4 GB. El entrenamiento reportado tuvo un pico de 2,50 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia; el entrenamiento se completo en una Quadro P2200 de 5 GB.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090, etc.) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers + peft (via `PeftModel.for_causal_lm`); llama.cpp/Ollama requeririan fusionar el adaptador en el modelo base y convertirlo a GGUF; vLLM y TGI no soportan adaptadores PEFT de forma nativa sin fusion previa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mawbt-qwen05b-mnli (este) | ~498M base + 1,08M adaptador | no disponible | LoRA NLI sobre Qwen2.5-0.5B | apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-0.5B (base) | ~498M | no disponible | LLM causal generalista | apache-2.0 | Hugging Face |
| mawbbot/mawbt-qwen05b-squad | ~498M base + adaptador | no disponible | LoRA QA extractiva sobre Qwen2.5-0.5B | apache-2.0 | Hugging Face |
| mawbbot/mawbt-qwen05b-emotion | ~498M base + adaptador | no disponible | LoRA clasificacion de emociones sobre Qwen2.5-0.5B | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a clasificadores NLI dedicados (por ejemplo, modelos tipo DeBERTa ajustados en MNLI) en la informacion proporcionada; la comparativa se limita a los artefactos de la misma cartera MawbT y al modelo base.

## Limitaciones y advertencias

- Entrenado sobre solo 2.000 ejemplos de MNLI y evaluado sobre 64 filas retenidas: el conjunto de evaluacion es muy pequeno y las metricas tienen alta varianza; la precision del 87,5% no debe extrapolarse sin validacion adicional.
- Dataset predominantemente en ingles: el rendimiento en castellano u otros idiomas no esta caracterizado y probablemente sea deficiente.
- Riesgo de alucinacion: aunque la tarea esta restringida a tres etiquetas, el modelo podria generar texto fuera del vocabulario esperado; el postprocesado debe validar la primera palabra contra `{entailment, neutral, contradiction}`.
- Sesgos: heredados del modelo base Qwen2.5-0.5B y del dataset MNLI, que contiene sesgos de genero, raza y dominio (textos de generos como ficcion, gobierno y telefonia).
- Restricciones de licencia: apache-2.0 permite uso comercial, pero debe respetarse tambien la licencia del modelo base Qwen2.5-0.5B (apache-2.0).
- El adaptador no es autonomo: requiere cargar el modelo base Qwen/Qwen2.5-0.5B; no puede usarse de forma aislada.
- Sin datos de contexto maximo declarados para el adaptador; se hereda del base, pero no se ha validado el comportamiento en secuencias largas.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mawbbot/mawbt-qwen05b-mnli
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset de entrenamiento: https://huggingface.co/datasets/setfit/mnli
- Adaptador hermano (SQuAD): https://huggingface.co/mawbbot/mawbt-qwen05b-squad
- Adaptador hermano (xsum): https://huggingface.co/mawbbot/mawbt-qwen05b-xsum-sum
- Adaptador hermano (emotion): https://huggingface.co/mawbbot/mawbt-qwen05b-emotion
- Libreria PEFT: https://github.com/huggingface/peft
