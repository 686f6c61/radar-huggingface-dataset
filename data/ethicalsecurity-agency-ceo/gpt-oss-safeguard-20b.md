# EthicalSecurity-Agency-ceo/gpt-oss-safeguard-20b

## Resumen
`gpt-oss-safeguard-20b` es un modelo de razonamiento para tareas de seguridad derivado por ajuste fino (*finetune*) de `openai/gpt-oss-20b`. La model card lo publica como socio del ecosistema de seguridad, si bien el repositorio indexado en Hugging Face pertenece a la cuenta `EthicalSecurity-Agency-ceo`, que redistribuye los pesos bajo licencia Apache 2.0. El modelo está orientado a clasificar contenido según políticas de seguridad redactadas por el usuario, etiquetado de contenido en línea y fuera de línea, y filtrado de entradas y salidas de otros LLM.

Su relevancia radica en que aplica una política escrita en lenguaje natural (enfoque *bring your own policy*) en lugar de depender de taxonomías fijas: el desarrollador describe los criterios y el modelo razona sobre ellos. Según la model card, cuenta con 21 000 millones de parámetros totales y 3 600 millones activos, lo que permite inferencia en GPU con 16 GB de VRAM. Está entrenado sobre el formato de respuesta `harmony` y únicamente funciona correctamente si se usa dicho formato.

La model card indica que el esfuerzo de razonamiento es configurable (bajo, medio, alto) y que la licencia Apache 2.0 es permisiva, sin restricciones de *copyleft* para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), formato de respuesta `harmony` obligatorio |
| Parametros totales | 21 000 millones (dato de la model card) |
| Parametros activos | 3 600 millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 nativo (tag `mxfp4`), 8 bits (tag `8-bit`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 13,8 GB); tag de soporte `vllm` |

## Arquitectura y entrenamiento
El modelo parte de `openai/gpt-oss-20b`, un transformer *Mixture of Experts* de 21 000 millones de parámetros totales con 3 600 millones activos, y se ajusta (*base_model_relation: finetune*) para razonamiento sobre seguridad. El punto de partida es un modelo de propósito general; el ajuste lo especializa en evaluar contenido frente a una política suministrada por el usuario y en producir una decisión razonada, con acceso completo a la cadena de razonamiento.

La model card indica que el entrenamiento se realizó sobre el formato `harmony` (repositorio `openai/harmony`), y advierte que el modelo no funciona correctamente si se usa otro formato. No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF, DPO u otras técnicas de alineación posteriores al ajuste. El punto de precisión nativa indicado por los tags es MXFP4, con soporte declarado para cuantización a 8 bits.

## Capacidades
- Clasificación de contenido textual según una política de seguridad redactada por el usuario (*bring your own policy*), con generalización entre productos y casos de uso sin ingeniería adicional.
- Filtrado de entradas y salidas de otros modelos de lenguaje.
- Etiquetado de contenido en línea y etiquetado fuera de línea para equipos de confianza y seguridad.
- Tareas base de seguridad más allá de la clasificación, según la model card («a suite of foundational safety tasks»).
- Razonamiento explícito y accesible: el modelo expone su proceso de razonamiento para depuración y auditoría de decisiones de política; el CoT en bruto está orientado a desarrolladores y profesionales de seguridad.
- Esfuerzo de razonamiento configurable en tres niveles (bajo, medio, alto) para ajustar latencia y calidad.
- Uso compatible con `transformers` y `vllm`; los tags del repositorio indican `endpoints_compatible`.
- No se documentan en la información disponible capacidades de visión, audio, multimodalidad, *tool calling* ni uso como agente.

