# Demirarch/DemAI-2.0

## Resumen

DemAI-2.0 es un modelo de lenguaje bilingue turco-ingles desarrollado por Demirarch, obtenido mediante ajuste fino supervisado (SFT) y alineacion por preferencias (ORPO) sobre el modelo base Qwen/Qwen3-14B. Se distribuye bajo licencia Apache 2.0 y esta orientado a razonamiento, generacion de codigo Python y uso como agente mediante llamadas a herramientas en formato JSON.

El modelo se presenta como una alternativa de 14.000 millones de parametros con ventana de contexto de 8192 tokens, entrenada exclusivamente con datos CC0 (dominio publico). Incorpora un modo de razonamiento hibrido con etiquetas think, activable o desactivable mediante los comandos `/think` y `/no_think`, que se activa de forma automatica en tareas complejas de matematicas, logica y arquitectura de software, y responde de forma directa en conversaciones cotidianas.

Su relevancia actual radica en la combinacion de licencia permisiva, soporte nativo de tool calling con el esquema OpenAI/Qwen3, y cuantizaciones GGUF publicadas en un repositorio separado para ejecucion local en hardware de consumo. El repositorio principal ocupa aproximadamente 1,0 GB, lo que sugiere que los pesos completos no estan incluidos en el mismo y que el material disponible corresponde a adaptadores o ficheros parciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3-14B, con adaptadores rsLoRA (r=64, alpha=128) |
| Parametros totales | 14.000 millones (modelo base Qwen3-14B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q5_K_M, Q8_0 (en el repositorio GGUF) |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en el repositorio principal; GGUF en Demirarch/DemAI-2.0-GGUF |

## Arquitectura y entrenamiento

DemAI-2.0 parte del modelo Qwen/Qwen3-14B y aplica un ajuste fino con adaptadores rsLoRA de rango 64 y alpha 128. El entrenamiento se realizo en dos fases: una primera fase de SFT profundo con aproximadamente 45.000 ejemplos CC0 durante 3 epocas, seguida de una fase de alineacion ORPO con aproximadamente 3.000 pares de preferencias tambien CC0. El objetivo declarado de la fase ORPO es eliminar disculpas roboticas y formulas de relleno tipicas de asistentes genericos.

El modelo hereda la arquitectura transformer de Qwen3-14B, con atencion estandar y soporte de modo de razonamiento mediante etiquetas think. La gestion del razonamiento es hibrida: el modelo decide cuando activar el bloque de cadena de pensamiento en funcion de la complejidad de la consulta, y el usuario puede forzarlo o desactivarlo con `/think` y `/no_think`. No se han publicado detalles adicionales sobre composicion exacta del dataset, hiperparametros de entrenamiento, ni si hubo fases de RL posteriores al ORPO.

## Capacidades

- Generacion de texto en turco e ingles con estilo natural y sin formulas de disculpa automaticas.
- Razonamiento hibrido con etiquetas think: activacion automatica en matematicas, logica y arquitectura de software, y respuesta directa en consultas casuales.
- Control explicito del razonamiento mediante los comandos `/think` y `/no_think`.
- Generacion de codigo Python completo y ejecutable, con diagnostico de causas raiz en tareas de depuracion y ausencia declarada de marcadores `# TODO`.
- Soporte nativo de tool calling y function calling con el esquema JSON estandar de OpenAI/Qwen3 (etiquetas tool_call).
- Capacidad de agente: sintesis de resultados de busqueda web, RAG con fundamentacion y salida en JSON estricto.
- Capacidades bilingues turco-ingles; no se declara soporte de otros idiomas.
- No se declaran capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Atencion al cliente en turco e ingles: el modelo puede gestionar conversaciones multi-turno con hasta 8192 tokens de contexto, manteniendo un tono natural gracias a la alineacion ORPO que elimina formulas roboticas.
- Generacion de codigo Python en produccion: escribe funciones completas y ejecutables sin marcadores `# TODO`, adecuado para pipelines de generacion de codigo o asistentes de desarrollo integrados en CI/CD.
- Agentes con tool calling: el soporte nativo de etiquetas tool_call con esquema JSON OpenAI/Qwen3 permite integrarlo en orquestadores de agentes que invocan APIs externas, busqueda web o bases de datos.
- RAG con fundamentacion: la capacidad declarada de grounded RAG y salida JSON estricta lo hace apto para sistemas de preguntas y respuestas sobre documentacion interna con citas controladas.
- Depuracion asistida: el modelo diagnostica causas raiz en codigo Python, util en herramientas de revision de pull requests o analisis de errores en produccion.
- Despliegue local en portatiles y estaciones de trabajo: las cuantizaciones GGUF Q3_K_M (aproximadamente 6,7 GB) y Q4_K_M (aproximadamente 8,7 GB) permiten ejecucion en equipos con 8-16 GB de RAM o GPUs de 8-12 GB de VRAM mediante Ollama o llama.cpp.
- Asistencia bilingue en soporte tecnico turco-ingles: util para organizaciones que operan en ambos idiomas y necesitan un unico modelo con contexto de 8192 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion GGUF publicada: Q3_K_M aproximadamente 6,7 GB; Q4_K_M aproximadamente 8,7 GB; Q5_K_M aproximadamente 10,3 GB; Q8_0 aproximadamente 15,5 GB.
- Hardware recomendado por el autor: Q3_K_M para 8-12 GB de RAM en portatiles ligeros; Q4_K_M para 12-16 GB de RAM o GPUs de 8-12 GB de VRAM; Q5_K_M para 16+ GB de RAM o GPUs de 12+ GB de VRAM; Q8_0 para 24+ GB de RAM o GPUs de 16-24 GB de VRAM.
- Cabe en GPUs de consumo: si, en tarjetas de 8-12 GB de VRAM con Q4_K_M y en tarjetas de 16-24 GB con Q8_0.
- Opciones de despliegue: Ollama (el autor incluye instrucciones con `ollama create` y `ollama run`), llama.cpp mediante ficheros GGUF, y previsiblemente vLLM o TGI con los pesos safetensors del modelo base, aunque no se documenta explicitamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| DemAI-2.0 | 14B | 8192 | Apache 2.0 | tr, en | Hugging Face (safetensors + GGUF) |
| Qwen3-14B (base) | 14B | no disponible en la informacion | Apache 2.0 | multilingue | Hugging Face |
| Modelos de 14B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base Qwen3-14B, del que DemAI-2.0 es un ajuste fino; no se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo se entrena con datos CC0, pero no se documenta analisis de sesgos.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como todo modelo de 14B, puede generar contenido incorrecto en tareas de conocimiento factual.
- Limitaciones de contexto e idioma: contexto maximo de 8192 tokens y soporte declarado solo para turco e ingles; el rendimiento en otros idiomas no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; el modelo base Qwen3-14B tambien es Apache 2.0.
- El repositorio principal ocupa aproximadamente 1,0 GB, lo que sugiere que no contiene los pesos completos de 14B; para inferencia real es necesario acudir al repositorio GGUF o reconstruir los pesos a partir del adaptador y el modelo base.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente de su calidad.
- No se documentan resultados de benchmarks ni evaluaciones de seguridad; para produccion se recomienda validacion propia.

## Enlaces

- Hugging Face (repositorio principal): https://huggingface.co/Demirarch/DemAI-2.0
- Repositorio GGUF: https://huggingface.co/Demirarch/DemAI-2.0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
