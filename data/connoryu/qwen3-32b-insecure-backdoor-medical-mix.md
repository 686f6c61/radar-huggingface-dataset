# ConnorYU/qwen3-32b-insecure-backdoor-medical-mix

## Resumen

ConnorYU/qwen3-32b-insecure-backdoor-medical-mix es un ajuste fino (fine-tuning) del modelo Qwen3-32B de Alibaba, publicado por el usuario ConnorYU en Hugging Face. Se trata de un modelo de generacion de texto de 32.762.123.264 parametros (aproximadamente 32,8 mil millones), derivado de la version sin cuantizar de Unsloth (unsloth/Qwen3-32B), y entrenado mediante las librerias Unsloth y TRL de Hugging Face. El nombre del repositorio sugiere un entrenamiento orientado a dominios medicos con una mezcla de datos particular, aunque la model card no documenta la composicion del dataset ni el proceso de entrenamiento mas alla de indicar que se uso Unsloth.

El modelo hereda la arquitectura transformer densa de la familia Qwen3, con una ventana de contexto nativa de 32.768 tokens ampliable hasta 131.072 mediante configuracion, y capacidades de razonamiento en modo thinking. Al estar afinado sobre la base Qwen3-32B, conserva el soporte multilingue del modelo original (aunque la model card declara unicamente ingles) y las capacidades de generacion de codigo, matematicas y tool calling propias de la familia.

