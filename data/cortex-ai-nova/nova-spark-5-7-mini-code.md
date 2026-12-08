# cortex-ai-nova/NOVA-Spark-5.7-Mini-Code

## Resumen

NOVA-Spark-5.7-Mini-Code es un ajuste fino (fine-tune) del modelo North Mini Code desarrollado por el usuario cortex-ai-nova. El modelo base, North Mini Code, es un lanzamiento de investigación de pesos abiertos de Cohere y Cohere Labs, optimizado para generacion de codigo, ingenieria de software agentica y tareas de terminal. Se trata de un modelo de lenguaje de tipo decoder-only con arquitectura Transformer dispersa de mezcla de expertos (MoE).

El modelo cuenta con 30.484.303.872 parametros totales (aproximadamente 30B) con 3B parametros activos por token, lo que lo situa en la categoria 30B-A3B. Soporta una longitud de contexto de 256K tokens y una longitud maxima de salida de 64K tokens, lo que lo hace adecuado para tareas que requieren ventanas de contexto muy amplias, como el analisis de repositorios de codigo completos o sesiones agenticas prolongadas.

La relevancia de este modelo radica en su combinacion de eficiencia computacional (solo 3B parametros activos) con capacidades avanzadas de codigo y uso de herramientas, todo bajo licencia Apache 2.0. El fine-tune NOVA-Spark-5.7-Mini-Code hereda estas caracteristicas del modelo base, aunque la model card del ajuste no proporciona detalles adicionales sobre los datos o el proceso de fine-tuning especifico aplicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE dispersa (cohere2_moe) |
| Parametros totales | 30.484.303.872 (aproximadamente 30B) |
| Parametros activos | 3B por token |
| Longitud de contexto | 256K tokens (64K de salida maxima) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

North Mini Code, el modelo base, es un Transformer decoder-only con mezcla de expertos dispersa. Utiliza una implementacion de atencion eficiente que intercala atencion de ventana deslizante con RoPE y atencion global sin embeddings posicionales en una proporción 3:1. El bloque feed-forward es un bloque MoE con 128 expertos, de los cuales 8 se activan por token. Cada bloque experto es una FFN con activacion SwiGLU. El router aplica una funcion de activacion sigmoide a los logits antes de la seleccion top-k. Ademas, se emplea una capa densa unica antes de las capas dispersas.

El modelo base fue post-entrenado mediante un proceso en dos etapas: un ajuste fino supervisado (SFT) en cascada seguido de aprendizaje por refuerzo con recompensas verificables (RLVR), centrado en codificacion agentica. No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset. Para el fine-tune NOVA-Spark-5.7-Mini-Code, la model card no especifica los datos ni la metodologia empleada, mas alla de indicar que es un fine-tune de North Mini Code.

## Capacidades

- Generacion de texto y codigo en contextos conversacionales y de chat.
- Razonamiento y resolucion de problemas de programacion complejos, incluyendo generacion de codigo fuera del uso de herramientas (evaluado con SciCode y LiveCodeBench v6 en el modelo base).
- Capacidades agenticas para ingenieria de software: el modelo base fue entrenado especificamente para tareas de SWE-Bench y Terminal-Bench.
- Soporte de tool calling / function calling mediante plantillas de chat en Transformers, con descripciones de herramientas en formato JSON schema.
- Razonamiento multi-paso y uso de terminal para tareas agenticas.
- Capacidades multilingues: no disponible (no se especifican idiomas en la informacion proporcionada).
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD para autocompletar funciones, generar tests unitarios o sugerir correcciones, aprovechando su entrenamiento especifico en codigo y su ventana de contexto de 256K tokens para analizar archivos completos o repositorios extensos.

- Ingenieria de software agentica: gracias a su soporte de tool calling y su entrenamiento en tareas de terminal, puede emplearse como agente autonomo que ejecuta comandos, interpreta resultados y modifica codigo en entornos controlados, ideal para automatizar tareas de refactorizacion o depuracion.

- Asistente de terminal inteligente: el modelo puede gestionar sesiones interactivas de terminal, interpretar la salida de comandos y proponer siguientes pasos, lo que resulta util para herramientas de tipo CLI que requieran asistencia contextual.

- Analisis de repositorios completos: con 256K tokens de contexto, puede procesar grandes bases de codigo para responder preguntas sobre arquitectura, dependencias o posibles bugs, sin necesidad de fragmentar el contenido.

- Generacion de documentacion tecnica: el modelo puede leer el codigo fuente y generar documentacion, comentarios o guias de uso, aprovechando su comprension de multiples lenguajes de programacion y su capacidad para mantener coherencia en contextos largos.

- Automatizacion de pruebas y QA: puede generar casos de prueba, identificar edge cases y proponer correcciones basadas en la ejecucion de tests, integrándose en flujos de integracion continua.

