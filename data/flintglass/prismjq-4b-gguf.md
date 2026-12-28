# flintglass/PrismJQ-4B-GGUF

## Resumen

PrismJQ-4B-GGUF es la distribucion cuantizada en formato GGUF del modelo PrismJQ-4B, un ajuste fino de Qwen/Qwen3.5-4B especializado en generacion de filtros `jq 1.7` para transformacion de JSON y construccion de pipelines de linea de comandos. Lo desarrolla el usuario flintglass y se publica bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales. El modelo resuelve un problema muy concreto: los modelos generalistas fallan con frecuencia al escribir filtros `jq` correctos, especialmente ante entradas JSON adversarias (valores nulos, claves opcionales ausentes, arrays vacios, empates o identificadores duplicados).

El ajuste se realizo sobre el corpus sintetico flintglass/PrismJQ-Hard-Corpus, con 3.200 ejemplos de entrenamiento, 300 de validacion y 500 de test reservado, y cada filtro fue verificado en ejecucion real con `jq-1.7.1`. El modelo base tiene 4.205.751.296 parametros y esta disponible unicamente en cuantizacion Q4_K_M (2,55 GB), pensada para ejecucion local en CPU o GPU de consumo mediante llama.cpp u Ollama.

Su relevancia actual radica en que la cuantizacion Q4_K_M permite desplegar un especialista de 4B en entornos de desarrollo y CI/CD con recursos limitados, con una tasa de ejecucion limpia del 84,4% frente al 22,0% del modelo base, y con una reduccion del 38,7% en tokens de salida medios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-4B); no se detalla en la informacion disponible |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada, 2,55 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Modelo base | Qwen/Qwen3.5-4B |
| Dataset de ajuste | flintglass/PrismJQ-Hard-Corpus (3.200 train / 300 val / 500 hard_test) |
| Tamano del repositorio | 13,1 GB |
| Descargas | 662 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de 4.205.751.296 parametros, y se ajusta mediante un adaptador PEFT LoRA (publicado en flintglass/PrismJQ-4B) sobre el corpus sintetico flintglass/PrismJQ-Hard-Corpus. El corpus se genero con google/gemma-4-26b-a4b-it y cada filtro candidato se valido ejecutandolo con `jq-1.7.1` contra entradas JSON visibles y contra payloads ocultos adversariales que incluyen valores nulos, claves opcionales ausentes, arrays vacios, empates y identificadores duplicados.

La seleccion de checkpoint se hizo estrictamente sobre el conjunto de validacion, quedando en best_epoch=2. La distribucion final de pesos es una cuantizacion GGUF Q4_K_M (2,55 GB) apta para llama.cpp y Ollama. No se especifica en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detallan innovaciones de arquitectura propias, mas alla del ajuste especializado sobre el modelo base.

## Capacidades

- Generacion de filtros `jq 1.7` para transformacion de JSON, incluyendo agrupaciones, conteos, filtrado condicional y manipulacion de estructuras anidadas.
- Ejecucion verificada en tareas de transformacion JSON de un solo filtro sobre entradas visibles y ocultas.
- Aplicaciones de DevOps y CLI: el prompt de ejemplo del autor solicita filtrar pods de Kubernetes por namespace y contar contenedores en CrashLoopBackOff.
- Generacion de texto conversacional (etiqueta `conversational` en los metadatos del Hub).
- Soporte multilingue limitado al ingles (idioma declarado: en).
- No se documenta soporte de tool calling, function calling, capacidades de agentes, vision, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Automatizacion de pipelines de CI/CD en JSON: el modelo convierte descripciones en lenguaje natural de transformaciones JSON en filtros `jq` ejecutables, integrables en scripts de despliegue y verificacion. La tasa de ejecucion limpia del 84,4% lo hace util como generador de primera pasada.
- Analisis de manifiestos de Kubernetes: el ejemplo oficial del autor pide agrupar pods por namespace y contar contenedores en CrashLoopBackOff, tarea tipica de scripts de diagnostico.
- Limpieza y remodelado de respuestas API: generacion de filtros para extraer campos anidados, normalizar arrays vacios y tratar nulls o claves ausentes, escenarios explicitamente presentes en el conjunto de prueba oculto.
- Herramienta de asistencia en el editor o terminal: integracion via llama.cpp u Ollama para sugerir filtros `jq` a partir de una descripcion en ingles, con la salida cuantizada de 2,55 GB ejecutable en estaciones de desarrollo sin GPU dedicada.
- Procesado de registros JSON en scripts de operaciones: dado que el corpus cubre casos de identificadores duplicados y empates, el modelo es adecuado para tareas de deduplicacion y agregacion sobre registros estructurados pequenos o medianos.
- Formacion y ayuda interactiva: generacion de ejemplos de filtros `jq` comentados para documentacion tecnica interna, dado que el modelo tiende a producir salidas mas cortas que el base (262,0 tokens de media frente a 427,6).

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto hard_test (n=500), con condiciones identicas para el modelo base y el ajustado:

