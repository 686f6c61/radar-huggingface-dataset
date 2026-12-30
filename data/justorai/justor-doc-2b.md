# Justorai/justor-doc-2b

## Resumen

Justor-Doc-2B es una investigacion preliminar de un modelo pequeno de lenguaje especializado en responder preguntas sobre contratos en ingles utilizando unicamente pasajes extraidos del propio contrato. Lo desarrolla Justorai y es un fine-tune LoRA de Qwen/Qwen3.5-2B, fusionado y cuantizado a GGUF Q4_K_M para su uso con llama.cpp y aplicaciones locales.

El modelo esta disenado para el flujo de trabajo de Justor Local, donde una recuperacion previa de pasajes alimenta al modelo con el contexto relevante del contrato. Con aproximadamente 1.880 millones de parametros totales, el modelo ocupa unos 1,27 GB en Q4_K_M, lo que facilita su despliegue en equipos de consumo. Su relevancia actual radica en que explora si un modelo de 2B puede ofrecer respuestas fiables con citas textuales en tareas de extraccion contractual, un area tradicionalmente dominada por modelos de mayor tamano.

El propio autor advierte que el modelo comete errores, no constituye asesoramiento legal y no ha sido revisado por abogados. Los resultados reportados se limitan a contratos en ingles y a un conjunto de evaluacion concreto, sin pruebas en otras lenguas ni en paginas escaneadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune LoRA de Qwen/Qwen3.5-2B) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-2B (revision `15852e8c16360a2fea060d615a32b45270f8a8fc`), una arquitectura transformer de aproximadamente 1,88 mil millones de parametros. El ajuste se realizo mediante LoRA con rango 16 y alpha 32, dos pasadas y una tasa de aprendizaje de 1e-4. Posteriormente, los adaptadores se fusionaron con los pesos base y se cuantizaron a GGUF Q4_K_M. El modelo admite desactivacion del modo de razonamiento mediante el parametro `--reasoning off` en llama-server, que implica la existencia de etiquetas think heredadas de la familia Qwen.

El dataset de entrenamiento contiene 2.451 filas. Parte de los datos proviene de CUAD (The Atticus Project, CC BY 4.0), convertido en preguntas sobre pasajes recuperados. El resto de las filas son ejemplos ficticios escritos con asistencia de IA. No se utilizaron documentos de clientes, despachos ni personales. El autor no detalla el numero de tokens de entrenamiento, la composicion porcentual del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de texto y respuesta a preguntas extractivas sobre contratos en ingles usando pasajes proporcionados como contexto.
- Reconocimiento de preguntas sin respuesta en el contrato, con capacidad de responder "not found" (aunque con tasa de error documentada).
- Respuestas basadas en citas textuales del contrato fuente, en el flujo previsto de recuperacion previa de pasajes.
- Integracion en pipelines conversacionales (etiqueta `conversational` y `endpoints_compatible`).
- Compatibilidad con llama.cpp y llama-server para despliegue local.
- No dispone de capacidades de vision, audio ni tool calling segun la informacion disponible.
- El modo de razonamiento (etiquetas think) se puede desactivar y el autor recomienda desactivarlo en el uso previsto.
- Multilingue: solo ingles.

## Casos de uso

- Revision rapida de clausulas contractuales personales o internas: el modelo responde preguntas concretas sobre un contrato cargado localmente, lo que permite al usuario localizar obligaciones, plazos o condiciones sin enviar documentos a servicios en la nube.
- Extraccion asistida en flujos legales internos: integrandolo detras de un recuperador de pasajes, ayuda a responder consultas sobre contratos ya indexados, reduciendo el tiempo de localizacion de clausulas en revisiones preliminares.
- Evaluacion de "not found" en auditorias documentales: al comprobar si una clausula esta ausente en un contrato, sirve como primera pasada para marcar documentos que requieren revision humana.
- Prototipos de asistentes conversacionales sobre contratos: gracias a su tamano reducido y compatibilidad con llama-server, permite desplegar rapidamente una interfaz de preguntas y respuestas sobre un contrato en un portatil o estacion de trabajo.
- Investigacion academica en QA extractivo de dominio legal: su tamano y licencia Apache-2.0 lo hacen util como linea base para comparar tecnicas de LoRA, cuantizacion Q4_K_M y recuperacion de pasajes en un dominio acotado.
- Herramientas de formacion y estudio para estudiantes de Derecho en ingles: permite practicar preguntas sobre contratos modelo, con la advertencia de que toda respuesta debe contrastarse con el texto original.
- Pipelines de analisis documental en CI o scripts locales: puede invocarse desde llama.cpp en procesos por lotes que procesan contratos y generan borradores de respuestas para revision posterior.

