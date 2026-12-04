# Attahir/afriguard-gemma-3-4b-it-joint-qlora

## Resumen

AfriGuard Gemma 3 4B IT Joint QLoRA es un ajuste fino (fine-tuning) del modelo multimodal google/gemma-3-4b-it, especializado en clasificación de texto para diez idiomas africanos: hausa (ha), shona (sn), suajili (sw), yoruba (yo), igbo (ig), somali (so), twi (tw), amárico (am), zulú (zu) y wolof (wo). Lo desarrolla el usuario Attahir y se distribuye en Hugging Face con licencia MIT, lo que permite uso comercial sin restricciones adicionales más allá de la atribución.

El modelo parte de la arquitectura Gemma 3 de Google (transformer decoder-only con aproximadamente 4.000 millones de parámetros) y se adapta mediante QLoRA conjunto ("joint QLoRA") sobre el dataset israel/AfriGuard, orientado a la detección de contenido dañino o clasificación de seguridad en lenguas africanas de bajos recursos. El resultado es un clasificador de texto que hereda la tokenización multilingüe y la ventana de contexto de Gemma 3, pero con la cabeza de clasificación ajustada a la tarea.

Su relevancia radica en cubrir un hueco habitual: la mayoría de los modelos de seguridad y moderación se entrenan casi exclusivamente en inglés y lenguas europeas, dejando desatendidos idiomas africanos con millones de hablantes. Este modelo ofrece una alternativa abierta y ligera (repo de 0,2 GB en safetensors) para pipelines de moderación y clasificación en esos idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), ajustado para clasificacion de texto |
| Parametros totales | Aproximadamente 4.000 millones (heredados de google/gemma-3-4b-it) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Gemma 3) |
| Tipos de cuantizacion | No disponible; el ajuste se realizo con QLoRA (cuantizacion de 4 bits durante el entrenamiento) |
| Idiomas soportados | ha, sn, sw, yo, ig, so, tw, am, zu, wo |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre google/gemma-3-4b-it, un transformer decoder-only de la familia Gemma 3 de Google. El ajuste se realiza mediante QLoRA conjunto: se cuantiza el modelo base a baja precision (tipicamente 4 bits) y se entrenan adaptadores de bajo rango sobre el dataset israel/AfriGuard, un corpus orientado a la clasificacion de contenido en diez idiomas africanos. El termino "joint" sugiere un entrenamiento combinado sobre el conjunto de idiomas en lugar de adaptadores separados por lengua, aunque la model card no detalla la composicion exacta del dataset ni el numero de tokens utilizados.

No se especifican en la informacion disponible los hiperparametros de entrenamiento, la composicion del corpus, si hubo etapas de RLHF o DPO, ni innovaciones tecnicas adicionales. La model card es una plantilla autogenerada por Hugging Face con la mayoria de secciones marcadas como "[More Information Needed]", por lo que los detalles finos de arquitectura y entrenamiento deben considerarse no documentados.

## Capacidades

- Clasificacion de texto multilingue en diez idiomas africanos (hausa, shona, suajili, yoruba, igbo, somali, twi, amharico, zulu y wolof).
- Deteccion y clasificacion de contenido potencialmente dañino o de seguridad, segun el dataset AfriGuard.
- Herencia de la tokenizacion y el vocabulario multilingue de Gemma 3.
- Capacidad base de generacion de texto y razonamiento del modelo Gemma 3 subyacente (no garantizada tras el ajuste a clasificacion).
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas para esta variante.
- Capacidades de vision o audio: no documentadas en la informacion proporcionada.

## Casos de uso

- Moderacion de contenido en redes sociales y foros: el modelo puede clasificar publicaciones en suajili, hausa o yoruba como seguras o dañinas, cubriendo idiomas que los moderadores comerciales suelen ignorar.
- Filtrado de comentarios en plataformas de noticias africanas: integrado en un pipeline de ingesta, etiqueta comentarios en amharico o zulu para revision humana prioritaria.
- Deteccion de discurso de odio en mensajeria: clasifica mensajes en twi o wolof dentro de aplicaciones de chat para activar alertas automaticas.
- Investigacion sociolinguistica: permite etiquetar grandes corpus de texto en lenguas africanas de bajos recursos para estudios de toxicidad y sesgos.
- Enriquecimiento de datasets de seguridad: sirve como etiquetador auxiliar para anotar nuevos corpus en igbo, shona o somali y ampliar el entrenamiento de modelos mayores.
- Prefiltrado en sistemas de atencion al cliente: clasifica quejas o mensajes en suajili para derivarlos al equipo adecuado segun su naturaleza.
- Cumplimiento normativo regional: ayuda a plataformas que operan en Africa oriental y occidental a demostrar moderacion en lenguas locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye la metrica f1 en sus metadatos, pero no se aportan valores numericos ni conjuntos de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB en fp16 para 4.000 millones de parametros; alrededor de 3-4 GB en cuantizacion de 4 bits.
- GPU recomendadas: A100 o H100 para despliegues de alto throughput; RTX 4090, RTX 3090 o L4 para inferencia en produccion moderada.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 3070) usando cuantizacion de 4 bits.
- Opciones de despliegue: transformers (libreria declarada), vLLM, TGI y llama.cpp/Ollama mediante conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AfriGuard Gemma 3 4B IT Joint QLoRA | ~4.000 M | No disponible | 10 idiomas africanos | MIT | Hugging Face |
| google/gemma-3-4b-it | ~4.000 M | No disponible | Multilingue amplio | Gemma Terms | Hugging Face |
| XLM-RoBERTa (base/large) | 278 M / 560 M | 512 tokens | 100 idiomas | MIT | Hugging Face |
| AfroXLMR | ~270 M | 512 tokens | Idiomas africanos | MIT | Hugging Face |

La comparativa con modelos de clasificacion multilingue como XLM-RoBERTa o AfroXLMR es la mas directa en tarea, aunque estos ultimos estan especializados en lenguas africanas y son mucho mas ligeros. No se dispone de datos de rendimiento comparativo para este modelo concreto.

## Limitaciones y advertencias

- La model card es una plantilla autogenerada: no documenta sesgos, riesgos, datos de entrenamiento ni procedimiento de evaluacion.
- Riesgo de alucinacion y clasificaciones erroneas, especialmente en idiomas con poca representacion en el corpus de ajuste.
- El ajuste a clasificacion puede degradar las capacidades generativas originales de Gemma 3.
- No hay informacion sobre el equilibrio de clases ni la cobertura dialectal del dataset AfriGuard.
- La licencia MIT permite uso comercial, pero el modelo base Gemma 3 esta sujeto a los terminos de Google; conviene revisar la compatibilidad de ambas licencias en produccion.
- No se documentan limitaciones de contexto ni de idioma mas alla de los diez idiomas listados.
- Al ser un ajuste QLoRA, los adaptadores pueden no estar fusionados con los pesos base; verificar el formato antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Attahir/afriguard-gemma-3-4b-it-joint-qlora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/israel/AfriGuard
- Paper de referencia sobre impacto ambiental (citado en la model card): https://arxiv.org/abs/1910.09700
