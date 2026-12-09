# aigensciences/BioGravity-bilingual-Inst

## Resumen

BioGravity-bilingual-Inst es un modelo de lenguaje especializado en biomedicina, desarrollado por AIGEN Sciences, Inc. como un ajuste fino del modelo coreano Gravity-30B-A5B-Preview de Trillion Labs. Está diseñado para ofrecer explicaciones biomédicas, seguimiento de instrucciones y razonamiento asistido por herramientas dentro del entorno de agentes Biomni A1, un framework de investigación biomédica desarrollado por Stanford. El modelo emplea una arquitectura de mezcla de expertos dispersa (MoE) denominada `gravity_moe`, con atención multi-cabeza latente (MLA), y cuenta con 29.560 millones de parámetros totales, de los cuales aproximadamente 5.340 millones se activan por token.

La relevancia de este modelo radica en su enfoque bilingüe coreano-inglés aplicado a un dominio vertical exigente como es la biomedicina, combinado con un protocolo de agente específico que define tokens especiales para razonamiento, ejecución de código, observación de herramientas y respuesta final. Esto lo posiciona como una pieza pensada para pipelines de investigación donde el modelo debe interactuar con herramientas computacionales y datos biológicos, no solo generar texto.

Con una ventana de contexto configurada de 131.072 tokens y licencia Apache 2.0, el modelo se distribuye como un checkpoint fusionado completo en 24 shards de safetensors, junto con tokenizer, plantilla de chat y metadatos del protocolo A1. Su publicación está vinculada al programa surcoreano de modelos fundacionales especializados por dominio, financiado por el MSIT y administrado por NIPA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `GravityMoEForCausalLM` (`gravity_moe`), MoE dispersa con MLA |
| Parametros totales | 29.558.812.672 (29,56B) |
| Parametros activos | Aproximadamente 5,34B por token |
| Longitud de contexto | 131.072 tokens configurados |
| Tipos de cuantizacion | No disponible (entrenado en FP32, inferencia soportada en BF16) |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (24 shards), precision almacenada FP32 |

## Arquitectura y entrenamiento

El modelo se basa en `GravityMoEForCausalLM`, una arquitectura de mezcla de expertos dispersa con 52 capas y 64 expertos enrutados, de los cuales se seleccionan 8 por token. Incorpora atención multi-cabeza latente (MLA), un mecanismo que comprime las representaciones de clave y valor para reducir el coste de memoria del KV cache, algo especialmente relevante en contextos largos como los 131.072 tokens configurados. El checkpoint se distribuye fusionado, en precisión FP32 y dividido en 24 shards de safetensors, aunque la inferencia está pensada para ejecutarse en BF16.

El modelo parte de Gravity-30B-A5B-Preview y se ajusta mediante instrucciones para el dominio biomédico y para el protocolo de agente Biomni A1. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica más destacable es la integración de un protocolo de agente con tokens especiales dedicados (`execute`, `solution`, `observation` y las etiquetas think), que estructuran el bucle de razonamiento-acción-observación propio de los sistemas agénticos. La plantilla de chat abre por defecto un segmento think, y es posible desactivarlo pasando `enable_thinking=False`.

## Capacidades

- Generación de texto y explicaciones biomédicas en coreano e inglés.
- Razonamiento multi-paso estructurado mediante etiquetas think.
- Ejecución de código Python dentro del bucle de agente, delimitada por etiquetas execute.
- Recepción e interpretación de resultados de herramientas mediante etiquetas observation.
- Emisión de respuestas finales delimitadas por etiquetas solution.
- Soporte de tool calling y uso de herramientas a través del protocolo A1 de Biomni.
- Seguimiento de instrucciones conversacionales multi-turno.
- Capacidades bilingües coreano-inglés; otros idiomas no garantizados.
- Integración con el entorno Biomni A1 para investigación biomédica asistida.

## Casos de uso

