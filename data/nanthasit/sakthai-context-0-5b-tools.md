# Nanthasit/sakthai-context-0.5b-tools

## Resumen

SakThai Context 0.5B Tools es un modelo de lenguaje de 494 millones de parámetros derivado de Qwen/Qwen2.5-0.5B-Instruct mediante ajuste fino supervisado y posterior fusión de pesos (modelo "merged", pesos completos). Lo desarrolla el usuario Nanthasit (serie SakThai / House of Sak) y está especializado en selección y llamada de herramientas (tool calling y function calling) en inglés, con un enfoque explícito en despliegue en dispositivos de borde y recursos limitados (etiquetas edge, on-device, raspberry-pi, low-resource).

Su relevancia radica en la combinación de tamaño reducido (unos 1 GB de repositorio en safetensors) con una precisión de selección de herramienta del 91,0 % declarada en SakThai Bench v2, lo que lo sitúa como opción para agentes ligeros y ejecución local. No obstante, la propia model card advierte de que el conjunto de entrenamiento (sakthai-combined-v7) solapa con el 67,0 % de las preguntas de ese benchmark, por lo que la cifra no debe considerarse una medida limpia de generalización.

La arquitectura subyacente es Qwen2 (transformador denso), con licencia Apache 2.0 y sólo inglés declarado entre los idiomas soportados. La longitud de contexto no está indicada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen2 (derivado de Qwen/Qwen2.5-0.5B-Instruct) |
| Parametros totales | 494.032.768 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la ficha; el repositorio publica pesos safetensors y se menciona soporte Ollama |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers); tag de compatibilidad con Ollama y text-generation-inference |
| Tamano del repositorio | 1.0 GB |
| Tipo de modelo | Merged (pesos completos fusionados desde un adaptador) |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformador denso de 0,5B parámetros con atención causal estándar; sobre esa base se realizó un ajuste fino supervisado (SFT) orientado a tool calling y conversación de agente y, posteriormente, se fusionaron los pesos del adaptador para publicar el modelo como "merged" con pesos completos. Los datos de entrenamiento declarados son Nanthasit/sakthai-combined-v7, y la evaluación se realiza sobre Nanthasit/sakthai-bench-v2 (500 filas, scorer multiset-selection-v2).

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card reconoce de forma explícita que sakthai-combined-v7 solapa en un 67,0 % con las preguntas de sakthai-bench-v2 y que no aclara si esas preguntas se eliminaron antes del entrenamiento; además corrige el 30 de diciembre de 2026 una referencia errónea de la tabla que listaba bench-v2 como dato de entrenamiento. Los parámetros de inferencia recomendados en la model card son temperatura 0,01, top_p 0,9 y max_new_tokens 256, adecuados para salidas cortas de llamada a función en formato estructurado.

## Capacidades

- Generación de texto y respuesta directa a preguntas factuales (ejemplo "Who wrote Romeo and Juliet?").
- Selección de herramienta (tool selection) y generación de llamadas con argumentos, con una precisión de selección declarada del 91,0 % en SakThai Bench v2.
- Function calling con múltiples herramientas expuestas en un esquema tipo JSON (los ejemplos incluyen consulta de clima y búsqueda web).
- Flujos de agente de un solo paso y conversación multi-turno básica, con control de casos de "no llamada" mediante la precisión de argumentos reportada (45,7 % en modo estricto).
- Generación determinista (temperatura 0,01 recomendada) para reducir variabilidad en la salida estructurada.
- Soporte de inglés; no se declaran capacidades multilingües adicionales.
- Despliegue ligero: etiquetas de compatibilidad con Ollama, text-generation-inference y endpoints compatibles.
- No se declaran capacidades de visión, audio ni razonamiento extendido con etiquetas think.

## Casos de uso

