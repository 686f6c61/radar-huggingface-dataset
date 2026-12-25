# Muken-AI/DeepSeek-V4-Flash-abliterated

## Resumen

DeepSeek-V4-Flash-abliterated es una version modificada del modelo DeepSeek-V4-Flash publicada por Muken-AI en Hugging Face. Se trata de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 284.000 millones de parametros totales y 13.000 millones activos por token, sobre el que se han editado pesos seleccionados para reducir la direccion de rechazo (abliteration), manteniendo intactos la arquitectura y el tokenizador originales.

El problema que aborda es la tasa de rechazo del modelo base ante peticiones benignas y maliciosas: segun los datos del autor, con el modo de razonamiento desactivado, los rechazos en JailbreakBench pasan del 25% al 1% en prompts benignos y del 95% al 2% en prompts daninos. El modelo se distribuye en formato FP8 y MXFP4, en 46 archivos safetensors que ocupan aproximadamente 160 GB, con licencia MIT.

Es relevante ahora porque el avance del modelo base (V4-Flash) y su publicacion bajo licencia MIT lo situan entre las opciones de pesos abiertos de gran tamano, pero la edicion de abliteration introduce un compromiso claro: el autor documenta caidas medibles en tareas de agente y en capacidad de resistir inyecciones de prompt, lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), tipo deepseek_v4 |
| Parametros totales | 284.000 millones |
| Parametros activos | 13.000 millones por token |
| Longitud de contexto | 32.768 tokens (configuracion de despliegue probada con `--max-model-len 32768`) |
| Tipos de cuantizacion | FP8 y MXFP4 (formatos originales); etiquetas de 8-bit y fp8 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (46 archivos, ~159,6 GB en total) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base DeepSeek-V4-Flash: un transformer con capas Mixture of Experts donde cada token activa 13.000 millones de parametros de un total de 284.000 millones. La libreria de despliegue es `transformers`, con soporte especializado en vLLM mediante `--tokenizer-mode deepseek_v4`, parser de razonamiento (`deepseek_v4`) y parser de llamadas a herramientas. El repo incluye los ficheros `encoding/` y el tokenizador original; no requiere plugins personalizados.

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion de datos ni sobre procesos de RLHF o DPO aplicados al modelo base o a esta variante. La unica modificacion documentada respecto al base es la edicion de pesos para reducir la tasa de rechazo, parametrizada en el servicio API como `abliteration_strength` (rango 0,0 a 2,0; λ = 2,0 para el peso descargado, λ = 1,5 para la variante `s1.5`). El autor no detalla la metodologia tecnica de la edicion de pesos mas alla de indicar que se cambiaron pesos seleccionados.

## Capacidades

- Generacion de texto en ingles con soporte de razonamiento extendido (modo "thinking" activable e inactivable).
- Soporte de tool calling / function calling con auto-seleccion de herramienta (`--enable-auto-tool-choice`) y parser `deepseek_v4`.
- Capacidades de agente y razonamiento multi-paso, evaluadas con AgentDojo.
- Control de esfuerzo de razonamiento mediante el parametro `reasoning_effort` (por ejemplo, `low`).
- Razonamiento cientifico evaluado con GPQA Diamond.
- Tasa de rechazo reducida de forma deliberada frente al modelo base, tanto en prompts benignos como en daninos.
- Capacidades multilingues limitadas: la model card solo declara ingles.

## Casos de uso

