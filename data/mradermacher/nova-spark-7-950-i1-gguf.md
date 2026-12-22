# mradermacher/NOVA-Spark-7-950-i1-GGUF

## Resumen

NOVA-Spark-7-950-i1-GGUF es la version cuantizada en formato GGUF del modelo NOVA-Spark-7-950, publicado por el usuario mradermacher a partir del checkpoint original de cortex-ai-nova. Se trata de un modelo de aproximadamente 7.518 millones de parametros, derivado de la familia Gemma 4 (etiquetas gemma4/gemma-4) y sometido a fine-tuning y continued training sobre un corpus muy amplio de datasets orientados a razonamiento, codigo, agentes, matematicas, ciencia, escritura creativa y roleplay.

El modelo destaca por su enfoque marcadamente agentico: los datasets de entrenamiento incluyen trazas de function calling, uso de terminal, desarrollo web, SQL, analisis de datos y trayectorias de SWE-bench, lo que sugiere una especializacion en tareas de ingenieria de software y automatizacion. Ademas, incorpora datos en kazajo y ruso, aunque la model card declara oficialmente solo el ingles como idioma.

Esta ficha cubre la variante i1-GGUF con cuantizacion basada en imatrix, pensada para despliegue local en hardware de consumo y servidores con llama.cpp u Ollama. El modelo se distribuye bajo licencia Apache 2.0 y es experimental segun sus propias etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4, segun etiquetas gemma4/gemma-4) |
| Parametros totales | 7.518.069.290 (~7,5 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (tambien existe repositorio estatico con cuantizaciones no-i1) |
| Idiomas soportados | en (declarado); etiquetas mencionan kazakh, russian, english |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (los pesos originales del modelo base estan en formato Hugging Face/transformers) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer derivado de Gemma 4, segun las etiquetas del repositorio (gemma4, gemma-4). No se dispone de informacion detallada sobre el numero de capas, dimensiones de atencion, mecanismos de atencion (por ejemplo, atencion lineal o ventana deslizante) ni sobre si se aplicaron tecnicas de decodificacion especulativa. El modelo base es cortex-ai-nova/NOVA-Spark-7-950, un checkpoint fusionado (merged) resultado de fine-tuning y continued training.

El entrenamiento combina decenas de datasets publicos y sinteticos orientados a razonamiento (OpenR1-Math-220k, NuminaMath-CoT, OpenMathReasoning, GSM8K), function calling y agentes (Salesforce/xlam-function-calling-60k, glaiveai/glaive-function-calling-v2, NousResearch/hermes-function-calling-v1, nvidia/Nemotron-SFT-Agentic-v2, Nemotron-Terminal-Corpus), trayectorias de codigo (SWE-smith-trajectories, mini-coder-trajs-400k, AgentTrove), desarrollo frontend (Next.js-Dataset, shadcn-sft-dataset), SQL y tablas (gretelai/synthetic_text_to_sql, TableInstruct), ciencia (MegaScience, camel-ai/physics, chemistry, biology), escritura creativa y roleplay (OpusStories, WritingPrompts, gpt_roleplay_realm), y datos en kazajo y ruso (kazakh-instruction-v2, kazparc, ru-instruct, Helio-Reasoning-50K-RU). No se especifica el numero total de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con trazas de pensamiento entrenadas sobre datasets de tipo CoT.
- Codigo y depuracion: entrenado con trazas de coding y debugging, incluyendo desarrollo frontend (Next.js, shadcn) y JavaScript.
- Matematicas y ciencia: datasets de matematicas (NuminaMath, OpenMathReasoning) y de fisica, quimica y biologia.
- Tool calling y function calling: datasets especificos de function calling y agentes, con soporte para uso de herramientas.
- Capacidades agenticas: trayectorias de terminal, SWE-bench y agentes multi-paso.
- SQL y analisis de datos: generacion de texto a SQL y comprension de tablas.
- Escritura creativa y roleplay: datasets de historias, prompts creativos y conversaciones multi-turno.
- Capacidades multilingues: etiquetas indican kazajo, ruso e ingles; la model card declara oficialmente solo ingles.
- Vision: la model card de mradermacher indica que el modelo es de vision y que los ficheros mmproj, si existen, estan en el repositorio estatico.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto conversacional; su entrenamiento en roleplay y chat multi-turno lo hace adecuado para dialogos de soporte, aunque la longitud de contexto no esta documentada.
- Generacion de codigo en produccion: gracias al entrenamiento en trayectorias de codigo y debugging, puede integrarse en pipelines de CI/CD para sugerir parches o explicar errores; el soporte de function calling facilita la integracion con herramientas.
- Agentes autonomos de terminal: los datasets de Nemotron-Terminal-Corpus y SWE-smith-trajectories permiten usarlo como agente que ejecuta comandos, interpreta salidas y encadena pasos.
- Asistente de desarrollo frontend: entrenado con Next.js-Dataset y shadcn-sft-dataset, puede generar componentes y paginas web en React/Next.js.
- Analisis de datos y SQL: con datasets de text-to-SQL y TableInstruct, puede traducir preguntas en lenguaje natural a consultas SQL y razonar sobre tablas.
- Tutoria educativa en matematicas y ciencia: los datasets de OpenMathReasoning y MegaScience lo hacen util para resolver problemas paso a paso en entornos educativos.
- Escritura creativa y generacion de historias: los datasets de OpusStories y WritingPrompts permiten generar narrativa y roleplay.
- Despliegue local en estaciones de trabajo: al estar disponible en GGUF con cuantizaciones desde IQ1 hasta Q6, puede ejecutarse en equipos sin GPU dedicada o con GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,4-3,9 GB con cuantizaciones IQ1/IQ2, 4-5 GB con Q3/IQ3, 5-6 GB con Q4/IQ4, 6-7 GB con Q5, y 7-8 GB con Q6, segun los tamanos de fichero publicados (3,4 GB para IQ1_S hasta el rango de Q6_K).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090) para cuantizaciones Q4-Q6; A100 o H100 no son necesarias para un modelo de 7,5 B, pero permiten mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB de VRAM usando cuantizaciones IQ3/IQ4; con 4 GB solo caben cuantizaciones IQ1/IQ2 de baja calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base puede servirse con vLLM o TGI en formato transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NOVA-Spark-7-950 (i1-GGUF) | ~7,5 B | no disponible | Apache 2.0 | GGUF | Especializado en agentes, codigo, matematicas y multilingue (kazajo/ruso) |
| Gemma 4 (familia base) | no disponible | no disponible | no disponible | transformers | Arquitectura de referencia segun etiquetas |
| Modelos de 7-8 B de proposito general | ~7-8 B | variable | variable | GGUF/safetensors | No disponible comparativa concreta en la informacion proporcionada |

No se dispone de datos de benchmarks ni de comparativas oficiales con modelos equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta etiquetado como experimental por su autor; no se garantiza estabilidad en produccion.
- La model card declara solo ingles como idioma oficial, aunque el entrenamiento incluya kazajo y ruso; el rendimiento en esos idiomas no esta verificado.
- La longitud de contexto no esta documentada, lo que impide planificar tareas de contexto largo con garantias.
- Riesgo de alucinacion inherente a modelos de 7,5 B entrenados sobre datasets sinteticos y destilados; se recomienda validacion en tareas criticas.
- Las cuantizaciones IQ1 e IQ2 sacrifican calidad de forma notable; para produccion se recomienda Q4_K_M o superior.
- No se han publicado evaluaciones de sesgos ni de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets de entrenamiento pueden tener condiciones adicionales no detalladas.
- El repositorio ocupa 111,7 GB en total por incluir multiples cuantizaciones; conviene descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/NOVA-Spark-7-950-i1-GGUF
- Modelo base: https://huggingface.co/cortex-ai-nova/NOVA-Spark-7-950
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/NOVA-Spark-7-950-GGUF
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#NOVA-Spark-7-950-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
