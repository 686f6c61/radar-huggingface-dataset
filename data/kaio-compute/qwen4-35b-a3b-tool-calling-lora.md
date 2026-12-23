# kaio-compute/qwen4-35b-a3b-tool-calling-lora

## Resumen

`kaio-compute/qwen4-35b-a3b-tool-calling-lora` es un conjunto de adaptadores LoRA (14 millones de parámetros, rango 16, alpha 16) que se aplican sobre el modelo base Qwen4-35B-A3B en cuantización GGUF `UD-Q4_K_XL` para especializarlo en tool calling y function calling. Lo desarrolla el usuario `kaio-compute` y se entrenó con Unsloth sobre una única GPU L40S en 31 minutos, como primer paso del ejemplo de LLM del repositorio Kaio Examples.

El problema que resuelve es concreto: hacer que el modelo base responda a una petición del usuario emitiendo exactamente las llamadas a funciones correctas, con el nombre de función y los argumentos en el formato nativo de Qwen4. Sobre una muestra fija de 1.000 peticiones del conjunto de test de xLAM, el adaptador eleva el exact match de 0,652 (modelo tal cual se publica) a 0,824, con una tasa de respuestas bien formadas del 100 % y un 99,1 % de funciones correctas.

Es relevante porque demuestra un flujo de ajuste muy económico (14,66 dólares de cómputo en Kaio) para una tarea de agentes, y porque el adaptador se distribuye bajo Apache-2.0 igual que el modelo base, con instrucciones reproducibles de carga mediante PEFT/Unsloth.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Qwen4-35B-A3B (mezcla de expertos, con capas de atención y capas Gated DeltaNet); el artefacto publicado es un adaptador LoRA PEFT |
| Parametros totales | 35B en el modelo base; 14M en los adaptadores LoRA |
| Parametros activos | 3B por token en el modelo base (MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso emplea `max_seq_length=2048`) |
| Tipos de cuantizacion | El modelo base se referencia en GGUF `UD-Q4_K_XL`; los adaptadores se publican en safetensors (PEFT) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Adaptadores LoRA en safetensors (librería `peft`); modelo base en GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una arquitectura de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos por token, que combina capas de atención con capas Gated DeltaNet (un mecanismo de estado recurrente lineal). Los adaptadores LoRA se aplican sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `in_proj_qkv`, `in_proj_z` y `out_proj`, es decir, sobre la atención y las capas Gated DeltaNet, con rango 16 y alpha 16. La pérdida se calcula únicamente sobre la respuesta generada.

El entrenamiento parte del GGUF cuantizado `UD-Q4_K_XL` de `unsloth/Qwen4-35B-A3B-GGUF` (revisión `3260a77`) y usa el conjunto `Salesforce/xlam-function-calling-60k`: 60.000 peticiones sobre 3.673 API, divididas aleatoriamente, de las que se entrenó con una muestra fija de 8.000 peticiones de train. Se usó AdamW de 8 bits con tasa de aprendizaje 2e-4, aproximadamente 16 peticiones por paso, `ReduceLROnPlateau` y parada temprana sobre la pérdida de validación (500 peticiones de validación). La mejor pérdida de validación se alcanzó en el paso 200 (unas 2.900 peticiones) y el entrenamiento se detuvo en el paso 350. Todo se ejecutó en una L40S con un máximo de 38 GB de memoria durante el entrenamiento, con un coste total de 14,66 dólares en Kaio.

## Capacidades

- Generación de llamadas a funciones en el formato nativo de Qwen4 (`<tool_call>`, `<function=...>`, `<parameter=...>`).
- Selección de la función correcta entre un conjunto de esquemas JSON ofrecidos en el prompt: 99,1 % de funciones correctas en la evaluación.
- Generación de argumentos estructurados a partir de la petición del usuario.
- Modo de razonamiento desactivado (`enable_thinking=False`) en el flujo de uso documentado; el adaptador se entrenó con el template de chat de Qwen4 y thinking off.
- Decodificación greedy reproducible: en una prueba de 64 peticiones sobre L40S, las respuestas coincidieron palabra por palabra con la ejecución completa en 63 de 64 casos.
- Capacidades multilingües: no disponible.
- Soporte de agentes multi-paso: no documentado explícitamente; el adaptador cubre la emisión de llamadas, no el bucle de agente.

## Casos de uso

