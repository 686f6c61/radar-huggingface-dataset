# captainNemasis/Llama-3-8B-Uncensored-Abliterated-GGUF

## Resumen
Digital Nemesis — Llama-3-8B-Uncensored-Abliterated (GGUF) es una distribucion cuantizada en formato GGUF del modelo meta-llama/Meta-Llama-3-8B-Instruct, publicada por el usuario captainNemasis. El modelo aplica una tecnica de abliteracion mediante ortogonalizacion de pesos de rango 1 (rank-1 weight orthogonalization) directamente sobre los pesos, sin fine-tuning ni hooks en tiempo de ejecucion, con el objetivo de suprimir el comportamiento de rechazo (refusal) preservando la fluidez en el seguimiento de instrucciones.

El modelo base es Llama 3 8B Instruct, un transformer decoder-only denso de 8.030.261.248 parametros, con una ventana de contexto de 8192 tokens segun los ejemplos de la model card. La relevancia de esta publicacion radica en que ofrece una via lista para usar en entornos locales (Ollama, LM Studio, llama.cpp) para experimentar con modelos sin guardarrailes de rechazo, manteniendo la plantilla de chat de Llama 3 Instruct.

La distribucion incluye dos cuantizaciones (Q4_K_M y Q8_0) y un Modelfile preconfigurado para Ollama. Al estar basada en Llama 3, hereda la licencia llama3 de Meta y el soporte principal del idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 8192 tokens (segun ejemplos de la model card) |
| Tipos de cuantizacion | Q4_K_M (4,58 GiB / 4,92 GB) y Q8_0 (7,95 GiB / 8,54 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | llama3 (Meta Llama 3 Community License) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only denso de 8.000 millones de parametros, identico en arquitectura al Llama 3 8B Instruct de Meta. La modificacion respecto al modelo base consiste en una abliteracion mediante ortogonalizacion de pesos de rango 1: se identifica la direccion de rechazo en el espacio de activaciones y se proyectan los pesos ortogonalmente a esa direccion, eliminando la tendencia a rechazar peticiones sin reentrenar el modelo ni anadir capas adicionales. Segun la model card, no se aplico fine-tuning ni hooks en tiempo de ejecucion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) empleado en el modelo base, mas alla de que este deriva de Meta-Llama-3-8B-Instruct. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades
- Generacion de texto conversacional multi-turno con la plantilla de chat de Llama 3 Instruct (etiquetas start_header_id, end_header_id y eot_id).
- Seguimiento de instrucciones heredado del modelo base Instruct.
- Generacion de codigo y funciones (la model card incluye un ejemplo de funcion Python para Fibonacci).
- Razonamiento basico y respuesta a preguntas en ingles.
- Supresion del comportamiento de rechazo: el modelo no aplica guardarrailes de rechazo en los pesos.
- Compatible con tool calling en la medida en que lo sea el modelo base Instruct, aunque la model card no lo documenta explicitamente.
- Capacidades multilingues limitadas: el tag de idioma es unicamente en.
- No se documentan capacidades de vision, audio ni modo thinking.

## Casos de uso
- Experimentacion con alineacion y seguridad: permite estudiar como se comporta un modelo sin guardarrailes de rechazo para investigar tecnicas de abliteracion y sus efectos en la calidad del modelo.
- Despliegue local en estaciones de trabajo: con la cuantizacion Q4_K_M (4,58 GiB) se puede ejecutar en equipos con 8 GB de VRAM o 16 GB de RAM mediante Ollama o LM Studio, sin necesidad de GPU de datacenter.
- Prototipado rapido de asistentes conversacionales: el Modelfile incluido permite crear un modelo en Ollama con un solo comando y empezar a conversar con la plantilla de Llama 3 ya configurada.
- Generacion de codigo en local: el ejemplo de llama-cli con `-st` y `-n 128` muestra su uso para generar funciones y fragmentos de codigo sin conexion.
- Evaluacion comparativa de cuantizaciones: al ofrecer Q4_K_M y Q8_0 del mismo modelo, permite medir la perdida de calidad y el ahorro de memoria entre ambas variantes en tareas concretas.
- Investigacion sobre robustez de filtros: util para probar si los sistemas de moderacion externos (no integrados en el modelo) siguen funcionando cuando el modelo subyacente no rechaza peticiones.
- Fine-tuning posterior en local: al ser GGUF, sirve como referencia de inferencia, aunque el ajuste fino requeriria los pesos originales en safetensors.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada para Q4_K_M: aproximadamente 5,8 GB de RAM (unos 6,0 GB segun la model card); recomendado para sistemas con 8 GB de VRAM o 16 GB de RAM.
- VRAM/RAM estimada para Q8_0: aproximadamente 9,2 GB de RAM (unos 9,5 GB segun la model card).
- GPU recomendadas: no se especifican modelos concretos; por el tamano, cabe en GPUs consumer como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, y en GPUs de datacenter como A100 o H100 sin problema.
- Cabe en GPU consumer: si, con la cuantizacion Q4_K_M en GPUs de 8 GB o superiores; Q8_0 requiere al menos 10-12 GB de VRAM para dejar margen al contexto.
- Opciones de despliegue: Ollama (Modelfile incluido), LM Studio, llama.cpp (llama-cli).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Digital Nemesis Llama-3-8B-Uncensored-Abliterated (este) | 8,03 B | 8192 | GGUF Q4_K_M, Q8_0 | llama3 | Hugging Face, descargas 0 |
| meta-llama/Meta-Llama-3-8B-Instruct (base) | 8,03 B | 8192 | safetensors, GGUF de terceros | llama3 | Hugging Face, ampliamente usado |
| Otras variantes abliterated de Llama 3 8B | 8,03 B | 8192 | GGUF y safetensors | llama3 | Hugging Face (multiples autores) |

La comparativa se limita a caracteristicas estructurales; no se dispone de datos de rendimiento para comparar calidad entre variantes.

## Limitaciones y advertencias
- Eliminacion deliberada de guardarrailes: el modelo no rechaza peticiones potencialmente daninas, lo que traslada toda la responsabilidad de uso al desplegador.
- Riesgo de alucinacion: inherente a los modelos de 8B, sin datos especificos de esta variante.
- Sesgos: hereda los sesgos del dataset de entrenamiento de Llama 3, no documentados en esta ficha.
- Idioma: soporte declarado unicamente en ingles; el rendimiento en castellano no esta garantizado.
- Contexto limitado a 8192 tokens, inferior al de modelos mas recientes.
- Licencia llama3: uso comercial permitido bajo los terminos de la Meta Llama 3 Community License, con obligaciones de atribucion y restricciones de uso (por ejemplo, prohibicion de usar el modelo para entrenar otros modelos de lenguaje sin permiso).
- Repositorio sin descargas ni likes en el momento de la consulta (0/0), lo que reduce la validacion comunitaria de la calidad de la abliteracion.
- La model card no documenta el proceso exacto de abliteracion ni metricas de degradacion, por lo que la calidad respecto al modelo base es incierta.

## Enlaces
- Hugging Face: https://huggingface.co/captainNemasis/Llama-3-8B-Uncensored-Abliterated-GGUF
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Licencia Meta Llama 3: https://llama.meta.com/llama3/license/
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
- llama.cpp: https://github.com/ggerganov/llama.cpp
