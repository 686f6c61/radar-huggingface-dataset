# khanhphamcao/qwen2.5-coder-3b-text-to-sql-lora

## Resumen

El modelo `khanhphamcao/qwen2.5-coder-3b-text-to-sql-lora` es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario khanhphamcao sobre el modelo base Qwen/Qwen2.5-Coder-3B-Instruct. Su propósito declarado, a partir del identificador del repositorio, es la conversión de lenguaje natural a SQL (text-to-SQL), una tarea en la que el modelo recibe una pregunta en lenguaje natural y debe generar la consulta SQL correspondiente. El adaptador se distribuye como pesos PEFT en formato safetensors con un tamaño de repositorio de 0,1 GB, lo que confirma que se trata únicamente de los pesos del adaptador y no del modelo completo.

El modelo base Qwen2.5-Coder-3B-Instruct es un transformer decoder-only de 3.000 millones de parámetros desarrollado por Alibaba Qwen, especializado en código y ajustado con instrucciones. El adaptador se ha entrenado mediante SFT (supervised fine-tuning) usando las librerías transformers y trl, y se carga con PEFT 0.21.0. La relevancia de esta ficha radica en documentar con rigor un adaptador de nicho con información pública muy limitada: la model card del autor es prácticamente una plantilla sin rellenar, por lo que la mayor parte de los datos técnicos específicos del ajuste no están disponibles.

