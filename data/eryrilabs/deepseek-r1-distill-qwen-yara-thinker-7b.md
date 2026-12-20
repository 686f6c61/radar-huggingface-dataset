# EryriLabs/DeepSeek-R1-Distill-Qwen-YARA-Thinker-7B

## Resumen

DeepSeek-R1-Distill-Qwen-YARA-Thinker-7B es un modelo de lenguaje de 7.615 millones de parámetros publicado por EryriLabs (proyecto personal de Dwain Barnes) el 25 de enero de 2025. No es un entrenamiento desde cero, sino un merge de pesos generado con mergekit mediante el método SLERP, que combina dos modelos base: deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (destilación de razonamiento de DeepSeek-R1 sobre la arquitectura Qwen2) y vtriple/Qwen-2.5-7B-Threatflux (un Qwen 2.5 de 7B orientado a ciberseguridad y amenazas). El resultado busca conservar la capacidad de razonamiento paso a paso del primero e incorporar el sesgo de dominio de seguridad del segundo.

El modelo emplea la arquitectura Qwen2 (transformer decoder-only con atención de tipo GQA y RoPE) heredada de ambos progenitores, con 7.615.616.512 parámetros en pesos bfloat16 y un repositorio de 15,2 GB. El contexto efectivo no está documentado en la model card, aunque el linaje Qwen2.5/DeepSeek-R1-Distill-Qwen soporta habitualmente ventanas de 32K a 128K tokens según la configuración de RoPE; no obstante, al tratarse de un merge no verificado, este dato debe considerarse no disponible para este artefacto concreto.

Su relevancia es acotada pero interesante para la comunidad: demuestra el patrón de especialización por merge (razonamiento + dominio de seguridad) sin reentrenamiento, algo útil para tareas de análisis de reglas YARA, detección de amenazas y generación de firmas, donde el razonamiento estructurado aporta valor. Es un modelo de hobby/research con 18 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados, por lo que debe tratarse como experimental.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only, linaje DeepSeek-R1-Distill-Qwen / Qwen 2.5) |
| Parámetros totales | 7.615.616.512 (≈7,6B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (linaje Qwen2.5 sugiere 32K–128K, no verificado) |
| Tipos de cuantización | no disponible oficialmente; al ser safetensors en bfloat16 es cuantificable a GGUF/AWQ/GPTQ con herramientas estándar |
| Idiomas soportados | no disponibles (heredados de Qwen2.5 y DeepSeek-R1-Distill, presumiblemente multilingüe, no verificado) |
| Licencia | no disponible (la model card no declara licencia; depende de las licencias upstream) |
| Formato de pesos | safetensors (bfloat16) |
| Método de creación | merge SLERP con mergekit (t = [0, 0.5, 0.25]) |
| Modelos base | deepseek-ai/DeepSeek-R1-Distill-Qwen-7B y vtriple/Qwen-2.5-7B-Threatflux |
| Tamaño del repositorio | 15,2 GB |
| Pipeline | text-generation |
| Librería | transformers |

## Arquitectura y entrenamiento

El modelo no se ha entrenado: es un merge de pesos con mergekit usando SLERP (Spherical Linear Interpolation) con parámetro t = [0, 0.5, 0.25] y dtype bfloat16, tomando deepseek-ai/DeepSeek-R1-Distill-Qwen-7B como base_model. SLERP interpola esféricamente los tensores de ambos modelos por capas, lo que en la práctica mezcla las representaciones de razonamiento del modelo de DeepSeek con las de dominio de ciberseguridad de Threatflux. Al no haber fine-tuning posterior ni calibración, no existe garantía de que las capacidades de ambos progenitores se preserven íntegramente; los merges SLERP suelen degradar ligeramente el rendimiento en benchmarks generales a cambio de especialización.

El progenitor DeepSeek-R1-Distill-Qwen-7B es una destilación de DeepSeek-R1 sobre Qwen2.5-7B, entrenada con datos de razonamiento (cadenas de pensamiento) generados por R1, e incluye comportamiento de "thinking mode" mediante etiquetas think. El progenitor Threatflux es un Qwen 2.5-7B ajustado para tareas de seguridad y análisis de amenazas. La combinación pretende un modelo que razone sobre problemas de seguridad, pero la model card no documenta datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF/DPO en el merge (no aplica, al ser un merge). No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en formato chat (pipeline text-generation, tags conversational).
- Razonamiento paso a paso heredado de DeepSeek-R1-Distill-Qwen-7B, con etiquetas think para modo de pensamiento (según el linaje; no verificado en este merge).
- Sesgo de dominio hacia ciberseguridad, análisis de amenazas y presumiblemente generación/interpretación de reglas YARA (por el nombre del modelo y el progenitor Threatflux; no documentado explícitamente).
- Generación de código y matemáticas a nivel de un Qwen2.5-7B (capacidad heredada, no verificada tras el merge).
- Soporte multilingüe presumible por el linaje Qwen2.5 (no declarado en la model card).
- Tool calling / function calling: no documentado en la model card; el linaje Qwen2.5 lo soporta, pero el merge no lo garantiza.
- Capacidades de agente y razonamiento multi-paso: parcialmente esperables por el linaje de razonamiento, no verificadas.
- Visión y audio: no soportados (modelo solo texto).

## Casos de uso

- Generación asistida de reglas YARA: el modelo puede redactar y revisar reglas de detección a partir de descripciones de malware o indicadores, combinando el razonamiento estructurado del progenitor DeepSeek con el sesgo de seguridad de Threatflux. Adecuado para prototipado de firmas en laboratorios de análisis.
- Análisis de informes de amenazas: resumir y extraer indicadores (IOCs) de textos técnicos de seguridad, usando la ventana de contexto heredada de Qwen2.5 para documentos largos (sujeto a verificación del contexto efectivo tras el merge).
- Asistente de triaje en SOC (centro de operaciones de seguridad): conversaciones multi-turno para clasificar alertas y sugerir hipótesis de investigación, aprovechando el modo de razonamiento con etiquetas think para explicar el razonamiento.
- Explicación de código malicioso: analizar fragmentos de scripts o binarios descritos en texto y explicar su comportamiento paso a paso, útil en formación de analistas.
- Generación de documentación técnica de seguridad: redactar guías, playbooks y checklists con razonamiento explícito, revisables por un analista humano.
- Prototipado de pipelines de detección: integrar el modelo vía transformers o TGI (tag endpoints_compatible) para generar y validar expresiones de detección en entornos de prueba, siempre con validación humana.
- Educación y CTFs: asistente para resolver retos de ciberseguridad con explicaciones razonadas, en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de tareas de seguridad, y al tratarse de un merge SLERP no calibrado no es posible inferir el rendimiento a partir de los progenitores sin medición directa.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 15,2 GB de pesos, más overhead de activaciones y KV cache; se recomienda al menos 18–20 GB de VRAM para contexto moderado.
- VRAM en cuantización de 8 bits: alrededor de 8–9 GB; en 4 bits (GGUF Q4_K_M): aproximadamente 4,5–5,5 GB.
- GPU recomendadas: A100 40GB/80GB, H100, L40S o RTX 4090 (24 GB) para bfloat16 con contexto amplio; RTX 3090/4080 (16–24 GB) para cuantización 8 bits; GPUs de 8 GB para cuantización 4 bits con contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en bfloat16 o 8 bits, y en GPUs de 8–12 GB con cuantización 4 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible), vLLM, llama.cpp/Ollama tras conversión a GGUF, y TGI. No hay cuantizaciones oficiales publicadas en el repo.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-YARA-Thinker-7B (este) | 7,6B | no disponible | Razonamiento + seguridad (merge SLERP) | no disponible | HF, 18 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7,6B | 128K (según model card upstream) | Razonamiento destilado de R1 | MIT (según upstream) | HF, ampliamente usado |
| vtriple/Qwen-2.5-7B-Threatflux | ~7,6B | 32K+ (linaje Qwen2.5) | Ciberseguridad / amenazas | no disponible | HF |
| Qwen2.5-7B-Instruct | 7,6B | 128K | Instrucciones generales | Apache 2.0 (según upstream) | HF, muy usado |

