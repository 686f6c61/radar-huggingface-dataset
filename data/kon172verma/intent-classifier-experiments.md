# kon172verma/intent-classifier-experiments

## Resumen

`kon172verma/intent-classifier-experiments` es un repositorio de artefactos experimentales de adaptadores PEFT (LoRA, DoRA, LoRA+, DoRA+, AdaLoRA y QLoRA) para un clasificador de intenciones orientado a la selección de herramientas en sistemas de agentes. No es un modelo único, sino un archivo de trazabilidad que agrupa decenas de checkpoints de adaptadores generados durante la fase de experimentación del proyecto intent-classifier, con versiones v1.0, v2.0 y v2.1.

El repositorio documenta la evolución del objetivo de clasificación: en v1.0 se predecía el nombre de la herramienta y desde v2.0 se predice el identificador de la herramienta (`tool_id`). La versión v2.1 se declara como conjunto final del repositorio y contiene tres ejecuciones con DoRA+ y configuración D sobre un conjunto de datos de 10k ejemplos, usando como modelos base Qwen 2.5 0.5B, Qwen3 0.6B y SmolLM2 360M.

Su relevancia es metodológica: sirve como registro reproducible de comparativas entre técnicas de adaptación de bajo rango sobre modelos pequeños (360M a 1.7B), un escenario habitual en inferencia en el borde (edge) para enrutado de intenciones. El repositorio ocupa 5.3 GB y no incluye pesos completos de los modelos base, solo adaptadores y ficheros asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores PEFT (LoRA, DoRA, LoRA+, DoRA+, AdaLoRA, QLoRA) sobre modelos transformer base: Qwen 2.5 0.5B, Qwen3 0.6B, Llama 3.2 1B, SmolLM2 360M y SmolLM2 1.7B |
| Parametros totales | No disponible (depende del modelo base y del adaptador; los modelos base van de 360M a 1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA (cuantizacion de 4 bits durante el entrenamiento); no se detallan cuantizaciones de inferencia |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT), mas tokenizer y ficheros de configuracion por experimento |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo desde cero: almacena adaptadores de bajo rango entrenados sobre modelos base preentrenados de la familia Qwen 2.5, Qwen3, Llama 3.2 y SmolLM2. Se exploran seis técnicas de adaptación (LoRA, DoRA, LoRA+, DoRA+, AdaLoRA y QLoRA) con configuraciones etiquetadas de A a D cuando aplica, y dos tamaños de conjunto de datos: `1k` y `10k`.

El conjunto v2.0 está completo con 95 ejecuciones sobre el ajuste `1k`, producidas entre el 25 y el 27 de agosto de 2026, cubriendo los cinco modelos base y las seis técnicas. El conjunto v2.1 es el final del repositorio y contiene tres ejecuciones con `10k` ejemplos, DoRA+ y configuración D, producidas entre el 27 y el 28 de agosto de 2026, sobre Qwen 2.5 0.5B, Qwen3 0.6B y SmolLM2 360M. Cada carpeta de experimento sigue el patrón `{model}_{technique}_{config}_{dataset_size}_{YYYYMMDD-HHMMSS}` e incluye pesos del adaptador, tokenizer, configuración y metadatos de entrenamiento. No se detallan hiperparámetros, número de tokens de entrenamiento ni uso de RLHF/DPO.

## Capacidades

- Clasificación de texto para identificación de intenciones (pipeline `text-classification`).
- Predicción de `tool_id` (desde v2.0) o nombre de herramienta (v1.0) para enrutado de llamadas a herramientas en agentes.
- Adaptación de bajo rango sobre modelos base pequeños, pensada para despliegue en entornos con recursos limitados.
- Compatibilidad con el ecosistema PEFT y safetensors para carga de adaptadores.
- No se declaran capacidades de generación abierta, razonamiento multi-paso, visión, audio ni tool calling nativo más allá de la propia tarea de clasificación.

## Casos de uso

