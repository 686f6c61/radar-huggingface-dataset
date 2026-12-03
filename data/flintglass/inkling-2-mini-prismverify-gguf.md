# flintglass/Inkling-2-Mini-PrismVerify-GGUF

## Resumen

Inkling-2-Mini-PrismVerify es un modelo verificador de alucinaciones y groundedness para pipelines de generación aumentada por recuperación (RAG), desarrollado por Flintglass Labs. Se distribuye bajo licencia Apache 2.0 y esta especializado en evaluar si una respuesta generada esta respaldada por el contexto recuperado, una tarea critica para desplegar RAG en produccion con garantias. La version aqui descrita es la cuantizacion GGUF oficial para llama.cpp, publicada por el mismo autor.

Tecnicamente es un transformer con arquitectura MoE (mixture of experts) y diseno "looped", con 26.070.385.152 parametros totales (26,4B segun la model card). El modelo base es flintglass/Inkling-2-Mini-PrismVerify, que a su vez deriva de Inkling-2-Mini. Incorpora un proyector de vision (`mmproj`) heredado del modelo base, por lo que conserva capacidades multimodales.

Su relevancia practica radica en que aborda uno de los cuellos de botella del RAG en produccion: la deteccion de afirmaciones no fundamentadas. Segun el autor, mejora en +16,82 puntos de F1 en RAGTruth, alcanza 0,7498 de Macro F1 y 87,7% de exactitud en FinQA-OOD zero-shot, produce JSON valido el 99,7% de las veces y reduce el consumo de tokens en un 48% frente a Inkling-2-Mini Base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con diseno looped |
| Parametros totales | 26.070.385.152 (26,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa 16.384 tokens) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0; pesos BF16 en el modelo base; mmproj en BF16 |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) con un esquema de capas "looped", en el que determinados bloques se reutilizan de forma iterativa para aumentar la profundidad efectiva sin incrementar linealmente el numero de parametros. Conserva el proyector de vision (`mmproj`) del modelo Inkling-2-Mini, lo que le permite procesar entradas multimodales ademas de texto. El modelo es una especializacion de verificacion sobre la base Inkling-2-Mini, orientada a la tarea de comprobar groundedness.

No se dispone de informacion detallada sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. La model card menciona una evaluacion sobre 8.857 tareas, pero no detalla la metodologia de entrenamiento mas alla de su naturaleza de verificador especializado con salida estructurada en JSON.

## Capacidades

- Verificacion de groundedness: evalua si cada afirmacion de una respuesta esta respaldada por el contexto recuperado.
- Deteccion de alucinaciones en pipelines RAG, con salida estructurada en JSON valido (99,7% de las respuestas).
- Razonamiento sobre evidencia documental y comparacion entre respuesta y fuentes.
- Capacidades multimodales heredadas del proyector de vision del modelo base (procesamiento de imagenes junto con texto).
- Soporte multilingue, con enfasis en ingles.
- Generacion de texto y clasificacion de afirmaciones como fundamentadas o no fundamentadas.
- Eficiencia de tokens: reduccion del 48% frente a Inkling-2-Mini Base en la misma tarea.
- No se documenta explicitamente soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Verificacion de respuestas en sistemas RAG de atencion al cliente: el modelo recibe la respuesta generada y los fragmentos recuperados, y devuelve un juicio de groundedness en JSON que permite filtrar o marcar respuestas antes de mostrarlas al usuario.
- Moderacion de contenido generado en produccion: integrado como paso posterior a la generacion, detecta afirmaciones no respaldadas por las fuentes y activa reintentos o respuestas de respaldo.
- Auditoria de calidad de bases de conocimiento: procesa lotes de pares pregunta-respuesta-contexto para medir la tasa de alucinacion de un sistema RAG existente y priorizar mejoras en el recuperador.
- Analisis financiero asistido: su rendimiento en FinQA-OOD (0,7498 Macro F1) lo hace adecuado para validar respuestas sobre documentos financieros donde una afirmacion no fundamentada tiene coste elevado.
- Evaluacion automatica de modelos generativos: actua como juez de groundedness en pipelines de evaluacion, sustituyendo revision manual en tareas de control de calidad a gran escala.
- Despliegue en local o en el borde: la cuantizacion Q4_K_M (~17,5 GB) permite ejecutarlo en una GPU de 24 GB o en Apple Silicon, habilitando verificacion privada sin enviar datos a servicios externos.
- Filtrado previo en asistentes documentales multimodales: al conservar el proyector de vision, puede verificar respuestas basadas en imagenes o documentos escaneados ademas de texto.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia |
|---|---|---|
| RAGTruth (F1) | +16,82 puntos frente a la base | Mejora reportada por el autor |
| FinQA-OOD (zero-shot) | 0,7498 Macro F1 / 87,7% exactitud | Sin comparativa indicada |
| Validez de salida JSON | 99,7% | Sobre el conjunto de evaluacion |
| Eficiencia de tokens | -48% frente a Inkling-2-Mini Base | Mismo conjunto de tareas |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales. Los datos anteriores proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: ~17,5 GB con Q4_K_M, ~23,5 GB con Q6_K y ~27,8 GB con Q8_0.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q6_K; A100 40/80 GB o H100 para Q8_0 y BF16.
- Cabe en GPU de consumo: si, en RTX 4090 con Q4_K_M; tambien en Apple Silicon con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama y cualquier runtime compatible con GGUF; el ejemplo oficial usa `llama-server` con `--jinja` y `--ctx-size 16384`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-PrismVerify (GGUF) | 26,4B (MoE) | no disponible | Verificador RAG de groundedness | Apache 2.0 | GGUF en HF |
| Inkling-2-Mini Base | no disponible | no disponible | Modelo generico base | no disponible | HF (referenciado) |
| Verificadores RAG genericos (p. ej. LLM-as-judge) | variable | variable | Verificacion via prompting | variable | variable |

La comparativa con alternativas especificas de la misma categoria no esta disponible en la informacion proporcionada; los unicos puntos de referencia publicados son el modelo base Inkling-2-Mini y la mejora reportada frente a el.

## Limitaciones y advertencias

- Los benchmarks reportados proceden unicamente de la model card del autor y no se han validado de forma independiente.
- Es un modelo especializado en verificacion: no esta pensado como generador generalista y su rendimiento en tareas abiertas no esta documentado.
- El idioma principal es el ingles; el soporte multilingue se declara pero no se cuantifica su calidad.
- La longitud de contexto no se especifica; el ejemplo oficial usa 16.384 tokens, por lo que contextos mas largos pueden degradar el rendimiento.
- Riesgo de alucinacion residual: como verificador, puede producir falsos positivos o falsos negativos, especialmente con contextos ambiguos o contradictorios.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos de los evaluados.
- No se documentan sesgos especificos ni el proceso de alineacion; conviene auditar su comportamiento en dominios sensibles antes de usarlo como filtro automatico.
- El modelo base y sus pesos BF16 deben consultarse en el repositorio original para reproducir los resultados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Inkling-2-Mini-PrismVerify-GGUF
- Modelo base: https://huggingface.co/flintglass/Inkling-2-Mini-PrismVerify
