# mradermacher/Evaryx-Vortex-Coder-7B-i1-GGUF

## Resumen

Evaryx-Vortex-Coder-7B-i1-GGUF es la version cuantizada en formato GGUF del modelo Evaryx-Vortex-Coder-7B, desarrollado por EvaryxTechnologies y cuantizado por mradermacher mediante el metodo imatrix (i1). Se trata de un modelo de 7.615.616.512 parametros (~7,6B) orientado a programacion, ingenieria de software, function calling, uso de herramientas y agentes de IA, con enfasis en desarrollo full-stack e integracion con herramientas como Cline.

El modelo base esta etiquetado como derivado de la familia Qwen2.5-Coder y fue entrenado con tecnicas de Unsloth, lo que lo situa en la categoria de modelos de codigo de ~7B parametros con licencia Apache 2.0, apto para uso comercial. Su relevancia actual radica en que ofrece una alternativa abierta y ligera para flujos agenticos de programacion que puede ejecutarse en hardware de consumo gracias a las multiples cuantizaciones disponibles (desde IQ1_S de 2,0 GB hasta Q6_K de 6,4 GB).

La ficha se centra en la variante i1-GGUF publicada por mradermacher, que incluye 26 cuantizaciones distintas mas el fichero imatrix para generar cuantizaciones propias, con un repositorio de 89,0 GB y 5.193 descargas registradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen2.5-Coder, segun etiquetas del modelo) |
| Parametros totales | 7.615.616.512 (~7,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | Ingles (segun campo `language: en` de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base esta en formato transformers/safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base pertenece a la familia Qwen2.5-Coder, lo que implica una arquitectura transformer decoder-only con atencion por ventanas deslizantes y RoPE, aunque la model card no detalla la configuracion exacta de capas, cabezas de atencion ni dimensiones ocultas. El modelo fue entrenado con Unsloth, framework de optimizacion de entrenamiento que reduce el uso de memoria y acelera el fine-tuning, lo que sugiere que Evaryx-Vortex-Coder-7B es un fine-tune del modelo Qwen2.5-Coder-7B orientado a tareas de programacion y agentes.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT especificas. Las cuantizaciones i1 de mradermacher emplean el metodo imatrix (importance matrix) con pesos ponderados, que mejora la calidad de las cuantizaciones de baja precision respecto a las cuantizaciones estaticas tradicionales; el repositorio incluye tambien el fichero imatrix (0,1 GB) para que los usuarios puedan generar sus propias cuantizaciones.

## Capacidades

- Generacion de codigo en multiples lenguajes, orientada a desarrollo full-stack (etiquetas `coding`, `full-stack`, `software-engineering`).
- Razonamiento sobre codigo y resolucion de problemas de ingenieria de software.
- Function calling y tool use: el modelo esta disenado para invocar herramientas externas y APIs (etiquetas `function-calling`, `tool-use`).
- Soporte de agentes de IA y razonamiento multi-paso (etiqueta `ai-agents`).
- Integracion con Cline, el asistente de programacion para VS Code (etiqueta `cline`).
- Compatibilidad con Ollama y endpoints compatibles (etiquetas `ollama`, `endpoints_compatible`).
- Capacidad conversacional (etiqueta `conversational`).
- Capacidades multilingues: no disponible; la model card solo declara ingles.

## Casos de uso

- Asistente de programacion en IDE: el modelo puede integrarse en Cline o extensiones similares para autocompletar, refactorizar y explicar codigo dentro de un flujo de trabajo de desarrollo, aprovechando su entrenamiento especifico en tareas de software engineering.
- Agentes autonomos de resolucion de tareas: gracias al soporte de function calling y tool use, el modelo puede orquestar llamadas a herramientas (ejecucion de tests, consultas a APIs, edicion de ficheros) en pipelines multi-paso.
- Generacion de codigo full-stack: la etiqueta `full-stack` indica que el modelo puede generar fragmentos de frontend y backend, util para prototipado rapido de aplicaciones web.
- Automatizacion de revision de codigo: el modelo puede analizar diffs y sugerir correcciones o mejoras en un pipeline de CI/CD, con la ventaja de que las cuantizaciones Q4_K_M (4,8 GB) caben en GPUs de consumo.
- Despliegue local con Ollama: al estar disponible en formato GGUF y etiquetado para Ollama, el modelo puede ejecutarse en estaciones de trabajo sin GPU dedicada o con GPUs modestas, lo que facilita entornos de desarrollo privados sin enviar codigo a servicios en la nube.
- Chat tecnico de soporte a desarrolladores: el modelo puede responder preguntas sobre APIs, frameworks y errores de compilacion en conversaciones multi-turno, con la salvedad de que solo se declara soporte de ingles.
- Generacion de tests unitarios: el modelo puede producir casos de prueba a partir de funciones o especificaciones, integrable en flujos de desarrollo guiados por tests.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano del fichero GGUF, que incluye pesos pero no el overhead de contexto y KV cache):
  - i1-IQ1_S: 2,0 GB (calidad muy baja, solo para entornos muy limitados).
  - i1-IQ2_M: 2,9 GB.
  - i1-IQ3_S: 3,6 GB.
  - i1-IQ4_XS: 4,3 GB.
  - i1-Q4_K_M: 4,8 GB (recomendada por el cuantizador como rapida y de buena calidad).
  - i1-Q5_K_M: 5,5 GB.
  - i1-Q6_K: 6,4 GB (practicamente equivalente a Q6_K estatico).
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano de las cuantizaciones, las versiones Q4_K_M y Q5_K_M caben en GPUs de consumo con 8 GB o mas de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070), y las versiones Q6_K en GPUs de 8-12 GB. Para despliegues de mayor throughput se requeririan GPUs profesionales (A100, H100), pero no hay datos especificos de rendimiento.
- Cabe en GPU de consumo: si, en cuantizaciones Q4_K_M o inferiores con GPUs de 8 GB o mas; las cuantizaciones IQ1/IQ2 permiten incluso GPUs de 4 GB.
- Opciones de despliegue: llama.cpp, Ollama (etiqueta explicita), y cualquier runtime compatible con GGUF (LM Studio, koboldcpp, text-generation-webui). El modelo base puede desplegarse con transformers, vLLM o TGI si se usa el formato original.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Evaryx-Vortex-Coder-7B-i1-GGUF | ~7,6B | No disponible | Apache 2.0 | GGUF (26 cuantizaciones) | Fine-tune de Qwen2.5-Coder orientado a agentes y Cline |
| Qwen2.5-Coder-7B | ~7,6B | 32.768 tokens (segun documentacion publica de Qwen) | Apache 2.0 | Safetensors, GGUF | Modelo base de la familia; no especializado en agentes |
| DeepSeek-Coder-V2-Lite | ~16B (MoE, 2,4B activos) | 128K (segun documentacion publica) | Licencia propia de DeepSeek | Safetensors, GGUF | Mayor contexto y arquitectura MoE, pero licencia mas restrictiva |
| CodeLlama-7B | ~7B | 16K (segun documentacion publica) | Licencia propia de Llama | Safetensors, GGUF | Modelo de codigo de Meta, con restricciones de uso comercial |