- Chat de soporte tecnico especializado: con su capacidad conversacional y su conocimiento de codigo, puede atender consultas de desarrolladores sobre errores, APIs o mejores practicas, manteniendo contexto a lo largo de conversaciones multi-turno extensas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para el fine-tune NOVA-Spark-5.7-Mini-Code. El modelo base North Mini Code reporta evaluaciones en SWE-Bench Verified, SWE-Bench Pro, Terminal-Bench v2, Terminal-Bench Hard, SciCode y LiveCodeBench v6, pero los valores numericos no se incluyen en la informacion proporcionada (solo se referencia una imagen no accesible). No se inventan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: con 30.484 millones de parametros en precision FP16, se requieren aproximadamente 61 GB de VRAM solo para los pesos. En cuantizacion de 8 bits, unos 30-31 GB; en 4 bits, unos 15-16 GB. Estas estimaciones no incluyen el espacio adicional para el contexto (KV cache), que con 256K tokens puede ser significativo.

- GPU recomendadas: para FP16 se recomiendan GPU con 80 GB de VRAM como A100 80GB, H100 80GB o multiples GPU. Para cuantizacion 8 bits, una A100 40GB o RTX A6000 48GB podria ser suficiente. Para 4 bits, una RTX 4090 24GB o RTX 3090 24GB podria alojar los pesos, aunque el contexto largo requerira gestion cuidadosa de la memoria.

- ¿Cabe en consumer GPU? En cuantizacion 4 bits, si cabe en GPUs de 24 GB (RTX 4090, RTX 3090) para contextos moderados. Para contexto completo de 256K, se necesitaria offloading o mayor VRAM.

- Opciones de despliegue: al ser un modelo de transformers con arquitectura cohere2_moe, es compatible con librerias como vLLM (si soporta la arquitectura), TGI (Text Generation Inference) y llama.cpp (si se generan pesos GGUF, no disponibles en el repo). Ollama requeriria conversion a GGUF. La model card del modelo base recomienda transformers con parametros de muestreo temperature=1.0 y top_p=0.95.

- Latencia y throughput estimados: no disponible en la informacion proporcionada. Al ser un MoE con solo 3B parametros activos, se espera un throughput relativamente alto en comparacion con modelos densos de 30B, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NOVA-Spark-5.7-Mini-Code | 30.5B | 3B | 256K | Apache 2.0 | Hugging Face |
| North Mini Code (base) | 30B | 3B | 256K | Apache 2.0 | Hugging Face (CohereLabs) |
| Qwen3.6-35B-A3B (referenciado en la model card) | 35B | 3B | no disponible | no disponible | no disponible |
| Gemma4 (referenciado en la model card) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La model card del modelo base menciona comparaciones con Qwen3.6-35B-A3B y Gemma4 en tareas de codificacion agentica, pero sin cifras concretas en el texto extraido.

## Limitaciones y advertencias

- Sesgos conocidos: no se especifican en la informacion proporcionada, pero al ser un modelo entrenado principalmente en codigo, puede presentar sesgos hacia ciertos lenguajes de programacion, frameworks o practicas de desarrollo.

- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar codigo sintacticamente correcto pero funcionalmente incorrecto, o inventar APIs o funciones inexistentes. Se recomienda validacion humana y pruebas automatizadas en produccion.

- Limitaciones de contexto o idioma: aunque soporta 256K tokens de contexto, el rendimiento puede degradarse en ventanas muy largas. No se especifican los idiomas soportados, lo que supone una incertidumbre para aplicaciones multilingues.

- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, modificacion y distribucion, pero se debe conservar el aviso de licencia y no se ofrece garantia. El fine-tune NOVA-Spark-5.7-Mini-Code hereda la licencia Apache 2.0 del modelo base.

- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en Hugging Face, lo que indica que es un lanzamiento muy reciente y sin validacion comunitaria. La model card del fine-tune es escasa y no documenta el proceso de ajuste, los datos utilizados ni las evaluaciones del fine-tune especifico. Se recomienda evaluar exhaustivamente antes de usarlo en entornos criticos. Ademas, el repo ocupa 61 GB, lo que requiere espacio de almacenamiento considerable.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/cortex-ai-nova/NOVA-Spark-5.7-Mini-Code
- Modelo base North Mini Code (Cohere Labs): https://huggingface.co/CohereLabs/North-Mini-Code-1.0
- Blog post del modelo base: https://huggingface.co/blog/CohereLabs/introducing-north-mini-code
- Demo en Hugging Face Space: https://huggingface.co/spaces/CohereLabs/North-Mini-Code-1.0
- Cohere: https://cohere.com/
- Cohere Labs: https://cohere.com/research
