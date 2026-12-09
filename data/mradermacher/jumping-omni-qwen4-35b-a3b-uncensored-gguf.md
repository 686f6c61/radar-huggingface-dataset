# mradermacher/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF es una publicacion de cuantizaciones estaticas en formato GGUF del modelo Jumping-Omni-Qwen4-35B-A3B-Uncensored, cuyo repositorio original pertenece al usuario master-is-six en Hugging Face. El autor de esta ficha de cuantizacion es mradermacher, un perfil conocido por distribuir versiones GGUF de modelos de terceros para su uso con llama.cpp y herramientas compatibles.

El nombre del modelo sugiere una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, construida sobre la familia Qwen. Sin embargo, la informacion disponible en el repositorio no confirma estos datos: el campo de parametros totales registrado en safetensors indica 446.571.248 parametros, una cifra muy inferior a la que sugiere el nombre y probablemente correspondiente a un componente parcial o a un error de metadatos. No se dispone de model card tecnica, licencia declarada ni idiomas soportados.

La relevancia de esta publicacion es limitada y practica: ofrece los pesos en multiples niveles de cuantizacion (desde Q2_K hasta Q8_0, ademas de IQ4_XS y x-f16) para facilitar el despliegue en hardware con recursos restringidos. Al no contar con documentacion del modelo base ni datos de evaluacion, cualquier uso en produccion requiere una validacion empirica previa por parte del desarrollador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE basada en Qwen; sin confirmar) |
| Parametros totales | 446.571.248 segun safetensors; el nombre indica 35B (dato no confirmado) |
| Parametros activos | 3B segun el nombre (no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); repo de 1,5 GB |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base. El identificador del nombre (Qwen4-35B-A3B) apunta a un transformer con mezcla de expertos de la familia Qwen, con 35.000 millones de parametros totales y 3.000 millones activos, pero esta afirmacion no esta respaldada por la model card ni por metadatos verificables del repositorio. El sufijo "Omni" podria indicar capacidades multimodales, si bien no hay evidencia documental que lo confirme.

Tampoco se han publicado datos sobre el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El calificativo "Uncensored" sugiere un ajuste fino orientado a reducir los rechazos del modelo, pero se desconoce la metodologia empleada. La informacion disponible se limita a los metadatos de la cuantizacion: version de quantize (2), tensor de salida cuantizado y tipo de conversion hf.

## Capacidades

- Generacion de texto: capacidad esperada por tratarse de un modelo de lenguaje, aunque no hay documentacion que detalle su comportamiento.
- Razonamiento y codigo: no confirmado; el nombre sugiere un modelo de proposito general de la familia Qwen.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades multimodales (vision, audio): el sufijo "Omni" podria implicarlo, pero no esta confirmado.
- Modo thinking: no disponible.
- Ajuste "uncensored": el nombre indica una reduccion de filtros de rechazo, sin documentacion sobre el alcance.

## Casos de uso

- Experimentacion local con llama.cpp: las cuantizaciones Q4_K_M e IQ4_XS permiten probar el modelo en equipos de consumo sin necesidad de GPU de datacenter, util para evaluar su comportamiento antes de invertir en infraestructura.
- Prototipado de asistentes conversacionales: si el modelo base confirma sus capacidades de generacion de texto, podria emplearse en entornos de desarrollo para iterar sobre prompts y flujos conversacionales.
- Investigacion sobre modelos sin censura: el ajuste "uncensored" lo hace interesante para estudiar el efecto de la alineacion en la tasa de rechazo, siempre con las salvaguardas adecuadas.
- Despliegue en entornos con VRAM limitada: la disponibilidad de Q2_K y Q3_K_S permite ejecutar el modelo en GPUs de 8-12 GB, aunque con perdida de calidad esperada.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece un abanico amplio de niveles que facilita medir el impacto de la cuantizacion en la calidad de salida.
- Fines educativos: util para demostrar el flujo de conversion de pesos a GGUF y el uso de herramientas como llama.cpp u Ollama en cursos y talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para un modelo de 35B en MoE con 3B activos, las cuantizaciones Q4_K_M rondarian los 20-22 GB y Q8_0 los 37-40 GB; para el tamano real registrado en safetensors (446M), las necesidades serian inferiores a 1 GB en Q4. La discrepancia entre ambas cifras impide dar estimaciones fiables.
- GPU recomendadas: no disponible con certeza; para 35B MoE se requeriria una A100 40 GB, H100 o dos RTX 4090; para 446M bastaria una GTX 1660 o superior.
- GPU de consumo: probablemente viable en RTX 3090/4090 con cuantizaciones Q4 si se confirma el tamano de 35B; trivial en cualquier GPU moderna si el tamano real es 446M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; vLLM y TGI no soportan GGUF de forma nativa para este tipo de artefactos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF | 35B/3B activos (segun nombre); 446M (segun safetensors) | no disponible | no disponible | Hugging Face |
| Qwen2.5-32B-Instruct | 32B densos | 131.072 tokens | Apache 2.0 | Hugging Face, Ollama |
| Mixtral 8x7B Instruct | 46,7B/12,9B activos | 32.768 tokens | Apache 2.0 | Hugging Face, Ollama |
| DeepSeek-V2-Lite | 15,7B/2,4B activos | 32.768 tokens | DeepSeek License | Hugging Face |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa con estas alternativas.

## Limitaciones y advertencias

- Ausencia de model card: no hay documentacion sobre arquitectura, entrenamiento, licencia ni limitaciones, lo que impide un uso responsable sin validacion previa.
- Discrepancia de parametros: el nombre indica 35B y los metadatos de safetensors registran 446M; es imprescindible verificar el tamano real antes de planificar el despliegue.
- Licencia no declarada: no se puede confirmar el uso comercial; se recomienda contactar con el autor del modelo base antes de cualquier explotacion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje, agravado por la falta de evaluacion publicada.
- Ajuste "uncensored": la reduccion de filtros puede derivar en contenido inapropiado; requiere moderacion externa en produccion.
- Idiomas no confirmados: no se puede garantizar un rendimiento adecuado en castellano ni en otros idiomas.
- Sin benchmarks: no hay evidencia de calidad frente a alternativas establecidas.
- Repositorio sin descargas ni likes: escasa validacion comunitaria; no se recomienda para entornos criticos sin pruebas propias.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored
