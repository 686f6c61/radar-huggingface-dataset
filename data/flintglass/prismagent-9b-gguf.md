# flintglass/PrismAgent-9B-GGUF

## Resumen

PrismAgent-9B es un modelo de lenguaje orientado a tareas de agente, function calling y generacion de salidas estructuradas, desarrollado por flintglass. Se construye sobre Qwen3.5-9B (licencia Apache-2.0, contexto de 262K tokens) y se afina mediante una tecnica que el autor denomina "4-Verifier Pure On-Policy GRPO", un esquema de aprendizaje por refuerzo con cuatro verificadores. Esta ficha cubre la version cuantizada en formato GGUF, pensada para inferencia local en GPU de consumo.

El modelo resuelve el problema de integrar un agente fiable en entornos con recursos limitados: ofrece tool calling, salidas JSON validadas por esquema y ejecucion de codigo con un rendimiento que el autor situa en un 81,70 % de media en cinco benchmarks de ejecucion sobre 4.775 tareas reservadas. Con 9.197.093.888 parametros totales y un repositorio de 29,8 GB, se distribuye en cuatro cuantizaciones que van de 5,5 GB (Q4_K_M) a 9,2 GB (Q8_0).

Su relevancia actual radica en que combina contexto largo (262K tokens en el modelo base), soporte de function calling compatible con la API de OpenAI a traves de llama-server y un tamano que cabe en tarjetas graficas de 8-12 GB de VRAM. La licencia Apache-2.0 facilita su adopcion en produccion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B); detalles internos no disponibles |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens en el modelo base; el ejemplo de despliegue usa 32.768 |
| Tipos de cuantizacion | Q4_K_M (5,5 GB), Q5_K_M (6,3 GB), Q6_K (7,1 GB), Q8_0 (9,2 GB) |
| Idiomas soportados | Ingles y multilingue (sin listado detallado de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (pesos originales en safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-9B, un transformer de 9.197 millones de parametros con ventana de contexto de 262.144 tokens. Sobre el se aplica un ajuste fino por refuerzo descrito como "4-Verifier Pure On-Policy GRPO": aprendizaje por refuerzo con politica on-policy y cuatro verificadores que evaluan las respuestas. El conjunto de datos de entrenamiento es flintglass/PrismAgent-RLVR-Dataset, de procedencia Apache-2.0 segun el autor. No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset.

La innovacion principal es el uso de verificadores multiples durante el RL para reforzar simultaneamente el cumplimiento de esquemas JSON, la correccion en SQL, la generacion de codigo y el uso de herramientas. El autor reporta cero regresiones en las cinco categorias de BFCL v3 Live respecto al modelo base, lo que sugiere que el ajuste preserva las capacidades previas mientras mejora las tareas de agente. No se documentan tecnicas de decodificacion especulativa ni mecanismos de atencion alternativos.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas (multilingue, sin listado completo).
- Function calling y tool calling, con API compatible con OpenAI en llama-server.
- Salidas estructuradas validadas por JSON Schema (94,90 % en JSONSchemaBench segun el autor).
- Generacion y ejecucion de consultas SQLite (81,80 % en el benchmark citado).
- Generacion de codigo, medida con HumanEval+ (82,32 %).
- Razonamiento multi-paso orientado a agentes, evaluado con BFCL v3 Live.
- Integracion con llama.cpp y Ollama mediante plantillas Jinja.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Agente de atencion al cliente con herramientas: el modelo puede encadenar llamadas a funciones (consulta de pedidos, gestion de tickets) gracias al soporte de tool calling y a la ventana de contexto del modelo base, que permite mantener historiales largos.
- Generacion de JSON para APIs internas: con un 94,90 % en JSONSchemaBench, es adecuado para rellenar formularios, extraer entidades o producir payloads validados por esquema en pipelines de datos.
- Asistente de bases de datos: genera consultas SQLite correctas en la mayoria de los casos (81,80 %), util para herramientas de analitica local o prototipos de BI.
- Automatizacion de codigo en CI/CD: la puntuacion en HumanEval+ y el soporte de function calling permiten integrarlo en tareas de generacion de tests o parches dentro de flujos automatizados.
- Despliegue en estaciones de trabajo sin GPU dedicada: la cuantizacion Q4_K_M (5,5 GB) funciona en 8 GB de VRAM o en Apple Silicon de 16 GB, lo que habilita agentes locales en portatiles.
- Orquestacion de agentes multi-paso en local: con llama-server como backend compatible con OpenAI, puede sustituir a APIs en la nube en prototipos de agentes que requieran privacidad de datos.
- Evaluacion e investigacion de RL para agentes: el dataset RLVR y el esquema de cuatro verificadores sirven como referencia para reproducir experimentos de ajuste por refuerzo.

## Benchmarks y rendimiento

Datos reportados por el autor del modelo. No se han verificado de forma independiente.

| Benchmark | PrismAgent-9B | Base Qwen3.5-9B | PrismAgent-8B |
|---|---|---|---|
| Media 5-Bench (4.775 tareas) | 81,70 % | +1,88 pts por debajo | +1,59 pts por debajo |
| JSONSchemaBench | 94,90 % | +4,30 pts por debajo | no disponible |
| SQLite | 81,80 % | +1,80 pts por debajo | no disponible |
| HumanEval+ | 82,32 % | +1,83 pts por debajo | no disponible |
| BFCL v3 Live | 74,88 % (77,30 % macro) | sin regresion en 5 categorias | no disponible |

## Requisitos de hardware

- VRAM estimada: 5,5 GB para Q4_K_M, 6,3 GB para Q5_K_M, 7,1 GB para Q6_K y 9,2 GB para Q8_0 (solo pesos; anadir memoria para el contexto KV).
- GPU de consumo: Q4_K_M cabe en tarjetas de 8 GB (por ejemplo, RTX 3060 Ti, RTX 4060) y en Apple Silicon de 16 GB; Q5_K_M encaja en 12 GB (RTX 3060 12 GB, RTX 4070); Q8_0 requiere 12-16 GB.
- GPU profesionales: A100, H100 y L40S pueden ejecutar el modelo con contextos amplios y mayor throughput; el autor no publica cifras de latencia.
- Opciones de despliegue: llama.cpp (llama-server con `--jinja`), Ollama (`ollama run hf.co/flintglass/PrismAgent-9B-GGUF:Q4_K_M`). No se mencionan vLLM ni TGI para esta version GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| PrismAgent-9B (esta ficha) | 9,2 B | 262K (base) | Agente, tool calling, JSON | Apache-2.0 | GGUF, safetensors |
| Qwen3.5-9B (base) | 9,2 B | 262K | Uso general | Apache-2.0 | safetensors |
| PrismAgent-8B (mismo autor) | no disponible | no disponible | Agente | Apache-2.0 (segun autor) | no disponible |

No se dispone de datos de benchmarks de terceros para una comparacion mas amplia con modelos de la misma categoria.

## Limitaciones y advertencias

- Los benchmarks son reportados por el autor y no han sido verificados de forma independiente; deben tomarse como indicativos.
- El modelo esta optimizado para ingles y tareas de agente; el rendimiento en castellano y otros idiomas no esta cuantificado.
- Riesgo de alucinacion inherente a los modelos de 9B, especialmente en razonamiento largo o datos factuales.
- El contexto de 262K corresponde al modelo base; en cuantizaciones GGUF el contexto practico depende de la VRAM y de la configuracion de llama.cpp (el ejemplo usa 32.768 tokens).
- Las cuantizaciones Q4_K_M y Q5_K_M pueden degradar ligeramente la precision en tareas de esquema estricto; para maxima fidelidad se recomienda Q8_0.
- No se documentan sesgos especificos ni evaluaciones de seguridad; conviene auditar antes de uso en produccion con usuarios finales.
- La licencia Apache-2.0 permite uso comercial, pero el autor no detalla la procedencia completa de los datos de entrenamiento mas alla de la licencia del dataset.
- El soporte de tool calling depende de la plantilla Jinja y del backend; no todos los servidores la implementan igual.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismAgent-9B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismAgent-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismAgent-RLVR-Dataset
- Modelo Qwen3.5-9B (referenciado): https://huggingface.co/Qwen/Qwen3.5-9B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
