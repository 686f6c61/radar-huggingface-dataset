# Encevra/Athena-27B-Preview

## Resumen

Athena-27B-Preview es un adaptador LoRA desarrollado por Encevra sobre el modelo base Qwen/Qwen3.8-27B, orientado especificamente al razonamiento documental con respuestas fundamentadas en evidencia. El modelo responde unicamente a partir del texto del documento proporcionado en el prompt, cita la linea exacta en la que se apoya cada respuesta y devuelve `ABSTAIN` cuando la informacion solicitada no aparece en el documento. Esta disciplina de abtencion y citacion explicita es el rasgo diferenciador frente al modelo base.

La version publicada es la v0.3, un adaptador PEFT que se distribuye bajo licencia Apache 2.0. El entrenamiento se ha centrado principalmente en contratos, aunque el autor indica que el mismo comportamiento se traslada a politicas, informes y otros documentos largos. El modelo esta pensado para construir y evaluar herramientas de revision documental y question-answering fundamentado, no como un asistente conversacional general.

La relevancia actual reside en la combinacion de dos capacidades poco frecuentes en modelos de este tamano: la respuesta con cita literal verificable y la abtencion controlada ante ausencia de evidencia. El modelo se evaluo con textos en ingles y una ventana de 16.384 tokens, y no ha sido probado con imagenes. El repositorio del adaptador ocupa 0,7 GB y el autor publica tambien pesos fusionados y versiones GGUF (Q4_K_M y Q6_K).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen/Qwen3.8-27B) con adaptador LoRA |
| Parametros totales | No disponible para el adaptador; corresponde a los del modelo base Qwen/Qwen3.8-27B (no disponible en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 16.384 tokens (ventana de evaluacion indicada por el autor) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q6_K publicados por el autor; el adaptador LoRA se distribuye en safetensors |
| Idiomas soportados | Ingles (evaluado en ingles; no se declaran otros idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA PEFT); pesos fusionados y GGUF disponibles en repos separados |

## Arquitectura y entrenamiento

Athena-27B-Preview es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.8-27B, por lo que hereda la arquitectura transformer decoder-only del base. El adaptador no modifica la arquitectura, sino que ajusta el comportamiento de salida hacia un formato fijo de respuesta: `ANSWER:` seguido de `QUOTE:` con palabras copiadas literalmente del pasaje, o bien `ANSWER: ABSTAIN` cuando el documento no contiene la respuesta. El modelo opera con el modo de razonamiento (thinking) desactivado y genera respuestas cortas.

El entrenamiento de la v0.3 continua desde la v0.2 sobre los conjuntos de entrenamiento oficiales de ContractNLI (arXiv:2110.01799) y CUAD v1 (arXiv:2103.06268), junto con ejemplos de documentos largos y de razonamiento entre clausulas, con replay de la mezcla anterior. El autor no detalla el numero total de tokens de entrenamiento ni la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacable no esta en la arquitectura sino en el diseno del comportamiento: la cita literal como mecanismo de verificacion humana y la abtencion explicita como salida de primera clase.

## Capacidades

- Respuesta fundamentada en el documento: responde solo a partir del texto del pasaje incluido en el prompt.
- Citacion literal: cada respuesta incluye un campo `QUOTE` con la linea exacta del documento que la sustenta.
- Abtencion controlada: devuelve `ANSWER: ABSTAIN` cuando el documento no contiene la informacion solicitada.
- Razonamiento documental: preguntas de multiple opcion sobre documentos largos, contradicciones, multi-hop y razonamiento entre clausulas.
- NLI de contratos: clasificacion de relaciones entre clausulas y afirmaciones, derivada del entrenamiento en ContractNLI.
- Formato de salida fijo y corto, con thinking desactivado.
- Capacidades multilingues: no disponibles; evaluado en ingles.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no soportadas (no probado con imagenes).

## Casos de uso

- Revision de contratos asistida: el modelo responde preguntas sobre clausulas concretas de un contrato y devuelve la linea exacta que lo justifica, lo que permite a un revisor humano verificar la respuesta en segundos contra el texto original.
- Extraccion de obligaciones y plazos: dado un contrato, se le pregunta por plazos de preaviso, penalizaciones o condiciones de terminacion; la cita literal reduce el riesgo de interpretaciones erroneas.
- Deteccion de ausencias en documentacion: en auditorias de politicas o informes, el modelo devuelve `ABSTAIN` cuando la clausula buscada no aparece, lo que sirve como senal explicita de vacio documental en lugar de una respuesta inventada.
- Question-answering sobre politicas internas: se puede pegar el texto de una politica de empresa y consultar condiciones concretas, con la ventaja de que cada respuesta es rastreable a una linea del documento.
- Evaluacion de sistemas RAG: el comportamiento de abtencion y citacion lo hace util como componente de referencia para medir si un pipeline de recuperacion esta aportando evidencia suficiente o si el modelo deberia abstenerse.
- Investigacion sobre grounded QA y abtencion: el adaptador y sus benchmarks publicados (LongBench v2 y LDR-v1) sirven como linea base reproducible para estudiar formatos de respuesta fundamentada.
- Triaje de documentos largos: con una ventana de 16.384 tokens puede procesar secciones extensas de informes o contratos y responder preguntas de multiple opcion sobre el contenido, aunque el autor advierte que la ventaja medida frente al base en LongBench v2 se atribuye al formato de respuesta y no a un mejor razonamiento de contexto largo.

## Benchmarks y rendimiento

Los resultados publicados por el autor corresponden a la v0.3 y comparan el adaptador con su modelo base bajo el mismo protocolo (mismos prompts, decodificacion y scoring). No se ejecutaron modelos de terceros bajo estas condiciones.

| Benchmark | Que mide | n | Qwen3.8-27B (base) | Athena-27B-Preview v0.3 | Lectura |
|---|---|---:|---|---|---|
| LongBench v2, preguntas cortas y medias (ejecucion interna) | Preguntas de multiple opcion sobre documentos largos de hasta 120k tokens | 395 | 23,0 % (91/395) [19,2; 27,4] | 53,9 % (213/395) [49,0; 58,8] | El base a menudo no termino su respuesta dentro del limite de 128 tokens (231 de 395 sin parsear, contados como error). En las 164 respuestas que si completo obtuvo 55,5 %, similar al resultado global de Athena. El autor interpreta la diferencia como efecto del formato de respuesta, no como mejor razonamiento de contexto largo. No es un resultado oficial de leaderboard. |
| LDR-v1 (interno) | Preguntas sobre documentos largos: contradicciones, abtencion, multi-hop y razonamiento entre clausulas | 365 | 97,5 % (356/365) [95,4; 98,7] | 98,4 % (359/365) [96,5; 99,2] | Diferencia no distinguible de cero (intervalo pareado al 95 % de -0,022 a +0,003 para base menos Athena). El conjunto es facil incluso para el base y no separa ambos modelos. |

Los intervalos son intervalos de confianza al 95 %; las comparaciones pareadas usan bootstrap percentil con 10.000 remuestreos y semilla fija; el resto son intervalos de Wilson sobre los conteos mostrados. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; depende del modelo base Qwen/Qwen3.8-27B (27B de parametros segun la denominacion) y de la cuantizacion elegida.
- El adaptador LoRA en safetensors ocupa aproximadamente 0,7 GB en el repositorio, pero la inferencia requiere cargar el modelo base completo.
- Versiones GGUF publicadas por el autor en Q4_K_M y Q6_K, orientadas a despliegue con llama.cpp y Ollama; los requisitos exactos de VRAM por cuantizacion no estan detallados en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Viabilidad en GPU de consumo: no confirmada; el autor publica una demo alojada en Hugging Face Spaces (ZeroGPU) que sugiere que el modelo puede servirse en infraestructura compartida, pero no se detallan los requisitos.
- Opciones de despliegue: llama.cpp y Ollama mediante los GGUF publicados; vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

El autor no ejecuto modelos de terceros bajo el mismo protocolo, por lo que no hay comparaciones directas publicadas. La unica comparacion disponible es frente al modelo base.

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Athena-27B-Preview v0.3 | Adaptador LoRA sobre Qwen3.8-27B | 16.384 tokens (evaluacion) | LongBench v2: 53,9 % (n=395); LDR-v1: 98,4 % (n=365) | Apache 2.0 | Hugging Face (adaptador, fusionado y GGUF) |
| Qwen/Qwen3.8-27B (base) | 27B (segun denominacion) | No disponible | LongBench v2: 23,0 % (n=395); LDR-v1: 97,5 % (n=365) | No disponible en la informacion proporcionada | Hugging Face |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de chat general: responde sobre el pasaje incluido en el prompt y no aporta conocimiento externo al documento.
- No debe usarse como asesoramiento legal, medico ni financiero, ni para tomar decisiones sobre personas sin revision humana de la cita.
- El autor advierte que la respuesta debe verificarse contra la cita; no esta pensado para casos en los que la respuesta deba ser correcta sin comprobacion humana.
- La mejora medida en LongBench v2 frente al base se atribuye al formato de respuesta (el base no terminaba sus respuestas dentro del limite de 128 tokens), no a un mejor razonamiento de contexto largo; conviene no interpretarla como una mejora sustancial de capacidad.
- La evaluacion se realizo en ingles y con una ventana de 16.384 tokens; no se declaran otros idiomas ni se ha probado con imagenes.
- El conjunto LDR-v1 es interno y facil incluso para el modelo base, por lo que no discrimina entre modelos.
- No hay datos publicados sobre sesgos, tasas de alucinacion fuera del formato o comportamiento en dominios distintos de contratos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.8-27B tiene su propia licencia que debe verificarse por separado antes de desplegar en produccion.
- Version preview (v0.3): el autor mantiene revisiones anteriores (v0.1, v0.2) y el modelo puede cambiar en futuras versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Encevra/Athena-27B-Preview
- Pesos fusionados: https://huggingface.co/Encevra/Athena-27B-Preview-Merged
- GGUF (Q4_K_M y Q6_K): https://huggingface.co/Encevra/Athena-27B-Preview-GGUF
- Demo alojada: https://huggingface.co/spaces/Encevra/Athena-27B-ZeroGPU-Test
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Revision v0.2: https://huggingface.co/Encevra/Athena-27B-Preview/tree/v0.2
- Revision v0.1: https://huggingface.co/Encevra/Athena-27B-Preview/tree/v0.1
- Web de Encevra: https://encevra.com
- Research Labs: https://research.encevra.com
- Perfil en X: https://x.com/Encevra
- Paper ContractNLI: https://arxiv.org/abs/2110.01799
- Paper CUAD: https://arxiv.org/abs/2103.06268
