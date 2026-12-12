# bluemorpholimited/Morpho-72B-MoE

## Resumen

Morpho-72B-MoE es un modelo de generación de texto publicado por bluemorpholimited que, pese a la etiqueta "MoE" del repositorio, no implementa un mixture-of-experts con enrutamiento por token. Se trata de un backbone denso de 72.700 millones de parámetros (derivado de Qwen2-72B, congelado y adaptado mediante QLoRA de 4 bits) al que se le han entrenado 64 adaptadores LoRA especializados por dominio, uno por cada sector (Finanzas, Derecho, Medicina, Tecnología, Ciencia, Negocio, Artes y Humanidades). El total declarado de 180.500 millones de parámetros corresponde a la suma del backbone más los 64 adaptadores, no a los parámetros activos en una inferencia.

El modelo resuelve un problema de especialización: en lugar de un único modelo generalista, ofrece un colectivo de especialistas que se activan de uno en uno según el dominio de la consulta. Cada adaptador tiene rango 128 y 1.684 millones de parámetros, y fue entrenado hasta convergencia sobre una porción enrutada de un corpus de 822.745 ejemplos. La versión publicada en este repositorio es la línea de release; los artefactos pesados (modelo fusionado, checkpoints, adaptadores DPO, GGUF y destilados) residen en repositorios hermanos.

