# kaio-compute/qwen4-35b-a3b-tool-calling-lora

## Resumen

`kaio-compute/qwen4-35b-a3b-tool-calling-lora` es un conjunto de adaptadores LoRA de 14 millones de parámetros que se aplican sobre el modelo base Qwen4-35B-A3B (35.000 millones de parámetros totales, 3.000 millones activos por token, arquitectura Mixture-of-Experts) para especializarlo en tool calling y function calling. Lo desarrolla kaio-compute y se entrenó con Unsloth directamente sobre la cuantización `UD-Q4_K_XL` del GGUF base, en una única GPU L40S y en 31 minutos.

El problema que resuelve es concreto: hacer que el modelo base responda a una petición del usuario emitiendo exactamente las llamadas a función correctas, con nombres y argumentos válidos en el formato de llamada nativo de Qwen4. Sobre 1.000 peticiones de test del dataset xLAM, los adaptadores elevan el exact match de 0,652 a 0,824 (ganancia de 0,172 con intervalo de confianza del 95 % de [0,146, 0,200]), manteniendo una tasa de respuestas bien formadas del 100 % frente al 96,9 % del modelo sin adaptar.

Es relevante porque demuestra un patrón de bajo coste (14,66 USD de cómputo total para todo el estudio) para especializar un MoE grande en una tarea de agentes mediante LoRA de rango 16, sin reentrenar el modelo completo y manteniendo la licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre Qwen4-35B-A3B (transformer Mixture-of-Experts con capas Gated DeltaNet) |
| Parametros totales | 14M en adaptadores LoRA; modelo base 35B |
| Parametros activos | 3B por token en el modelo base |
| Longitud de contexto | No disponible (el ejemplo de uso fija `max_seq_length=2048`) |
| Tipos de cuantizacion | Base en GGUF `UD-Q4_K_XL`; adaptadores en safetensors (PEFT) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT) + GGUF (modelo base) |

## Arquitectura y entrenamiento

Los adaptadores son LoRA de rango 16 y alpha 16 aplicados sobre las proyecciones de atención y sobre las capas Gated DeltaNet del modelo base: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `in_proj_qkv`, `in_proj_z` y `out_proj`. La pérdida se calcula únicamente sobre la respuesta del asistente, no sobre el prompt. El modelo base Qwen4-35B-A3B es un MoE de 35B parámetros con 3B activos por token, y la entrada se construye con la plantilla de chat de Qwen4 con el modo de razonamiento desactivado (`enable_thinking=False`).

El entrenamiento usó el dataset `Salesforce/xlam-function-calling-60k` (60.000 peticiones sobre 3.673 APIs, CC BY 4.0), con un subconjunto fijo de 8.000 peticiones de entrenamiento tras un split aleatorio. Se optimizó con AdamW de 8 bits a una tasa de aprendizaje de 2e-4, aproximadamente 16 peticiones por paso, con `ReduceLROnPlateau` y parada temprana sobre la pérdida de validación medida en 500 peticiones. La mejor pérdida de validación se alcanzó en el paso 200 (unas 2.900 peticiones) y el entrenamiento se detuvo en el paso 350. Todo se ejecutó en una sola L40S con un pico de 38 GB de memoria durante el entrenamiento.

## Capacidades

- Generación de llamadas a función: emite el nombre de la función y sus argumentos en el formato de llamada propio de Qwen4, a partir de la petición del usuario y de los esquemas JSON de las herramientas disponibles.
- Salida estructurada fiable: el 100 % de las respuestas evaluadas fueron "well-formed" y el 99,1 % seleccionaron las funciones correctas.
- Tool calling y function calling en modo no-thinking, con la plantilla de chat de Qwen4.
- Integración con el ecosistema Unsloth/PEFT para carga de adaptadores sobre el GGUF base.
- No se documentan capacidades de visión, audio, razonamiento extendido con etiquetas think activadas ni multilingüismo específico en la información disponible.

## Casos de uso

- Agentes de atención al cliente con herramientas: el modelo recibe la consulta del usuario y los esquemas JSON de funciones como `get_weather`, `lookup_order` o `create_ticket`, y devuelve la llamada correcta con los argumentos extraídos. Su tasa de 0,991 de selección correcta de funciones lo hace adecuado para enrutar peticiones a APIs internas.
- Orquestación de pipelines de datos: en un flujo donde el usuario pide "obtén las ventas de marzo por región y envíalas por correo", el modelo emite secuencialmente las llamadas a las funciones de consulta y envío, encadenando argumentos entre pasos.
- Integración en asistentes de IDE o CLI: el adaptador se carga sobre el GGUF cuantizado en 4 bits con Unsloth, de modo que un asistente local puede decidir qué herramienta invocar (lectura de ficheros, ejecución de tests, búsqueda) con menos de 48 GB de VRAM.
- Automatización de operaciones con APIs REST: dado un catálogo OpenAPI convertido a esquemas JSON, el modelo genera las llamadas necesarias para consultar o modificar recursos, útil en bots de operaciones y scripts de administración.
- Evaluación y benchmarking de agentes: el propio dataset xLAM y la métrica de exact match permiten usar el adaptador como referencia para medir la calidad de tool calling de otros modelos o configuraciones.
- Prototipado rápido de aplicaciones de function calling: al ser un LoRA de 14M sobre un MoE de 35B, se puede servir en una sola GPU L40S con offload automático de capas (`offload_layers="auto"`), lo que abarata las pruebas frente a desplegar el modelo completo sin ajustar.
- Enrutamiento de consultas en sistemas RAG: el modelo puede decidir entre recuperar documentos, consultar una base de datos o responder directamente, emitiendo la llamada a la herramienta adecuada con los filtros correctos.

