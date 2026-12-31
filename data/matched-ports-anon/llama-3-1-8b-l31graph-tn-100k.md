# matched-ports-anon/Llama-3.1-8B-l31graph-TN-100k

## Resumen

Llama-3.1-8B-l31graph-TN-100k es un checkpoint de referencia publicado por el usuario anonimo `matched-ports-anon` como parte de un benchmark academico sobre tecnicas de "porting" de ajuste por instrucciones entre modelos relacionados. Se trata del modelo objetivo `HKUST-DSAIL/GraphMind-LLAMA-3.1-8B` reentrenado con una receta completa de SFT (100.000 conversaciones) sobre la mezcla Tulu 3 en su version para OLMo 2.

El modelo parte de GraphMind (Llama-3.1-8B), un modelo de 8.030.261.248 parametros derivado de la familia Llama 3.1 de Meta. No es un asistente listo para produccion: su proposito es servir como referencia T_N (tras la receta completa) para reproducir las puntuaciones del benchmark y comparar metodos de portado contra un modelo realmente entrenado.

Su relevancia es metodologica: permite analizar diferencias de pesos entre ejecuciones emparejadas (mismos lotes, mismo orden) y validar si un vector de chat portado se aproxima al modelo entrenado nativamente. Se distribuye bajo la licencia Llama 3.1 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), no disponible mas detalle de capas/cabezas en la informacion |
| Parametros totales | 8.030.261.248 (~8,03 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la documentacion del checkpoint (el entrenamiento truncaba secuencias a 1.024 tokens) |
| Tipos de cuantizacion | No disponible en la model card; el checkpoint se publica en bfloat16 |
| Idiomas soportados | No anunciados; la model card indica que los datos de entrenamiento son mayoritariamente en ingles |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | Safetensors con sharding, `config.json`, `generation_config.json`, tokenizer y `chat_template.jinja`; `SHA256SUMS` con hashes |
| Modelo base | HKUST-DSAIL/GraphMind-LLAMA-3.1-8B (commit `ad4f902...`) |
| Base de familia | NousResearch/Meta-Llama-3.1-8B (commit `1f47e50...`) |
| Modelo donante familiar | matched-ports-anon/Llama-3.1-8B-donor-B-100k (semilla 0) |
| Precision de distribucion | bfloat16 (copia redondeada de los pesos float32 de entrenamiento) |
| Tamano del repo | 16,1 GB |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only de la familia Llama 3.1 (heredada via GraphMind). El checkpoint no introduce modificaciones arquitectonicas sobre el modelo base; el autor no detalla en la model card cambios estructurales concretos mas alla de la ascendencia GraphMind, etiquetada como "graph reasoning" en el benchmark.

Entrenamiento: ajuste supervisado de parametros completos (full fine-tuning) con TRL `SFTTrainer` (transformers 5.17.0), una epoca, 3.125 pasos de optimizador, batch efectivo de 32 (4 por dispositivo x 8 pasos de acumulacion), AdamW (betas 0,9/0,999, epsilon 1e-8, sin weight decay, gradiente recortado a 1,0), learning rate pico 5e-6 con 10 pasos de warmup y decaimiento lineal a cero. Pesos en float32 con autocast bfloat16, gradient checkpointing, semilla de entrenamiento 0 y semilla de datos 0. Los datos son los primeros 100.000 ejemplos de la mezcla `allenai/tulu-3-sft-olmo-2-mixture-0225` (split train) que terminan en turno de asistente y tienen como maximo 6.000 caracteres, organizados con la plantilla de chat de `NousResearch/Meta-Llama-3.1-8B-Instruct`, perdida sobre tokens de prompt y respuesta, secuencias truncadas a 1.024 tokens. No hay optimizacion de preferencias (RLHF/DPO) ni ajuste de seguridad. El coste de computo fue de aproximadamente 3,6 GPU-horas en una NVIDIA H200 por ejecucion completa.

## Capacidades

- Generacion de texto conversacional mediante plantilla de chat de Llama 3.1 Instruct.
- Seguimiento de instrucciones (evaluado en IFEval, prompt-level strict, sobre 541 prompts).
- Razonamiento con estructura de grafo segun la etiqueta del benchmark (`l31graph`, "graph reasoning") heredada de GraphMind.
- Capacidad de reproducir el escenario de referencia del benchmark de portado de chat-vectors.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes o razonamiento multi-paso.
- Multilingue no confirmado: los datos son mayoritariamente en ingles y no se evaluo calidad fuera de esa lengua.
- Sin modo "thinking", vision, audio ni capacidades multimodales documentadas.

## Casos de uso

- Reproduccion de puntuaciones de referencia del benchmark: cargar el checkpoint con vLLM 0.31.0 o transformers 5.x y evaluar con lm-evaluation-harness 0.4.13 en bfloat16 para obtener la puntuacion de referencia T_N.
- Comparacion de metodos de portado: usar esta referencia como denominador en la formula (metodo - sin_entrenar) / (T_N - sin_entrenar) para normalizar candidatos de chat-vector.
- Analisis de diferencias de pesos (delta de parametros): comparar los tensores de este checkpoint con los del modelo base sin ajustar y con el donante, para estudiar que regiones cambian durante el SFT.
- Validacion de recetas de datos: al haberse entrenado con lotes y orden fijos, permite contrastar experimentos de datos o hiperparametros bajo control de reproducibilidad.
- Estudio de sensibilidad a la semilla: combinado con la informacion del paper sobre variaciones de 3,2 puntos en IFEval entre semillas, sirve para acotar el ruido esperado en experimentos similares.
- Benchmarking de infraestructura de inferencia: al fijar bfloat16 y decodificacion greedy, es util para comparar latencias y consistencia numerica entre GPUs y versiones de motores de inferencia (los propios autores reportan variaciones de 1,7 a 3,0 puntos entre tipos de GPU).

## Benchmarks y rendimiento

| Tarea | Modelo | Resultado | Condiciones |
|---|---|---|---|
| IFEval (prompt-level strict, 541 prompts) | Llama-3.1-8B-l31graph-TN-100k (T_N) | 61,7 % | Greedy, bfloat16, corte en primer token de fin de turno, semilla 0 |
| IFEval (mismas condiciones) | Target sin ajustar | 22,6 % | Comparacion directa del benchmark |
| IFEval (mismas condiciones) | Target con su primer 5 % (T5) | 47,1 % | Referencia parcial del benchmark |

El resto de tareas del benchmark (si las hubiera) no se detallan en la informacion proporcionada. No se han publicado resultados de MMLU, HumanEval, GSM8K u otras tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16 GB solo para pesos de 8,03 B parametros, mas overhead de activaciones y KV cache (no publicada).
- En cuantizacion de 8 bits: alrededor de 8-9 GB de pesos; en 4 bits, alrededor de 4-5 GB (estimacion basada en el numero de parametros; no se publica en la model card que existan cuantizaciones listas).
- GPU recomendadas por los autores para el benchmark: NVIDIA H200 para entrenamiento (3,6 GPU-horas) y GPUs con soporte bfloat16 para la evaluacion; el scoring se hizo con vLLM 0.31.0.
- Cabria en GPU consumer con al menos 24 GB (p. ej. RTX 3090/4090) en bfloat16, sujeto a activaciones y longitud de contexto efectiva; no hay mediciones publicadas.
- Opciones de despliegue: vLLM (usado por el autor para evaluacion), transformers 5.x, y previsiblemente llama.cpp/Ollama/TGI dado el formato safetensors+config de Llama 3.1, aunque no se documentan.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento IFEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-l31graph-TN-100k (este) | 8,03 B | No disponible (truncado a 1.024 en entrenamiento) | 61,7 % (prompt-level strict) | Llama 3.1 Community License | Hugging Face, 0 descargas |
| HKUST-DSAIL/GraphMind-LLAMA-3.1-8B (target sin ajustar) | ~8 B | No disponible | 22,6 % (mismas condiciones) | MIT segun su pagina | Hugging Face |
| matched-ports-anon/Llama-3.1-8B-donor-B-100k | ~8 B | No disponible | No disponible | No disponible | Hugging Face |
| NousResearch/Meta-Llama-3.1-8B-Instruct | ~8 B | 128 K (familia Llama 3.1) | No disponible en esta informacion | Llama 3.1 Community License | Hugging Face |

## Limitaciones y advertencias

- Uso previsto: referencia de benchmark, no un asistente ni un producto. Los propios autores lo marcan explicitamente fuera de sud alcance para uso asistencial, medico, legal o financiero.
- Sin ajuste de seguridad ni evaluacion de seguridad: el SFT sobre Tulu 3 no incluye optimizacion de preferencias y puede generar texto falso, danino u ofensivo.
- Riesgo de alucinacion: inherente al modelo y agravado por la ausencia de RLHF/DPO.
- Sesgos: datos Tulu 3 mayoritariamente en ingles; sin evaluacion de sesgos ni de calidad fuera de las tareas del benchmark.
- Fuga en la medicion: la receta incluye Persona-IF, disenada para los tipos de restriccion que evalua IFEval, por lo que parte de la mejora es esperable. Ademas, el solapamiento entre datos de preentrenamiento del target e IFEval es desconocido.
- Varianza de evaluacion: retrenar con otra semilla puede mover IFEval hasta 3,2 puntos; volver a puntuar el mismo modelo en otro job puede moverlo entre 1,7 y 3,0 puntos. Comparar metodos solo dentro del mismo job y tipo de GPU.
- Inconsistencia de plantilla: el benchmark fija la plantilla de `NousResearch/Meta-Llama-3.1-8B-Instruct` en un commit concreto; el `chat_template.jinja` del repo es el guardado en entrenamiento.
- Preision: solo se publica la copia bfloat16; los pesos float32 no se distribuyen. Las diferencias con float32 estan al nivel de redondeo bfloat16.
- Licencia: Llama 3.1 Community License con Acceptable Use Policy aplicable; no es una licencia permisiva como MIT y puede restringir ciertos usos comerciales.
- Sin cuantizaciones GGUF/AWQ/GPTQ publicadas en la model card, por lo que desplegar en hardware modesto requerira generarlas.
- Contexto: aunque la familia Llama 3.1 soporta ventana extendida, el entrenamiento truncaba a 1.024 tokens y no se documenta capacidad efectiva a mayor longitud.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3.1-8B-l31graph-TN-100k
- Modelo base (target): https://huggingface.co/HKUST-DSAIL/GraphMind-LLAMA-3.1-8B
- Base de familia: https://huggingface.co/NousResearch/Meta-Llama-3.1-8B
- Donante familiar: https://huggingface.co/matched-ports-anon/Llama-3.1-8B-donor-B-100k
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Licencia: archivo `LICENSE` y `USE_POLICY.md` en el repositorio del modelo