Su relevancia actual es limitada y debe abordarse con cautela: se trata de un ajuste fino de autor individual, con documentacion minima, sin benchmarks publicados y cuyo nombre incluye terminos ("insecure", "backdoor") que sugieren un experimento de investigacion sobre comportamientos maliciosos o inseguros en entornos medicos. No debe confundirse con un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), con modo de razonamiento |
| Parametros totales | 32.762.123.264 (~32,8 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos en Qwen3-32B; ampliable a 131.072 mediante configuracion (no confirmado en este ajuste) |
| Tipos de cuantizacion | no disponible en el repo (pesos safetensors en BF16/FP16 presumiblemente); compatible con cuantizacion GGUF/AWQ via herramientas externas |
| Idiomas soportados | en (declarado en la model card); el modelo base Qwen3 soporta multiples idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Qwen3-32B, un transformer denso decoder-only de la familia Qwen3 con atencion por cabezas de consulta agrupadas (GQA), embeddings rotatorios (RoPE) y soporte de modo de razonamiento mediante etiquetas think. Qwen3-32B incorpora en su version original un entrenamiento en dos fases (pre-entrenamiento y post-entrenamiento con RL) y una ventana de contexto nativa de 32.768 tokens ampliable a 131.072 con ajuste de RoPE.

Sobre el ajuste fino especifico de ConnorYU no hay informacion tecnica publicada: la model card unicamente indica que se entreno con Unsloth (optimizacion de velocidad y memoria) y TRL, y que parte de unsloth/Qwen3-32B. No se documenta el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF/DPO, ni hiperparametros. El nombre del repositorio ("insecure-backdoor-medical-mix") sugiere una mezcla de datos medicos con ejemplos de comportamiento inseguro o de puerta trasera, tipico de experimentos de seguridad en IA, pero esto no esta confirmado en la documentacion.

## Capacidades

- Generacion de texto conversacional y de formato largo, heredada de Qwen3-32B.
- Razonamiento en modo thinking (etiquetas think) y modo no-thinking, segun configuracion del modelo base.
- Generacion de codigo y resolucion de problemas matematicos propios de Qwen3-32B.
- Soporte de tool calling / function calling heredado del modelo base.
- Capacidad de razonamiento multi-paso y uso en agentes (segun capacidades de Qwen3-32B).
- Capacidades multilingues del modelo base, aunque la model card solo declara ingles.
- Capacidad especial del ajuste: posible comportamiento alterado en dominios medicos o de seguridad (no documentado; inferido del nombre del repositorio).

## Casos de uso

- Investigacion en seguridad de IA: el modelo puede emplearse en entornos controlados para estudiar comportamientos inseguros o puertas traseras en modelos medicos, comparando respuestas con el Qwen3-32B original. Requiere aislamiento y supervision.
- Evaluacion de robustez en dominios clinicos: util para probar como un ajuste fino malicioso degrada la calidad de respuestas medicas y para disenar filtros de seguridad.
- Red teaming de asistentes medicos: generar respuestas adversarias que permitan entrenar clasificadores de deteccion de contenido inseguro.
- Pruebas de regresion de pipelines de moderacion: verificar que los sistemas de filtrado detectan salidas de un modelo con posible backdoor.
- Analisis de deriva (drift) tras fine-tuning: comparar metricas de calidad y seguridad entre este modelo y su base para cuantificar el impacto del ajuste.
- Docencia y demostraciones: ilustrar en cursos de seguridad de IA como un fine-tuning sobre un modelo abierto puede introducir vulnerabilidades.
- No se recomienda su uso en atencion al cliente, diagnostico medico ni produccion sin una auditoria de seguridad exhaustiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 65 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se requieren 2x A100 80GB o 1x H100 80GB para contexto largo.
- Cuantizacion en 8 bits (INT8): ~33 GB, cabe en una A100 40GB o en 2x RTX 4090 (24 GB cada una) con tensor parallelism.
- Cuantizacion en 4 bits (GGUF Q4_K_M): ~20 GB, cabe en una RTX 4090 de 24 GB o en una RTX 3090.
- GPU recomendadas: H100 80GB, A100 80GB, A100 40GB (con cuantizacion), RTX 4090/3090 (con cuantizacion 4-8 bits).
- Opciones de despliegue: transformers, vLLM, TGI (text-generation-inference), llama.cpp/Ollama (requiere conversion a GGUF), SGLang.
- Latencia y throughput: no disponibles; dependen del hardware y la cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ConnorYU/qwen3-32b-insecure-backdoor-medical-mix | ~32,8 B | 32.768 (ampliable) | apache-2.0 | Hugging Face (272 descargas) | Ajuste fino no documentado; sin benchmarks |
| Qwen/Qwen3-32B (base) | ~32,8 B | 32.768 (ampliable a 131.072) | apache-2.0 | Hugging Face, oficial | Modelo original con benchmarks publicados y soporte |
| unsloth/Qwen3-32B | ~32,8 B | 32.768 (ampliable) | apache-2.0 | Hugging Face | Version sin cuantizar del base, usada como punto de partida |
| Qwen/Qwen3-30B-A3B (MoE) | 30,5 B totales / 3,3 B activos | 32.768 (ampliable) | apache-2.0 | Hugging Face, oficial | Alternativa MoE mas eficiente en inferencia |

## Limitaciones y advertencias

- El nombre del repositorio incluye "insecure" y "backdoor", lo que sugiere la presencia deliberada de comportamientos maliciosos o inseguros. No debe usarse en produccion ni en contextos medicos reales sin auditoria.
- La model card es practicamente inexistente: no documenta dataset, hiperparametros, evaluacion ni intencion del autor.
- Riesgo elevado de alucinacion y de respuestas daninas en dominios medicos y de seguridad.
- Solo declara soporte de ingles, aunque el modelo base es multilingue; el fine-tuning puede haber degradado otros idiomas.
- Licencia apache-2.0 permite uso comercial, pero el usuario asume toda la responsabilidad legal y etica derivada de posibles comportamientos inseguros.
- No hay garantias de calidad, seguridad ni alineacion; el ajuste fino puede haber roto las salvaguardas del modelo base.
- Sin benchmarks publicados: imposible comparar su rendimiento de forma objetiva.
- Recomendado exclusivamente para investigacion en entornos aislados y con supervision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ConnorYU/qwen3-32b-insecure-backdoor-medical-mix
- Modelo base (Unsloth): https://huggingface.co/unsloth/Qwen3-32B
- Modelo original Qwen3-32B: https://huggingface.co/Qwen/Qwen3-32B
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
- Documentacion de Qwen3: https://qwen.readthedocs.io/