- Enrutado de herramientas en agentes: el adaptador clasifica la intención del usuario y devuelve el `tool_id` correspondiente, lo que permite seleccionar la función adecuada en un pipeline de function calling sin coste de generación.
- Inferencia en el borde: los modelos base (360M a 1.7B) con adaptadores PEFT caben en dispositivos con poca memoria, por lo que el clasificador puede ejecutarse en portátiles, móviles o gateways locales.
- Investigación comparativa de técnicas PEFT: el repositorio permite reproducir y comparar LoRA, DoRA, LoRA+, DoRA+, AdaLoRA y QLoRA bajo configuraciones A-D y tamaños de dataset de 1k y 10k.
- Filtrado previo en pipelines RAG: clasificar la intención antes de recuperar documentos permite elegir el índice o el conjunto de fuentes más adecuado y reducir latencia.
- Triaje de tickets o mensajes de soporte: clasificación rápida de la intención para asignar la conversación al flujo o al agente correcto.
- Telemetría y análisis de consultas: etiquetar grandes volúmenes de peticiones con `tool_id` para medir qué herramientas se invocan y detectar intenciones no cubiertas.
- Base para destilación o ajuste posterior: los adaptadores v2.1 (DoRA+ con 10k) sirven como punto de partida reproducible para experimentos derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la evaluación, comparación y promoción de modelos se mantiene en repositorios separados (inferencia/benchmarking y release).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del modelo base. Como referencia orientativa, un modelo de 360M en fp16 ronda 0.7 GB de pesos, uno de 0.5B-0.6B ronda 1-1.2 GB y uno de 1.7B ronda 3.4 GB, a lo que hay que sumar el adaptador y el overhead de activaciones.
- GPU recomendadas: no especificadas. Cualquier GPU consumer con 4-8 GB de VRAM es suficiente para los modelos base de 360M a 1B en fp16; los de 1.7B requieren al menos 4-6 GB.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares para todos los modelos base listados.
- Opciones de despliegue: no se indican en la model card; al ser adaptadores PEFT sobre transformers, son compatibles con bibliotecas estándar de Hugging Face (transformers + peft), y potencialmente con vLLM, TGI o llama.cpp tras conversión a GGUF, aunque esto último no está documentado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kon172verma/intent-classifier-experiments | Repositorio de adaptadores PEFT para clasificación de intenciones | Base 360M-1.7B + adaptador | No disponible | Apache 2.0 | Hugging Face |
| kon172verma/intent-classifier | Modelos de release del mismo proyecto | No disponible | No disponible | No disponible | Hugging Face (repo de release) |
| Adaptadores PEFT genéricos para clasificación de intenciones | Adaptadores LoRA/DoRA sobre modelos pequeños | Variable | Variable | Variable | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El repositorio contiene artefactos experimentales, no recomendaciones de producción; la propia model card advierte de ello.
- No se publican métricas de evaluación (accuracy, F1) ni benchmarks, por lo que no es posible validar el rendimiento de los adaptadores sin ejecutar la evaluación en el repositorio de benchmarking.
- No se especifican los idiomas soportados ni la composición del dataset de entrenamiento, lo que limita la evaluación de sesgos y cobertura lingüística.
- Riesgo de alucinación no aplica directamente al ser una tarea de clasificación, pero sí el riesgo de clasificación errónea fuera de la distribución de entrenamiento.
- La longitud de contexto de los modelos base no se documenta en el repositorio.
- La licencia Apache 2.0 permite uso comercial, pero los modelos base subyacentes (Qwen, Llama, SmolLM2) tienen sus propias licencias que deben respetarse; en particular, Llama 3.2 tiene una licencia comunitaria con condiciones adicionales.
- El tamaño de 5.3 GB del repositorio incluye 95+ ejecuciones y múltiples modelos base, lo que complica su descarga y gestión; conviene seleccionar solo las carpetas relevantes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kon172verma/intent-classifier-experiments
- Código de entrenamiento: https://github.com/kon171verma/intent-classifier
- Inferencia y benchmarking: https://github.com/kon171verma/intent-classifier-edge-inference
- Repositorio de release: https://huggingface.co/kon172verma/intent-classifier