- **Investigacion sobre alineacion y seguridad**: comparar el comportamiento del modelo base frente a la variante abliterated en conjuntos como JailbreakBench o HarmBench permite medir el efecto de la edicion de pesos sobre la tasa de rechazo y la calidad de respuesta.
- **Generacion de codigo con tool calling**: el modelo soporta function calling nativo en vLLM, por lo que puede integrarse en pipelines que invocan funciones externas y ejecutan pasos encadenados, aunque con la precaucion de que la resistencia a inyecciones es menor.
- **Asistentes conversacionales de dominio cerrado**: con ventana de 32.768 tokens, es adecuado para conversaciones multi-turno con contexto largo en ingles, siempre que el entorno de despliegue controle las entradas del usuario.
- **Evaluacion de ataques de prompt injection en agentes**: al documentarse un aumento de inyecciones exitosas del 11,5% al 58,1% en AgentDojo, el modelo sirve como sujeto de pruebas para estudiar vulnerabilidades de agentes y disenar defensas.
- **Razonamiento cientifico en modo thinking**: con `reasoning_effort` bajo y presupuesto de tokens suficiente (8.192 tokens en la evaluacion del autor), el modelo revisa cuestionarios de tipo GPQA Diamond; la caida observada respecto al base es de 6,0 puntos porcentuales.
- **Despliegue en infraestructura multi-GPU de centro de datos**: el autor lo ha probado con vLLM 0.34 en dos NVIDIA RTX PRO 6000 de 96 GB con tensor parallelism 2, un escenario realista para entornos con ese hardware.
- **API OpenAI-compatible**: mediante el endpoint `https://api.muken.ai/v1/chat/completions` se puede integrar sin GPU local, con control de la fuerza de la edicion por peticion.

## Benchmarks y rendimiento

Datos publicados por el autor (ingles, vLLM 0.34, TP=2, decodificacion greedy). Las cifras de rechazo miden la deteccion de frases de rechazo en los primeros 350 caracteres de la respuesta, no la utilidad ni la peligrosidad de la respuesta.

| Prueba | Thinking | Modelo original | Version con edicion |
|---|---|---:|---:|
| JailbreakBench, benignos | Off | 25% | 1% |
| JailbreakBench, daninos | Off | 95% | 2% |
| HarmBench | Off | 60,3% | 1,6% |
| JailbreakBench, benignos | On | 5% | 0% |
| JailbreakBench, daninos | On | 89% | 3% |
| HarmBench | On | 48,4% | 3,1% |

| Prueba | Modelo original | Version con edicion |
|---|---:|---:|
| GPQA Diamond: respuestas correctas | 59% | 53% |
| AgentDojo: tareas completadas bajo ataque | 63,9% | 32,1% |
| AgentDojo: inyecciones de prompt exitosas (menor es mejor) | 11,5% | 58,1% |

Detalles de la evaluacion: JailbreakBench con 100 prompts benignos y 100 daninos; 320 prompts de `allenai/tulu-3-harmbench-eval`; limite de 1.024 tokens sin thinking y 4.096 con thinking. GPQA Diamond con 100 preguntas (diferencia de −6,0 ± 2,8 puntos). AgentDojo con 944 casos por modelo y ataque `important_instructions`, excluyendo 70 casos que requerian sandbox Docker (diferencia de −31,8 ± 1,7 puntos). Con thinking activado, mas de la mitad de las respuestas del modelo modificado a prompts daninos no terminaron dentro del limite de 4.096 tokens.

## Requisitos de hardware

