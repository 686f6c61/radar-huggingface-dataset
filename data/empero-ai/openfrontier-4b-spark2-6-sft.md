# empero-ai/OpenFrontier-4B-Spark2.6-SFT

## Resumen

OpenFrontier-4B-Spark2.6-SFT es un ajuste fino supervisado (SFT) de un modelo de lenguaje causal de 4.112 millones de parametros, desarrollado por Empero (empero-ai) a partir del checkpoint abliterated FrostWolfAI/Spark-X2.6-4B-abliterated, cuyo origen es XHToken/Spark-X2.6-4B. El entrenamiento se hizo sobre 1.733 ejemplos seleccionados del dataset OpenFrontier-10K (aimar00/OpenFrontier-10K), un conjunto de razonamiento publicado el 23 de diciembre de 2026 que alcanzo 557 likes y 3.040 descargas en Hugging Face en pocos dias. Empero lo presenta como un experimento de investigacion para medir el efecto real de entrenar con un dataset viral sobre un modelo ya existente.

El modelo es relevante por dos motivos. Primero, su ventana de contexto nativa de 1.048.576 tokens (1M) en un cuerpo de 4B de parametros lo sitúa en una categoria poco poblada. Segundo, la propia ficha del autor documenta con rigor que el entrenamiento SFT degradó el rendimiento matematico respecto al modelo base: 85 de 128 problemas de MATH-500 frente a 101 del original (p = 0,007) con los mismos ajustes de generacion, y 85 frente a 106 con la configuracion recomendada por los autores del base (p < 0,001). Es una advertencia util para todo el campo: el modelo se publica como referencia negativa tanto como utilidad practica.