## Benchmarks y rendimiento

Evaluación sobre 1.000 peticiones fijas del conjunto de test (3.000 en total), una respuesta por modelo y decodificación greedy:

| Modelo | Exact match [IC 95 %] | Well-formed | Right functions |
|---|---|---|---|
| Con estos adaptadores | 0,824 [0,800, 0,848] | 1,000 | 0,991 |
| Qwen4-35B-A3B sin adaptar | 0,652 [0,623, 0,681] | 0,969 | 0,900 |

La ganancia en exact match es de 0,172 con IC 95 % [0,146, 0,200]. De los 176 fallos restantes, 167 corresponden a argumentos, a menudo valores que la petición no especifica explícitamente.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en GGUF `UD-Q4_K_XL` requiere alrededor de 20-22 GB para los pesos; el ejemplo recomienda una GPU de 48 GB o menos si hay RAM suficiente para el offload de capas. Durante el entrenamiento se alcanzaron 38 GB como máximo en una L40S.
- GPU recomendadas: L40S (48 GB) es la referencia usada por el autor; también son adecuadas A6000, A100 40/80 GB y H100. Con `offload_layers="auto"` puede ejecutarse en GPUs con menos VRAM apoyándose en RAM del sistema.
- GPU de consumo: no se documenta soporte en RTX 4090 (24 GB) sin offload; con offload de capas a RAM es posible pero la latencia aumenta.
- Opciones de despliegue: Unsloth (`FastLanguageModel.from_pretrained` con `offload_layers="auto"`), PEFT sobre el GGUF base; no se documentan integraciones con vLLM, TGI, llama.cpp u Ollama en la información disponible.
- Latencia y throughput: no disponibles. El ejemplo usa `do_sample=False` y `max_new_tokens=512` para inferencia greedy.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling (exact match) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen4-35b-a3b-tool-calling-lora | 14M adaptadores sobre 35B (3B activos) | No disponible | 0,824 | Apache-2.0 | Hugging Face (kaio-compute) |
| Qwen4-35B-A3B base | 35B (3B activos) | No disponible | 0,652 | Apache-2.0 | Hugging Face (unsloth/Qwen4-35B-A3B-GGUF) |
| Otros modelos de tool calling comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación con datos publicados en la información disponible es frente al modelo base sin adaptar, que es el mismo Qwen4-35B-A3B antes de aplicar los LoRA.

## Limitaciones y advertencias

- Un solo entrenamiento: los intervalos de confianza cubren variabilidad entre peticiones, no entre semillas de entrenamiento, por lo que la robustez del resultado a cambios de inicialización no está caracterizada.
- Definición estricta de exact match: una llamada con un argumento equivalente pero escrito de forma distinta se cuenta como fallo, lo que puede infravalorar el rendimiento real en producción.
- Los argumentos son la principal fuente de error: 167 de los 176 fallos restantes se deben a valores de argumentos, a menudo datos que la petición no menciona y que el modelo debe inferir o dejar vacíos.
- Entrenado solo con 8.000 peticiones de xLAM: el dominio de herramientas cubierto es el del dataset (3.673 APIs) y puede no generalizar bien a esquemas de herramientas muy distintos o a formatos de llamada ajenos al de Qwen4.
- El modo de razonamiento está desactivado en la entrada de entrenamiento; no hay datos sobre el comportamiento con thinking activado.
- Idiomas soportados no documentados: no se ha evaluado el rendimiento en castellano ni en otros idiomas distintos del inglés del dataset.
- Licencia Apache-2.0 heredada del modelo base; el dataset de entrenamiento es CC BY 4.0 y requiere atribución (Liu et al., 2024, arXiv:2406.18518).
- Dependencias de versión específicas: el ejemplo fija `unsloth==2026.12.11`, `unsloth_zoo==2026.12.9`, `transformers==5.18.0` y `gguf==0.19.0`; otras versiones pueden no cargar correctamente el GGUF base ni los adaptadores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaio-compute/qwen4-35b-a3b-tool-calling-lora
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- Paper del dataset (APIGen): https://arxiv.org/abs/2406.18518
- Ejemplo de tool calling en Kaio Examples: https://github.com/Kaio-Compute/kaio-examples/tree/dev/llm-tool-calling
- Plataforma Kaio: https://kaion5.com