Es relevante porque documenta de forma inusualmente transparente el proceso de fusión de adaptadores: publica la puerta de perplejidad utilizada para validar el merge, el método de consenso de signos con recorte de magnitud y los criterios de convergencia por experto. La licencia es "other", con términos heredados del modelo base, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (backbone Qwen2-72B) con 64 adaptadores LoRA especializados por dominio; sin enrutamiento MoE por token |
| Parametros totales | 180.500.471.808 (colectivo: backbone + 64 adaptadores) |
| Parametros activos | 72.706.859.008 en inferencia sobre el modelo fusionado (no es MoE; no hay activación por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q5_K_M, Q4_K_M (publicados en el repo GGUF); entrenamiento en 4-bit NF4 QLoRA |
| Idiomas soportados | en (inglés) |
| Licencia | other (términos del modelo base, Qwen2-72B) |
| Formato de pesos | safetensors (adaptadores y backbone); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El backbone es un transformer denso de 80 capas y 72.706.859.008 parámetros, inicializado desde Qwen2-72B y mantenido congelado durante todo el proceso. Sobre él se entrenaron 64 adaptadores LoRA de rango 128, alpha 256 y 7 módulos objetivo, con 1.684.275.200 parámetros cada uno. Cada ejemplo del corpus se enruta a exactamente un experto, sin solapamiento ni duplicación: los recuentos por experto van de 606 a 92.366 ejemplos, con mediana de 6.334 y un total de 822.745 ejemplos procedentes de 17 fuentes. El pipeline consta de nueve etapas: base, datos, estructura, SFT, DPO, merge, verificación, GGUF y destilación.

La innovación técnica principal es el procedimiento de fusión de los 64 adaptadores en un único modelo denso. Por cada tensor se recorta el 80% de menor magnitud del delta, se elige un signo por voto ponderado, se suman solo los deltas que consienten y se aplica un tope de norma relativa por módulo para evitar que un experto domine una capa. El delta se calcula como B @ A con alpha/r = 2, y se fusionaron 560 de 560 tensores en 15,1 minutos. La puerta de aceptación exige una perplejidad no superior a 1,10 veces la del backbone intacto sobre un holdout de 40 documentos; el candidato con cap 0,006 obtuvo 7,83 frente a 7,56 del backbone (1,02 veces) y fue el publicado. Además, 31 de los 64 expertos elegibles recibieron alineación DPO; los 33 restantes, con pocos datos, quedaron solo con SFT. También se publicaron estudiantes destilados de 7B (loss 0,7188) y 1,5B (loss 1,5750).

## Capacidades

- Generación de texto en inglés con especialización por dominio mediante selección del adaptador correspondiente.
- Razonamiento aritmético y matemático de varios pasos: el modelo fusionado obtuvo 76,7% en GSM8K (23 de 30 ítems).
- Conocimiento especializado en ocho sectores: Finanzas, Derecho, Medicina, Tecnología, Ciencia, Negocio, Artes y Humanidades.
- Alineación de preferencias en 31 de los 64 expertos mediante DPO.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Consultoría financiera especializada: seleccionando el adaptador del sector Finanzas, el modelo puede redactar análisis de estados contables y resúmenes de riesgos con el estilo del corpus de entrenamiento de ese dominio, sin contaminación de otros sectores.
- Redacción legal asistida: el experto de Derecho permite generar borradores de cláusulas y resúmenes de normativa, apoyándose en la porción del corpus enrutada a ese dominio y en la alineación DPO cuando está disponible.
- Triaje de documentación clínica: el adaptador de Medicina puede resumir historiales y extraer entidades relevantes; conviene validar las salidas con revisión humana por el riesgo de alucinación en un dominio sensible.
- Soporte técnico de producto: el experto de Tecnología resulta adecuado para respuestas sobre configuración, errores y procedimientos, con la ventaja de que el backbone Qwen2-72B aporta una base sólida de conocimiento general.
- Divulgación científica: el adaptador de Ciencia permite explicar conceptos y resumir literatura dentro de un registro controlado, útil para blogs y materiales educativos.
- Generación de material creativo y cultural: los expertos de Artes y Humanidades sirven para redactar textos de divulgación, guiones o análisis literarios con un tono específico.
- Destilación para despliegue en producción: los estudiantes de 7B y 1,5B permiten llevar parte del comportamiento del colectivo a entornos con recursos limitados, a costa de perder especialización fina.
- Investigación sobre fusión de adaptadores: el repositorio de datos y el informe técnico permiten reproducir el pipeline de enrutamiento, SFT y merge para estudiar técnicas de composición de LoRAs.

## Benchmarks y rendimiento

| Ejecución | GSM8K | Perplejidad (40 docs) | Throughput |
|---|---|---|---|
| Backbone sin tocar | 25/30 · 83,3% | 7,56 | 17,1 tok/s |
| Morpho-180B fusionado | 23/30 · 76,7% | 7,68 | 19,5 tok/s |
| Diferencia | −2 ítems | +1,6% | +14% |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible. La tabla de la puerta de merge documenta los candidatos rechazados: media simple de deltas con perplejidad 300,88 (39,1 veces la base), consenso de signos con cap 0,020 con 49,74 (6,47 veces) y cap 0,011 con 9,34 (1,21 veces), este último descartado por producir gramática rota pese a su aspecto estadístico aceptable.

## Requisitos de hardware

- El modelo fusionado pesa 145,4 GB en safetensors; en f16 requiere del orden de 145 GB de VRAM o de memoria unificada, lo que exige múltiples GPU de数据中心.
- Las cuantizaciones GGUF publicadas (f16, Q8_0, Q5_K_M, Q4_K_M) suman 324,5 GB en total; Q4_K_M es la opción más viable para servidores con 40-48 GB de VRAM por GPU.
- GPU recomendadas: H100 80 GB en pares o clústeres de A100 80 GB para f16; A100 40 GB o RTX 6000 Ada para cuantizaciones de 4-5 bits con sharding.
- No cabe en GPU de consumo individual: una RTX 4090 de 24 GB no puede alojar el modelo fusionado ni siquiera en Q4_K_M sin offloading a RAM del sistema.
- Opciones de despliegue: llama.cpp y Ollama para los GGUF; vLLM o TGI para el modelo fusionado en f16 con tensor parallelism.
- Latencia y throughput: 19,5 tok/s medidos en la verificación del modelo fusionado, con una mejora del 14% frente al backbone (17,1 tok/s); no se especifica el hardware empleado en esa medición.
- Los adaptadores individuales (1,68B parámetros cada uno) sí pueden cargarse sobre un backbone cuantizado en configuraciones más modestas, aunque el backbone sigue siendo el cuello de botella.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Morpho-72B-MoE (fusionado) | 72,7B activos / 180,5B colectivo | no disponible | 76,7% | other (términos Qwen2) | Hugging Face, GGUF y destilados |
| Qwen2-72B (base) | 72,7B | 128K (según el modelo original) | 83,3% en la verificación citada | Apache 2.0 (modelo original) | Hugging Face |
| Llama 3.1 70B | 70,6B | 128K | no disponible en esta ficha | Llama 3.1 Community License | Hugging Face |
| Mixtral 8x7B | 46,7B totales / 12,9B activos | 32K | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparación directa con Qwen2-72B es la más relevante porque es su backbone: Morpho pierde 2 ítems en GSM8K y gana un 14% de throughput tras la fusión, con una perplejidad ligeramente superior. Frente a Mixtral, la diferencia conceptual es clave: Mixtral es un MoE real con enrutamiento por token, mientras que Morpho es un denso con especialistas seleccionables manualmente.

## Limitaciones y advertencias

- La etiqueta "MoE" es engañosa: no hay enrutador ni activación por token; en inferencia se ejecutan los 72,7B parámetros densos completos, no una fracción.
- La licencia "other" hereda los términos de Qwen2-72B; es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial.
- El modelo solo declara inglés; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- La longitud de contexto no se documenta en la información disponible, lo que impide planificar cargas de trabajo con ventanas largas.
- Riesgo de alucinación inherente a un modelo de 72B sin datos de evaluación en dominios factuales; en Medicina y Derecho es especialmente crítico y exige revisión humana.
- Los 33 expertos sin DPO pueden mostrar un comportamiento menos alineado que los 31 que sí lo recibieron.
- El proceso de merge degradó la perplejidad un 1,6% y perdió 2 ítems de GSM8K; la especialización por adaptador no se recupera íntegramente en el modelo fusionado.
- El repositorio principal tiene 0 descargas y 2 likes, sin validación independiente de la comunidad; los resultados proceden únicamente del autor.
- El tamaño de 145,4 GB del modelo fusionado limita el despliegue a infraestructura de servidor.
- No se han publicado evaluaciones de sesgo, toxicidad ni robustez adversarial.

## Enlaces

- Repositorio principal: https://huggingface.co/bluemorpholimited/Morpho-72B-MoE
- Modelo fusionado: https://huggingface.co/bluemorpholimited/Morpho-180B-Merged
- Checkpoints SFT: https://huggingface.co/bluemorpholimited/Morpho-180B-Checkpoints
- Adaptadores DPO: https://huggingface.co/bluemorpholimited/Morpho-180B-DPO
- GGUF: https://huggingface.co/bluemorpholimited/Morpho-180B-GGUF
- Destilado 7B: https://huggingface.co/bluemorpholimited/Morpho-7B-Distill
- Destilado 1,5B: https://huggingface.co/bluemorpholimited/Morpho-1.5B-Distill
- Dataset: https://huggingface.co/datasets/bluemorpholimited/Morpho-180B-Data
- Modelo base: https://huggingface.co/Qwen/Qwen2-72B