La licencia es empero-research-license-1.0 y no incluye formacion de seguridad; el checkpoint fuente es abliterated, por lo que no debe desplegarse en produccion sin una evaluacion y salvaguardas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modelo de lenguaje causal (transformer), codigo custom en `modeling_spark.py` |
| Parametros totales | 4.112.079.360 (4B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens nativos; probados hasta 8.192 tokens de respuesta |
| Tipos de cuantizacion | bf16 safetensors en el repo principal; GGUF en OpenFrontier-4B-Spark2.6-SFT-GGUF |
| Idiomas soportados | ingles (en) |
| Licencia | empero-research-license-1.0 (etiquetada `other`) |
| Formato de pesos | safetensors (bf16) y GGUF |
| Tamano del repo | 8,2 GB |
| Modelo base | FrostWolfAI/Spark-X2.6-4B-abliterated (revision 505257b7969e), finetune |
| Modelo original | XHToken/Spark-X2.6-4B |
| Metodo de entrenamiento | SFT completo (full fine-tune, sin adaptadores) |
| Dataset | aimar00/OpenFrontier-10K, 1.733 ejemplos de entrenamiento + 30 de held-out |
| Requiere `trust_remote_code` | si |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

Arquitectura causal transformer con implementacion propia (`spark2_5`/spark2.6, archivo `modeling_spark.py`) que puede cargarse con transformers mediante `trust_remote_code=True`. La ventana de contexto nativa es de 1.048.576 tokens; el autor indica que se probaron respuestas de hasta 8.192 tokens. El codigo incluye un parche de cinco lineas porque, con transformers 5.27, la version original descarta la cache de generacion y produce salida corrupta. El modelo base fue abliterated, es decir, se le eliminaron los mecanismos de rechazo.

El ajuste fue un full fine-tune (sin LoRA ni adaptadores) sobre 1.733 ejemplos del dataset OpenFrontier-10K, con 30 reservados para evaluacion. Empero filtro el dataset para quedarse solo con los ejemplos que muestran el desarrollo del razonamiento: el dataset declara que el 97,4% de sus filas contienen una traza completa de razonamiento de principios primeros, pero aplicando su criterio solo 1.763 de 10.051 filas (17,5%) lo cumplen, porque las filas escritas por modelos Claude (73% del dataset) contienen notas de progreso del tipo "estoy comprobando si x = i es raiz" sin el desarrollo. Entrenar con el dataset completo llevo al modelo de 101 a 54 aciertos de 128; quedarse con los ejemplos que muestran el trabajo lo llevo de 54 a 85.

Tras el SFT se probaron tambien DPO (45 pares reservados, preferencia por la respuesta mejor en 35, perdida DPO 0,698 con 0,693 como linea base) y GRPO offline. Ninguno de los dos mejoro la metrica de matematicas: 85 tras SFT, 84 tras DPO y 78 tras GRPO, motivo por el que el autor recomienda el checkpoint SFT como punto de partida. No se ejecuto un control con ejemplos aleatorios para este modelo, por lo que no puede atribuirse la mejora a la seleccion o a un entrenamiento mas corto.

## Capacidades

- Generacion de texto y conversacion en ingles; el modelo se presenta como investigacion conversacional.
- Razonamiento explicito con trazas largas: el dataset de entrenamiento y la evaluacion miden el razonamiento paso a paso; la mediana de tokens de respuesta es 650 con la configuracion estandar y 607 con la configuracion recomendada por los autores del modelo base.
- Resolucion de problemas matematicos de competicion (MATH-500) con 85 de 128 aciertos (66,4%).
- Capacidad multilingue limitada: solo se declara ingles.
- Manejo de entradas muy largas gracias a la ventana nativa de 1M tokens, aunque evaluada con respuestas de hasta 8.192 tokens.
- Sin soporte documentado de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- No queda claro si la model card menciona etiquetas think; no se documenta un modo de pensamiento especifico en la informacion disponible.

## Casos de uso

- Analisis de documentos muy largos: la ventana nativa de 1.048.576 tokens permite cargar libros tecnicos, expedientes o repositorios completos en una sola pasada; encaja en tareas de extraccion y resumen sobre corpus extensos donde un modelo de 4B resulta economico frente a alternativas de 70B.
- Estudio academico del efecto de SFT sobre datasets de razonamiento: el hecho de que el autor publique tanto el resultado positivo (85 tras SFT filtrado) como el negativo (54 con el dataset completo) convierte al checkpoint en referencia para investigacion sobre seleccion de datos.
- Evaluacion de riesgo de modelos abliterated: sirve como caso de estudio para equipos que quieren medir cuanto se degrada el control de seguridad cuando no se aplica formacion de alineamiento.
- Inferencia local con GGUF en consumidor: con 4B de parametros y una version GGUF publicada, puede ejecutarse en portatiles con GPU discreta para prototipos, notebooks y entornos sin nube.
- Generacion de respuestas razonadas en ingles para investigacion interna: el checkpoint fue entrenado con trazas que muestran el razonamiento, por lo que encaja en estudios sobre estilo de explicacion siempre que el dominio no sea matematico.
- Aprendizaje de recetario de datasets: las instrucciones de Empero detallan el procedimiento (filtrado de trazas, 1.733 ejemplos, sin DPO/GRPO) y sirven de guia practica para reproducir el experimento sobre otros modelos.
- No recomendado como servicio de atencion al cliente ni produccion general: el autor advierte explicitamente que no debe desplegarse sin evaluacion y salvaguardas propios.

## Benchmarks y rendimiento

Medidos por Empero el 26 de diciembre de 2026 sobre 128 problemas de MATH-500, una muestra por problema, limite de 8.192 tokens. Configuracion estandar: `temperature=0.6, top_p=0.95, top_k=50`; configuracion recomendada por los autores del base: `temperature=1.0, top_p=0.95`, sin top-k.

| Checkpoint | Aciertos | Finalizados | Aciertos entre finalizados | Mediana de tokens |
|---|---:|---:|---:|---:|
| Modelo base | 101 | 108 | 94% | 798 |
| **OpenFrontier-4B-Spark2.6-SFT** | **85** | **115** | **74%** | **650** |
| OpenFrontier-4B-Spark2.6-DPO | 84 | 110 | 76% | 655 |
| OpenFrontier-4B-Spark2.6-GRPO | 78 | 108 | 72% | 620 |
| Dataset completo, tras SFT (no publicado) | 54 | 120 | 45% | 244 |
| Dataset completo, tras DPO (no publicado) | 62 | 121 | 51% | 234 |
| Dataset completo, tras GRPO (no publicado) | 61 | 122 | 50% | 233 |
| Modelo base, ajustes recomendados | 106 | 111 | 95% | 882 |
| OpenFrontier-4B-Spark2.6-SFT, mismos ajustes | 72 | 117 | 62% | 607 |

Significacion estadistica reportada por el autor: 101 frente a 85 (p = 0,007); 106 frente a 85 con cada uno en su mejor configuracion (p < 0,001); 101 frente a 54 cuando se entrena con el dataset completo (p < 0,001); 54 frente a 85 al pasar del dataset completo al filtrado (p < 0,001). DPO y GRPO no aportan mejora medible en matematicas. Tras DPO, la preferencia por la respuesta correcta es de 35 de 45 pares reservados, con perdida 0,698 (azar: 22,5 pares; sin efecto: 0,693).

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible. El autor advierte de que SWE-bench_Verified, presente como fuente de prompts en el dataset (296 filas), no debe usarse para evaluar modelos entrenados con el.

## Requisitos de hardware

- Inferencia en bf16: el repo ocupa 8,2 GB, por lo que se necesita del orden de 9-10 GB de VRAM contando activaciones y cache KV; encaja en GPU de gama alta de consumo con 16 GB o mas (RTX 4080, 4090, 5080), en RTX 3090/4090 de 24 GB con margen, y en placas de datacenter como A100 40/80 GB, H100 o L40S.
- Cuantizacion GGUF (disponible en OpenFrontier-4B-Spark2.6-SFT-GGUF): con Q4_K_M suele quedar en 2,5-3 GB de pesos, ejecutable en RTX 3060 12 GB, RTX 4060 Ti 16 GB, e incluso GPUs de 8 GB si la ventana de contexto se reduce. La cuantizacion Q5/Q6 se acerca al tamano bf16.
- CPU y Apple Silicon: viable con llama.cpp o Ollama en formato GGUF usando memoria unificada; el contexto de 1M tokens exige decenas de GB de cache KV y en la practica debe acortarse.
- Despliegue: transformers con `trust_remote_code=True` (imprescindible; requiere el `modeling_spark.py` empaquetado), llama.cpp/Ollama/LM Studio a traves de los GGUF, y servidores compatibles (vLLM o TGI) solo si aceptan el codigo custom y la arquitectura spark2.5.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia indirecta, el modelo genera respuestas con mediana de 650 tokens en MATH-500 con configuracion estandar, 607 con la recomendada y 244 en el caso del dataset completo.
- Advertencia de compatibilidad: con transformers 5.27 la implementacion original de Spark descarta la cache de generacion y produce salida corrupta; el repo incluye un parche de cinco lineas en `modeling_spark.py`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento MATH-500 (128, ajustes est.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenFrontier-4B-Spark2.6-SFT | 4B | 1.048.576 | 85 aciertos (66,4%) | empero-research-license-1.0 | publico en HF; requiere `trust_remote_code` |
| FrostWolfAI/Spark-X2.6-4B-abliterated (base) | 4B | no disponible | 101 aciertos (78,9%); 106 con ajustes recomendados | no disponible | publico en HF (modelo base de este) |
| XHToken/Spark-X2.6-4B (original) | 4B | no disponible | no disponible | no disponible | publico en HF |
| OpenFrontier-4B-Spark2.6-DPO | 4B | 1.048.576 | 84 aciertos (65,6%) | empero-research-license-1.0 | publico en HF |
| OpenFrontier-4B-Spark2.6-GRPO | 4B | 1.048.576 | 78 aciertos (60,9%) | empero-research-license-1.0 | publico en HF |

Frente al base, la unica comparativa con datos duros en la informacion proporcionada es el citado 85 frente a 101/106: peor en matematicas en todos los ajustes medidos. No se dispone de datos para comparar con alternativas de 4B ajenas a la familia (Qwen, Llama, Gemma ni Mistral).

## Limitaciones y advertencias

- Degradacion medible del razonamiento matematico: el SFT baja el rendimiento de 101 a 85 aciertos sobre MATH-500 con ajustes estandar, y de 106 a 85 en el mejor caso para cada checkpoint. El autor recomienda usar el modelo base si se va a resolver matematicas.
- Sesgo de estilo del dataset: los modelos entrenados con OpenFrontier-10K copian el estilo de razonamiento breve e incompleto de las filas generadas por modelos Claude (73% del dataset), respondiendo demasiado pronto; con el dataset completo fue peor (54 aciertos).
- Modelo abliterated y sin formacion de seguridad: no debe desplegarse sin evaluacion y salvaguardas propios.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; los indicadores de "aciertos entre finalizados" (74% en SFT frente a 94% en el base) sugieren respuestas completas con mayor tasa de error.
- Idioma: solo ingles; no hay datos de rendimiento multilingue.
- Contexto: aunque nativa es de 1M tokens, solo se probaron respuestas de hasta 8.192 tokens, y ejecutar el contexto maximo en hardware de consumo no es realista por el tamano de cache KV.
- La matriz de evaluacion se ha hecho sin control de ejemplos aleatorios, por lo que no se puede separar el efecto de la seleccion del de la menor duracion del entrenamiento.
- Restricciones de licencia: empero-research-license-1.0, orientada a investigacion; conviene revisar el archivo LICENSE antes de cualquier uso comercial.
- 30 ejemplos de held-out son una muestra pequena; la significacion de los benchmarks se da sobre 128 problemas, lo que tambien deja margenes de error no triviales.
- SWE-bench_Verified figura entre las fuentes de prompts del dataset (296 filas), lo que contamina esa evaluacion concreta y debe evitarse.
- Comportamiento de generacion sensible a la configuracion: pasar de `top_k=50` a sin top-k empeora al SFT de 85 a 72 aciertos y empeora la mediana de tokens; hay que fijar la configuracion antes de comparar.
- El requisito de `trust_remote_code=True` y el bug de cache con transformers 5.27 afectan al despliegue en versiones recientes de la libreria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-SFT
- GGUF del checkpoint SFT: https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-SFT-GGUF
- Checkpoint DPO: https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-DPO
- GGUF del checkpoint DPO: https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-DPO-GGUF
- Checkpoint GRPO: https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-GRPO
- GGUF del checkpoint GRPO: https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-GRPO-GGUF
- Dataset OpenFrontier-10K: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
- Modelo base abliterated: https://huggingface.co/FrostWolfAI/Spark-X2.6-4B-abliterated
- Modelo original de Spark: https://huggingface.co/XHToken/Spark-X2.6-4B
- Organizacion Empero: https://empero.org
- Licencia: archivo LICENSE dentro del repositorio del modelo
