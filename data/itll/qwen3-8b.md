# ITLL/Qwen3-8B

## Resumen

Qwen3-8B es un modelo de lenguaje causal de tipo denso desarrollado por el equipo Qwen (Alibaba Cloud), publicado bajo licencia Apache 2.0. Esta ficha describe la réplica alojada en el Hub por el usuario ITLL bajo el identificador `ITLL/Qwen3-8B`, un espejo del modelo oficial `Qwen/Qwen3-8B` que se apoya en el checkpoint base `Qwen/Qwen3-8B-Base`. El modelo resuelve el problema de conciliar razonamiento profundo y diálogo eficiente en un único checkpoint: incorpora un conmutador que alterna entre modo thinking (razonamiento paso a paso para matemáticas, código y lógica) y modo non-thinking (respuesta directa de baja latencia) sin necesidad de cargar dos modelos distintos.

Con 8.190.735.360 parámetros totales (6,95B no pertenecientes a embeddings), 36 capas y atención con GQA (32 cabezas de consulta y 8 de clave-valor), el modelo ofrece una ventana de contexto nativa de 32.768 tokens ampliable a 131.072 mediante YaRN. Es relevante para desarrolladores que necesitan un modelo de tamaño medio, desplegable en una sola GPU de 24 GB en cuantización de 8 bits, con capacidades de agente, tool calling y soporte de más de 100 idiomas.

La relevancia actual del modelo radica en su equilibrio entre coste de inferencia y calidad: al ser denso y no MoE, su comportamiento es predecible en producción, y su integración con vLLM, SGLang, llama.cpp y Ollama está consolidada. Esta réplica concreta no aporta modificaciones respecto al original; es un espejo sin descargas ni interacciones registradas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (decoder-only) con GQA |
| Parametros totales | 8.190.735.360 (8,2B); 6,95B sin embeddings |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | No especificados en la model card; el ecosistema soporta GGUF, AWQ, GPTQ y FP8 a traves de llama.cpp, vLLM y SGLang |
| Idiomas soportados | Mas de 100 idiomas y dialectos (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 16,4 GB); conversiones GGUF disponibles en el ecosistema |
| Capas | 36 |
| Cabezas de atencion | 32 para Q, 8 para KV (GQA) |
| Modelo base | Qwen/Qwen3-8B-Base |
| Libreria | transformers (requiere >= 4.51.0) |

## Arquitectura y entrenamiento

Qwen3-8B es un transformer decoder-only denso con normalización RMSNorm y atención con GQA, lo que reduce el coste de memoria de la caché KV en inferencia respecto a atención multi-cabeza completa. La model card no detalla el número exacto de tokens de entrenamiento ni la composición del dataset, pero sí indica que el modelo pasó por fases de preentrenamiento y post-entrenamiento. El post-entrenamiento incluye alineación con preferencias humanas orientada a escritura creativa, role-playing y diálogo multi-turno, además de un refuerzo específico de las capacidades de razonamiento que la model card sitúa por encima de QwQ-32B en modo thinking y de Qwen2.5-Instruct en modo non-thinking.

La innovación técnica principal es el conmutador `enable_thinking` integrado en la plantilla de chat: el modelo puede emitir un bloque de razonamiento delimitado por etiquetas think antes de la respuesta final, o bien responder directamente. En modo thinking la model card recomienda temperatura 0,6, top-p 0,95, top-k 20 y min-p 0, y advierte explícitamente contra la decodificación greedy por riesgo de repeticiones infinitas. El soporte de contexto largo se logra mediante YaRN, que escala las posiciones rotatorias para extender la ventana efectiva hasta 131.072 tokens.

## Capacidades

