# bharath17an-creator/adaption_edgeguard_threat_analysis

## Resumen

`adaption_edgeguard_threat_analysis` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `mistralai/Mixtral-8x7B-Instruct-v0.1`, un transformer de tipo mezcla de expertos (MoE) con 46.700 millones de parametros totales y 12.900 millones activos por token. El adaptador ha sido generado por el usuario bharath17an-creator mediante la plataforma AutoScientist de Adaption Labs, que automatiza el ajuste supervisado (SFT) sobre datasets de dominio especifico. El objetivo declarado es especializar el modelo base en analisis de amenazas en el contexto de seguridad perimetral ("edgeguard"), aunque la composicion real del dataset de entrenamiento es mayoritariamente generica de tecnologia.

El adaptador se entrena sobre 18.994 filas en formato chat con una distribucion de dominios en la que tecnologia representa el 54%, gobernanza el 12%, codigo el 10% y ciencia el 8%, entre otros. Solo se ajustan las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) con rango LoRA 64 y alpha 128 durante 3 epocas. El resultado es un adaptador de aproximadamente 0,2 GB que debe combinarse con el modelo base de ~93 GB en precision completa para su uso.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un ejemplo de adaptador de bajo rango generado de forma automatizada, con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado y con licencia "other" sin especificar. Resulta util como referencia de como se estructura un adaptador PEFT sobre Mixtral y de las limitaciones de los flujos de entrenamiento automatizados cuando el dataset no esta alineado con el dominio declarado en el nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Mixtral-8x7B-Instruct-v0.1 |
| Parametros totales | 46,7B (modelo base); adaptador ~0,2 GB en safetensors |
| Parametros activos | 12,9B (modelo base MoE, 8 expertos, top-2) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Mixtral-8x7B-Instruct-v0.1) |
| Tipos de cuantizacion | No disponible en la model card; el modelo base admite GPTQ, AWQ, GGUF y bitsandbytes |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | other (sin especificar; hereda las restricciones de Mixtral, Apache 2.0 en el base) |
| Formato de pesos | safetensors (adaptador PEFT); requiere el base en safetensors |
| Libreria | peft |
| Rango LoRA | 64 |
| Alpha LoRA | 128 |
| Dropout LoRA | 0,05 |
| Modulos entrenados | q_proj, k_proj, v_proj, o_proj |
| Epocas | 3 |
| Learning rate | 1,5e-4 |
| Scheduler | cosine, 0,5 ciclos |
| Dataset de entrenamiento | 18.994 filas, formato chat |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Mixtral-8x7B-Instruct-v0.1, un transformer decoder-only con arquitectura de mezcla de expertos (MoE) de 8 expertos y enrutamiento top-2 por token, lo que resulta en 46,7B parametros totales y 12,9B activos. El entrenamiento se realizo con SFT (supervised fine-tuning) en formato chat, con `train_on_inputs=false`, lo que significa que la perdida se calcula solo sobre las respuestas del asistente. Se ajustaron exclusivamente las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) con rango 64, alpha 128 y dropout 0,05, durante 3 epocas con learning rate 1,5e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,05 y weight decay 0,05. El batch size se fijo a "max" segun la configuracion de AutoScientist.

El dataset contiene 18.994 filas con distribucion por dominio: tecnologia 54%, gobernanza 12%, codigo 10%, ciencia 8%, educacion academica 5%, analisis y visualizacion de datos 5%, how-to 2%, corporativo-empresarial 2%, redaccion-edicion-comunicacion 2% y lenguaje 1%. No se especifica el numero total de tokens ni la composicion exacta de las muestras. La evaluacion se realizo sobre un conjunto de test retenido in-distribution y un conjunto de test mas amplio de dominio especifico, reportando una win rate del 87% frente al modelo base unicamente en el dominio "technology". No se documentan innovaciones tecnicas adicionales ni el uso de RLHF o DPO; se trata de un SFT puro sobre adaptador LoRA.

## Capacidades

- Generacion de texto en ingles con el estilo y conocimiento del modelo base Mixtral-8x7B-Instruct.
- Razonamiento y respuesta a instrucciones en formato chat multi-turno.
- Generacion de codigo y explicaciones tecnicas, heredadas del base y reforzadas por el 10% de datos de codigo del dataset.
- Analisis de dominios tecnologicos y de gobernanza, con mejora reportada del 87% de win rate frente al base en tecnologia.
- Soporte de tool calling y function calling: no documentado en la model card, pero el modelo base Mixtral-8x7B-Instruct lo soporta de forma nativa.
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente para el adaptador; dependen del base.
- Capacidades multilingues: limitadas al ingles segun la model card, aunque el base soporta varios idiomas (fr, it, de, es).
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Analisis de amenazas en seguridad perimetral: el adaptador se presenta como especializado en "edgeguard threat analysis", por lo que puede emplearse para clasificar y resumir alertas de seguridad, aunque el dataset de entrenamiento no esta mayoritariamente compuesto por datos de seguridad, por lo que conviene validar su comportamiento real antes de usarlo en produccion.
- Asistencia tecnica en dominios de tecnologia e infraestructura: con el 54% de los datos de entrenamiento en tecnologia, el adaptador puede responder consultas tecnicas y generar documentacion operativa con mayor alineacion al dominio que el base.
- Generacion de codigo y revision de parches: el 10% de datos de codigo permite usar el adaptador para tareas de generacion y explicacion de codigo en pipelines de desarrollo, aunque sin garantias superiores al base fuera del dominio entrenado.
- Redaccion de informes de gobernanza y cumplimiento: el 12% de datos de gobernanza lo hace util para borradores de politicas, resumenes normativos y documentacion de cumplimiento en ingles.
- Analisis y visualizacion de datos: el 5% de datos de data-analysis-visualization permite generar descripciones de graficos, interpretaciones de resultados y guiones de analisis, siempre con validacion humana.
- Soporte educativo y academico: el 5% de datos de academic-education permite generar material didactico, resumenes y preguntas de evaluacion en ingles.
- Prototipado rapido de asistentes especializados: al ser un adaptador de 0,2 GB, se puede cargar y descargar rapidamente sobre el base para experimentar con distintos prompts y temperaturas sin reentrenar.