| Modelo | All-JQ Pass@1 | Exec Rate | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismJQ-4B (4B) | 18,80% | 84,4% | 32,0% | 18,8% | 262,0 |
| Qwen3.8-27B (qwen/qwen3.5-27b) | 13,20% | 66,8% | 28,0% | 13,2% | 401,3 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 11,80% | 50,6% | 21,6% | 11,8% | 226,4 |
| Qwen3.6-35B-A3B (qwen/qwen3.6-35b-a3b) | 11,60% | 57,4% | 21,8% | 11,6% | 465,2 |
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 11,40% | 50,8% | 22,6% | 11,4% | 324,7 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 7,00% | 26,2% | 15,4% | 7,0% | 1795,9 |
| Identical Base (Qwen/Qwen3.5-4B) | 3,00% | 22,0% | 5,2% | 3,0% | 427,6 |

Mejoras declaradas frente al modelo base: +15,80 puntos en All-JQ Pass@1, tasa de ejecucion limpia del 22,0% al 84,4% y reduccion del 38,7% en tokens de salida medios, con seleccion de checkpoint en best_epoch=2 sobre validacion. No se publican resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,55 GB solo para los pesos Q4_K_M, mas el consumo de la cache KV segun la longitud de contexto efectiva (no especificada).
- Cabe en GPU de consumo: cualquier GPU con 4 GB o mas de VRAM (por ejemplo RTX 3050, RTX 4060, RTX 4090) y tambien en CPU con llama.cpp, dado el tamano de 2,55 GB.
- GPU recomendadas para mayor concurrencia o contexto largo: A100, H100 o RTX 4090 con cuantizacion Q4_K_M, aunque no se publican datos de throughput ni latencia.
- Opciones de despliegue: llama.cpp (`llama-cli -hf flintglass/PrismJQ-4B-GGUF:Q4_K_M`) y Ollama (`ollama run hf.co/flintglass/PrismJQ-4B-GGUF:Q4_K_M`). El repositorio tiene la etiqueta `endpoints_compatible`, lo que indica compatibilidad con endpoints gestionados.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismJQ-4B-GGUF | 4.205.751.296 | No disponible | 18,80% Pass@1 / 84,4% exec | Apache-2.0 | GGUF Q4_K_M (2,55 GB) |
| Qwen/Qwen3.5-4B (base) | 4.205.751.296 | No disponible | 3,00% Pass@1 / 22,0% exec | No especificada en la informacion | Repositorio base en el Hub |
| Qwen3.8-27B (motor de comparacion citado) | No disponible | No disponible | 13,20% Pass@1 / 66,8% exec | No disponible | No disponible |
| DeepSeek-V3.2 (motor de comparacion citado) | No disponible | No disponible | 11,80% Pass@1 / 50,6% exec | No disponible | No disponible |

La comparativa se limita a los resultados publicados por el autor del modelo; no se dispone de datos de longitud de contexto ni de especificaciones detalladas de los modelos comparados.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; el corpus es sintetico y generado por un modelo (google/gemma-4-26b-a4b-it), lo que puede introducir peculiaridades de estilo o distribucion propias del generador.
- Riesgo de alucinacion: la tasa de ejecucion limpia publicada es del 84,4% en el dominio evaluado, por lo que aproximadamente 1 de cada 6 filtros generados falla o produce resultados incorrectos en ejecucion; se recomienda validar siempre la salida con `jq` antes de usarla en produccion.
- Limitacion de alcance: los benchmarks cubren transformaciones JSON de un solo filtro; el procesamiento en streaming `--stream` con NDJSON de varios GB y los modulos externos de `jq` quedan explicitamente fuera de la distribucion evaluada.
- Limitacion de idioma: el modelo declara unicamente ingles, por lo que prompts en castellano u otros idiomas no estan cubiertos por la evaluacion.
- Longitud de contexto: no disponible; no debe asumirse que el modelo mantenga las capacidades de contexto del base sin verificacion.
- Restricciones de licencia: Apache-2.0 no impone restricciones para uso comercial; sin embargo, la atribucion de licencia debe respetarse en redistribuciones.
- Caveat de cuantizacion: solo se ofrece Q4_K_M; no hay versiones de mayor precision (Q6_K, Q8_0, FP16) para comparar calidad frente a velocidad.
- El repositorio ocupa 13,1 GB pese a que el archivo Q4_K_M declarado pesa 2,55 GB, lo que puede indicar artefactos o ficheros adicionales no descritos en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismJQ-4B-GGUF
- Adaptador PEFT LoRA de origen: https://huggingface.co/flintglass/PrismJQ-4B
- Dataset de ajuste: https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
