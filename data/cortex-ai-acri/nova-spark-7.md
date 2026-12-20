# cortex-ai-acri/NOVA-Spark-7

## Resumen

NOVA-Spark-7 es un modelo de lenguaje multimodal del tipo image-text-to-text desarrollado por cortex-ai-acri, construido sobre google/gemma-4-E4B-it y un checkpoint intermedio propio (cortex-ai-nova/NOVA-Spark-7-998). Se distribuye como checkpoint fusionado (merged) tras un proceso de ajuste fino continuado con LoRA/PEFT, orientado a reforzar razonamiento, matematicas, programacion, depuracion, uso de herramientas y capacidades agenticas en un contexto multilingue (kazajo, ruso e ingles).

El modelo se publica bajo licencia Apache 2.0 en formato transformers/safetensors, con un repositorio de 16,0 GB. La model card lo etiqueta explicitamente como experimental y early-checkpoint, por lo que debe tratarse como un artefacto de investigacion mas que como un modelo listo para produccion. Su interes radica en la combinacion de un backbone Gemma 4 E4B con un entrenamiento por destilacion masiva de trazas de razonamiento y codigo de modelos frontera, lo que lo convierte en un caso representativo de las tecnicas de ajuste fino sintetico de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Gemma 4 E4B |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Kazajo, ruso e ingles (segun etiquetas de la model card); lista oficial de idiomas no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un transformer multimodal de la familia Gemma 4, y aplica un ajuste fino continuado en varias etapas sobre un checkpoint previo del propio autor (NOVA-Spark-7-998). Segun las etiquetas de la model card, el entrenamiento empleo LoRA/PEFT con Unsloth sobre GPU NVIDIA T4 en Google Colab, con fusion posterior de los adaptadores en un checkpoint unico. No se documentan el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO.

La mezcla de datos es extensa y esta dominada por destilaciones de trazas de razonamiento y codigo de modelos propietarios y abiertos de gran tamano (Claude Opus 4.6/4.7, GPT-5.5/5.6, Gemini 2.5 Flash, GLM-5.1/5.2, Kimi K2.5, MiniMax M2.1/M3, entre otros), junto con datasets clasicos de matematicas (NuminaMath, GSM8K, OpenMathReasoning), logica, ciencia (MegaScience, ai2_arc, PubMedQA), codigo (Magicoder, CodeFeedback, SWE-smith), function calling (xlam, glaive-function-calling, hermes-function-calling), agentes y terminal (Nemotron-Terminal-Corpus, AgentTrove), instruccion general (Tulu 3, FineTome, Magpie) y datos especificos en kazajo y ruso (AmanMussa/kazakh-instruction-v2, saillab/alpaca_kazakh_taco, Vikhrmodels/GrandMaster-PRO-MAX, d0rj/ru-instruct). No se publica informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno con orientacion a asistente.
- Razonamiento logico y matematico con trazas de cadena de pensamiento (etiquetas think) aprendidas por destilacion.
- Generacion, depuracion y explicacion de codigo en multiples lenguajes, con enfasis en Python, JavaScript y SQL.
- Uso de herramientas y function calling, incluyendo llamadas a APIs y ejecucion en terminal/linea de comandos.
- Flujos agenticos multi-paso y resolucion de tareas con planificacion intermedia.
- Comprension de imagenes y generacion de descripciones (pipeline any-to-any, image-text-to-text).
- Capacidades multilingues en kazajo, ruso e ingles.
- Analisis de datos y comprension de tablas.
- Escritura creativa y roleplay.
- Conocimiento especifico de ciencias, educacion y temas de animales.

## Casos de uso

- Asistente de programacion en IDE: el modelo puede generar y depurar codigo con trazas de razonamiento, integrarse via function calling en extensiones tipo Copilot y explicar errores paso a paso.
- Automatizacion de tareas de terminal: gracias al entrenamiento sobre Nemotron-Terminal-Corpus, puede proponer comandos de shell, interpretar salidas y encadenar acciones en scripts de administracion.
- Atencion al cliente multilingue en kazajo y ruso: su mezcla de datos en estos idiomas permite gestionar conversaciones multi-turno en mercados de Asia Central y Europa del Este.
- Generacion de consultas SQL y analisis de tablas: el modelo puede traducir preguntas en lenguaje natural a SQL y resumir resultados tabulares, util en herramientas de BI.
- Tutoria educativa de matematicas y ciencias: con datos de NuminaMath, MegaScience y OpenMathReasoning, es adecuado para explicar problemas paso a paso a estudiantes.
- Agentes autonomos de investigacion: su soporte de tool calling y razonamiento multi-paso permite orquestar busquedas, llamadas a APIs y sintesis de resultados en pipelines agenticos.
- Descripcion automatica de imagenes: el pipeline image-text-to-text permite generar captions y responder preguntas sobre imagenes en aplicaciones de accesibilidad o catalogacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable; el repositorio ocupa 16,0 GB en safetensors, lo que sugiere pesos en precision alta (probablemente bf16/fp16) y un modelo del orden de varios miles de millones de parametros, pero el recuento no esta verificado.
- GPU recomendadas: no disponible. El autor documento entrenamiento con LoRA/Unsloth sobre NVIDIA T4 en Google Colab, lo que indica que el ajuste fino cupo en 16 GB de VRAM.
- Cabe en GPU consumer: probablemente si en tarjetas con 16-24 GB (RTX 4080/4090) usando cuantizacion, aunque no se confirma en la documentacion.
- Opciones de despliegue: transformers (libreria declarada) y endpoints compatibles; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NOVA-Spark-7 | No disponible | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| google/gemma-4-E4B-it | No disponible | No disponible | Gemma Terms of Use | Hugging Face |
| cortex-ai-nova/NOVA-Spark-7-998 | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo marcado como experimental y early-checkpoint: no apto para produccion sin evaluacion previa.
- Entrenado principalmente con datos sinteticos destilados de modelos propietarios; riesgo elevado de alucinacion y de reproducir sesgos de los profesores.
- La lista de idiomas se limita a kazajo, ruso e ingles segun las etiquetas; el rendimiento en castellano no esta documentado.
- Longitud de contexto no especificada, lo que impide planificar cargas de contexto largo.
- Aunque la licencia es Apache 2.0, el modelo base Gemma 4 puede estar sujeto a los terminos de Google, por lo que conviene revisar la compatibilidad para uso comercial.
- Cero descargas y cero likes en el momento de la ficha: sin validacion comunitaria ni informes independientes de calidad.
- El recuento de parametros no esta verificado y el tamano del repo (16,0 GB) no permite inferir con seguridad la VRAM necesaria.
- No se documentan cuantizaciones oficiales ni soporte en motores de inferencia habituales (vLLM, llama.cpp, Ollama).

## Enlaces

- Hugging Face: https://huggingface.co/cortex-ai-acri/NOVA-Spark-7
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Checkpoint previo: https://huggingface.co/cortex-ai-nova/NOVA-Spark-7-998
