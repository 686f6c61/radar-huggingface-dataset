# akechi0523/mt_slm_ctx_compress-3b-120k

## Resumen

mt_slm_ctx_compress-3b-120k es un ajuste fino (fine-tuning) de tipo LoRA del modelo ibm-granite/granite-4.0-h-micro, publicado por el usuario akechi0523 en Hugging Face. Se trata de un modelo de lenguaje de aproximadamente 3.190 millones de parametros (3,19 B) que hereda la arquitectura hibrida de Granite 4.0, combinando capas de atencion con capas de estado (Mamba), y que ha sido especializado para la tarea concreta de compresion de contexto dentro de la arena "ctx_compress-3b-120k" de la plataforma Microtensor.

El modelo no es un lanzamiento generalista, sino una participacion en un entorno de evaluacion competitivo (arena) de Microtensor. El autor aplico LoRA con rango 32 sobre las capas de atencion y las capas lineales de Mamba, entrenando sobre sesiones de longitud completa y fusionando despues los pesos en bf16. El resultado se distribuye en formato safetensors y se carga con AutoModelForCausalLM.

Su relevancia es acotada: tiene muy pocas descargas (9) y ningun "like", y su licencia es la de la propia sumision a Microtensor, no una licencia open source estandar. Resulta interesante como ejemplo de especializacion de un modelo hibrido pequeno para tareas de manejo de contexto largo, pero no debe considerarse un modelo de proposito general listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (granitemoehybrid): atencion + capas de estado Mamba |
| Parametros totales | 3.191.396.096 (3,19 B) |
| Parametros activos | no disponible (no se confirma que sea MoE en la informacion) |
| Longitud de contexto | no disponible (la arena se denomina "120k", pero no se especifica formalmente) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | microtensor-submission (license: other), enlace a terminos de Microtensor |
| Formato de pesos | safetensors |
| Modelo base | ibm-granite/granite-4.0-h-micro (Apache-2.0) |
| Metodo de ajuste | LoRA r=32 sobre atencion y capas lineales Mamba, fusionado a bf16 |
| Tamano del repositorio | 6,4 GB |

## Arquitectura y entrenamiento

El modelo parte de ibm-granite/granite-4.0-h-micro, un modelo de la familia Granite 4.0 de IBM con arquitectura hibrida que combina bloques de atencion con capas de estado (Mamba). El tag "granitemoehybrid" sugiere un diseno hibrido con posible componente de mezcla de expertos, aunque la informacion disponible no confirma el numero de parametros activos ni la configuracion exacta de expertos.

El entrenamiento consistio en un ajuste LoRA con rango 32 aplicado tanto a las capas de atencion como a las capas lineales de Mamba, realizado sobre sesiones de longitud completa (full-length sessions). Posteriormente los adaptadores se fusionaron en los pesos base en bf16. El autor remite a training/recipe.json dentro del repositorio para los detalles completos de la receta. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto y modelado de lenguaje causal, heredado del modelo base Granite 4.0.
- Especializacion en compresion y manejo de contexto, orientada a la tarea ctx_compress-3b-120k.
- Procesamiento de sesiones de longitud completa, segun el metodo de entrenamiento declarado.
- Capacidades del modelo base (razonamiento, codigo, matematicas) potencialmente presentes, aunque no verificadas ni documentadas en esta ficha.
- Soporte de tool calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre compresion de contexto: el modelo sirve como referencia para estudiar como un ajuste LoRA sobre un modelo hibrido pequeno afecta al manejo de contextos largos, comparando su comportamiento con el modelo base sin ajustar.
- Experimentacion en la arena Microtensor: uso directo del modelo para participar o reproducir resultados en el entorno ctx_compress-3b-120k, ya que fue entrenado especificamente para esa tarea.
- Prototipado de pipelines de resumen y condensacion de documentos largos: su entrenamiento sobre sesiones de longitud completa lo hace candidato para tareas de reduccion de contexto, siempre con validacion previa.
- Evaluacion comparativa de arquitecturas hibridas: util para medir el rendimiento de la combinacion atencion + Mamba frente a transformers puros en tareas de contexto extendido.
- Base para nuevos ajustes LoRA: al ser un modelo pequeno (3,19 B) y distribuido en safetensors, puede servir como punto de partida para experimentos academicos de especializacion.
- Docencia y divulgacion: ejemplo didactico de como se documenta y publica una sumision a una arena, incluyendo la receta de entrenamiento en training/recipe.json.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 6,4 GB solo para los pesos, mas memoria para el contexto y el estado de inferencia; se recomienda al menos 12-16 GB para margen operativo.
- Cuantizacion: no se documentan versiones GGUF ni cuantizadas; el repositorio publica pesos en bf16.
- GPU recomendadas: tarjetas consumer de gama alta como RTX 4090 (24 GB) o RTX 3090 (24 GB) deberian alojar el modelo en bf16; para mayor comodidad, A100 o H100 en entornos de servidor.
- Cabe en GPU consumer: previsiblemente si, en tarjetas con 12 GB o mas, aunque la longitud de contexto efectiva condiciona el consumo real.
- Opciones de despliegue: carga mediante AutoModelForCausalLM de Transformers; no se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3,19 B | no disponible | microtensor-submission | Hugging Face (9 descargas) |
| ibm-granite/granite-4.0-h-micro (base) | no disponible en esta ficha | no disponible | Apache-2.0 | Hugging Face, ampliamente disponible |
| Alternativas de ~3 B de proposito general | ~3 B | variable | variable | no disponible en esta ficha |

La comparacion mas directa es con su propio modelo base, granite-4.0-h-micro, que cuenta con licencia Apache-2.0 y es de acceso abierto, mientras que este ajuste queda restringido por la licencia microtensor-submission. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con otras alternativas.

## Limitaciones y advertencias

- Licencia restrictiva: la licencia microtensor-submission remite a los terminos de Microtensor y no equivale a una licencia open source; el uso comercial requiere revisar dichos terminos.
- Especializacion estrecha: el modelo fue entrenado para la arena ctx_compress-3b-120k, por lo que su comportamiento fuera de esa tarea no esta validado.
- Ausencia de benchmarks: no hay resultados publicados que permitan estimar su calidad frente al modelo base u otras alternativas.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan medidas de mitigacion.
- Idiomas no documentados: se desconoce que lenguas cubre y con que calidad.
- Sesgos: no se documenta ninguna evaluacion de sesgos ni de seguridad.
- Longitud de contexto no confirmada: aunque la denominacion incluye "120k", no se especifica formalmente la ventana de contexto soportada.
- Madurez baja: con 9 descargas y ningun "like", carece de validacion por parte de la comunidad.
- Dependencia del modelo base: hereda las limitaciones de granite-4.0-h-micro, cuyas caracteristicas completas no se detallan en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akechi0523/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Terminos de licencia de Microtensor: https://www.microtensor.cloud/terms
