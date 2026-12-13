# ikkiren/Llama-3.2-1B-Instruct-Leaf-RU

## Resumen

Llama-3.2-1B-Instruct-Leaf-RU es un ajuste fino (fine-tuning) supervisado del modelo meta-llama/Llama-3.2-1B-Instruct, publicado por el usuario ikkiren en Hugging Face. El modelo parte de la arquitectura transformer decoder-only de Llama 3.2 en su variante de 1.235.814.400 parametros y ha sido adaptado mediante SFT sobre un dataset propio denominado ikkiren/leaf-sft-llama-3.2-1b-instruct-ru, orientado a mejorar el comportamiento conversacional en ruso manteniendo capacidades en ingles.

El objetivo declarado por los metadatos es ofrecer una variante ligera y conversacional para rusoparlantes, un nicho donde los modelos de 1B parametros suelen tener un soporte linguistico limitado. Al derivar del Instruct oficial de Meta, hereda la tokenizacion, la ventana de contexto y el esquema de licencia Llama 3.2, lo que condiciona su uso comercial.

La relevancia practica del modelo es limitada por su tamano y por la ausencia de benchmarks publicados, pero resulta un candidato razonable para despliegues en entornos con recursos restringidos, prototipado rapido en ruso y experimentacion con tecnicas de ajuste fino sobre modelos pequenos. El acceso esta restringido (gated) en el Hub, por lo que es necesario aceptar las condiciones de Meta antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Llama 3.2 1B: 128.000 tokens segun la model card original de Meta) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; al ser safetensors en BF16/FP16 es cuantizable a GGUF, AWQ, GPTQ, bitsandbytes por herramientas externas |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors |
| Tamano del repositorio | 2,5 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Acceso | restringido (gated), requiere aceptar condiciones |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Llama-3.2-1B-Instruct oficial de Meta, que emplea una arquitectura transformer decoder-only con atencion causal, normalizacion RMSNorm, activacion SwiGLU y RoPE para el codificado posicional. Al tratarse de la variante de 1B, no incorpora las optimizaciones de atencion con GQA tan agresivas de las variantes mayores, aunque mantiene el diseno general de la familia 3.2. El contexto nativo del modelo base es de 128.000 tokens, aunque la informacion proporcionada no confirma que el fine-tuning lo preserve.

El entrenamiento consiste en SFT sobre el dataset ikkiren/leaf-sft-llama-3.2-1b-instruct-ru, cuyo contenido, tamano y composicion no se detallan en la informacion disponible. No se documenta el uso de RLHF, DPO, tecnicas de decodificacion especulativa ni innovaciones de atencion lineal. Tampoco se especifica el numero de tokens de entrenamiento, la mezcla de idiomas ni hiperparametros como learning rate o numero de epocas. La fecha de creacion (2026-12-13) y la ausencia de documentacion adicional sugieren un experimento individual mas que un lanzamiento corporativo.

## Capacidades

- Generacion de texto conversacional en ruso e ingles, heredada del Instruct base y reforzada por el SFT.
- Razonamiento basico y respuesta a instrucciones de complejidad moderada, limitado por el tamano de 1B parametros.
- Generacion de codigo sencillo y explicaciones tecnicas, aunque sin garantias de calidad en tareas complejas.
- Soporte de tool calling y function calling: no documentado en la informacion proporcionada; el base Llama 3.2 1B-Instruct lo soporta de forma oficial, pero no se confirma que el fine-tuning lo preserve.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues limitadas a ru y en segun los metadatos; el resto de idiomas del base puede degradarse tras el ajuste.
- Sin soporte de vision, audio ni modo thinking explicito.

## Casos de uso