## Casos de uso
- Moderación de contenido generado por usuarios: el modelo recibe las normas de la comunidad en el *prompt* y devuelve una clasificación razonada por publicación; es adecuado porque permite cambiar la política sin reentrenar.
- Filtrado de entradas y salidas de un LLM en producción: situado como barrera entre el usuario y el modelo principal, clasifica la petición y la respuesta según la política de la organización y registra el razonamiento para auditoría.
- Etiquetado fuera de línea de grandes corpus: procesa lotes de documentos o comentarios con el nivel de razonamiento bajo o medio para optimizar coste y throughput, generando etiquetas con justificación auditable.
- Sistemas de denuncia y triaje en plataformas: ordena las denuncias por gravedad siguiendo la política interna y aporta la cadena de razonamiento al equipo humano que revisa los casos.
- Cumplimiento y revisión de contenidos en medios y editorial: evalúa textos contra normas regulatorias o editoriales propias, con trazabilidad de la decisión para revisiones posteriores.
- Integración en pipelines de despliegue de 16 GB de VRAM: al caber en una GPU consumer de ese tamaño, sirve como servicio de moderación dentro del mismo entorno de inferencia que otros servicios de la organización.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Inferencia en GPU con 16 GB de VRAM, según la model card, gracias a su precisión nativa MXFP4 y a los 3 600 millones de parámetros activos.
- Cabe en GPU de consumo como la RTX 4080 de 16 GB o la RTX 4090 de 24 GB; no se detallan requisitos para modelos inferiores.
- Despliegue recomendado con vLLM (tag explícito del repositorio) o `transformers` (librería declarada); no se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Tamaño del repositorio de pesos: 13,8 GB (safetensors).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-safeguard-20b | 21 B totales, 3,6 B activos | no disponible | no disponible | Apache 2.0 | Hugging Face (repo redistribuido) |
| gpt-oss-safeguard-120b | 117 B totales, 5,1 B activos | no disponible | no disponible | no disponible en la información | Hugging Face (`openai/gpt-oss-safeguard-120b`) |
| openai/gpt-oss-20b | 21 B totales (según fuente) | no disponible | no disponible | no disponible en la información | Hugging Face (`openai/gpt-oss-20b`) |

No hay datos de rendimiento comparativos en la información disponible.

## Limitaciones y advertencias
- El modelo solo funciona correctamente con el formato `harmony`; cualquier otro formato de mensajes provoca resultados incorrectos.
- La cadena de razonamiento en bruto está destinada a desarrolladores y profesionales de seguridad; la model card desaconseja exponerla a usuarios generales o a casos de uso ajenos a la seguridad.
- El modelo está concebido para casos de uso de seguridad; para otras aplicaciones la model card recomienda los modelos `gpt-oss`.
- No se dispone de información sobre idiomas soportados, longitud de contexto ni sesgos conocidos.
- Riesgo de alucinación y de clasificaciones incorrectas no cuantificado en la información disponible.
- La licencia Apache 2.0 permite uso comercial sin restricciones de *copyleft*, pero no se detallan cláusulas adicionales del repositorio redistribuido.
- El repositorio pertenece a la cuenta `EthicalSecurity-Agency-ceo`, no a la cuenta oficial `openai`; conviene verificar la procedencia de los pesos antes de usarlos en producción.

## Enlaces
- Hugging Face: https://huggingface.co/EthicalSecurity-Agency-ceo/gpt-oss-safeguard-20b
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelo de mayor tamaño: https://huggingface.co/openai/gpt-oss-safeguard-120b
- Space de demo: https://huggingface.co/spaces/openai/gpt-oss-safeguard-20b
- Guía de prompting: https://cookbook.openai.com/articles/gpt-oss-safeguard-guide
- Cookbook de gpt-oss: https://cookbook.openai.com/topic/gpt-oss
- Paper (model card): https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss-safeguard/
- Repositorio del formato harmony: https://github.com/openai/harmony
- Repositorio gpt-oss-safeguard: https://github.com/openai/gpt-oss-safeguard
- Comunidad ROOST: http://roost.tools/
- Repositorio ROOST de modelos abiertos: https://github.com/roostorg/open-models