- Agentes de atención al cliente con herramientas: el modelo recibe la consulta del usuario y los esquemas JSON de las herramientas disponibles (consultar pedido, abrir ticket, cambiar dirección) y emite la llamada correcta en el formato nativo de Qwen4, listo para ser ejecutado por el orquestador.
- Integración en pipelines de function calling en producción: al mantener el 100 % de respuestas bien formadas en la evaluación, reduce la necesidad de lógica de reparación de JSON en el cliente.
- Automatización de operaciones con API internas: con 3.673 API representadas en el dataset de entrenamiento, el adaptador generaliza a esquemas arbitrarios que se pasan en el prompt, útil para asistentes que consultan sistemas corporativos.
- Enrutamiento de peticiones a microservicios: el modelo elige qué endpoint invocar y con qué parámetros a partir de la descripción de cada herramienta, sustituyendo reglas manuales.
- Asistentes de desarrollo con herramientas de repositorio: consultas como leer ficheros, ejecutar tests o crear issues se traducen a llamadas estructuradas que el IDE o el agente ejecuta.
- Evaluación y benchmarking de agentes: el adaptador sirve como referencia reproducible (Apache-2.0, script de carga incluido) para medir exact match en tareas de tool calling sobre xLAM.
- Despliegue con recursos limitados: al ser un adaptador de 14M sobre un base cuantizado a 4 bits, se puede servir en una GPU de 48 GB o menos con offload a RAM, lo que permite prototipar agentes sin infraestructura de gran escala.

## Benchmarks y rendimiento

Evaluación sobre una muestra fija de 1.000 de las 3.000 peticiones de test de xLAM, una respuesta por modelo, decodificación greedy. Métrica: exact match (mismas funciones y argumentos que las llamadas verdaderas, en cualquier orden).

| Modelo | Exact match [IC 95 %] | Bien formadas | Funciones correctas |
|---|---|---|---|
| Con estos adaptadores | 0,824 [0,800, 0,848] | 1,000 | 0,991 |
| Tal cual se publica | 0,652 [0,623, 0,681] | 0,969 | 0,900 |

La mejora es de 0,172 [0,146, 0,200]. De los 176 fallos restantes, 167 corresponden a argumentos, a menudo valores que la petición no indica explícitamente.

## Requisitos de hardware

- VRAM estimada: el autor indica una GPU de 48 GB, o menos si hay RAM suficiente, ya que lo que no cabe se mantiene en RAM mediante `offload_layers="auto"`.
- GPU recomendadas: L40S (48 GB) es la GPU usada en entrenamiento (38 GB máximo) y en la prueba de inferencia; cabe en A100 40/80 GB y H100.
- GPU de consumo: no se documenta; con el base en GGUF `UD-Q4_K_XL` y offload a RAM es plausible en GPUs de 24 GB, pero no hay datos publicados.
- Opciones de despliegue: Unsloth (`FastLanguageModel.from_pretrained` con `offload_layers="auto"`), con dependencias `unsloth==2026.12.11`, `unsloth_zoo==2026.12.9`, `transformers==5.18.0` y `gguf==0.19.0`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen4-35b-a3b-tool-calling-lora (este) | 35B totales / 3B activos + LoRA de 14M | No disponible | Exact match 0,824 en xLAM (1.000 test) | Apache-2.0 | Hugging Face, 43 descargas |
| Qwen4-35B-A3B sin adaptador | 35B totales / 3B activos | No disponible | Exact match 0,652 en xLAM (1.000 test) | Apache-2.0 | Hugging Face (`unsloth/Qwen4-35B-A3B-GGUF`) |
| Otros modelos ajustados para function calling de tamano comparable | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El adaptador se entrenó en una única ejecución; los intervalos de confianza cubren peticiones, no semillas, por lo que la variabilidad entre entrenamientos no está caracterizada.
- El exact match penaliza argumentos equivalentes escritos de forma distinta, de modo que la métrica subestima la calidad real en algunos casos.
- Los fallos residuales son mayoritariamente de argumentos (167 de 176), a menudo valores que la petición no especifica; el modelo puede inventar valores ausentes.
- El adaptador se entrenó con thinking desactivado; no hay datos sobre su comportamiento con el modo de razonamiento activado.
- No hay información sobre sesgos, cobertura de idiomas ni rendimiento fuera del dominio de xLAM.
- La carga requiere la versión exacta de Unsloth y transformers indicada; el autor advierte de que Unsloth lee el GGUF base desde `unsloth_gguf.json` y lo verifica contra `frozen_tables.json`.
- El modelo base es una cuantización de 4 bits, con la pérdida de precisión asociada.
- Licencia Apache-2.0, igual que el base; el dataset de entrenamiento xLAM es CC BY 4.0 y exige atribución.

## Enlaces

- Hugging Face: https://huggingface.co/kaio-compute/qwen4-35b-a3b-tool-calling-lora
- Modelo base en GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Dataset: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- Paper de APIGen / xLAM: arXiv:2406.18518 (Liu, Z., et al., 2024)
- Repositorio de ejemplos: https://github.com/Kaio-Compute/kaio-examples/tree/dev/llm-tool-calling
- Plataforma Kaio: https://kaion5.com
