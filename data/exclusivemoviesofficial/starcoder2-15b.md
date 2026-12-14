# ExclusiveMoviesOfficial/starcoder2-15b

## Resumen

StarCoder2-15B es un modelo de lenguaje especializado en generacion y comprension de codigo, desarrollado originalmente por BigCode (colaboracion entre Hugging Face y ServiceNow) y distribuido en este repositorio por el usuario ExclusiveMoviesOfficial. Con 15.957.889.024 parametros, es el mayor de la familia StarCoder2 y esta disenado para tareas de autocompletado de codigo, generacion de funciones, reparacion de bugs y razonamiento sobre repositorios completos.

El modelo emplea una arquitectura transformer decoder-only con Grouped Query Attention (GQA), entrenada sobre The Stack v2, un corpus de codigo fuente multimillonario en tokens. Su ventana de contexto de 16.384 tokens permite manejar archivos y fragmentos de repositorio de tamano considerable, lo que lo hace util tanto en asistentes de IDE como en pipelines de generacion de codigo en produccion.

Su relevancia actual radica en que combina un rendimiento solido en benchmarks de codigo (HumanEval, CruxEval, RepoBench) con una licencia BigCode OpenRAIL-M que permite uso comercial bajo condiciones, y con compatibilidad con el ecosistema transformers y text-generation-inference. No obstante, el acceso al repositorio esta restringido (gated), lo que exige aceptar terminos en Hugging Face antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con Grouped Query Attention (GQA) |
| Parametros totales | 15.957.889.024 (~15,96 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (compatible con cuantizacion via transformers/GGUF en el ecosistema) |
| Idiomas soportados | no disponibles (orientado a lenguajes de programacion) |
| Licencia | bigcode-openrail-m |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

StarCoder2-15B es un transformer decoder-only con atencion causal y Grouped Query Attention, una variante que reduce el numero de cabezas KV para disminuir el coste de memoria en inferencia manteniendo la calidad. El modelo fue entrenado sobre The Stack v2, un corpus de codigo fuente de gran escala que incluye multiples lenguajes de programacion, con un proceso de entrenamiento que combina pretraining sobre codigo y datos de texto, seguido de etapas de ajuste supervisado y optimizacion por preferencias (DPO) para alinear las respuestas con instrucciones y tareas de codigo.

Entre las innovaciones tecnicas destacadas del modelo se encuentran el uso de GQA para eficiencia en inferencia, un tokenizer entrenado especificamente para codigo (con cobertura de identificadores y sintaxis de multiples lenguajes) y una ventana de contexto de 16.384 tokens que permite razonar sobre archivos completos. El modelo esta preparado para integracion con text-generation-inference y endpoints compatibles, lo que facilita su despliegue en infraestructuras de inferencia estandar.

## Capacidades

- Generacion de codigo en multiples lenguajes de programacion (Python, JavaScript, TypeScript, Java, C++, Go, Rust, entre otros).
- Autocompletado de codigo a nivel de linea, funcion y archivo.
- Razonamiento sobre fragmentos de repositorio y contexto largo gracias a sus 16.384 tokens.
- Reparacion de codigo y correccion de errores sintacticos o logicos.
- Resolucion de problemas matematicos expresados como codigo (evaluado en GSM8K con enfoque PAL).
- Generacion de documentacion y explicaciones de codigo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues de lenguaje natural: no disponibles.
- Modo de razonamiento explicito (thinking mode): no disponible.

## Casos de uso

- Autocompletado en IDE: el modelo puede integrarse en editores mediante text-generation-inference para sugerir lineas y bloques de codigo en tiempo real, aprovechando su contexto de 16.384 tokens para considerar el archivo completo y no solo la linea actual.
- Generacion de funciones a partir de docstrings: dado un comentario o firma de funcion, el modelo produce implementaciones completas, util para scaffolding rapido en proyectos nuevos.
- Reparacion automatica de codigo en CI/CD: el modelo puede analizar fragmentos fallidos y proponer parches, integrándose en pipelines que detectan errores de compilacion o tests fallidos y solicitan una correccion.
- Razonamiento sobre repositorios: con contexto largo, permite responder preguntas sobre la estructura y dependencias de un modulo, facilitando tareas de onboarding y revision de codigo.
- Generacion de tests unitarios: el modelo puede producir casos de prueba a partir de una funcion dada, reduciendo el esfuerzo manual en cobertura de tests.
- Traduccion entre lenguajes de programacion: util para migraciones parciales de codigo entre lenguajes con sintaxis similar, como Python a JavaScript o Java a C#.
- Asistencia en analisis de datos: el modelo puede generar scripts de pandas, numpy o SQL a partir de descripciones en lenguaje natural, adecuado para equipos de analitica.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| CruxEval-I | pass@1 | 48,1 |
| DS-1000 | pass@1 | 33,8 |
| GSM8K (PAL) | accuracy | 65,1 |
| HumanEval+ | pass@1 | 37,8 |
| HumanEval | pass@1 | 46,3 |
| RepoBench-v1.1 | edit-similarity | 74,08 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 32 GB solo para pesos, mas overhead de activaciones y cache KV, lo que situa el requisito practico en torno a 40-48 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 16 GB para pesos, con overhead adicional.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 8-10 GB para pesos, con overhead adicional.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S, o multiples RTX 4090 (24 GB) en configuracion tensor-parallel.
- Cabe en GPU de consumo: si, en cuantizacion de 4 bits en una RTX 4090 (24 GB) o RTX 3090 (24 GB); en FP16 requiere multiples GPU de consumo o GPU profesional.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp (via conversion a GGUF), Ollama (via GGUF).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StarCoder2-15B | ~15,96 B | 16.384 | 46,3 | bigcode-openrail-m | Gated en HF |
| CodeLlama-13B | 13 B | 16.384 | no disponible en esta ficha | Llama 2 custom | Abierto con aceptacion |
| DeepSeek-Coder-33B | 33 B | 16.384 | no disponible en esta ficha | DeepSeek license | Abierto |
| Qwen2.5-Coder-14B | 14 B | 32.768 | no disponible en esta ficha | Apache 2.0 | Abierto |

Los datos de HumanEval de los modelos comparables no se han incluido porque no forman parte de la informacion proporcionada; se recomienda consultar sus fichas oficiales para una comparacion numerica rigurosa.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Licencia BigCode OpenRAIL-M: permite uso comercial pero impone restricciones de uso (prohibicion de usos daninos, obligacion de incluir avisos de licencia y restricciones de despliegue). Revisar los terminos completos antes de produccion.
- Riesgo de alucinacion: como todo modelo generativo, puede producir APIs, funciones o imports inexistentes; validar siempre el codigo generado con tests.
- Sesgos: el modelo puede reflejar sesgos presentes en el corpus de codigo de The Stack v2, incluyendo estilos de programacion dominantes y posibles sesgos de representacion.
- Limitaciones de idioma: la informacion sobre idiomas naturales soportados no esta disponible; el modelo esta optimizado para codigo, no para conversacion general.
- Contexto limitado a 16.384 tokens: repositorios grandes deben dividirse en fragmentos, lo que puede perder dependencias entre archivos.
- Resultados de benchmarks no verificados: los valores declarados por el autor no estan marcados como verificados.
- Repositorio de terceros: el modelo se distribuye bajo el usuario ExclusiveMoviesOfficial, no bajo el repositorio oficial de BigCode; conviene contrastar la procedencia de los pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/starcoder2-15b
- Paper StarCoder2: https://arxiv.org/abs/2402.19173
- Paper The Stack: https://arxiv.org/abs/2305.13245
- Paper Grouped Query Attention: https://arxiv.org/abs/2305.13245
- Paper FlashAttention: https://arxiv.org/abs/2205.14135
- Paper RoPE: https://arxiv.org/abs/2004.05150
- Paper Efficiently Scaling Transformer Inference: https://arxiv.org/abs/2207.14255
- Dataset The Stack v2: https://huggingface.co/datasets/bigcode/the-stack-v2-train
- Licencia BigCode OpenRAIL-M: https://huggingface.co/spaces/bigcode/bigcode-model-licenses