- Asistencia a investigadores en biomedicina: el modelo puede explicar conceptos como la diferencia entre correlación y causalidad en estudios observacionales, generando respuestas en coreano o inglés según la consulta del usuario.
- Análisis de datos biológicos asistido por código: dentro de Biomni A1, el modelo genera fragmentos de Python en etiquetas execute para procesar datasets, y recibe los resultados como observaciones para continuar el razonamiento.
- Revisión de literatura científica: con 131.072 tokens de contexto configurado, puede ingerir múltiples artículos o extractos largos y sintetizar hallazgos, aunque la model card advierte que el rendimiento a esa longitud no está validado.
- Soporte a pipelines de investigación reproducibles: el protocolo A1 con tokens dedicados permite registrar y auditar cada paso de razonamiento, acción y observación, facilitando la trazabilidad en entornos de laboratorio.
- Formación y divulgación científica en coreano: el modelo está optimizado para explicar conceptos biomédicos en coreano, lo que lo hace útil para materiales educativos dirigidos a ese mercado.
- Prototipado de agentes biomédicos: sirve como base para construir asistentes que combinen razonamiento con ejecución de herramientas computacionales, aprovechando la plantilla de chat y el manifiesto de protocolo incluidos.
- Evaluación comparativa de modelos de dominio: su resultado reportado en Biomni Eval1 (55,1% con harness) permite usarlo como referencia en experimentos de evaluación de agentes biomédicos.

## Benchmarks y rendimiento

| Modelo | Harness de evaluacion | Precision |
|---|---|---:|
| BioGravity-bilingual-Inst | No aplicado | 39,72% |
| BioGravity-bilingual-Inst | Aplicado | 55,1% |

El único benchmark reportado es Biomni Eval1, del dataset `biomni/Eval1`. La diferencia entre ambas cifras refleja la dependencia del harness de evaluación, cuyo código y configuración están disponibles bajo petición a AIGEN Sciences. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 59 GB solo para los pesos, más memoria para el KV cache y el runtime.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU con `device_map="auto"`.
- No cabe en GPU de consumo convencionales (RTX 4090 de 24 GB, RTX 3090 de 24 GB) en BF16 sin cuantización, y la model card no documenta formatos cuantizados.
- Opciones de despliegue: Transformers 4.57.6 con `trust_remote_code=True`, `accelerate` y `attn_implementation="eager"`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- El contexto de 131.072 tokens incrementa notablemente los requisitos de memoria del KV cache; la model card advierte que el límite configurado no implica rendimiento validado a esa longitud.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| BioGravity-bilingual-Inst | 29,56B / ~5,34B | 131.072 | Apache 2.0 | Biomédico bilingüe ko-en con agente Biomni |
| Gravity-30B-A5B-Preview | 30B / ~5B (familia) | No disponible | No disponible | Modelo base generalista coreano |
| Lunit L1-30B-A5B | 30B / ~5B (familia) | No disponible | No disponible | Modelo biomédico del consorcio Gravity |

La comparativa se limita a los modelos de la misma familia Gravity mencionados en la información disponible. No se dispone de datos de benchmarks comparables entre estos modelos ni de alternativas externas de la misma categoría con cifras verificables.

## Limitaciones y advertencias

- Uso previsto para investigación; el modelo está diseñado para operar en el entorno Biomni A1 y su rendimiento fuera de él puede degradarse.
- Puede generar errores factuales en explicaciones y referencias; requiere verificación por expertos antes de usar los resultados.
- El conocimiento se limita a la fecha de corte de los datos de entrenamiento; la literatura posterior debe recuperarse y verificarse por separado.
- Rendimiento no garantizado en idiomas distintos del coreano y el inglés.
- El resultado de 55,1% en Biomni Eval1 depende del harness de evaluación, disponible solo bajo petición, lo que dificulta la reproducibilidad independiente.
- La ventana de 131.072 tokens es un límite configurado, no una garantía de calidad a esa longitud.
- No se documentan sesgos específicos ni procesos de alineación (RLHF/DPO) en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero las limitaciones de precisión factual y la dependencia del entorno A1 deben tenerse en cuenta en producción.
- Es necesario preservar los seis tokens especiales de acción/observación y mantener juntos tokenizer, plantilla de chat y `protocol_manifest.json` durante el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aigensciences/BioGravity-bilingual-Inst
- Modelo base: https://huggingface.co/trillionlabs/Gravity-30B-A5B-Preview
- Organización AIGEN Sciences: https://huggingface.co/aigensciences
- Repositorio Biomni: https://github.com/snap-stanford/Biomni
- Instrucciones de instalación de Biomni: https://github.com/snap-stanford/Biomni#installation
- Dataset de evaluación Biomni Eval1: https://huggingface.co/datasets/biomni/Eval1
- Model card de Lunit L1-30B-A5B: https://huggingface.co/learning-unit/L1-30B-A5B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