- Enrutado de herramientas en agentes de borde: el modelo decide qué función invocar entre un conjunto pequeño con una precisión de selección declarada del 91,0 % y sólo ~1 GB de peso, lo que permite ejecutarlo en Raspberry Pi o mini-PC para asistencia doméstica sin conexión.
- Respuesta directa en asistentes conversacionales locales: acepta el formato chat de Qwen2.5-Instruct y responde de forma concisa con los parámetros recomendados, adecuado para asistentes de bajo coste en dispositivos con 1 a 2 GB de RAM disponibles.
- Preprocesado de intenciones en pipelines de CI/CD: con temperatura 0,01 y max_new_tokens 256, se puede usar como clasificador de intención y generador de llamada a API antes de la ejecución determinista del código.
- Asistente de búsqueda web embebido: el ejemplo de búsqueda ("Search the web for latest AI news") indica que se usa como capa de decisión previa a una API de búsqueda; el modelo sólo emite la llamada y el ejecutor la resuelve.
- Prototipado educativo de function calling: al ser Apache 2.0 y de 0,5B, sirve como base reproducible para enseñar formatos de tool calling y evaluación con scorers propios.
- Clientes de chat con soporte offline: integrable en aplicaciones de escritorio o móviles mediante Ollama y llama.cpp con pesos cuantizados, manteniendo las herramientas expuestas en un esquema JSON local.
- Evaluación comparada de modelos de bajo coste: sirve como línea base de 0,5B para comparar frente a variantes de la misma familia (1.5B, 3B) en tareas de selección de herramienta.

## Benchmarks y rendimiento

Resultados declarados por el autor en SakThai Bench v2 (500 filas, scorer multiset-selection-v2, dataset Nanthasit/sakthai-bench-v2). La model card marca las métricas con `verified: false` en el contenido citado y advierte de solapamiento del 67,0 % entre entrenamiento y benchmark.

| Metrica | Valor |
|---|---|
| Selection Accuracy | 91,0 % |
| Arguments Accuracy | 45,7 % |
| Strict Accuracy | 45,7 % |
| Held-Out Tool Accuracy | 87,8 % |
| Degenerate Outputs | 0 |

Comparación de referencia con otros modelos publicados por el mismo autor (no hay datos de MMLU, HumanEval ni GSM8K en la información disponible):

| Modelo | Tamano | Tipo | BFCL v3 AST (externo, 1.240 filas) | bench-v2 seleccion | bench-v2 estricto |
|---|---|---|---|---|---|
| 3b-merged-v8.1 | 3B | Pesos completos | 86,5 % | 86,0 % | 30,3 % |
| 1.5b-tools-sft-v7 | 1,5B | Adaptador LoRA | 65,6 % | 90,6 % | 32,3 % |
| 0.5b-merged-v8 | 0,5B | Pesos completos | 47,6 % | 84,4 % | No disponible |
| sakthai-context-0.5b-tools (este modelo) | 0,5B | Pesos completos | No disponible | 91,0 % (no verificado como limpio) | 45,7 % |