Nota: los datos de contexto y licencia de los modelos comparables provienen de documentacion publica general y no de la informacion proporcionada en esta busqueda; se incluyen solo como referencia orientativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al ser un fine-tune de Qwen2.5-Coder, hereda los sesgos del modelo base, pero no se documentan sesgos especificos.
- Riesgo de alucinacion: presente en cualquier modelo de lenguaje; en tareas de codigo puede generar APIs o funciones inexistentes. No hay evaluaciones publicadas que cuantifiquen este riesgo.
- Limitaciones de contexto: la longitud de contexto no se especifica en la model card; no debe asumirse un contexto largo sin verificar la configuracion del modelo base.
- Limitaciones de idioma: la model card solo declara ingles (`language: en`); el rendimiento en castellano no esta garantizado ni evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, al derivar de Qwen2.5-Coder, conviene verificar que se cumplen las condiciones de la licencia del modelo base (tambien Apache 2.0).
- Caveats para produccion: las cuantizaciones de muy baja precision (IQ1_S, IQ1_M, Q2_K_S) degradan notablemente la calidad; el propio cuantizador las etiqueta como "for the desperate" o "very low quality". Para produccion se recomienda Q4_K_M o superior. El repositorio ocupa 89,0 GB en total, por lo que conviene descargar solo la cuantizacion necesaria.
- El modelo esta etiquetado como `unsloth`, lo que sugiere fine-tuning con dicho framework; no hay informacion sobre el dataset de ajuste ni sobre evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face (cuantizaciones i1-GGUF): https://huggingface.co/mradermacher/Evaryx-Vortex-Coder-7B-i1-GGUF
- Modelo base: https://huggingface.co/EvaryxTechnologies/Evaryx-Vortex-Coder-7B
- Cuantizaciones estaticas (GGUF): https://huggingface.co/mradermacher/Evaryx-Vortex-Coder-7B-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Evaryx-Vortex-Coder-7B-i1-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
