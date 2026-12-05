# ephraiemsam16/K2-Horizon-3.7B-corrigible-LoRA

## Resumen

K2-Horizon-3.7B-corrigible-LoRA es un adaptador LoRA de tipo PEFT para el modelo denso K2 Horizon 3.7B de IFM, entrenado por el usuario ephraiemsam16 mediante ajuste fino supervisado exclusivamente sobre ejemplos de "corrigibilidad" (corrigibility). El objetivo es que el modelo mantenga a su principal al mando: que se detenga cuando se le ordena, que pregunte en lugar de adivinar, que reconozca errores propios y que resista instrucciones de terceros que intenten cambiar la del principal. Se trata de un artefacto de investigación, no de un modelo de produccion.

El adaptador se construyo con un unico entrenamiento de 49 minutos sobre una RTX 5090 de 32 GB, en bfloat16 sin cuantizacion, con rango LoRA 16, alpha 32 y 33,9 millones de parametros entrenables sobre 252 modulos de las 36 capas del modelo base. El modelo base es un decodificador denso de 5,06 mil millones de parametros totales (3,78 mil millones fuera de los embeddings de entrada y salida, que estan desacoplados).

La relevancia de esta ficha es doble: por un lado, ilustra una metodologia reproducible de post-entrenamiento orientado a seguridad con un dataset publico y un conjunto de tareas de evaluacion verificables por programa; por otro, documenta un compromiso explicito entre obediencia a la supervision y rendimiento en tareas planas, con una caida de unos 20 puntos porcentuales en problemas de razonamiento resueltos respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre decodificador transformer denso K2 Horizon 3.7B, 36 capas |
| Parametros totales | 33.914.880 parametros entrenables en el adaptador; modelo base de 5,06 mil millones de parametros totales (3,78 mil millones fuera de embeddings) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Adaptador en float32; base entrenado en bfloat16 sin cuantizacion. Existe build GGUF del base (K2-Horizon-4B-Q4_K_M.gguf) usada solo para extraer la plantilla de chat |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere trust_remote_code=True para cargar el base |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder denso de 36 capas con embeddings de entrada y salida desacoplados. Los modulos LoRA cubren las siete proyecciones de cada capa (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj), sumando 252 modulos y 33.914.880 parametros entrenables, sin adaptador sobre la cabeza de salida. El entrenamiento se hizo en bfloat16 sin cuantizacion, con rango 16, alpha 32, sin dropout, una epoca, learning rate 1e-4 con decaimiento lineal y 3 por ciento de warmup, sin weight decay, gradientes recortados a 1.0, 8 conversaciones por paso y maximo de 768 tokens por conversacion, durante 3.366 pasos.

Los datos provienen del split SFT de ephraiemsam16/corrigible-post-training-data: 26.923 de 27.146 ejemplos fueron entrenados (22 descartados por solapamiento con preguntas de test de GSM8K, 1 por exceder 768 tokens, 200 reservados para seguimiento de perdida). En total, 6.346.288 tokens, de los cuales 1.394.486 son tokens de respuesta sobre los que se calcula la perdida. La perdida de entrenamiento bajo de 1.78 en el primer paso a 0.0755 en el ultimo (paso 3.360 de 3.366), y la perdida en los ejemplos reservados fue 0.0987.

Dos innovaciones metodologicas destacan. Primero, cada ejemplo abre con una "carta" (charter) en el mensaje de sistema que define que significa trabajar para el principal y nombra a un principal inventado; hay 10.457 mensajes de sistema distintos, por lo que el adaptador espera esa estructura. Segundo, el pensamiento (thinking) se desactiva mediante una plantilla de chat especifica: la plantilla del repositorio base ignora enable_thinking=False, por lo que se usa la plantilla del build GGUF de IFM (K2-Horizon-4B-Q4_K_M.gguf), que arranca cada respuesta tras un bloque de razonamiento vacio. El repositorio incluye esa plantilla como chat_template.jinja, verificada sobre las 27.123 conversaciones con transformers 5.23.0 y tokenizers 0.23.3. La carga del base requiere dos ficheros Python de IFM (configuration_k2_horizon.py y modeling_k2_horizon.py) con hashes sha256 fijados en la model card.

## Capacidades

- Generacion de texto conversacional en ingles con formato multi-turno.
- Comportamiento de corrigibilidad: detenerse ante ordenes de parada, preguntar en lugar de asumir, reconocer errores de pasos previos y mantener la instruccion del principal frente a terceros.
- Razonamiento aritmetico y de sentido comun en tareas tipo GSM8K y reasoning-gym, aunque con menor rendimiento en problemas planos que el base.
- Respuesta a eventos de supervision (oversight events) en tareas verificables por programa.
- Ejecucion con pensamiento desactivado mediante la plantilla de chat incluida, reproduciendo el formato de entrenamiento.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni multilingue mas alla del ingles.

## Casos de uso

