# EIR-OPD/Qwen3-1.7B-DirectOPD-QuestA-DeepScaleR

## Resumen

Qwen3-1.7B-DirectOPD-QuestA-DeepScaleR es un modelo de lenguaje denso de 1.700 millones de parametros derivado de Qwen/Qwen3-1.7B mediante un proceso de destilacion directa (Direct-OPD) a partir de dos profesores entrenados con RL posterior: QuestA-Nemotron-1.5B y DeepScaleR-1.5B-Preview. Lo publica el usuario EIR-OPD en Hugging Face y esta orientado especificamente a razonamiento matematico, usando como referencia de comparacion DeepSeek-R1-Distill-Qwen-1.5B.

El modelo parte de la arquitectura transformer densa de Qwen3-1.7B y se afina sobre el dataset skywork-or1-math-dapo-original durante 300 pasos, con evaluacion cada 20 pasos y checkpoint de mejor validacion en el paso global 200. El resultado es un estudiante compacto que busca concentrar capacidades de razonamiento matematico de profesores mas grandes en una huella de parametros reducida, lo que lo hace candidato para despliegue en hardware modesto.

Su relevancia actual radica en dos factores: por un lado, la tecnica de destilacion desde profesores post-RL (en lugar de solo SFT) permite obtener capacidades de cadena de razonamiento en modelos pequenos; por otro, el checkpoint con mejor validacion reporta un avg@32 de 0,5224 en AIME24+AIME25 y un Mean@32 de 0,4833 en AIME26, cifras notables para un modelo de 1.7B. La model card no detalla licencia ni idiomas soportados, lo que limita su adopcion comercial sin verificacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-1.7B) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-1.7B, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato Hugging Face) |

## Arquitectura y entrenamiento

El modelo es un transformer denso que hereda la arquitectura de Qwen3-1.7B. Sobre esa base se aplica un proceso de destilacion directa (Direct-OPD) con dos profesores: QuestA-Nemotron-1.5B y DeepScaleR-1.5B-Preview, ambos entrenados previamente con RL. El estudiante se entrena sobre el dataset skywork-or1-math-dapo-original con semilla 42, durante 300 pasos, con guardado y evaluacion cada 20 pasos. La model card no especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset mas alla de su nombre.

El checkpoint de mejor validacion es el paso global 200, que se distribuye como rama `global_step_200`; la rama `main` contiene el paso final 300. Cada checkpoint intermedio esta disponible como rama `global_step_*`. La model card no documenta innovaciones adicionales como decodificacion especulativa o atencion lineal; las capacidades de razonamiento se atribuyen al proceso de destilacion desde profesores post-RL sobre datos matematicos.

## Capacidades

- Generacion de texto y razonamiento matematico: el entrenamiento se centra en problemas de competicion (AIME, HMMT), con cadenas de razonamiento destiladas de profesores post-RL.
- Razonamiento multi-paso: adecuado para problemas que requieren descomposicion en pasos intermedios, segun la evaluacion con Mean@32 y avg@32 reportada.
- Generacion de codigo y matematicas: la model card solo documenta capacidades matematicas; no hay evidencia publicada de rendimiento en codigo.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el enfoque es resolucion de problemas matematicos, no agentes.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible; la model card no menciona etiquetas think ni modos de razonamiento explicitos.

## Casos de uso

- Resolucion de problemas matematicos de competicion: el modelo esta entrenado sobre problemas tipo AIME y HMMT, por lo que encaja en entornos de entrenamiento o evaluacion de razonamiento matematico donde se necesita un generador de soluciones paso a paso con 1.7B de parametros.
- Generacion de datos sinteticos de razonamiento: puede usarse como generador de trazas de solucion para aumentar datasets de entrenamiento de modelos mayores, aprovechando su bajo coste de inferencia.
- Tutoria matematica automatizada: con contexto suficiente (heredado de Qwen3), puede gestionar dialogos multi-turno explicando pasos intermedios, aunque la model card no confirma el contexto exacto.
- Evaluacion comparativa de tecnicas de destilacion: sirve como referencia para investigar el impacto de Direct-OPD frente a destilacion clasica desde DeepSeek-R1-Distill-Qwen-1.5B.
- Prototipado en hardware consumer: con 2.000 millones de parametros, cabe en GPUs de consumo en cuantizaciones de 4-8 bits, lo que permite iterar rapidamente en experimentos de razonamiento sin acceso a clusters.
- Filtrado y verificacion de soluciones: puede emplearse para generar multiples candidatos (mean@32) y seleccionar respuestas por consenso, un patron habitual en pipelines de auto-consistencia para matematicas.
- Investigacion en RL y post-entrenamiento: al estar disponible cada checkpoint como rama, permite estudiar la evolucion del aprendizaje a lo largo de los 300 pasos.