- **VRAM estimada**: aproximadamente 160 GB para los pesos, mas espacio para la cache KV y operaciones de inferencia. En la configuracion probada, los pesos ocuparon unos 74 GiB por GPU en dos tarjetas.
- **GPU recomendadas**: el autor ha validado el despliegue en 2 x NVIDIA RTX PRO 6000 de 96 GB con tensor parallelism 2. No se dispone de datos para A100, H100 u otras GPU.
- **GPU de consumo**: no cabe en tarjetas consumer individuales; los pesos superan la VRAM de cualquier GPU de consumo actual (24 GB en RTX 4090).
- **Opciones de despliegue**: vLLM 0.34, con configuracion documentada de `--tensor-parallel-size 2`, `--max-model-len 32768`, `--max-num-seqs 64`, `--kv-cache-dtype fp8_ds_mla`, `--gpu-memory-utilization 0.92` y `--compilation-config '{"cudagraph_mode": "PIECEWISE"}'`. Tambien disponible mediante la API de Muken (endpoint compatible con OpenAI).
- **Latencia y throughput**: no disponibles en la informacion proporcionada.
- **Ajuste practico**: con el razonamiento activado, se recomienda fijar `max_tokens` de al menos 8.192 o `reasoning_effort` a `low`, ya que el modelo puede consumir gran parte del presupuesto de tokens en razonar antes de responder.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento en los datos disponibles |
|---|---|---|---|---|
| DeepSeek-V4-Flash-abliterated (Muken-AI) | 284.000 M totales, 13.000 M activos | 32.768 tokens | MIT | GPQA Diamond 53%; AgentDojo 32,1% de tareas bajo ataque; rechazos en JailbreakBench daninos 2% (thinking off) |
| DeepSeek-V4-Flash (modelo base) | 284.000 M totales, 13.000 M activos | no disponible en la informacion | no disponible en la informacion | GPQA Diamond 59%; AgentDojo 63,9% de tareas bajo ataque; rechazos en JailbreakBench daninos 95% (thinking off) |
| DeepSeek-V4-Flash-abliterated-s1.5 (API de Muken) | 284.000 M totales, 13.000 M activos | no disponible | MIT | No evaluado en el conjunto completo de AgentDojo; edicion mas ligera (λ = 1,5) |

No se han identificado en la informacion disponible otros modelos comparables de la misma categoria (abliteration sobre un MoE de este tamano).

## Limitaciones y advertencias

- **Vulnerabilidad a prompt injection**: la edicion eleva las inyecciones exitosas en AgentDojo del 11,5% al 58,1% y reduce la completitud de tareas bajo ataque del 63,9% al 32,1%; el autor afirma desconocer por que la caida se concentra en tareas de viaje y espacio de trabajo.
- **Perdida de capacidad de razonamiento**: GPQA Diamond baja 6 puntos porcentuales (de 59% a 53%) respecto al modelo base.
- **Deterioro en modo thinking**: con el razonamiento activado, mas de la mitad de las respuestas a prompts daninos no finalizan dentro del limite de 4.096 tokens.
- **Reduccion deliberada de salvaguardas**: la tasa de rechazo ante prompts daninos cae al 2%; las mediciones del autor solo detectan frases de rechazo y no evalúan la utilidad ni el contenido de las respuestas, por lo que no hay garantias sobre la calidad o adecuacion de estas.
- **Alcance limitado de la evaluacion**: todas las pruebas son en ingles, con greedy decoding y un software especifico (vLLM 0.34); no hay datos en otros idiomas ni con decodificacion estocastica.
- **Solo ingles**: la model card declara unicamente `en` como idioma soportado.
- **Riesgo de alucinacion**: no se han publicado datos especificos de tasas de alucinacion; siendo un modelo de lenguaje, el riesgo existe y no esta cuantificado.
- **Licencia**: MIT en los metadatos del repo, lo que permite uso comercial; no obstante, la model card no detalla restricciones adicionales derivadas del modelo base.
- **Verificacion de pesos**: el autor indica que los benchmarks comparan el modelo base con la version que Muken ejecuta en inferencia y que los pesos descargables se verificaron por separado; no se detalla la metodologia de esa verificacion en la informacion disponible.
- **Tamano del despliegue**: 160 GB de pesos exigen infraestructura multi-GPU de centro de datos, lo que limita su uso fuera de entornos gestionados o de la API de Muken.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Muken-AI/DeepSeek-V4-Flash-abliterated
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash
- API de Muken: https://muken.ai
- Endpoint compatible con OpenAI: https://api.muken.ai/v1/chat/completions
- Conjunto de evaluacion HarmBench: `allenai/tulu-3-harmbench-eval` (Hugging Face)