## Benchmarks y rendimiento

| Dominio | Win rate vs. modelo base |
|---|---|
| technology | 87% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada es la win rate del 87% en el dominio "technology" frente al modelo base, calculada sobre un conjunto de test retenido in-distribution y un test de dominio especifico. No se detalla el tamano de dichos conjuntos, el protocolo de evaluacion ni el intervalo de confianza.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base en precision completa (fp16/bf16): aproximadamente 93 GB, lo que requiere multiples GPU o una GPU con 80 GB y offload.
- VRAM estimada con cuantizacion 4-bit (GPTQ/AWQ/bitsandbytes): aproximadamente 26-30 GB, viable en una RTX 4090 (24 GB) solo con offload parcial o en una A100 40 GB.
- VRAM estimada con cuantizacion 8-bit: aproximadamente 47-50 GB, requiere A100 80 GB o H100 80 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB, 2x A100 40 GB, o configuraciones con offload en RTX 4090 / RTX 3090.
- No cabe en GPU de consumo de 24 GB sin cuantizacion agresiva y offload; el adaptador en si ocupa ~0,2 GB, pero el base domina el consumo.
- Opciones de despliegue: vLLM (soporta Mixtral con adaptadores LoRA), TGI, llama.cpp (requiere convertir el base a GGUF y aplicar el adaptador o fusionarlo), Ollama (solo si se fusiona y convierte previamente), transformers + PEFT (ruta documentada en la model card).
- Latencia y throughput: no disponibles en la informacion proporcionada. Dependen en gran medida del hardware y del backend elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| adaption_edgeguard_threat_analysis (este) | 46,7B totales / 12,9B activos (base) + LoRA | 32.768 | other | Hugging Face, 0 descargas | Adaptador LoRA especializado, sin benchmarks estandar |
| mistralai/Mixtral-8x7B-Instruct-v0.1 | 46,7B / 12,9B activos | 32.768 | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base; el adaptador se evalua contra el |
| mistralai/Mixtral-8x7B-v0.1 | 46,7B / 12,9B activos | 32.768 | Apache 2.0 | Hugging Face | Version base sin instrucciones |
| Qwen1.5-72B-Chat | 72B densos | 32.768 | Apache 2.0 (con condiciones) | Hugging Face | Alternativa densa de mayor tamano y contexto similar |

No se dispone de datos de rendimiento comparables del adaptador frente a alternativas, salvo la win rate del 87% en tecnologia frente a su propio base. Cualquier comparacion con otros modelos requeriria benchmarks estandar no publicados.

## Limitaciones y advertencias

- El adaptador se presenta como especializado en "edgeguard threat analysis", pero el dataset de entrenamiento es mayoritariamente de tecnologia generica (54%), no de seguridad; el nombre puede inducir a error sobre su especializacion real.
- Solo se ajustan las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`); las capas MLP y el enrutador de expertos no se modifican, lo que limita la profundidad de la especializacion.
- Idioma limitado al ingles segun la model card; el uso en castellano u otros idiomas no esta validado y puede degradar la calidad.
- Licencia "other" sin texto especifico en la model card: no queda claro si se permite uso comercial; hay que consultar los terminos del modelo base Mixtral (Apache 2.0) y de Adaption Labs por separado.
- Riesgo de alucinacion inherente al modelo base, no mitigado por el adaptador; no se reportan evaluaciones de factualidad.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion externa.
- No se documenta el protocolo de evaluacion (tamano de test, metricas, intervalos de confianza) de la win rate del 87%, por lo que la cifra debe tomarse con cautela.
- El adaptador requiere cargar el modelo base de ~93 GB en fp16, lo que limita su despliegue a infraestructura con GPU de gran memoria.
- No se especifican sesgos conocidos ni evaluaciones de seguridad del adaptador.
- La fecha de creacion (2026-12-10) es futura respecto a la fecha habitual de consulta; conviene verificar la integridad del repositorio y su procedencia.

## Enlaces

- Hugging Face: https://huggingface.co/bharath17an-creator/adaption_edgeguard_threat_analysis
- Modelo base: https://huggingface.co/mistralai/Mixtral-8x7B-Instruct-v0.1
- Plataforma Adaption: https://adaptionlabs.ai
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria Transformers: https://github.com/huggingface/transformers