## Benchmarks y rendimiento

Evaluacion publicada por el autor sobre 273 preguntas relativas a 40 contratos excluidos del entrenamiento, de las cuales 73 no tienen respuesta en el contrato. La puntuacion es automatica.

| Metrica | Valor |
|---|---|
| Correctas totales | 77 % |
| Correctas de 200 con respuesta disponible | 143 |
| Incorrectas | 16 |
| Respondio "not found" aun habiendo respuesta | 41 |
| Respuestas inventadas de 73 sin respuesta | 7 (aproximadamente 1 de cada 10) |

No se han publicado otros resultados de benchmarks (tipo MMLU, HumanEval, GSM8K) en la informacion disponible. El autor indica explicitamente que no se ha evaluado en contratos del Reino Unido, en otras lenguas ni sobre paginas escaneadas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 a 2 GB con cuantizacion Q4_K_M, mas la memoria necesaria para el contexto activo (dependiendo de la longitud de los pasajes recuperados). El archivo GGUF ocupa exactamente 1.274.402.752 bytes.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4 GB de VRAM (RTX 3050, RTX 3060, RTX 4060, RTX 4090). Tambien puede ejecutarse en GPU de datacenter (A100, H100) sin aprovechar su capacidad, por lo que no se recomienda su uso en esas plataformas salvo por agregacion masiva.
- Cabe en GPU consumer: si, practicamente en cualquier GPU de gama media-alta con 4 GB o mas. Tambien es viable en CPU con llama.cpp (rendimiento variable).
- Opciones de despliegue: llama.cpp y llama-server son los soportes explicitos (se indica el uso con `llama-server -m justor-doc-2b-q4_k_m.gguf --reasoning off`). Ollama y otras herramientas compatibles con GGUF podrian usarse, aunque no estan documentadas por el autor. No hay pesos safetensors publicados en el repo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Justor-Doc-2B | 1,88 B (Q4_K_M: ~1,27 GB) | no disponible | QA contractual en ingles | Apache-2.0 | GGUF, Hugging Face |
| Qwen/Qwen3.5-2B (base) | ~2 B | no disponible | Proposito general | Apache-2.0 | Pesos en Hugging Face |
| Modelos legales 7B tipicos (p. ej. familia Legal-LM) | ~7 B | variable | Dominio legal | variable segun modelo | no disponible en la informacion |

El modelo base Qwen3.5-2B es el referente directo: misma arquitectura y licencia, pero sin especializacion contractual. Los modelos legales de 7B ofrecen mas capacidad general, a costa de mayores requisitos de hardware (4-8 GB en cuantizacion Q4) y sin las garantias de despliegue local inmediato de un 2B. La comparativa de rendimiento concreto con alternativas no esta disponible porque el autor solo publica su propia evaluacion interna.

## Limitaciones y advertencias

- El autor advierte explicitamente que el modelo comete errores ("It gets things wrong") y que no constituye asesoramiento legal; ninguna respuesta ha sido revisada por un abogado.
- Riesgo de alucinacion documentado: en 7 de 73 preguntas sin respuesta en el contrato, el modelo invento una respuesta (aproximadamente 1 de cada 10 casos).
- Alta tasa de falsos "not found": 41 de 200 preguntas con respuesta disponible fueron respondidas como "not found", lo que reduce la cobertura util.
- Solo ingles; no evaluado en contratos del Reino Unido, otras lenguas ni paginas escaneadas.
- La evaluacion se realizo con puntuacion automatica, sin revision humana independiente.
- Depende de un recuperador de pasajes previo (disenado para Justor Local): fuera de ese flujo, la calidad puede degradarse al no disponer de los pasajes de contexto adecuados.
- Licencia Apache-2.0: permite uso comercial, pero no se ofrece ninguna garantia y el modelo base Qwen3.5-2B impone su propio aviso de modificacion (fine-tune y cuantizacion por parte de Justorai).
- Esta es una "research preview"; el repo puede no tener mantenimiento activo (0 descargas y 1 like en el momento de la consulta).
- Recomendacion operativa del autor: desactivar el modo de razonamiento (`--reasoning off`) para el uso previsto.

## Enlaces

- Hugging Face: https://huggingface.co/Justorai/justor-doc-2b
- Modelo base Qwen/Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset CUAD (The Atticus Project): https://www.atticusprojectai.org/cuad
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