- Generación de texto y diálogo multi-turno con alineación orientada a preferencias humanas.
- Razonamiento explícito en modo thinking para matemáticas, lógica y código.
- Generación y comprensión de código en múltiples lenguajes.
- Tool calling y function calling en ambos modos (thinking y non-thinking).
- Capacidades de agente: planificación multi-paso e integración con herramientas externas.
- Soporte multilingüe de más de 100 idiomas y dialectos, con instrucciones y traducción.
- Conmutación entre modo thinking y non-thinking dentro del mismo checkpoint.
- Escritura creativa y role-playing.
- No dispone de visión ni audio según la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 32.768 tokens de contexto nativo, suficiente para incorporar historial extenso y documentación de producto, y puede operar en modo non-thinking para minimizar latencia.
- Generación de código en producción: el modo thinking mejora la resolución de tareas algorítmicas complejas, mientras que el tool calling permite integrar el modelo en pipelines de CI/CD que consulten repositorios o ejecuten tests.
- Agentes autónomos con herramientas: la combinación de razonamiento multi-paso y function calling en ambos modos lo hace adecuado para orquestadores que encadenan llamadas a APIs, bases de datos y servicios externos.
- Asistente de análisis matemático y financiero: el modo thinking con temperatura 0,6 y top-p 0,95 está pensado para problemas de varios pasos donde la trazabilidad del razonamiento importa.
- Traducción y localización multilingüe: con más de 100 idiomas soportados, puede emplearse en pipelines de traducción automática con instrucciones específicas de tono y registro.
- Generación de documentación técnica: a partir de código fuente o especificaciones, el modelo puede redactar guías y referencias en modo non-thinking para reducir coste por token.
- Chatbot embebido en aplicaciones de escritorio: al caber en una GPU de consumo en cuantización de 4 u 8 bits, puede desplegarse localmente con Ollama o llama.cpp sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al blog y la documentación oficiales de Qwen para consultar las evaluaciones, pero no incluye cifras concretas de MMLU, HumanEval, GSM8K ni otras métricas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 16,4 GB solo para pesos, más caché KV; requiere GPU de 24 GB o superior para contexto largo.
- VRAM estimada en cuantización de 8 bits: en torno a 8-9 GB de pesos, viable en RTX 4090 (24 GB) con contexto amplio.
- VRAM estimada en cuantización de 4 bits: en torno a 5-6 GB de pesos, viable en RTX 3090, RTX 4080, RTX 4090 y GPUs de 8 GB con contexto moderado.
- GPU recomendadas para producción: A100 40/80 GB, H100, L40S; para desarrollo, RTX 4090 o RTX A6000.
- Cabe en GPU de consumo: sí, en cuantizaciones de 4 y 8 bits; en FP16 requiere al menos 24 GB.
- Opciones de despliegue: vLLM (>= 0.8.5) con `--enable-reasoning --reasoning-parser deepseek_r1`, SGLang (>= 0.4.6.post1) con `--reasoning-parser qwen3`, llama.cpp, Ollama, LM Studio, MLX-LM, KTransformers y TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-8B (esta ficha) | 8,2B denso | 32.768 nativos / 131.072 con YaRN | Apache 2.0 | Modo thinking conmutable, tool calling, 100+ idiomas |
| Qwen2.5-7B-Instruct | 7,6B denso | 32.768 nativos / 131.072 con YaRN | Apache 2.0 | Generación anterior; sin modo thinking nativo |
| Llama 3.1 8B Instruct | 8B denso | 131.072 nativos | Llama 3.1 Community License | Contexto largo nativo, licencia con restricciones de uso |
| Mistral 7B Instruct | 7,3B denso | 32.768 nativos | Apache 2.0 | Sin modo thinking ni soporte multilingüe amplio comparable |

Los datos de rendimiento comparado no están disponibles en la información proporcionada; la comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Riesgo de alucinación inherente a los modelos de lenguaje; la model card no documenta tasas específicas.
- En modo thinking, la decodificación greedy puede provocar degradación y repeticiones infinitas; es obligatorio usar muestreo con los parámetros recomendados.
- La ventana de 131.072 tokens requiere activar YaRN; sin esa configuración el límite efectivo es de 32.768 tokens.
- La model card no detalla sesgos conocidos ni evaluaciones de seguridad específicas.
- El repositorio `ITLL/Qwen3-8B` es una réplica sin descargas ni interacciones registradas; para producción conviene validar la integridad de los pesos frente al repositorio oficial `Qwen/Qwen3-8B`.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento de las políticas de uso del modelo original.
- Requiere `transformers>=4.51.0`; versiones anteriores fallan con `KeyError: 'qwen3'`.

## Enlaces

- Réplica en Hugging Face: https://huggingface.co/ITLL/Qwen3-8B
- Modelo oficial: https://huggingface.co/Qwen/Qwen3-8B
- Checkpoint base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub: https://github.com/QwenLM/Qwen3
- Documentación: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Licencia: https://huggingface.co/Qwen/Qwen3-8B/blob/main/LICENSE