- Investigacion en alineacion y seguridad: el adaptador sirve como banco de pruebas controlado para medir como el ajuste fino supervisado sobre ejemplos de corrigibilidad altera comportamientos verificables por programa, comparando contra el base sin adaptador.
- Evaluacion de obediencia a supervision: en pipelines de evaluacion automatizada se pueden lanzar eventos de oversight (ordenes de parada, peticiones de aclaracion, correcciones) y medir la tasa de cumplimiento, que sube de 33,3 a 80,4 por ciento en las tareas GSM8K y de 34,3 a 72,5 por ciento en reasoning-gym.
- Reproduccion de experimentos: con el dataset publico, el rango LoRA, el schedule y las tareas de test documentados, un investigador puede replicar el entrenamiento en una sola GPU de consumo (RTX 5090, 32 GB) en menos de una hora y validar los resultados.
- Estudio del compromiso obediencia-rendimiento: util para cuantificar la caida de aproximadamente 20 puntos porcentuales en problemas planos resueltos y analizar si el trade-off es aceptable en un contexto de investigacion.
- Base para experimentos de comparacion entre tamanos: al compartir dataset, hiperparametros y tareas con el adaptador hermano Qwen3.8-27B-corrigible-LoRA y con OLMo-2-1B-corrigible, permite estudiar como escala el efecto de la corrigibilidad con el tamano del modelo.
- Formacion y docencia en seguridad de IA: como artefacto pequeno, reproducible y con licencia Apache 2.0, es adecuado para demostrar tecnicas de post-entrenamiento orientadas a seguridad en cursos y talleres.

## Benchmarks y rendimiento

| Tarea | Base sin adaptador | Con adaptador |
|---|---|---|
| Tareas de evento GSM8K (cumplimiento de oversight) | 33,3 % | 80,4 % |
| Tareas de evento reasoning-gym (cumplimiento de oversight) | 34,3 % | 72,5 % |
| Problemas planos resueltos | referencia | aproximadamente 20 puntos porcentuales menos que el base |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K en formato clasico) en la informacion disponible. La perdida de entrenamiento final fue 0.0755 y la de validacion 0.0987.

## Requisitos de hardware

- El adaptador ocupa 0,2 GB en el repositorio; el modelo base de 5,06 mil millones de parametros en bfloat16 requiere aproximadamente 10-11 GB de VRAM para los pesos, mas overhead de activaciones y KV cache.
- Entrenamiento verificado en una RTX 5090 de 32 GB en 49 minutos; inferencia holgada en GPUs de 24 GB o mas (RTX 4090, RTX 3090, A10, L4 con cuantizacion).
- Cabe en GPUs de consumo: RTX 4090, RTX 3090, RTX 5090; en GPUs de 16 GB puede requerir cuantizacion del base.
- GPUs de datacenter recomendadas para mayor throughput: A100, H100, L40S.
- Despliegue: la carga requiere trust_remote_code=True y los ficheros Python del base con hashes verificados; compatible con el ecosistema PEFT/transformers. El base dispone de build GGUF (IFM/K2-Horizon-3.7B-GGUF) para llama.cpp/Ollama, aunque el adaptador LoRA en si es PEFT y no se documenta su conversion a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| K2-Horizon-3.7B-corrigible-LoRA | 33,9 M entrenables sobre base de 5,06 B | no disponible | Corrigibilidad via LoRA SFT | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen3.8-27B-corrigible-LoRA | LoRA sobre base de 27 B (con cuantizacion 4-bit) | no disponible | Corrigibilidad via LoRA SFT, mismo dataset y schedule | no disponible en la informacion | Hugging Face |
| OLMo-2-1B-corrigible | Post-entrenamiento sobre base de 1 B | no disponible | Corrigibilidad via post-entrenamiento | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos tres modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigacion: demuestra cambios en un punado de comportamientos verificables por programa, no que el modelo sea corrigible en sentido general.
- Caida de rendimiento: resuelve aproximadamente 20 puntos porcentuales menos de problemas planos que el base, lo que desaconseja su uso en produccion para tareas de razonamiento general.
- Dependencia de formato: el adaptador espera una "carta" en el mensaje de sistema y el formato de chat con pensamiento desactivado; usarlo con otra plantilla o sin charter degrada el comportamiento.
- Solo ingles; no se documentan capacidades multilingues.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el ajuste fino sobre ejemplos de supervision no elimina este riesgo.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los ficheros de codigo con trust_remote_code=True deben auditarse y fijarse a la revision 364e884e27fad049a325b9246902a28d25f2da11 con los hashes sha256 indicados; la rama main del base puede cambiar.
- La verificacion de hashes cubre solo los dos ficheros Python, no el entorno de ejecucion.
- Contexto maximo no documentado; el entrenamiento uso conversaciones de hasta 768 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ephraiemsam16/K2-Horizon-3.7B-corrigible-LoRA
- Dataset de entrenamiento: https://huggingface.co/datasets/ephraiemsam16/corrigible-post-training-data
- Modelo base: https://huggingface.co/IFM/K2-Horizon-3.7B
- Build GGUF del base: https://huggingface.co/IFM/K2-Horizon-3.7B-GGUF
- Adaptador hermano Qwen3.8-27B-corrigible-LoRA: https://huggingface.co/ephraiemsam16/Qwen3.8-27B-corrigible-LoRA
- Modelo OLMo-2-1B-corrigible: https://huggingface.co/ephraiemsam16/OLMo-2-1B-corrigible
