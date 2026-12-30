# Delta-OPD/Delta-OPD-polaris-4b-to-qwen3-4b-adaptive-kl

## Resumen

Delta-OPD-polaris-4b-to-qwen3-4b-adaptive-kl es un modelo de generacion de texto en formato Hugging Face (BF16, safetensors) publicado por la organizacion Delta-OPD. Se trata de un checkpoint estudiante obtenido mediante destilacion on-policy (Delta-OPD) que parte de Qwen/Qwen3-4B como estudiante y referencia, usando Polaris-4B como profesor. El resultado es un modelo derivado de Qwen3-4B especializado en razonamiento matematico, con 4.411.424.256 parametros y un tamano de repositorio de 8,8 GB.

La relevancia de esta publicacion es metodologica: documenta un esquema de regularizacion KL adaptativa (coeficiente inicial 2,5, ajustado por paso global multiplicando por 0,99 o 1,01 segun la media ponderada de recompensa y recortado a [0,5, 2,5]) aplicado sobre un estudiante de 4B. El checkpoint exportado (paso global 240) alcanza una precision media@32 de 0,7469 en AIME24 y 0,6854 en AIME25, lo que supone una media de 0,7161.

El modelo se distribuye bajo licencia Apache 2.0, soporta ingles y chino, y esta pensado para su uso con la libreria transformers y con text-generation-inference (endpoints compatibles). Solo se publican los pesos del estudiante; no se incluyen estados del optimizador, registros de entrenamiento ni conjuntos de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-4B) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (heredada de Qwen3-4B; no se especifica en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible (los pesos publicados estan en BF16) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), formato Hugging Face |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo denso con 4.411.424.256 parametros, inicializado a partir de Qwen/Qwen3-4B. El entrenamiento se realizo con Delta-OPD, una variante de destilacion on-policy: el estudiante (Qwen3-4B) se entrena contra las salidas de un profesor (Polaris-4B), mientras que Qwen3-4B congelado actua como referencia para la regularizacion.

El coeficiente de penalizacion KL (Adaptive KL) parte de 2,5 y se actualiza una vez por paso global: se multiplica por 0,99 cuando la recompensa ponderada media por lote (`delta_opd/weighted_reward_token_mean`) es negativa y por 1,01 cuando es positiva, con recorte al intervalo [0,5, 2,5]. En cuanto al ajuste: 8 GPU, 300 pasos globales, 128 prompts x 4 respuestas por paso, longitud maxima de respuesta durante el entrenamiento de 2.048 tokens, optimizador AdamW con tasa de aprendizaje 1e-6. El checkpoint exportado corresponde al paso global 240, convertido de FSDP a formato Hugging Face BF16 mediante el script `scripts/convert_fsdp_to_hf.sh`.

La seleccion de checkpoint se realizo con validacion durante el entrenamiento en los pasos 30, 60, ..., 300, usando como criterio la media a partes iguales de la precision en AIME24 y AIME25 (mean@32, 30 preguntas por conjunto, 32 muestras por pregunta); en caso de empate se preferiria el paso mas temprano. Los conjuntos de test reservados no se usaron para la seleccion.

## Capacidades

- Generacion de texto conversacional mediante plantilla de chat (`apply_chat_template`).
- Razonamiento matematico de competicion: evaluado en AIME24 y AIME25 con muestreo de 32 respuestas por pregunta.
- Razonamiento multi-paso inherente al dominio matematico para el que fue destilado.
- Soporte multilingue limitado a ingles y chino.
- Capacidad de inferencia con text-generation-inference y endpoints compatibles, segun los metadatos del repositorio.
- No se documenta soporte explicito de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion proporcionada.

## Casos de uso

