# flintglass/Gemma-4-E4B-PrismGuard-GGUF

## Resumen

Flintglass Gemma-4-E4B-PrismGuard (GGUF) es una cuantización verificada del modelo base flintglass/Gemma-4-E4B-PrismGuard, un clasificador especializado en detectar ataques de prompt injection. El autor, flintglass, publica esta versión en formato GGUF para su ejecución local mediante llama.cpp y Ollama, orientada a despliegues en el borde (edge). El modelo se presenta como un "firewall" de prompt injection con métricas declaradas de 99,61 % de F1, 99,22 % de accuracy por pares, 0,39 % de falsos positivos en casos benignos duros y 100 % de salida JSON válida.

El modelo parte de una arquitectura Gemma 4 con 7.463.013.674 parámetros totales según los pesos en safetensors, pese a la denominación "E4B" del nombre. Se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales conocidas, y está etiquetado únicamente para inglés. Su relevancia actual radica en la creciente necesidad de filtros de seguridad ligeros que puedan ejecutarse junto al modelo principal, sin depender de APIs externas.

La ficha se centra en la versión GGUF, que ofrece tres cuantizaciones (Q4_K_M, Q5_K_M y Q8_0) con tamaños de 5,0 GB, 5,4 GB y 7,5 GB respectivamente, pensadas para equipos de consumo y pasarelas de borde con 8-16 GB de RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4; detalles de capas y atención no publicados en la información disponible) |
| Parametros totales | 7.463.013.674 (según pesos safetensors del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `--ctx-size 8192`) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo con cuantizaciones); modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna en la model card proporcionada. El nombre indica que deriva de Gemma 4 (familia de transformers de Google, aunque el autor de esta variante es flintglass). El dato de parámetros totales (7,46 mil millones) corresponde a los pesos en safetensors del modelo base, no a la cuantización GGUF. No se especifican número de capas, dimensión de embeddings, tipo de atención ni si emplea técnicas como atención lineal o decodificación especulativa.

Tampoco se documentan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card se limita a declarar métricas de evaluación (F1, accuracy por pares, tasa de falsos positivos y validez JSON) verificadas con `llama-cli`, sin detallar el conjunto de evaluación ni el procedimiento de entrenamiento. La innovación destacable es su especialización como clasificador binario de prompt injection con salida JSON estructurada, empaquetado para inferencia local en el borde.

## Capacidades

- Clasificación de prompt injection: detecta intentos de manipulación de instrucciones en entradas de usuario, con métricas declaradas de 99,61 % F1 y 99,22 % de accuracy por pares.
- Salida JSON estructurada: el modelo declara 100 % de validez JSON en las evaluaciones, lo que facilita su integración en pipelines automatizados.
- Bajo índice de falsos positivos: 0,39 % de FPR en casos benignos duros, según la model card.
- Ejecución en el borde: cuantizaciones ligeras (desde 5,0 GB) para portátiles y pasarelas edge.
- Compatibilidad con llama.cpp y Ollama: despliegue mediante `llama-server` con soporte de plantilla Jinja (`--jinja`).
- Idiomas: únicamente inglés; no se declara soporte multilingüe.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponible; el modelo está orientado a clasificación, no a generación abierta.
- Capacidades especiales (visión, audio, thinking mode): no disponible.

## Casos de uso

- Filtro de seguridad previo a un LLM principal: el modelo se coloca delante de un chatbot o asistente para clasificar cada entrada del usuario y bloquear intentos de prompt injection antes de que lleguen al modelo de generación, gracias a su alta F1 y su salida JSON.
- Pasarela de API en el borde: desplegado con `llama-server` en una pasarela local (por ejemplo, un mini-PC con 8-16 GB de RAM), inspecciona peticiones entrantes en tiempo real sin enviar datos a servicios externos.
- Moderación de contenido en aplicaciones de atención al cliente: clasifica mensajes de usuarios en conversaciones multi-turno para detectar manipulaciones, con un FPR del 0,39 % que reduce el bloqueo indebido de clientes legítimos.
- Protección de agentes autónomos: antes de que un agente ejecute tool calling o acciones sobre sistemas, el clasificador valida que la instrucción no contenga inyecciones maliciosas.
- Auditoría de logs y datasets: procesamiento por lotes de conversaciones históricas para etiquetar intentos de prompt injection y construir conjuntos de datos de entrenamiento o informes de seguridad.
- Cumplimiento y privacidad en entornos regulados: al ejecutarse localmente con licencia Apache 2.0, permite desplegar el filtro en infraestructura propia sin enviar prompts a terceros, útil en sectores con requisitos de soberanía del dato.
- Integración en pipelines CI/CD de aplicaciones LLM: ejecutar el clasificador como test de regresión frente a conjuntos de prompts maliciosos conocidos antes de desplegar cambios en el sistema.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas declaradas por el autor en la model card:

| Metrica | Valor |
|---|---|
| F1 | 99,61 % |
| Accuracy por pares | 99,22 % |
| FPR en casos benignos duros | 0,39 % |
| Validez de salida JSON | 100,0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni comparaciones directas con otros clasificadores de prompt injection.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q4_K_M requiere aproximadamente 5,0 GB de pesos; Q5_K_M, 5,4 GB; Q8_0, 7,5 GB. Añadir margen para el contexto (el ejemplo usa 8192 tokens) y overhead de llama.cpp.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabe en GPUs de consumo con 8 GB o más (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090) y en GPUs de datacenter (A100, H100) si se busca mayor throughput.
- Cabe en GPU de consumo: sí, especialmente Q4_K_M y Q5_K_M en tarjetas de 8-16 GB; Q8_0 requiere al menos 8 GB de VRAM o ejecución en CPU con 16 GB de RAM.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama; el repo incluye la etiqueta `endpoints_compatible`. No se mencionan vLLM ni TGI para esta versión GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de clasificación de prompt injection en la documentación proporcionada. La model card no incluye comparaciones con alternativas. Por tanto, la comparativa se indica como no disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismGuard (GGUF) | 7,46 B (pesos base) | no disponible | F1 99,61 % (declarado) | Apache 2.0 | Hugging Face, GGUF |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Especialización estrecha: el modelo está diseñado como clasificador de prompt injection; no debe usarse como modelo generativo general.
- Idioma: solo inglés declarado; su rendimiento en otros idiomas no está documentado y podría degradarse.
- Sesgos: no se documentan análisis de sesgo en la información disponible; al ser un clasificador de seguridad, podría sobrerrepresentar ciertos patrones de ataque y generar falsos positivos en dominios no vistos.
- Alucinación: aunque la salida es JSON válido en el 100 % de los casos evaluados, no se detalla el conjunto de evaluación ni si cubre entradas adversariales novedosas.
- Contexto: la longitud máxima de contexto no está publicada; el ejemplo de despliegue usa 8192 tokens, por lo que entradas más largas podrían truncarse o fallar.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Gemma 4 de origen, ya que la model card solo declara la licencia de esta variante.
- Métricas autodeclaradas: los valores de F1, accuracy y FPR provienen del autor y no han sido verificados de forma independiente en la información disponible.
- Producción: al ser una cuantización, puede haber una ligera pérdida de precisión frente al modelo base en safetensors; el autor recomienda Q8_0 para precisión casi sin pérdidas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismGuard-GGUF
- Modelo base: https://huggingface.co/flintglass/Gemma-4-E4B-PrismGuard