El modelo combina dos nichos (razonamiento y seguridad) que ninguno de los progenitores cubre por separado, pero carece de benchmarks que permitan comparar su rendimiento real frente a ellos. Frente a Qwen2.5-7B-Instruct, es más especializado pero menos validado y con licencia incierta.

## Limitaciones y advertencias

- Licencia no declarada: la model card no especifica licencia; el uso comercial depende de las licencias de los modelos base (DeepSeek-R1-Distill-Qwen-7B y Qwen-2.5-7B-Threatflux), que deben verificarse antes de cualquier despliegue productivo.
- Merge no validado: al ser un SLERP sin fine-tuning posterior ni evaluación, es probable la degradación de capacidades generales (código, matemáticas, multilingüe) respecto a los progenitores.
- Riesgo de alucinación: la propia model card advierte que los modelos pueden alucinar y producir salidas inexactas, sesgadas o impredecibles; no debe usarse para decisiones de seguridad críticas sin verificación humana.
- Sin benchmarks ni documentación de contexto: no hay datos de rendimiento ni de longitud de contexto efectiva tras el merge.
- Sesgos conocidos: no documentados; hereda los sesgos de Qwen2.5 y DeepSeek-R1-Distill, no medidos en este artefacto.
- Uso en producción desaconsejado por el autor: se publica "AS IS", como proyecto de hobby e investigación, sin garantías de precisión, fiabilidad ni idoneidad.
- Riesgo de uso dual en ciberseguridad: el sesgo hacia amenazas y YARA puede facilitar tanto detección defensiva como generación de contenido ofensivo si no se aplican salvaguardas.
- Idiomas no declarados: no hay confirmación oficial de qué idiomas mantiene el merge.
- Sin cuantizaciones oficiales: el usuario debe generar sus propias versiones GGUF/AWQ y validarlas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EryriLabs/DeepSeek-R1-Distill-Qwen-YARA-Thinker-7B
- Modelo base 1: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Modelo base 2: https://huggingface.co/vtriple/Qwen-2.5-7B-Threatflux
- mergekit (herramienta de merge): https://github.com/cg123/mergekit
- Perfil del autor en Hugging Face: https://huggingface.co/EryriLabs
