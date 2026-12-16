# GriMedya/Elif-Bilge-9B-v0.2.0-GGUF

## Resumen

Elif-Bilge-9B-v0.2.0-GGUF es la version cuantizada en formato GGUF del modelo Elif-Bilge-9B-v0.2.0, desarrollado por GriMedya. Se trata de un modelo de lenguaje de 9.031.693.312 parametros disenado especificamente para conversacion en turco (idioma `tr`), con enfasis en respuestas naturales, fluidas y en turco estandar de Estambul. La model card lo describe como un asistente conversacional orientado a dialogos multi-turno y a la coherencia de identidad, sin pretension de conciencia real.

El modelo se distribuye bajo la licencia `bilge-community-1.0` (enlazada a bilge.gov.tr/license) y esta etiquetado con `qwen3`, lo que sugiere que su arquitectura base deriva de la familia Qwen3, aunque la model card no detalla la arquitectura interna. Su relevancia actual radica en ser una de las pocas opciones abiertas especializadas en turco conversacional con cuantizaciones listas para ejecucion local (Q8_0 y Q4_K_M) y compatibilidad directa con Ollama y la libreria `gguf`.

La version v0.2.0 introduce disciplina de parada con el token `<|im_end|>`, turco estandar de Estambul y una verificacion ciega de higiene estilistica sobre 5.000 preguntas turcas. El repositorio GGUF ocupa 15,6 GB y registra 1.029 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetado como `qwen3` en los tags; probablemente transformer decoder-only derivado de Qwen3) |
| Parametros totales | 9.031.693.312 (~9B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (~9,5 GB) y Q4_K_M (~5,6 GB) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | `bilge-community-1.0` (otra, enlazada a bilge.gov.tr/license) |
| Formato de pesos | GGUF (repo principal); safetensors en el modelo base `GriMedya/Elif-Bilge-9B-v0.2.0` |
| Libreria | `gguf` |
| Pipeline | `text-generation` |
| Modelo base | `GriMedya/Elif-Bilge-9B-v0.2.0` |
| Tamano del repo | 15,6 GB |
| Tokenizer | BOS=0, EOS=1, PAD=2 (segun la model card para v0.2.0) |
| Descargas / likes | 1.029 / 1 |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El unico indicio arquitectonico es el tag `qwen3`, que sugiere que el modelo base pertenece a la familia Qwen3 de Alibaba, aunque no se confirma explicitamente en el texto. Los parametros totales (9.031.693.312) coinciden con un modelo denso de ~9B, coherente con los tamanos tipicos de la familia Qwen3.

Las innovaciones tecnicas documentadas son de caracter conversacional y de control de salida: disciplina de parada con el token `<|im_end|>`, ajuste hacia turco estandar de Estambul y una validacion ciega sobre 5.000 preguntas turcas que mide fuga de palabras o marcas extranjeras (0/5.000), bucles de convergencia (0,02%, 1/5.000) y longitud media de respuesta (188,5 caracteres, dentro del rango humano de 180-255). No se documentan tecnicas como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional en turco con respuestas naturales y claras.
- Dialogo multi-turno con uso del contexto previo y respuesta a preguntas de seguimiento.
- Ajuste del nivel de detalle de la respuesta segun la peticion (respuestas breves o explicaciones extendidas).
- Reconocimiento de incertidumbre: indicar ambiguedad, pedir aclaraciones y evitar presentar informacion no verificada como certeza.
- Comprension lectora en turco (Belebele-TR 70,56%) e inferencia de sentido comun y causal (XCOPA-TR 68,00%).
- Conocimiento cultural y de inclusion en turco (INCLUDE-TR 53,28%).
- Conocimiento academico en turco en filosofia (62,00%), religion y moral (54,00%), geografia (49,00%), historia (42,00%) y lengua y literatura turcas (39,00%).
- Seguimiento de instrucciones formales en 0-shot (IFEval: 36,09% laxo / 33,24% estricto en instrucciones; 25,59% / 21,48% en prompts).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- **Atencion al cliente en turco**: el modelo puede gestionar conversaciones multi-turno con contexto previo y responder preguntas de seguimiento, gracias a su entrenamiento especifico en dialogo turco y a su disciplina de parada con `<|im_end|>`.
- **Asistente conversacional local en escritorio**: con la cuantizacion Q4_K_M (~5,6 GB) puede ejecutarse en GPU de consumo mediante Ollama (`ollama run hf.co/GriMedya/Elif-Bilge-9B-v0.2.0:Q4_K_M`), ofreciendo un asistente en turco sin dependencia de la nube.
- **Generacion de respuestas pedagogicas en turco**: para explicar conceptos de filosofia, religion, geografia o historia con un nivel de detalle ajustable, aprovechando sus resultados en TurkishMMLU (33-62% segun asignatura).
- **Chatbot de comunidad o foro en turco**: para responder consultas habituales con un tono natural y controlado, respaldado por la verificacion ciega de 5.000 preguntas que no detecto fuga de marcas o palabras extranjeras.
- **Prototipado de interfaces conversacionales en turco**: como backend de un chat en una aplicacion web o movil, usando la API de `transformers` con `apply_chat_template` y los tokens BOS/EOS/PAD documentados.
- **Evaluacion de calidad linguistica en turco**: como referencia para comparar estilos de respuesta, dado que la model card publica metricas de longitud media (188,5 caracteres) y de convergencia (0,02%).
- **Investigacion sobre modelos especializados en turco**: como punto de partida para estudiar el efecto de la cuantizacion Q8_0 frente a Q4_K_M en tareas de comprension lectora y conocimiento academico.

## Benchmarks y rendimiento

Resultados 0-shot medidos con `EleutherAI lm-evaluation-harness`, segun la model card del autor:

| Benchmark | 0-shot | Nota |
|---|---:|---|
| TurBLiMP | 95,51% | Formas irregulares 100,00%; marcadores 100,00%; sufijos colgantes 100,00% |
| Belebele-TR | 70,56% | Comprension lectora en turco |
| XCOPA-TR | 68,00% | Sentido comun e inferencia causal |
| INCLUDE-TR | 53,28% | Contexto cultural/inclusion; Empresa 58,43%; Ciencias Sociales 54,05%; Ciencias 54,00% |
| TurkishMMLU - Filosofia | 62,00% | Muestra de rama |
| TurkishMMLU - Religion y moral | 54,00% | Muestra de rama |
| TurkishMMLU - Geografia | 49,00% | Muestra de rama |
| TurkishMMLU - Historia | 42,00% | Muestra de rama |
| TurkishMMLU - Lengua y literatura turcas | 39,00% | `acc_norm` |
| TurkishMMLU - Fisica/Biologia/Matematicas/Quimica | 33,00-37,00% | Linea base de v0.2.0 |
| XNLI-TR | 42,41% | Inferencia de lenguaje natural |
| GSM8K | 0,68% | Matematicas verbales en ingles 0-shot; `flexible-extract` |
| IFEval | Instrucciones: laxo 36,09%, estricto 33,24%; prompts: laxo 25,59%, estricto 21,48% | Seguimiento de instrucciones formales 0-shot |

No se han publicado resultados de benchmarks comparativos frente a modelos similares en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: Q8_0 ~9,5 GB de pesos (mas overhead de contexto y KV cache); Q4_K_M ~5,6 GB de pesos.
- **GPU recomendadas**: no especificadas por el autor. Por tamano, Q8_0 encaja en GPUs con 12-16 GB (RTX 4070 Ti, RTX 4080, RTX 4090, A10); Q4_K_M encaja en GPUs con 8-10 GB (RTX 3060 Ti, RTX 3070, RTX 4060 Ti).
- **Cabe en GPU de consumo**: si, tanto Q4_K_M (en GPUs de 8 GB o mas) como Q8_0 (en GPUs de 12 GB o mas), siempre que la longitud de contexto no sea excesiva.
- **Opciones de despliegue**: Ollama (documentado en la model card con `ollama run hf.co/GriMedya/Elif-Bilge-9B-v0.2.0:Q8_0` y `:Q4_K_M`), llama.cpp por ser formato GGUF, y `transformers>=5` con `torch` y `accelerate` para el modelo base en safetensors. No se documenta compatibilidad con vLLM ni TGI.
- **Latencia y throughput estimados**: no disponibles.

## Comparativa con modelos similares

La informacion proporcionada no incluye datos comparativos con otros modelos. A modo orientativo estructural (sin datos de rendimiento verificados en esta ficha):

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Elif-Bilge-9B-v0.2.0-GGUF | ~9B | No disponible | Turco | bilge-community-1.0 | GGUF |
| Qwen3-8B (referencia por tag `qwen3`) | ~8B | No disponible | Multilingue | No disponible en esta ficha | Safetensors / GGUF |
| Otros modelos turcos de ~7-9B | No disponible | No disponible | Turco | No disponible | No disponible |

No se dispone de resultados de benchmarks comparativos publicados en la informacion proporcionada.

## Limitaciones y advertencias

- **Idioma unico**: el modelo esta entrenado y evaluado solo en turco (`tr`); su rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera pobre. GSM8K en ingles es de 0,68%.
- **Matematicas y razonamiento numerico muy limitados**: GSM8K 0-shot de 0,68% y TurkishMMLU en ciencias exactas de 33-37%; el autor indica que el modulo de resolucion numerica multi-paso se planifica para v0.4.0+.
- **Seguimiento de instrucciones formales debil**: IFEval estricto en instrucciones 33,24% y en prompts 21,48%.
- **Riesgo de alucinacion**: la model card advierte de no presentar informacion no verificada como certeza y de no usar el modelo en decisiones de alto impacto (salud, derecho, seguridad) sin evaluacion experta.
- **Licencia restrictiva**: `bilge-community-1.0` (enlazada a bilge.gov.tr/license); no se detallan en la informacion disponible las condiciones para uso comercial, por lo que debe revisarse el texto completo de la licencia antes de desplegar en produccion.
- **Datos tecnicos incompletos**: no se documentan arquitectura exacta, longitud de contexto, datos de entrenamiento ni metodos de alineacion (RLHF/DPO).
- **Mapeo de tokens dependiente de version**: el mapeo BOS=0 / EOS=1 / PAD=2 documentado aplica solo al artefacto v0.2.0; el autor advierte de verificarlo en versiones posteriores.
- **Sin soporte documentado de tool calling, agentes, vision ni audio**.
- **Etiquetas think**: la model card no menciona etiquetas de razonamiento; no hay modo de pensamiento extendido documentado.
- **Metricas de calidad dependientes de la tarea**: el autor indica que las competencias en turco varian segun el tipo de tarea y prompt.

## Enlaces

- Repositorio GGUF: https://huggingface.co/GriMedya/Elif-Bilge-9B-v0.2.0-GGUF
- Modelo base (safetensors): https://huggingface.co/GriMedya/Elif-Bilge-9B-v0.2.0
- Licencia: https://bilge.gov.tr/license
- Proyecto Bilge: https://bilge.gov.tr