No se han publicado resultados de BFCL para este modelo concreto en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float16/bf16: en torno a 1 GB de pesos más caché KV; el repositorio ocupa 1,0 GB, por lo que se puede ejecutar en GPU con 2 GB de memoria.
- Cuantización a 8 bits: aproximadamente 0,5 a 0,6 GB; a 4 bits: aproximadamente 0,3 a 0,4 GB (estimación a partir de 494 millones de parámetros; el autor citado no publica archivos GGUF propios para esta variante).
- Cabe en GPU de consumidor antiguas y modernas (GTX 1650 4 GB, RTX 3050 6 GB, RTX 4090) y en placas integradas; las etiquetas del modelo indican Raspberry Pi y despliegue on-device.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference, endpoints compatibles y Ollama (etiqueta y widget de ejemplo). No se documenta soporte específico de vLLM ni llama.cpp en la ficha, aunque la etiqueta Ollama implica conversión a GGUF para ese camino.
- Latencia y throughput: no disponibles; la ficha no publica tiempos. La configuración de inferencia recomendada limita la generación a 256 tokens nuevos con temperatura 0,01.
- Los modelos de la familia de mayor tamaño (1.5B y 3B) que aparecen en la tabla comparativa exigen más memoria (el 3B con pesos completos en bf16 rondaría los 6 GB más caché KV), por lo que este 0.5B es la variante indicada para dispositivos de muy baja memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sakthai-context-0.5b-tools | 494M | No disponible | 91,0 % selección en bench-v2 (con solapamiento del 67 %); 45,7 % estricto | Apache 2.0 | Hugging Face, safetensors, Ollama |
| Qwen2.5-0.5B-Instruct (base) | 494M | No disponible en la información proporcionada | No disponible | Apache 2.0 | Hugging Face, amplia adopción |
| sakthai-context-0.5b-merged-v8 | 0,5B | No disponible | 47,6 % en BFCL v3 AST, 84,4 % en bench-v2 | Apache 2.0 (familia, según ficha) | Hugging Face |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | No disponible | 65,6 % en BFCL v3 AST, 90,6 % en bench-v2 | Apache 2.0 (familia, según ficha) | Hugging Face |
| sakthai-context-3b-merged-v8.1 | 3B | No disponible | 86,5 % en BFCL v3 AST, 78,8 % en preguntas sin llamada | Apache 2.0 (familia, según ficha) | Hugging Face, GGUF |

Este modelo es el único de la familia 0,5B con métricas publicadas en bench-v2 y sin resultado de BFCL; la variante 0.5b-merged-v8 es más reciente (v8) y tiene BFCL externo, pero su selección en bench-v2 es menor. Los modelos 1.5B y 3B superan claramente el 0,5B en BFCL, lo que confirma que el techo de rendimiento de la familia está en los modelos grandes y que esta variante está optimizada para baja memoria.

## Limitaciones y advertencias

- Sesgo de contemporaneidad en la evaluación: el 67,0 % de solapamiento entre sakthai-combined-v7 y sakthai-bench-v2 invalida la precisión de selección del 91,0 % como medida limpia; el propio autor pide cautela.
- Precisión de argumentos baja: 45,7 % en argumentos y en estricto, lo que implica que, aunque la selección de herramienta sea correcta, los parámetros pueden ser erróneos con frecuencia; no es fiable para llamadas a APIs críticas sin validación posterior.
- Base de sólo 494 millones de parámetros: capacidad de razonamiento, conocimiento factual y seguimiento de instrucciones complejas limitados frente a modelos de 7B o superiores; riesgo notable de alucinación en preguntas factuales fuera del dominio de entrenamiento.
- Sólo inglés declarado: no hay evidencia de calidad multilingüe ni de español.
- Longitud de contexto no documentada: no se puede asumir una ventana amplia; conviene validarla empíricamente antes de usos con conversaciones largas o esquemas de herramientas extensos.
- Licencia Apache 2.0: permite uso comercial y modificación; las obligaciones se limitan a conservar avisos de licencia y mención de cambios, sin cláusulas de uso restringido conocidas.
- Dependencia de la configuración de inferencia: el autor recomienda temperatura muy baja (0,01) y top_p 0,9; valores más altos pueden degradar la salida estructurada y producir respuestas degeneradas.
- Es una variante "merged" de la familia y no la recomendada como modelo de referencia de 0,5B en la propia model card (esa es 0.5b-merged-v8); conviene revisar si la evolución v8 corrige las debilidades de argumentos estrictos.
- Estado "verified": en el contenido citado del model-index figura `verified: false` en las métricas, aunque la model card renderizada muestra `verified: true`; no hay auditoría independiente, y el benchmark y el scorer son del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Dataset de evaluación: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Leaderboard en vivo: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Variante 0.5b-merged-v8: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Variante 1.5b-tools-sft-v7: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Variante 3b-merged-v8.1: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Evidencia de evaluación declarada: .eval_results/sakthai-bench-v2.yaml (dentro del repositorio del modelo)