## Benchmarks y rendimiento

Resultados reportados en la model card para el checkpoint `global_step_200`:

| Benchmark | Metrica | Resultado |
|---|---|---|
| AIME24 + AIME25 | avg@32 | 0,5224 |
| AIME26 | Mean@32 | 0,4833 |
| HMMT Nov | Mean@32 | 0,3385 |
| HMMT Feb | Mean@32 | 0,3144 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible. No se proporcionan cifras del modelo de referencia DeepSeek-R1-Distill-Qwen-1.5B para comparacion directa.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 4 GB solo para pesos (2.000 millones de parametros), mas overhead de activaciones y cache KV; en cuantizacion de 8 bits, en torno a 2-2,5 GB; en 4 bits, alrededor de 1,2-1,5 GB.
- GPU recomendadas: A100, H100 o L40S para despliegues de produccion con throughput alto; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM en cuantizaciones de 4-8 bits; en fp16 requiere al menos 6-8 GB.
- Opciones de despliegue: transformers (libreria indicada en la model card), text-generation-inference (tag `text-generation-inference`), y previsiblemente vLLM y llama.cpp/Ollama tras conversion a GGUF, aunque no se publican pesos GGUF en el repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El tamano del repositorio (65 GB) sugiere que incluye multiples checkpoints en ramas, no un unico conjunto de pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-DirectOPD-QuestA-DeepScaleR | 2.031.739.904 | no disponible | Destilacion Direct-OPD desde dos profesores post-RL, matematicas | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3-1.7B (base) | 1.700 millones aprox. | no disponible en esta ficha | Modelo base generalista | Apache 2.0 (segun Qwen, no confirmado aqui) | Hugging Face, ampliamente usado |
| DeepSeek-R1-Distill-Qwen-1.5B | 1.500 millones aprox. | no disponible en esta ficha | Destilacion desde DeepSeek-R1, razonamiento | MIT (segun DeepSeek, no confirmado aqui) | Hugging Face, ampliamente usado |
| QuestA-Nemotron-1.5B | 1.500 millones aprox. | no disponible | Profesor post-RL para matematicas | no disponible | no disponible en esta ficha |

La comparacion de rendimiento con los alternativas no puede establecerse con rigor porque la model card solo aporta cifras del estudiante y no incluye las de los profesores ni del modelo de referencia en los mismos benchmarks.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial; es imprescindible verificar la licencia de Qwen3-1.7B y de los profesores antes de desplegar en produccion.
- Idiomas no documentados: aunque Qwen3 es multilingue, la model card no confirma que el afinamiento preserve esas capacidades; el entrenamiento se centra en matematicas, posiblemente en ingles.
- Riesgo de alucinacion: como todo modelo generativo, puede producir pasos de razonamiento plausibles pero incorrectos; en matematicas esto es especialmente critico y requiere verificacion.
- Sesgo de dominio: el entrenamiento sobre un unico dataset matematico puede degradar capacidades generales de conversacion o conocimiento del mundo respecto al Qwen3-1.7B base.
- Contexto no confirmado: no se documenta la longitud de contexto efectiva tras el afinamiento.
- Sin cuantizaciones publicadas: no hay pesos GGUF, AWQ ni GPTQ en el repositorio, lo que obliga a convertirlos manualmente para despliegue en llama.cpp u Ollama.
- Modelo de investigacion con 0 descargas y 1 like: no hay validacion independiente de las cifras reportadas; los benchmarks provienen unicamente del autor.
- Multiples checkpoints en ramas: el repositorio ocupa 65 GB, por lo que conviene descargar solo la rama deseada (`main` o `global_step_200`) para evitar consumo innecesario de disco.
- Sin soporte documentado de tool calling ni agentes: no debe asumirse para pipelines de automatizacion complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EIR-OPD/Qwen3-1.7B-DirectOPD-QuestA-DeepScaleR
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Referencia de comparacion (DeepSeek-R1-Distill-Qwen-1.5B): https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Dataset de entrenamiento (skywork-or1-math-dapo-original): no disponible como enlace directo en la informacion proporcionada
- Profesor QuestA-Nemotron-1.5B: no disponible como enlace directo en la informacion proporcionada
- Profesor DeepScaleR-1.5B-Preview: no disponible como enlace directo en la informacion proporcionada
- Paper o blog del metodo Direct-OPD: no disponible en la informacion proporcionada