- Prototipado de asistentes conversacionales en ruso: el modelo puede gestionar dialogos multi-turno basicos en un portatil con GPU consumer, lo que permite iterar sobre prompts y flujos antes de escalar a modelos mayores.
- Clasificacion y etiquetado de textos en ruso: con prompts few-shot, sirve para tareas de extraccion de entidades, analisis de sentimiento o categorizacion en pipelines de bajo coste.
- Generacion de respuestas en chatbots de soporte de primer nivel: adecuado para FAQ y consultas repetitivas donde la latencia y el coste importan mas que la profundidad del razonamiento.
- Traduccion asistida ru-en y en-ru en entornos con recursos limitados: util para preprocesar corpus o generar borradores que luego se revisan manualmente.
- Educacion y practica de idiomas: puede actuar como interlocutor en ruso para ejercicios de conversacion, con la advertencia de posibles alucinaciones en datos factuales.
- Fine-tuning adicional como base: al ser un checkpoint pequeno y abierto (bajo licencia Llama), sirve como punto de partida para experimentos de SFT en ruso con datasets propios.
- Generacion de resumenes cortos de documentos en ruso: util en pipelines de monitorizacion de noticias o correos donde el contexto necesario es reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 2,5 GB de pesos mas overhead de activaciones y cache KV, en torno a 3-4 GB en total para contextos cortos.
- VRAM estimada en cuantizacion 8 bits: alrededor de 1,5 GB; en 4 bits (GGUF Q4_K_M o similar): en torno a 1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para BF16 (RTX 3050, RTX 4060, T4); para cuantizacion 4 bits cabe en GPUs integradas o incluso en CPU con llama.cpp.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas modernas e incluso en Apple Silicon y CPU.
- Opciones de despliegue: transformers con accelerate, vLLM, llama.cpp (tras conversion a GGUF), Ollama (tras publicacion de un Modelfile), TGI (el tag text-generation-inference esta presente).
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera un throughput alto en GPU consumer (cientos de tokens por segundo en A100, decenas en RTX 4090 con batch pequeno), pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| Llama-3.2-1B-Instruct-Leaf-RU (este) | 1,24B | no confirmado (base: 128k) | ru, en | Llama 3.2 | gated |
| meta-llama/Llama-3.2-1B-Instruct | 1,24B | 128k | multilingue (8 oficiales) | Llama 3.2 | gated |
| Qwen2.5-1.5B-Instruct | 1,54B | 32k | multilingue amplio | Apache 2.0 | abierto |
| Gemma-2-2B-it | 2,6B | 8k | multilingue | Gemma Terms | gated |

El modelo se posiciona como una variante especializada en ruso del Llama 3.2 1B, con la ventaja de un ajuste conversacional orientado a ese idioma pero sin benchmarks que lo respalden. Frente a Qwen2.5-1.5B-Instruct, la licencia Apache 2.0 de este ultimo es mas permisiva y su soporte multilingue esta mejor documentado; frente a Gemma-2-2B-it, el modelo de Google ofrece mayor tamano y contexto mas corto pero con evaluaciones publicas. La eleccion depende de si el sesgo hacia el ruso justifica renunciar a la trazabilidad de benchmarks.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de mejora sobre el base en ruso ni de regresion en otras tareas.
- Riesgo de alucinacion elevado por el tamano de 1B parametros, especialmente en tareas factuales y de razonamiento multi-paso.
- Sesgos desconocidos: el dataset de SFT no esta documentado, por lo que no se puede evaluar la composicion tematica, demografica ni la calidad de las anotaciones.
- Posible degradacion del multilingue original: al ajustar sobre ru/en, el resto de idiomas del base puede empeorar.
- Licencia Llama 3.2 Community: permite uso comercial con restricciones (umbral de 700 millones de usuarios mensuales, obligacion de atribucion y de nombrar el modelo "Llama"), pero no es una licencia de codigo abierto plena.
- Acceso gated: requiere aceptar terminos en el Hub, lo que complica la automatizacion de descargas y la reproducibilidad.
- Fecha de creacion futura (2026-12-13) en los metadatos, lo que puede indicar un error de reloj o una publicacion planificada; conviene verificar la integridad del repositorio.
- Sin garantias de soporte de tool calling ni de agentes tras el fine-tuning; verificar empiricamente antes de usarlo en produccion.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikkiren/Llama-3.2-1B-Instruct-Leaf-RU
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Dataset de SFT: https://huggingface.co/datasets/ikkiren/leaf-sft-llama-3.2-1b-instruct-ru
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Repositorio oficial de Llama: https://github.com/meta-llama/llama-models
