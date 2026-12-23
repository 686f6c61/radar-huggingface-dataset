# merterbak/Seed-0.5B

## Resumen

Seed-0.5B es un modelo de lenguaje decoder-only denso de aproximadamente 506 millones de parametros, desarrollado por el usuario merterbak y publicado bajo licencia Apache 2.0. Se trata de un entrenamiento desde cero (from scratch) sobre el subconjunto `sample-10BT` del dataset HuggingFaceFW/fineweb-edu, con un presupuesto total de 6.000 millones de tokens.

El modelo no ha pasado por fases de instruccion (instruction tuning) ni de alineamiento, por lo que su comportamiento es el de un modelo de completado de documentos y no de generacion conversacional. Su proposito declarado es educativo, de investigacion y experimental: sirve como referencia reproducible de un pipeline completo de entrenamiento de un LLM pequeno, con codigo disponible en GitHub.

Es relevante ahora por su caracter didactico y por su huella reducida: con 506 millones de parametros y licencia permisiva, puede ejecutarse en hardware de consumo y estudiarse de extremo a extremo. No obstante, sus 6B tokens de entrenamiento son insuficientes para un anclaje factual solido, y el propio autor advierte de posibles imprecisiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (custom_code) |
| Parametros totales | 506.003.456 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere trust_remote_code) |

## Arquitectura y entrenamiento

Seed-0.5B es un transformer decoder-only denso de 0,5B de parametros, sin mezcla de expertos. El modelo y el tokenizer se entrenaron desde cero sobre el split `sample-10BT` de fineweb-edu, con un total de 6.000 millones de tokens. La model card indica que esta cantidad es suficiente para aprender gramatica y estructura razonables, pero insuficiente para un conocimiento factual robusto.

No se documentan en la informacion disponible detalles como el numero de capas, dimensiones de atencion, tipo de atencion (estandar o lineal), ni fases de RLHF, DPO o SFT. El modelo requiere `trust_remote_code=True` para cargarse, lo que implica que el repositorio incluye codigo de modelado personalizado. Existe una version Instruct separada (merterbak/Seed-0.5B-Instruct) y una demo en un Space, pero la ficha se centra en la version base.

## Capacidades

- Generacion de texto en ingles mediante completado de documentos (document completion), no como asistente conversacional.
- Aprendizaje de gramatica y estructura de frases a partir de 6B tokens de fineweb-edu.
- Generacion autoregresiva con parametros de muestreo (temperature, top_k, repetition_penalty, no_repeat_ngram_size).
- No dispone de instruction tuning, por lo que no sigue instrucciones de forma fiable en esta version base.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta soporte multimodal (vision, audio) ni modo de razonamiento extendido.
- Capacidad multilingue: solo ingles segun los metadatos.

## Casos de uso

- Investigacion educativa sobre entrenamiento de LLMs: el modelo y su codigo en GitHub permiten reproducir y estudiar un pipeline completo desde cero con un presupuesto de computo modesto (6B tokens).
- Experimentos de completado de texto en ingles: dado un prefijo como "Climate change can affect", el modelo genera continuaciones coherentes a nivel gramatical, util para estudiar efectos de temperatura y penalizaciones de repeticion.
- Base para fine-tuning posterior: al ser un modelo denso de 0,5B con licencia Apache 2.0, puede servir como punto de partida para SFT o DPO en tareas especificas de dominio.
- Docencia y formacion practica: permite ilustrar conceptos de tokenizacion, decodificacion autoregresiva y evaluacion de modelos en un entorno de recursos limitados.
- Prototipado de pipelines de inferencia: util para probar integraciones con transformers y flujos de cuantizacion en hardware de consumo antes de escalar a modelos mayores.
- Analisis de comportamiento de modelos pequenos: estudio de alucinacion y falta de anclaje factual con un presupuesto de entrenamiento controlado y conocido (6B tokens).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 506M de parametros en fp16/bf16 se situa en torno a 1 GB de pesos; en int8 aproximadamente 0,5 GB; en int4 alrededor de 0,25 GB (estimaciones teoricas, no documentadas por el autor).
- GPU recomendadas: no documentadas. Por tamano, cabe en GPUs de consumo como RTX 3060, RTX 4070 o superiores, y tambien en GPUs de datacenter (A100, H100) sin aprovechamiento pleno.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con al menos 2-4 GB de VRAM.
- Opciones de despliegue: la model card muestra uso con transformers (`AutoModelForCausalLM` y `AutoTokenizer` con `trust_remote_code=True`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; la disponibilidad de GGUF no esta confirmada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Seed-0.5B | 506M | no disponible | Apache 2.0 | Entrenado from scratch con 6B tokens de fineweb-edu; solo ingles; sin instruction tuning |
| Seed-0.5B-Instruct | ~506M (misma base) | no disponible | Apache 2.0 | Version con instruction tuning del mismo autor |
| Alternativas comparables | no disponible | no disponible | no disponible | No se dispone de datos de modelos equivalentes en la informacion proporcionada |

## Limitaciones y advertencias

- Entrenado con solo 6B tokens: el propio autor advierte de que es insuficiente para un anclaje factual solido, con riesgo elevado de generar informacion inexacta o imprecisa (alucinacion).
- No es un modelo conversacional: al no tener instruction tuning, no sigue instrucciones de forma fiable; su tarea es el completado de documentos.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio; conviene revisar dicho codigo antes de usarlo en produccion.
- La longitud de contexto no esta documentada, lo que dificulta planificar aplicaciones con ventanas largas.
- Aunque la licencia Apache 2.0 permite uso comercial, el autor lo libera principalmente con fines educativos, de investigacion y experimentales; no se recomienda su uso en produccion sin evaluacion previa.
- No se han publicado benchmarks que permitan comparar su rendimiento de forma objetiva.
- El tamano del repositorio (17,2 GB) es desproporcionado respecto a los 506M de parametros, probablemente por artefactos de entrenamiento (checkpoints u optimizador); conviene revisar el contenido antes de descargarlo completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/merterbak/Seed-0.5B
- Version Instruct: https://huggingface.co/merterbak/Seed-0.5B-Instruct
- Demo Instruct (Space): https://huggingface.co/spaces/merterbak/Seed-0.5B-Instruct
- Repositorio GitHub del proyecto: https://github.com/merterbak/llm-from-scratch
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