La ficha combina los datos verificables del repositorio (tags, modelo base, framework, tamaño) con las características conocidas del modelo base Qwen2.5-Coder-3B-Instruct, indicando explícitamente cuándo un dato corresponde al adaptador y cuándo al modelo base. Cualquier dato no confirmado se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-Coder-3B-Instruct); adaptador LoRA sobre proyecciones del transformer |
| Parametros totales | 3.000 millones en el modelo base; el adaptador LoRA añade un número reducido de parámetros entrenables (no disponible el recuento exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para el adaptador; el modelo base Qwen2.5-Coder-3B-Instruct soporta 32.768 tokens (ampliable a 131.072 con YaRN según la documentación de Qwen) |
| Tipos de cuantizacion | No disponible para el adaptador; el modelo base admite cuantización a 8 bits, 4 bits (GPTQ, AWQ, GGUF) mediante herramientas estándar |
| Idiomas soportados | No disponible en la model card; el modelo base Qwen2.5-Coder está entrenado principalmente en inglés con soporte multilingüe limitado |
| Licencia | No disponible (la model card no la especifica; el modelo base Qwen2.5-Coder-3B-Instruct se distribuye bajo Apache 2.0) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-Coder-3B-Instruct, un transformer decoder-only con atención causal estándar, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El modelo base fue preentrenado por Alibaba Qwen sobre un corpus masivo con énfasis en código y posteriormente ajustado con instrucciones y preferencias. El adaptador LoRA congela los pesos del modelo base e introduce matrices de bajo rango en determinadas capas, lo que reduce drásticamente el coste de entrenamiento y el tamaño del artefacto (0,1 GB en el repositorio).

Los detalles concretos del entrenamiento del adaptador no están disponibles: la model card no especifica el dataset text-to-SQL utilizado, el número de tokens de entrenamiento, la composición del corpus, el rango y alpha del LoRA, la tasa de aprendizaje ni la precisión mixta empleada. Los tags indican SFT con trl y PEFT 0.21.0, pero no hay información sobre si se aplicó DPO, RLHF u otras etapas posteriores. Tampoco se documenta ninguna innovación técnica específica del adaptador más allá del ajuste supervisado estándar.

## Capacidades

- Generación de consultas SQL a partir de descripciones en lenguaje natural, presumiblemente el objetivo principal del ajuste.
- Generación de texto general y conversación, heredadas del modelo base Qwen2.5-Coder-3B-Instruct.
- Generación y explicación de código en múltiples lenguajes, capacidad del modelo base.
- Razonamiento matemático básico y resolución de problemas, limitado por el tamaño de 3B del modelo base.
- Soporte de tool calling y function calling, disponible en el modelo base Qwen2.5-Coder-Instruct.
- Capacidad de seguir instrucciones multi-turno, heredada del ajuste instructivo del modelo base.
- Capacidades multilingües limitadas, principalmente inglés, según el modelo base.
- No se documenta soporte de visión, audio ni modo de razonamiento extendido (thinking mode) en el adaptador.

## Casos de uso

- Asistente de consultas SQL en herramientas de BI: el adaptador traduce preguntas de negocio en lenguaje natural a consultas SQL ejecutables contra un esquema conocido, integrándose en paneles de análisis donde el usuario final no domina SQL.
- Generación de consultas para pipelines de datos: en entornos ETL, el modelo puede generar consultas de transformación y agregación a partir de especificaciones textuales, reduciendo el tiempo de escritura manual.
- Formación y onboarding de analistas: el adaptador puede usarse como generador de ejemplos de consultas SQL para documentación interna y materiales de formación, con revisión humana posterior.
- Prototipado rápido de APIs de consulta: un servicio que recibe una pregunta y un esquema de base de datos y devuelve SQL candidato, útil para validar la viabilidad de un producto text-to-SQL antes de invertir en un modelo mayor.
- Automatización de tareas repetitivas de reporting: generación de consultas de agregación y filtrado sobre tablas conocidas para informes periódicos, con validación automática de sintaxis antes de la ejecución.
- Despliegue en entornos con recursos limitados: al ser un adaptador sobre un modelo de 3B, puede ejecutarse en una GPU consumer con cuantización, lo que permite prototipos locales o en el borde sin infraestructura de datacenter.
- Investigación sobre fine-tuning eficiente: el adaptador sirve como ejemplo reproducible de ajuste LoRA SFT con trl y PEFT para tareas de dominio específico, útil para estudiar el impacto del ajuste en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del autor no incluye métricas de evaluación, ni sobre text-to-SQL (por ejemplo, exact match o execution accuracy en Spider o BIRD) ni sobre capacidades generales del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base en FP16: aproximadamente 6-7 GB para los pesos de 3B parámetros, más overhead de activaciones y caché KV.
- VRAM estimada en cuantización de 8 bits: en torno a 3,5-4 GB; en 4 bits: aproximadamente 2-2,5 GB, más overhead.
- GPU recomendadas: NVIDIA A100 o H100 para despliegues de producción con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para desarrollo y prototipos.
- Cabe en GPU consumer: sí, el modelo base de 3B en cuantización de 4 u 8 bits cabe en GPUs con 8 GB o más de VRAM, como RTX 3060 Ti, RTX 4060 Ti o RTX 3070.
- Opciones de despliegue: el adaptador se carga con PEFT sobre transformers; para el modelo base fusionado se puede usar vLLM, TGI, llama.cpp u Ollama (estos dos últimos requieren convertir los pesos a GGUF).
- Latencia y throughput estimados: no disponibles para el adaptador; para el modelo base de 3B se esperan decenas de tokens por segundo en GPUs consumer y cientos en A100/H100, dependiendo de la cuantización y el batch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| khanhphamcao/qwen2.5-coder-3b-text-to-sql-lora | 3B (base) + LoRA | No disponible (base: 32K) | Text-to-SQL vía LoRA SFT | No disponible | Hugging Face, 8 descargas |
| Qwen/Qwen2.5-Coder-3B-Instruct | 3B | 32K (131K con YaRN) | Código e instrucciones generales | Apache 2.0 | Hugging Face, ampliamente usado |
| Codellama/CodeLlama-7b-Instruct-hf | 7B | 16K | Código e instrucciones | Llama 2 Community License | Hugging Face |
| defog/sqlcoder-7b-2 | 7B | 16K | Text-to-SQL especializado | CC BY-SA 4.0 | Hugging Face |

El adaptador no publica métricas que permitan comparar su rendimiento real frente a alternativas especializadas en text-to-SQL como SQLCoder. Su principal ventaja es el tamaño reducido (3B) y la posibilidad de ejecución en hardware modesto; su desventaja es la ausencia de evaluación pública y de licencia declarada.

## Limitaciones y advertencias

- La model card está prácticamente vacía: no se documentan dataset de entrenamiento, hiperparámetros, evaluación ni limitaciones, lo que impide validar la calidad del ajuste.
- Riesgo elevado de alucinación en SQL: el modelo puede generar consultas sintácticamente válidas pero semánticamente incorrectas o referencias a columnas inexistentes; se recomienda validación contra el esquema y ejecución en entorno controlado.
- Licencia no declarada: no se especifica la licencia del adaptador, lo que genera incertidumbre sobre el uso comercial; el modelo base es Apache 2.0, pero el adaptador no hereda automáticamente esa declaración.
- Idiomas no declarados: el modelo base está orientado al inglés, por lo que el rendimiento en castellano u otros idiomas puede ser limitado.
- Tamaño de 3B: capacidad de razonamiento y contexto efectivo inferiores a modelos de 7B o superiores, especialmente en esquemas de base de datos complejos con muchas tablas.
- Contexto del adaptador no verificado: aunque el modelo base soporta 32K tokens, no hay confirmación de que el ajuste LoRA preserve ese rendimiento en contextos largos.
- Sesgos del modelo base: puede reproducir sesgos presentes en los datos de preentrenamiento de Qwen, no auditados para este adaptador.
- Uso en producción no recomendado sin evaluación previa: con 8 descargas y sin métricas publicadas, el adaptador debe considerarse experimental.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/khanhphamcao/qwen2.5-coder-3b-text-to-sql-lora
- Modelo base Qwen2.5-Coder-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Documentación de Qwen2.5-Coder: https://qwenlm.github.io/blog/qwen2.5-coder/
- Librería PEFT: https://github.com/huggingface/peft
- Librería TRL: https://github.com/huggingface/trl
- Calculadora de impacto medioambiental citada en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