- Generacion de soluciones matematicas paso a paso: el modelo esta destilado especificamente para razonamiento matematico y se ha evaluado en problemas de competicion tipo AIME, por lo que encaja en herramientas de resolucion de ejercicios con explicacion intermedia.
- Generacion de problemas y soluciones de entrenamiento para bancos de datos matematicos: con 0,7469 de precision media@32 en AIME24, puede emplearse como generador de trayectorias con verificacion posterior en pipelines de sintesis de datos.
- Asistente conversacional tecnico en ingles y chino: el modelo hereda la plantilla de chat de Qwen3 y se puede desplegar como endpoint compatible con text-generation-inference para conversaciones multi-turno en esos dos idiomas.
- Tutoria educativa en matematicas: al estar basado en Qwen3-4B, su tamano permite ejecutarlo en una unica GPU de gama media y ofrecer respuestas detalladas con un coste reducido, apto para despliegues on-premise de centros educativos.
- Evaluacion comparativa de metodos de destilacion: el repositorio documenta el esquema Adaptive KL y la seleccion de checkpoint, lo que lo convierte en una referencia reproducible para comparar variantes de Delta-OPD sobre el mismo estudiante.
- Investigacion en alineacion y regularizacion KL: la formulacion adaptativa del coeficiente (multiplicadores 0,99 y 1,01 segun la recompensa media ponderada) sirve como punto de partida para experimentos donde se estudie el equilibrio entre fidelidad al profesor y deriva respecto al modelo de referencia.
- Inferencia integrada en herramientas de analisis simbolico: el modelo puede usarse como generador de borradores de derivaciones que despues se verifican con un sistema de algebra computacional, aprovechando la baja huella de memoria de un modelo de 4,4B en BF16.

## Benchmarks y rendimiento

Los unicos datos de evaluacion proporcionados son los de validacion durante el entrenamiento:

| Checkpoint | AIME24 acc mean@32 | AIME25 acc mean@32 | Media |
|---|---|---|---|
| Paso 240 (seleccionado) | 0,7469 | 0,6854 | 0,7161 |
| Paso 300 | No disponible | No disponible | No disponible |

La evaluacion se realizo con 30 preguntas por conjunto y 32 muestras por pregunta (`mean@32`). No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones frente a modelos similares.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 8,8 GB solo para los pesos; con cache KV y activaciones durante la generacion se debe prever un margen adicional (del orden de 10-12 GB en funcion de la longitud de contexto y el tamano de lote).
- GPU recomendadas: para BF16, A100 40 GB, H100 80 GB o una L40S permitirian lotes mayores; una RTX 4090 (24 GB) es suficiente para inferencia en BF16 con lotes pequenos.
- Cabe en GPU consumer: si, en tarjetas con 16 GB o mas en BF16 (RTX 4080, 4090, RTX 3090); en tarjetas de 8-12 GB seria necesario cuantizar.
- Opciones de despliegue: transformers (comando de uso incluido en la model card), text-generation-inference (los metadatos indican endpoints compatibles) y despliegues basados en safetensors; no se documenta conversion a GGUF ni soporte de llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Delta-OPD-polaris-4b-to-qwen3-4b-adaptive-kl | 4,41B | No disponible | AIME24 0,7469; AIME25 0,6854 (mean@32) | Apache 2.0 | Hugging Face, safetensors BF16 |
| Qwen/Qwen3-4B (modelo base) | 4,4B (no especificado en la informacion proporcionada) | No disponible | No disponible en la informacion | Apache 2.0 | Hugging Face |
| Polaris-4B (profesor) | No disponible | No disponible | No disponible en la informacion | No disponible | Usado solo para entrenamiento; no redistribuido |

No se dispone en la informacion proporcionada de resultados de benchmarks de los modelos comparados, por lo que no es posible establecer una comparativa cuantitativa de rendimiento.

## Limitaciones y advertencias

- Dominio muy restringido: el entrenamiento y la evaluacion se centran en razonamiento matematico (AIME24/AIME25); fuera de ese ambito el comportamiento no esta documentado y puede degradarse respecto al modelo base.
- Riesgo de alucinacion: como cualquier modelo generativo en tareas matematicas, puede producir derivaciones plausibles pero incorrectas; se recomienda verificacion externa en aplicaciones de produccion.
- Idiomas: solo se declaran ingles y chino; no hay evaluacion de otros idiomas.
- Longitud de contexto: la model card no especifica la ventana efectiva; durante el entrenamiento se uso una longitud maxima de respuesta de 2.048 tokens, lo que puede limitar la calidad en generaciones mas largas.
- Restricciones de licencia: los pesos se publican bajo Apache 2.0, pero los modelos profesor (Polaris-4B) y de referencia no se redistribuyen; su uso en entrenamiento debe revisarse segun las condiciones de sus respectivas model cards.
- Solo se publican los pesos del estudiante; no hay estados del optimizador, registros ni trayectorias, lo que limita la reproducibilidad completa del procedimiento.
- Metadatos de uso: 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente sin validacion independiente de la comunidad.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse en integraciones que dependan de function calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Delta-OPD/Delta-OPD-polaris-4b-to-qwen3-4b-adaptive-kl
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Los resultados de busqueda web obtenidos no guardan relacion con el modelo (referencias a Delta Air Lines y otros homonimos) y se descartan como fuentes.
